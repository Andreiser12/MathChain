using System.Text.Json;
using MathChain.Application.Assessment;
using MathChain.Application.DTOs;
using MathChain.Domain.Entities;
using MathChain.Domain.Enums;
using MathChain.Domain.Exceptions;
using MathChain.Domain.Gateways;
using MathChain.Domain.Interfaces;

namespace MathChain.Application.Contexts
{
    public class StudentTestContext : IStudentTestContext
    {
        public const int MaximumAttempts = 50;
        public const int MaximumAnswerLength = 200;
        public const int MaximumFiles = 10;
        public const int MaximumFileNameLength = 255;

        private readonly ITestGateway _testGateway;
        private readonly ISubmissionGateway _submissionGateway;
        private readonly ITestAnswerAttemptGateway _attemptGateway;
        private readonly IGradeGateway _gradeGateway;
        private readonly IIpfsStorageService _ipfs;
        private readonly AccessGuard _access;
        private readonly TimeProvider _time;

        public StudentTestContext(ITestGateway testGateway, ISubmissionGateway submissionGateway, ITestAnswerAttemptGateway attemptGateway,
            IGradeGateway gradeGateway, IIpfsStorageService ipfs, AccessGuard access, TimeProvider time)
        {
            _testGateway = testGateway;
            _submissionGateway = submissionGateway;
            _attemptGateway = attemptGateway;
            _gradeGateway = gradeGateway;
            _ipfs = ipfs;
            _access = access;
            _time = time;
        }

        public async Task<List<StudentTestSummaryDto>> GetMyTestsAsync(Guid classRoomId)
        {
            var wallet = await _access.RequireEnrolledStudentAsync(classRoomId);
            var tests = await _testGateway.GetByClassRoomIdAsync(classRoomId);
            var submissions = (await _submissionGateway.GetByAssignmentIdsAsync(tests.Select(t => t.Id).ToList()))
                .Where(s => IsSameWallet(s.StudentWallet, wallet))
                .ToList();
            var grades = await _gradeGateway.GetBySubmissionIdsAsync(submissions.Select(s => s.Id).ToList());
            var now = Now();

            return tests.Select(test =>
            {
                var submission = submissions.FirstOrDefault(s => s.AssignmentId == test.Id);
                var grade = submission == null ? null : grades.FirstOrDefault(g => g.SubmissionId == submission.Id);

                return new StudentTestSummaryDto
                {
                    Id = test.Id,
                    ClassRoomId = test.ClassRoomId,
                    Title = test.Title,
                    Type = test.Type,
                    OpensAt = test.OpensAt,
                    ClosesAt = test.ClosesAt,
                    Status = StatusOf(test, submission, grade, now),
                    SubmittedAt = submission?.SubmittedAt,
                    IsLate = submission != null && submission.SubmittedAt > test.ClosesAt,
                    Grade = ToGrade(grade)
                };
            }).ToList();
        }

        public async Task<StudentTestDto> GetTestAsync(Guid testId)
        {
            var (test, wallet) = await RequireTestAsync(testId);
            var submission = await _submissionGateway.GetByStudentAndAssignmentAsync(testId, wallet);
            var grade = submission == null ? null : await _gradeGateway.GetBySubmissionIdAsync(submission.Id);

            return await BuildTestAsync(test, wallet, submission, grade);
        }

        public async Task<StudentAnswerOnlyItemDto> SaveAnswerAsync(Guid testId, SaveTestAnswerRequest request)
        {
            var (test, wallet) = await RequireTestAsync(testId);

            if (test.Type != TestType.AnswerOnly)
            {
                throw new BusinessRuleException("Only answer-only tests save answers one by one.");
            }

            await RequireCanAnswerAsync(test, wallet);

            var items = TestItemsJson.Deserialize<AnswerOnlyTestItem>(test.ItemsJson);
            var itemIndex = request?.ItemIndex ?? -1;

            if (itemIndex < 0 || itemIndex >= items.Count)
            {
                throw new BusinessRuleException("This item does not exist in the test.");
            }

            var answer = request?.Answer?.Trim() ?? string.Empty;

            if (answer.Length == 0)
            {
                throw new BusinessRuleException("Enter an answer before saving it.");
            }

            if (answer.Length > MaximumAnswerLength)
            {
                throw new BusinessRuleException($"An answer can have at most {MaximumAnswerLength} characters.");
            }

            var attempts = (await _attemptGateway.GetAsync(testId, wallet))
                .Where(a => a.ItemIndex == itemIndex)
                .OrderBy(a => a.Number)
                .ToList();
            var last = attempts.LastOrDefault();

            if (last != null && string.Equals(last.Answer, answer, StringComparison.Ordinal))
            {
                return ToAnswerOnlyItem(items[itemIndex], attempts);
            }

            if (attempts.Count >= MaximumAttempts)
            {
                throw new BusinessRuleException($"You can save at most {MaximumAttempts} answers for an item.");
            }

            var attempt = new TestAnswerAttempt
            {
                Id = Guid.NewGuid(),
                TestId = testId,
                StudentWallet = wallet,
                ItemIndex = itemIndex,
                Number = (last?.Number ?? 0) + 1,
                Answer = answer,
                CreatedAt = Now()
            };

            if (!await _attemptGateway.AddAsync(attempt))
            {
                throw new BusinessRuleException("Another answer for this item was saved at the same time. Save your answer again.");
            }

            attempts.Add(attempt);

            return ToAnswerOnlyItem(items[itemIndex], attempts);
        }

        public async Task<StudentTestDto> SubmitAsync(Guid testId, SubmitTestRequest request)
        {
            var (test, wallet) = await RequireTestAsync(testId);

            await RequireCanAnswerAsync(test, wallet);

            var submission = new Submission
            {
                Id = Guid.NewGuid(),
                AssignmentId = test.Id,
                StudentWallet = wallet,
                SubmittedAt = Now()
            };
            var files = new List<SubmissionFile>();

            switch (test.Type)
            {
                case TestType.MultipleChoice:
                    submission.Content = BuildMultipleChoiceContent(test, request?.Selections);
                    break;
                case TestType.AnswerOnly:
                    submission.Content = await BuildAnswerOnlyContentAsync(test, wallet);
                    break;
                case TestType.Classic:
                    files = await BuildSubmissionFilesAsync(submission.Id, request?.Files);
                    break;
                default:
                    throw new BusinessRuleException("Unknown test type.");
            }

            if (!await _submissionGateway.CreateWithFilesAsync(submission, files))
            {
                throw new BusinessRuleException("You have already submitted this test.");
            }

            return await BuildTestAsync(test, wallet, submission, null);
        }

        private async Task<(Test Test, string Wallet)> RequireTestAsync(Guid testId)
        {
            var test = await _testGateway.GetByIdAsync(testId) ?? throw new NotFoundException("Test not found.");
            var wallet = await _access.RequireEnrolledStudentAsync(test.ClassRoomId);

            return (test, wallet);
        }

        private async Task RequireCanAnswerAsync(Test test, string wallet)
        {
            if (Now() < test.OpensAt)
            {
                throw new BusinessRuleException("This test is not open yet.");
            }

            if (await _submissionGateway.GetByStudentAndAssignmentAsync(test.Id, wallet) != null)
            {
                throw new BusinessRuleException("You have already submitted this test.");
            }
        }

        private async Task<StudentTestDto> BuildTestAsync(Test test, string wallet, Submission? submission, Grade? grade)
        {
            var now = Now();
            var status = StatusOf(test, submission, grade, now);
            var dto = new StudentTestDto
            {
                Id = test.Id,
                ClassRoomId = test.ClassRoomId,
                Title = test.Title,
                Type = test.Type,
                OpensAt = test.OpensAt,
                ClosesAt = test.ClosesAt,
                Now = now,
                Status = status,
                AllowsSeveralCorrectAnswers = test.AllowsSeveralCorrectAnswers,
                SubtractsScore = test.SubtractsScore,
                MaximumAttempts = MaximumAttempts,
                MaximumAnswerLength = MaximumAnswerLength,
                MaximumFiles = MaximumFiles,
                SubmittedAt = submission?.SubmittedAt,
                IsLate = submission != null && submission.SubmittedAt > test.ClosesAt,
                Grade = ToGrade(grade)
            };

            if (status != StudentTestStatus.Open && status != StudentTestStatus.Overdue)
            {
                return dto;
            }

            switch (test.Type)
            {
                case TestType.MultipleChoice:
                    dto.MultipleChoiceItems = TestItemsJson.Deserialize<MultipleChoiceTestItem>(test.ItemsJson)
                        .Select(item => new StudentMultipleChoiceItemDto
                        {
                            Statement = item.Statement,
                            Answers = item.Answers.Select(a => a.Text).ToList()
                        })
                        .ToList();
                    break;
                case TestType.AnswerOnly:
                    var attempts = await _attemptGateway.GetAsync(test.Id, wallet);
                    dto.AnswerOnlyItems = TestItemsJson.Deserialize<AnswerOnlyTestItem>(test.ItemsJson)
                        .Select((item, index) => ToAnswerOnlyItem(item, attempts.Where(a => a.ItemIndex == index).OrderBy(a => a.Number).ToList()))
                        .ToList();
                    break;
                case TestType.Classic:
                    dto.SubjectFileName = test.SubjectFileName;
                    dto.SubjectIpfsHash = test.SubjectIpfsHash;
                    break;
            }

            return dto;
        }

        private static string BuildMultipleChoiceContent(Test test, List<List<int>>? selections)
        {
            var items = TestItemsJson.Deserialize<MultipleChoiceTestItem>(test.ItemsJson);
            selections ??= new List<List<int>>();

            if (selections.Count != items.Count)
            {
                throw new BusinessRuleException("Send the selected answers for every item.");
            }

            var normalized = items.Select((item, index) =>
            {
                var selected = selections[index] ?? new List<int>();

                if (selected.Any(answer => answer < 0 || answer >= item.Answers.Count))
                {
                    throw new BusinessRuleException($"Item {index + 1}: the selected answer does not exist.");
                }

                if (selected.Distinct().Count() != selected.Count)
                {
                    throw new BusinessRuleException($"Item {index + 1}: an answer is selected more than once.");
                }

                if (!test.AllowsSeveralCorrectAnswers && selected.Count > 1)
                {
                    throw new BusinessRuleException($"Item {index + 1}: choose only one answer.");
                }

                return selected.OrderBy(answer => answer).ToList();
            }).ToList();

            return JsonSerializer.Serialize(normalized);
        }

        private async Task<string> BuildAnswerOnlyContentAsync(Test test, string wallet)
        {
            var itemCount = TestItemsJson.Deserialize<AnswerOnlyTestItem>(test.ItemsJson).Count;
            var attempts = await _attemptGateway.GetAsync(test.Id, wallet);

            var perItem = Enumerable.Range(0, itemCount)
                .Select(index => attempts
                    .Where(a => a.ItemIndex == index)
                    .OrderBy(a => a.Number)
                    .Select(a => a.Answer)
                    .ToList())
                .ToList();

            return JsonSerializer.Serialize(perItem);
        }

        private async Task<List<SubmissionFile>> BuildSubmissionFilesAsync(Guid submissionId, List<SubmittedFileDto>? files)
        {
            files ??= new List<SubmittedFileDto>();

            if (files.Count == 0)
            {
                throw new BusinessRuleException("Upload at least one file with your solution.");
            }

            if (files.Count > MaximumFiles)
            {
                throw new BusinessRuleException($"You can upload at most {MaximumFiles} files.");
            }

            var result = new List<SubmissionFile>();

            for (var index = 0; index < files.Count; index++)
            {
                var fileName = files[index]?.FileName?.Trim() ?? string.Empty;
                var ipfsHash = files[index]?.IpfsHash?.Trim() ?? string.Empty;

                if (fileName.Length == 0)
                {
                    throw new BusinessRuleException($"File {index + 1}: the file name is missing.");
                }

                if (fileName.Length > MaximumFileNameLength)
                {
                    throw new BusinessRuleException($"File {index + 1}: the file name can have at most {MaximumFileNameLength} characters.");
                }

                if (ipfsHash.Length == 0 || !await _ipfs.FileExistsAsync(ipfsHash))
                {
                    throw new BusinessRuleException($"File {index + 1} was not uploaded. Upload it again.");
                }

                result.Add(new SubmissionFile
                {
                    Id = Guid.NewGuid(),
                    SubmissionId = submissionId,
                    Position = index,
                    FileName = fileName,
                    IpfsHash = ipfsHash
                });
            }

            return result;
        }

        private static StudentAnswerOnlyItemDto ToAnswerOnlyItem(AnswerOnlyTestItem item, List<TestAnswerAttempt> attempts)
        {
            return new StudentAnswerOnlyItemDto
            {
                Statement = item.Statement,
                SavedAnswer = attempts.LastOrDefault()?.Answer,
                AttemptCount = attempts.Count
            };
        }

        private static StudentTestStatus StatusOf(Test test, Submission? submission, Grade? grade, DateTime now)
        {
            if (grade != null)
            {
                return StudentTestStatus.Graded;
            }

            if (submission != null)
            {
                return StudentTestStatus.Submitted;
            }

            if (now < test.OpensAt)
            {
                return StudentTestStatus.NotOpen;
            }

            return now > test.ClosesAt ? StudentTestStatus.Overdue : StudentTestStatus.Open;
        }

        private static int? ToGrade(Grade? grade)
        {
            return grade == null ? null : (int)Math.Round(grade.Score, MidpointRounding.AwayFromZero);
        }

        private static bool IsSameWallet(string first, string second)
        {
            return string.Equals(first.Trim(), second.Trim(), StringComparison.OrdinalIgnoreCase);
        }

        private DateTime Now()
        {
            return _time.GetUtcNow().UtcDateTime;
        }
    }
}

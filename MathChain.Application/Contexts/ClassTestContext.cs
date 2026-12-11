using MathChain.Application.Assessment;
using MathChain.Application.DTOs;
using MathChain.Domain.Entities;
using MathChain.Domain.Enums;
using MathChain.Domain.Exceptions;
using MathChain.Domain.Gateways;

namespace MathChain.Application.Contexts
{
    public class ClassTestContext : IClassTestContext
    {
        public const int MaximumTitleLength = 200;
        public const int MaximumItems = 50;
        public const int MinimumAnswers = 2;
        public const int MaximumAnswers = 8;
        public const decimal MaximumAnswerScore = 1000m;

        private readonly ITestGateway _testGateway;
        private readonly ISubmissionGateway _submissionGateway;
        private readonly IClassRoomGateway _classRoomGateway;
        private readonly AccessGuard _access;
        private readonly TimeProvider _time;

        public ClassTestContext(ITestGateway testGateway, ISubmissionGateway submissionGateway,
            IClassRoomGateway classRoomGateway, AccessGuard access, TimeProvider time)
        {
            _testGateway = testGateway;
            _submissionGateway = submissionGateway;
            _classRoomGateway = classRoomGateway;
            _access = access;
            _time = time;
        }

        public async Task<List<TestSummaryDto>> GetTestsAsync(Guid classRoomId)
        {
            await _access.RequireMemberAsync(classRoomId);

            var tests = await _testGateway.GetByClassRoomIdAsync(classRoomId);
            var studentCount = (await _classRoomGateway.GetEnrolledStudentsWalletsAsync(classRoomId)).Count;
            var submissions = await _submissionGateway.GetByAssignmentIdsAsync(tests.Select(t => t.Id).ToList());

            return tests
                .Select(test => ToSummary(test, submissions.Count(s => s.AssignmentId == test.Id), studentCount))
                .ToList();
        }

        public async Task<TestSummaryDto> CreateTestAsync(Guid classRoomId, CreateTestRequest request)
        {
            await _access.RequireOwnerAsync(classRoomId);

            var title = request.Title?.Trim() ?? string.Empty;
            var opensAt = ToUtc(request.OpensAt);
            var closesAt = ToUtc(request.ClosesAt);

            if (title.Length == 0)
            {
                throw new BusinessRuleException("Enter the title of the test.");
            }

            if (title.Length > MaximumTitleLength)
            {
                throw new BusinessRuleException($"The title can have at most {MaximumTitleLength} characters.");
            }

            if (closesAt <= opensAt)
            {
                throw new BusinessRuleException("The test must close after it opens.");
            }

            var test = new Test
            {
                Id = Guid.NewGuid(),
                ClassRoomId = classRoomId,
                Title = title,
                Type = request.Type,
                OpensAt = opensAt,
                ClosesAt = closesAt,
                CreatedAt = _time.GetUtcNow().UtcDateTime
            };

            switch (request.Type)
            {
                case TestType.MultipleChoice:
                    var multipleChoiceItems = ValidateMultipleChoiceItems(request);
                    test.AllowsSeveralCorrectAnswers = request.AllowsSeveralCorrectAnswers;
                    test.SubtractsScore = request.SubtractsScore;
                    test.ItemsJson = TestItemsJson.Serialize(multipleChoiceItems);
                    break;
                case TestType.AnswerOnly:
                    test.ItemsJson = TestItemsJson.Serialize(ValidateAnswerOnlyItems(request.AnswerOnlyItems));
                    break;
                case TestType.Classic:
                    test.SubjectFileName = RequireText(request.SubjectFileName, "Choose the file with the test.");
                    test.SubjectIpfsHash = RequireText(request.SubjectIpfsHash, "Upload the file with the test.");
                    break;
                default:
                    throw new BusinessRuleException("Unknown test type.");
            }

            var created = await _testGateway.CreateAsync(test);
            var studentCount = (await _classRoomGateway.GetEnrolledStudentsWalletsAsync(classRoomId)).Count;

            return ToSummary(created, 0, studentCount);
        }

        public async Task DeleteTestAsync(Guid testId)
        {
            var test = await RequireTestAsync(testId);

            await _access.RequireOwnerAsync(test.ClassRoomId);
            await _testGateway.DeleteAsync(testId);
        }

        private static TestSummaryDto ToSummary(Test test, int submissionCount, int studentCount)
        {
            return new TestSummaryDto
            {
                Id = test.Id,
                ClassRoomId = test.ClassRoomId,
                Title = test.Title,
                Type = test.Type,
                OpensAt = test.OpensAt,
                ClosesAt = test.ClosesAt,
                SubmissionCount = submissionCount,
                StudentCount = studentCount
            };
        }

        private static DateTime ToUtc(DateTime value)
        {
            return value.Kind switch
            {
                DateTimeKind.Utc => value,
                DateTimeKind.Local => value.ToUniversalTime(),
                _ => DateTime.SpecifyKind(value, DateTimeKind.Utc)
            };
        }

        private static string RequireText(string? value, string message)
        {
            if (string.IsNullOrWhiteSpace(value))
            {
                throw new BusinessRuleException(message);
            }

            return value.Trim();
        }

        private static void RequireItemCount(int count)
        {
            if (count < 1 || count > MaximumItems)
            {
                throw new BusinessRuleException($"A test must have between 1 and {MaximumItems} items.");
            }
        }

        private static List<MultipleChoiceTestItem> ValidateMultipleChoiceItems(CreateTestRequest request)
        {
            var items = request.MultipleChoiceItems ?? new List<MultipleChoiceTestItem>();

            RequireItemCount(items.Count);

            return items.Select((item, index) =>
            {
                var number = index + 1;
                var answers = item.Answers ?? new List<MultipleChoiceTestAnswer>();

                if (answers.Count < MinimumAnswers || answers.Count > MaximumAnswers)
                {
                    throw new BusinessRuleException($"Item {number}: an item must have between {MinimumAnswers} and {MaximumAnswers} answers.");
                }

                var validated = new MultipleChoiceTestItem
                {
                    Statement = RequireText(item.Statement, $"Item {number}: enter the statement."),
                    Answers = answers.Select((answer, answerIndex) => new MultipleChoiceTestAnswer
                    {
                        Text = RequireText(answer.Text, $"Item {number}: answer {(char)('a' + answerIndex)}) is empty."),
                        IsCorrect = answer.IsCorrect,
                        Score = Math.Round(answer.Score, 2, MidpointRounding.AwayFromZero)
                    }).ToList()
                };

                var correct = validated.Answers.Count(a => a.IsCorrect);

                if (correct == 0)
                {
                    throw new BusinessRuleException($"Item {number}: mark the correct answer.");
                }

                if (!request.AllowsSeveralCorrectAnswers && correct > 1)
                {
                    throw new BusinessRuleException($"Item {number}: a single-choice item has exactly one correct answer.");
                }

                if (validated.Answers.Any(a => Math.Abs(a.Score) > MaximumAnswerScore))
                {
                    throw new BusinessRuleException($"Item {number}: a score must be between -{MaximumAnswerScore} and {MaximumAnswerScore}.");
                }

                if (validated.Answers.Any(a => a.IsCorrect && a.Score <= 0))
                {
                    throw new BusinessRuleException($"Item {number}: a correct answer needs a positive score.");
                }

                if (validated.Answers.Any(a => !a.IsCorrect && (a.Score > 0 || (!request.SubtractsScore && a.Score != 0))))
                {
                    throw new BusinessRuleException(request.SubtractsScore
                        ? $"Item {number}: a wrong answer cannot add points."
                        : $"Item {number}: a wrong answer scores 0 when scores are not subtracted.");
                }

                return validated;
            }).ToList();
        }

        private static List<AnswerOnlyTestItem> ValidateAnswerOnlyItems(List<AnswerOnlyTestItem>? items)
        {
            items ??= new List<AnswerOnlyTestItem>();

            RequireItemCount(items.Count);

            return items.Select((item, index) => new AnswerOnlyTestItem
            {
                Statement = RequireText(item.Statement, $"Item {index + 1}: enter the statement."),
                CorrectAnswer = RequireText(item.CorrectAnswer, $"Item {index + 1}: enter the correct answer.")
            }).ToList();
        }

        private async Task<Test> RequireTestAsync(Guid testId)
        {
            return await _testGateway.GetByIdAsync(testId) ?? throw new NotFoundException("Test not found.");
        }
    }
}

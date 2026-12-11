using System.Globalization;
using System.Text.Json;
using MathChain.Application.Assessment;
using MathChain.Application.DTOs;
using MathChain.Domain.Entities;
using MathChain.Domain.Enums;
using MathChain.Domain.Exceptions;
using MathChain.Domain.Gateways;

namespace MathChain.Application.Contexts
{
    public class TestReviewContext : ITestReviewContext
    {
        public const int MaximumGrade = 100;

        private readonly ITestGateway _testGateway;
        private readonly ISubmissionGateway _submissionGateway;
        private readonly ISubmissionFileGateway _submissionFileGateway;
        private readonly IGradeGateway _gradeGateway;
        private readonly IClassRoomGateway _classRoomGateway;
        private readonly AccessGuard _access;
        private readonly TimeProvider _time;

        public TestReviewContext(ITestGateway testGateway, ISubmissionGateway submissionGateway, ISubmissionFileGateway submissionFileGateway,
            IGradeGateway gradeGateway, IClassRoomGateway classRoomGateway, AccessGuard access, TimeProvider time)
        {
            _testGateway = testGateway;
            _submissionGateway = submissionGateway;
            _submissionFileGateway = submissionFileGateway;
            _gradeGateway = gradeGateway;
            _classRoomGateway = classRoomGateway;
            _access = access;
            _time = time;
        }

        public async Task<TestSubmissionsDto> GetSubmissionsAsync(Guid testId)
        {
            var test = await _testGateway.GetByIdAsync(testId) ?? throw new NotFoundException("Test not found.");

            await _access.RequireOwnerAsync(test.ClassRoomId);

            var submissions = await _submissionGateway.GetByAssignmentIdAsync(testId);
            var grades = await _gradeGateway.GetBySubmissionIdsAsync(submissions.Select(s => s.Id).ToList());
            var studentCount = (await _classRoomGateway.GetEnrolledStudentsWalletsAsync(test.ClassRoomId)).Count;

            return new TestSubmissionsDto
            {
                TestId = test.Id,
                ClassRoomId = test.ClassRoomId,
                Title = test.Title,
                Type = test.Type,
                ClosesAt = test.ClosesAt,
                SubmissionCount = submissions.Count,
                StudentCount = studentCount,
                Submissions = submissions
                    .OrderBy(s => s.SubmittedAt)
                    .Select(s =>
                    {
                        var grade = grades.FirstOrDefault(g => g.SubmissionId == s.Id);

                        return new TestSubmissionDto
                        {
                            Id = s.Id,
                            StudentWallet = s.StudentWallet,
                            StudentName = WalletDisplay.Short(s.StudentWallet),
                            SubmittedAt = s.SubmittedAt,
                            IsLate = s.SubmittedAt > test.ClosesAt,
                            IsGraded = grade != null,
                            Grade = grade?.Score
                        };
                    })
                    .ToList()
            };
        }

        public async Task<MultipleChoiceReviewDto> GetMultipleChoiceReviewAsync(Guid submissionId)
        {
            var (submission, test) = await RequireSubmissionAsync(submissionId, TestType.MultipleChoice);
            var grade = await _gradeGateway.GetBySubmissionIdAsync(submissionId);

            return BuildMultipleChoiceReview(submission, test, grade != null);
        }

        public async Task<MultipleChoiceReviewDto> GradeMultipleChoiceSubmissionAsync(Guid submissionId)
        {
            var (submission, test) = await RequireSubmissionAsync(submissionId, TestType.MultipleChoice);
            var review = BuildMultipleChoiceReview(submission, test, true);

            await SaveGradeAsync(submissionId, review.Grade, null);

            return review;
        }

        public async Task<AnswerOnlyReviewDto> GetAnswerOnlyReviewAsync(Guid submissionId)
        {
            var (submission, test) = await RequireSubmissionAsync(submissionId, TestType.AnswerOnly);
            var grade = await _gradeGateway.GetBySubmissionIdAsync(submissionId);

            return BuildAnswerOnlyReview(submission, test, grade);
        }

        public async Task<AnswerOnlyReviewDto> GradeAnswerOnlySubmissionAsync(Guid submissionId, GradeAnswerOnlyRequest request)
        {
            var (submission, test) = await RequireSubmissionAsync(submissionId, TestType.AnswerOnly);
            var itemCount = TestItemsJson.Deserialize<AnswerOnlyTestItem>(test.ItemsJson).Count;
            var scores = (request?.ItemScores ?? new List<decimal>())
                .Select(score => Math.Round(score, 2, MidpointRounding.AwayFromZero))
                .ToList();

            if (scores.Count != itemCount)
            {
                throw new BusinessRuleException("Send a score for every item.");
            }

            for (var index = 0; index < scores.Count; index++)
            {
                if (scores[index] < 0m || scores[index] > TestScoring.AnswerOnlyItemScore)
                {
                    throw new BusinessRuleException(
                        $"Item {index + 1}: the score must be between 0 and {TestScoring.AnswerOnlyItemScore.ToString("0.##", CultureInfo.InvariantCulture)}.");
                }
            }

            var grade = await SaveGradeAsync(submissionId,
                TestScoring.Grade(scores.Sum(), itemCount * TestScoring.AnswerOnlyItemScore),
                JsonSerializer.Serialize(scores));

            return BuildAnswerOnlyReview(submission, test, grade);
        }

        public async Task<ClassicReviewDto> GetClassicReviewAsync(Guid submissionId)
        {
            var (submission, test) = await RequireSubmissionAsync(submissionId, TestType.Classic);
            var grade = await _gradeGateway.GetBySubmissionIdAsync(submissionId);

            return await BuildClassicReviewAsync(submission, test, grade);
        }

        public async Task<ClassicReviewDto> GradeClassicSubmissionAsync(Guid submissionId, GradeClassicRequest request)
        {
            var (submission, test) = await RequireSubmissionAsync(submissionId, TestType.Classic);

            if (request is null || request.Grade < 0 || request.Grade > MaximumGrade)
            {
                throw new BusinessRuleException($"The grade must be between 0 and {MaximumGrade}.");
            }

            var grade = await SaveGradeAsync(submissionId, request.Grade, null);

            return await BuildClassicReviewAsync(submission, test, grade);
        }

        private async Task<(Submission Submission, Test Test)> RequireSubmissionAsync(Guid submissionId, TestType type)
        {
            var submission = await _submissionGateway.GetByIdAsync(submissionId)
                ?? throw new NotFoundException("Submission not found.");
            var test = await _testGateway.GetByIdAsync(submission.AssignmentId)
                ?? throw new NotFoundException("Test not found.");

            await _access.RequireOwnerAsync(test.ClassRoomId);

            if (test.Type != type)
            {
                throw new BusinessRuleException($"This submission is not for {TypeName(type)} test.");
            }

            return (submission, test);
        }

        private async Task<Grade> SaveGradeAsync(Guid submissionId, int score, string? itemScoresJson)
        {
            var grade = await _gradeGateway.GetBySubmissionIdAsync(submissionId) ?? new Grade
            {
                Id = Guid.NewGuid(),
                SubmissionId = submissionId,
                Feedback = string.Empty
            };

            grade.Score = score;
            grade.ItemScoresJson = itemScoresJson;
            grade.GradedAt = _time.GetUtcNow().UtcDateTime;

            return await _gradeGateway.SaveAsync(grade);
        }

        private static string TypeName(TestType type)
        {
            return type switch
            {
                TestType.MultipleChoice => "a multiple-choice",
                TestType.AnswerOnly => "an answer-only",
                _ => "a classic"
            };
        }

        private static MultipleChoiceReviewDto BuildMultipleChoiceReview(Submission submission, Test test, bool isGraded)
        {
            var items = TestItemsJson.Deserialize<MultipleChoiceTestItem>(test.ItemsJson);
            var selections = TestScoring.ParseSelections(submission.Content, items.Count);

            var reviewItems = items.Select((item, index) =>
            {
                var selected = TestScoring.ValidSelections(item, selections[index]);

                return new MultipleChoiceReviewItemDto
                {
                    Statement = item.Statement,
                    ItemScore = TestScoring.ItemScore(item, selected),
                    Answers = item.Answers.Select((answer, answerIndex) => new MultipleChoiceReviewAnswerDto
                    {
                        Text = answer.Text,
                        IsCorrect = answer.IsCorrect,
                        Score = answer.Score,
                        IsSelected = selected.Contains(answerIndex)
                    }).ToList()
                };
            }).ToList();

            var total = reviewItems.Sum(i => i.ItemScore);
            var maximum = TestScoring.MaximumScore(items);

            return new MultipleChoiceReviewDto
            {
                SubmissionId = submission.Id,
                TestId = test.Id,
                StudentName = WalletDisplay.Short(submission.StudentWallet),
                Items = reviewItems,
                TotalScore = total,
                MaximumScore = maximum,
                Grade = TestScoring.Grade(total, maximum),
                IsGraded = isGraded
            };
        }

        private static AnswerOnlyReviewDto BuildAnswerOnlyReview(Submission submission, Test test, Grade? grade)
        {
            var items = TestItemsJson.Deserialize<AnswerOnlyTestItem>(test.ItemsJson);
            var attempts = TestScoring.ParseAttempts(submission.Content, items.Count);
            var savedScores = TestScoring.ParseItemScores(grade?.ItemScoresJson, items.Count);

            var reviewItems = items.Select((item, index) =>
            {
                var itemAttempts = attempts[index];
                var correctAttempt = itemAttempts.FirstOrDefault(attempt => AnswerMatcher.IsCorrect(attempt, item.CorrectAnswer));
                var automaticScore = correctAttempt != null ? TestScoring.AnswerOnlyItemScore : 0m;

                return new AnswerOnlyReviewItemDto
                {
                    Statement = item.Statement,
                    StudentAnswer = correctAttempt ?? itemAttempts.LastOrDefault(),
                    IsCorrect = correctAttempt != null,
                    Attempts = itemAttempts.ToList(),
                    AutomaticScore = automaticScore,
                    ItemScore = savedScores?[index] ?? automaticScore
                };
            }).ToList();

            var total = reviewItems.Sum(i => i.ItemScore);
            var maximum = items.Count * TestScoring.AnswerOnlyItemScore;

            return new AnswerOnlyReviewDto
            {
                SubmissionId = submission.Id,
                TestId = test.Id,
                StudentName = WalletDisplay.Short(submission.StudentWallet),
                Items = reviewItems,
                TotalScore = total,
                MaximumScore = maximum,
                Grade = TestScoring.Grade(total, maximum),
                IsGraded = grade != null
            };
        }

        private async Task<ClassicReviewDto> BuildClassicReviewAsync(Submission submission, Test test, Grade? grade)
        {
            var files = (await _submissionFileGateway.GetBySubmissionIdAsync(submission.Id))
                .Select(f => new SubmittedFileDto { FileName = f.FileName, IpfsHash = f.IpfsHash })
                .ToList();

            if (files.Count == 0 && !string.IsNullOrWhiteSpace(submission.IpfsHash))
            {
                files.Add(new SubmittedFileDto
                {
                    FileName = string.IsNullOrWhiteSpace(submission.FileName) ? "submission" : submission.FileName,
                    IpfsHash = submission.IpfsHash
                });
            }

            return new ClassicReviewDto
            {
                SubmissionId = submission.Id,
                TestId = test.Id,
                StudentName = WalletDisplay.Short(submission.StudentWallet),
                Files = files,
                Grade = grade == null ? null : (int)Math.Round(grade.Score, MidpointRounding.AwayFromZero),
                IsGraded = grade != null
            };
        }
    }
}

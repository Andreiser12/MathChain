using System.Text.Json;
using MathChain.Application.Contexts;
using MathChain.Application.DTOs;
using MathChain.Domain.Entities;
using MathChain.Domain.Enums;
using MathChain.Domain.Exceptions;
using MathChain.Tests.Shared.Fakes;

namespace MathChain.Application.UnitTests
{
    public class TestReviewContextTests
    {
        private const string Teacher = "0x1111111111111111111111111111111111111111";
        private const string OtherTeacher = "0x2222222222222222222222222222222222222222";
        private const string Student = "0x3333333333333333333333333333333333333333";
        private const string OtherStudent = "0x4444444444444444444444444444444444444444";

        private static readonly DateTime OpensAt = new(2026, 12, 12, 10, 7, 0, DateTimeKind.Utc);
        private static readonly DateTime ClosesAt = new(2026, 12, 12, 12, 10, 0, DateTimeKind.Utc);
        private static readonly JsonSerializerOptions ItemsJsonOptions = new(JsonSerializerDefaults.Web);

        private readonly InMemoryClassRoomGateway _classRooms = new();
        private readonly InMemoryTestGateway _tests = new();
        private readonly InMemorySubmissionGateway _submissions = new();
        private readonly InMemorySubmissionFileGateway _files = new();
        private readonly InMemoryGradeGateway _grades = new();
        private readonly FakeCurrentUser _currentUser = new();
        private readonly ManualTimeProvider _time = new();
        private readonly TestReviewContext _context;
        private readonly ClassRoom _classRoom;

        public TestReviewContextTests()
        {
            _context = new TestReviewContext(_tests, _submissions, _files, _grades, _classRooms, new AccessGuard(_currentUser, _classRooms), _time);

            _classRoom = new ClassRoom { Id = Guid.NewGuid(), Name = "Analiza", TeacherWallet = Teacher, JoinCode = "V67ECD" };
            _classRooms.ClassRooms.Add(_classRoom);
            _classRooms.ClassRooms.Add(new ClassRoom { Id = Guid.NewGuid(), Name = "Algebra", TeacherWallet = OtherTeacher, JoinCode = "ALG123" });
            _classRooms.Enrollments.Add(new Enrollment { Id = Guid.NewGuid(), ClassRoomId = _classRoom.Id, StudentWallet = Student });
            _classRooms.Enrollments.Add(new Enrollment { Id = Guid.NewGuid(), ClassRoomId = _classRoom.Id, StudentWallet = OtherStudent });
            _currentUser.As(Teacher, UserRole.Teacher);
        }

        private static MultipleChoiceTestItem Item(string statement, int correct, decimal correctScore = 10m, decimal wrongScore = 0m)
        {
            return new MultipleChoiceTestItem
            {
                Statement = statement,
                Answers = Enumerable.Range(0, 4).Select(i => new MultipleChoiceTestAnswer
                {
                    Text = $"{statement} {i}",
                    IsCorrect = i == correct,
                    Score = i == correct ? correctScore : wrongScore
                }).ToList()
            };
        }

        private Test AddTest(TestType type, string itemsJson = "[]")
        {
            var test = new Test
            {
                Id = Guid.NewGuid(),
                ClassRoomId = _classRoom.Id,
                Title = "Test",
                Type = type,
                OpensAt = OpensAt,
                ClosesAt = ClosesAt,
                SubtractsScore = true,
                ItemsJson = itemsJson
            };
            _tests.Tests.Add(test);
            return test;
        }

        private Test AddMultipleChoiceTest()
        {
            var test = AddTest(TestType.MultipleChoice,
                JsonSerializer.Serialize(new[] { Item("First", 1, 10m, -3.33m), Item("Second", 0, 10m, -3.33m) }, ItemsJsonOptions));
            test.Title = "Grila";
            return test;
        }

        private Test AddAnswerOnlyTest()
        {
            return AddTest(TestType.AnswerOnly, JsonSerializer.Serialize(new[]
            {
                new AnswerOnlyTestItem { Statement = "7 * 8", CorrectAnswer = "56" },
                new AnswerOnlyTestItem { Statement = "1 / 2", CorrectAnswer = "0.5" },
                new AnswerOnlyTestItem { Statement = "Capital of France", CorrectAnswer = "Paris" }
            }, ItemsJsonOptions));
        }

        private Submission AddSubmission(Guid testId, string student, string content, DateTime submittedAt)
        {
            var submission = new Submission { Id = Guid.NewGuid(), AssignmentId = testId, StudentWallet = student, Content = content, SubmittedAt = submittedAt };
            _submissions.Submissions.Add(submission);
            return submission;
        }

        [Fact]
        public async Task GetSubmissionsAsync_ShouldMarkLateAndGradedSubmissions_WhenTheTeacherOpensTheTest()
        {
            var test = AddMultipleChoiceTest();
            var onTime = AddSubmission(test.Id, Student, "[[1],[0]]", ClosesAt.AddMinutes(-5));
            var late = AddSubmission(test.Id, OtherStudent, "[[0],[0]]", ClosesAt.AddMinutes(1));
            _grades.Grades.Add(new Grade { Id = Guid.NewGuid(), SubmissionId = onTime.Id, Score = 100, GradedAt = ClosesAt });

            var result = await _context.GetSubmissionsAsync(test.Id);

            Assert.Equal("Grila", result.Title);
            Assert.Equal(2, result.SubmissionCount);
            Assert.Equal(2, result.StudentCount);
            var first = result.Submissions[0];
            var second = result.Submissions[1];
            Assert.Equal(onTime.Id, first.Id);
            Assert.True(first.IsGraded);
            Assert.False(first.IsLate);
            Assert.Equal(100, first.Grade);
            Assert.Equal("0x3333...3333", first.StudentName);
            Assert.Equal(late.Id, second.Id);
            Assert.True(second.IsLate);
            Assert.False(second.IsGraded);
        }

        [Fact]
        public async Task GetSubmissionsAsync_ShouldThrowForbiddenException_WhenTheUserIsAStudent()
        {
            var test = AddMultipleChoiceTest();
            _currentUser.As(Student, UserRole.Student);

            await Assert.ThrowsAsync<ForbiddenException>(() => _context.GetSubmissionsAsync(test.Id));
        }

        [Fact]
        public async Task GetMultipleChoiceReviewAsync_ShouldShowTheChoicesAndTheScores_WhenTheStudentAnswered()
        {
            var test = AddMultipleChoiceTest();
            var submission = AddSubmission(test.Id, Student, "[[1],[2]]", OpensAt.AddMinutes(30));

            var review = await _context.GetMultipleChoiceReviewAsync(submission.Id);

            Assert.Equal("0x3333...3333", review.StudentName);
            Assert.Equal(2, review.Items.Count);
            Assert.Equal(new[] { false, true, false, false }, review.Items[0].Answers.Select(a => a.IsSelected));
            Assert.Equal(10m, review.Items[0].ItemScore);
            Assert.Equal(-3.33m, review.Items[1].ItemScore);
            Assert.Equal(6.67m, review.TotalScore);
            Assert.Equal(20m, review.MaximumScore);
            Assert.Equal(33, review.Grade);
            Assert.False(review.IsGraded);
        }

        [Fact]
        public async Task GradeMultipleChoiceSubmissionAsync_ShouldStoreTheProportionalGrade_WhenTheTeacherConfirms()
        {
            var test = AddMultipleChoiceTest();
            var submission = AddSubmission(test.Id, Student, "[[1],[0]]", OpensAt.AddMinutes(30));

            var review = await _context.GradeMultipleChoiceSubmissionAsync(submission.Id);

            var grade = Assert.Single(_grades.Grades);
            Assert.Equal(submission.Id, grade.SubmissionId);
            Assert.Equal(100, grade.Score);
            Assert.Equal(_time.Now.UtcDateTime, grade.GradedAt);
            Assert.True(review.IsGraded);
        }

        [Fact]
        public async Task GradeMultipleChoiceSubmissionAsync_ShouldKeepOneGrade_WhenItIsConfirmedTwice()
        {
            var test = AddMultipleChoiceTest();
            var submission = AddSubmission(test.Id, Student, "[[1],[1]]", OpensAt.AddMinutes(30));

            await _context.GradeMultipleChoiceSubmissionAsync(submission.Id);
            await _context.GradeMultipleChoiceSubmissionAsync(submission.Id);

            Assert.Equal(33, Assert.Single(_grades.Grades).Score);
        }

        [Fact]
        public async Task GradeMultipleChoiceSubmissionAsync_ShouldThrowForbiddenException_WhenTheUserIsAStudent()
        {
            var test = AddMultipleChoiceTest();
            var submission = AddSubmission(test.Id, Student, "[[1],[0]]", OpensAt.AddMinutes(30));
            _currentUser.As(Student, UserRole.Student);

            await Assert.ThrowsAsync<ForbiddenException>(() => _context.GradeMultipleChoiceSubmissionAsync(submission.Id));
            Assert.Empty(_grades.Grades);
        }

        [Fact]
        public async Task GetMultipleChoiceReviewAsync_ShouldThrowBusinessRuleException_WhenTheTestIsNotMultipleChoice()
        {
            var test = new Test { Id = Guid.NewGuid(), ClassRoomId = _classRoom.Id, Title = "Teza", Type = TestType.Classic, OpensAt = OpensAt, ClosesAt = ClosesAt };
            _tests.Tests.Add(test);
            var submission = AddSubmission(test.Id, Student, string.Empty, OpensAt.AddMinutes(30));

            var error = await Assert.ThrowsAsync<BusinessRuleException>(() => _context.GetMultipleChoiceReviewAsync(submission.Id));

            Assert.Equal("This submission is not for a multiple-choice test.", error.Message);
        }

        [Fact]
        public async Task GetMultipleChoiceReviewAsync_ShouldThrowNotFoundException_WhenTheSubmissionIsForHomework()
        {
            var submission = AddSubmission(Guid.NewGuid(), Student, "answer", OpensAt);

            await Assert.ThrowsAsync<NotFoundException>(() => _context.GetMultipleChoiceReviewAsync(submission.Id));
        }

        [Fact]
        public async Task GetAnswerOnlyReviewAsync_ShouldJudgeTheLastAnswer_WhenTheStudentChangedItSeveralTimes()
        {
            var test = AddAnswerOnlyTest();
            var submission = AddSubmission(test.Id, Student, "[[\"54\",\"55\",\"57\",\"56\"],[\"0,50\"],[]]", OpensAt.AddMinutes(30));

            var review = await _context.GetAnswerOnlyReviewAsync(submission.Id);

            Assert.Equal("0x3333...3333", review.StudentName);
            Assert.True(review.Items[0].IsCorrect);
            Assert.Equal("56", review.Items[0].StudentAnswer);
            Assert.Equal(new[] { "54", "55", "57", "56" }, review.Items[0].Attempts);
            Assert.Equal(1m, review.Items[0].ItemScore);
            Assert.True(review.Items[1].IsCorrect);
            Assert.Equal("0,50", review.Items[1].StudentAnswer);
            Assert.False(review.Items[2].IsCorrect);
            Assert.Null(review.Items[2].StudentAnswer);
            Assert.Empty(review.Items[2].Attempts);
            Assert.Equal(0m, review.Items[2].ItemScore);
            Assert.Equal(2m, review.TotalScore);
            Assert.Equal(3m, review.MaximumScore);
            Assert.Equal(67, review.Grade);
            Assert.False(review.IsGraded);
        }

        [Fact]
        public async Task GetAnswerOnlyReviewAsync_ShouldMarkTheItemWrong_WhenOnlyAnEarlierAnswerWasCorrect()
        {
            var test = AddAnswerOnlyTest();
            var submission = AddSubmission(test.Id, Student, "[[\"1\",\"56\",\"3\"]]", OpensAt.AddMinutes(30));

            var item = (await _context.GetAnswerOnlyReviewAsync(submission.Id)).Items[0];

            Assert.False(item.IsCorrect);
            Assert.Equal("3", item.StudentAnswer);
            Assert.Equal(0m, item.AutomaticScore);
        }

        [Fact]
        public async Task GradeAnswerOnlySubmissionAsync_ShouldKeepTheEditedScores_WhenTheTeacherChangesAnItem()
        {
            var test = AddAnswerOnlyTest();
            var submission = AddSubmission(test.Id, Student, "[[\"56\"],[\"0.5\"],[\"Lyon\"]]", OpensAt.AddMinutes(30));

            await _context.GradeAnswerOnlySubmissionAsync(submission.Id, new GradeAnswerOnlyRequest { ItemScores = new List<decimal> { 0.5m, 1m, 0m } });
            var review = await _context.GetAnswerOnlyReviewAsync(submission.Id);

            var grade = Assert.Single(_grades.Grades);
            Assert.Equal(50, grade.Score);
            Assert.Equal(_time.Now.UtcDateTime, grade.GradedAt);
            Assert.Equal(1m, review.Items[0].AutomaticScore);
            Assert.Equal(0.5m, review.Items[0].ItemScore);
            Assert.Equal(1.5m, review.TotalScore);
            Assert.Equal(50, review.Grade);
            Assert.True(review.IsGraded);
        }

        [Fact]
        public async Task GradeAnswerOnlySubmissionAsync_ShouldReplaceTheScores_WhenItIsGradedTwice()
        {
            var test = AddAnswerOnlyTest();
            var submission = AddSubmission(test.Id, Student, "[[\"56\"],[\"0.5\"],[\"Paris\"]]", OpensAt.AddMinutes(30));

            await _context.GradeAnswerOnlySubmissionAsync(submission.Id, new GradeAnswerOnlyRequest { ItemScores = new List<decimal> { 1m, 1m, 1m } });
            var review = await _context.GradeAnswerOnlySubmissionAsync(submission.Id, new GradeAnswerOnlyRequest { ItemScores = new List<decimal> { 0m, 0m, 1m } });

            var grade = Assert.Single(_grades.Grades);
            Assert.Equal(33, grade.Score);
            Assert.Equal(new[] { 0m, 0m, 1m }, review.Items.Select(i => i.ItemScore));
        }

        [Theory]
        [InlineData(-0.5)]
        [InlineData(1.5)]
        public async Task GradeAnswerOnlySubmissionAsync_ShouldThrowBusinessRuleException_WhenAScoreIsOutOfRange(double score)
        {
            var test = AddAnswerOnlyTest();
            var submission = AddSubmission(test.Id, Student, "[]", OpensAt.AddMinutes(30));
            var request = new GradeAnswerOnlyRequest { ItemScores = new List<decimal> { 1m, (decimal)score, 1m } };

            var error = await Assert.ThrowsAsync<BusinessRuleException>(() => _context.GradeAnswerOnlySubmissionAsync(submission.Id, request));

            Assert.Equal("Item 2: the score must be between 0 and 1.", error.Message);
            Assert.Empty(_grades.Grades);
        }

        [Fact]
        public async Task GradeAnswerOnlySubmissionAsync_ShouldThrowBusinessRuleException_WhenAnItemHasNoScore()
        {
            var test = AddAnswerOnlyTest();
            var submission = AddSubmission(test.Id, Student, "[]", OpensAt.AddMinutes(30));

            var error = await Assert.ThrowsAsync<BusinessRuleException>(() =>
                _context.GradeAnswerOnlySubmissionAsync(submission.Id, new GradeAnswerOnlyRequest { ItemScores = new List<decimal> { 1m, 1m } }));

            Assert.Equal("Send a score for every item.", error.Message);
        }

        [Fact]
        public async Task GradeAnswerOnlySubmissionAsync_ShouldThrowForbiddenException_WhenTheUserIsAStudent()
        {
            var test = AddAnswerOnlyTest();
            var submission = AddSubmission(test.Id, Student, "[]", OpensAt.AddMinutes(30));
            _currentUser.As(Student, UserRole.Student);

            await Assert.ThrowsAsync<ForbiddenException>(() =>
                _context.GradeAnswerOnlySubmissionAsync(submission.Id, new GradeAnswerOnlyRequest { ItemScores = new List<decimal> { 1m, 1m, 1m } }));
            Assert.Empty(_grades.Grades);
        }

        [Fact]
        public async Task GetAnswerOnlyReviewAsync_ShouldThrowBusinessRuleException_WhenTheTestIsMultipleChoice()
        {
            var test = AddMultipleChoiceTest();
            var submission = AddSubmission(test.Id, Student, "[[1],[0]]", OpensAt.AddMinutes(30));

            var error = await Assert.ThrowsAsync<BusinessRuleException>(() => _context.GetAnswerOnlyReviewAsync(submission.Id));

            Assert.Equal("This submission is not for an answer-only test.", error.Message);
        }

        [Fact]
        public async Task GetClassicReviewAsync_ShouldListTheFilesInOrder_WhenTheStudentUploadedSeveral()
        {
            var test = AddTest(TestType.Classic);
            var submission = AddSubmission(test.Id, Student, string.Empty, OpensAt.AddMinutes(30));
            _files.Files.Add(new SubmissionFile { Id = Guid.NewGuid(), SubmissionId = submission.Id, Position = 1, FileName = "page2.pdf", IpfsHash = "bafy-page2" });
            _files.Files.Add(new SubmissionFile { Id = Guid.NewGuid(), SubmissionId = submission.Id, Position = 0, FileName = "page1.pdf", IpfsHash = "bafy-page1" });
            _files.Files.Add(new SubmissionFile { Id = Guid.NewGuid(), SubmissionId = Guid.NewGuid(), Position = 0, FileName = "other.pdf", IpfsHash = "bafy-other" });

            var review = await _context.GetClassicReviewAsync(submission.Id);

            Assert.Equal(new[] { "page1.pdf", "page2.pdf" }, review.Files.Select(f => f.FileName));
            Assert.Equal("bafy-page1", review.Files[0].IpfsHash);
            Assert.Null(review.Grade);
            Assert.False(review.IsGraded);
        }

        [Fact]
        public async Task GetClassicReviewAsync_ShouldShowTheSubmissionFile_WhenThereAreNoSeparateFiles()
        {
            var test = AddTest(TestType.Classic);
            var submission = AddSubmission(test.Id, Student, string.Empty, OpensAt.AddMinutes(30));
            submission.FileName = "solution.pdf";
            submission.IpfsHash = "bafy-solution";

            var file = Assert.Single((await _context.GetClassicReviewAsync(submission.Id)).Files);

            Assert.Equal("solution.pdf", file.FileName);
            Assert.Equal("bafy-solution", file.IpfsHash);
        }

        [Fact]
        public async Task GradeClassicSubmissionAsync_ShouldStoreTheGrade_WhenItIsBetween0And100()
        {
            var test = AddTest(TestType.Classic);
            var submission = AddSubmission(test.Id, Student, string.Empty, OpensAt.AddMinutes(30));

            var review = await _context.GradeClassicSubmissionAsync(submission.Id, new GradeClassicRequest { Grade = 87 });

            var grade = Assert.Single(_grades.Grades);
            Assert.Equal(87, grade.Score);
            Assert.Null(grade.ItemScoresJson);
            Assert.Equal(87, review.Grade);
            Assert.True(review.IsGraded);
        }

        [Theory]
        [InlineData(-1)]
        [InlineData(101)]
        public async Task GradeClassicSubmissionAsync_ShouldThrowBusinessRuleException_WhenTheGradeIsOutOfRange(int value)
        {
            var test = AddTest(TestType.Classic);
            var submission = AddSubmission(test.Id, Student, string.Empty, OpensAt.AddMinutes(30));

            var error = await Assert.ThrowsAsync<BusinessRuleException>(() =>
                _context.GradeClassicSubmissionAsync(submission.Id, new GradeClassicRequest { Grade = value }));

            Assert.Equal("The grade must be between 0 and 100.", error.Message);
            Assert.Empty(_grades.Grades);
        }

        [Fact]
        public async Task GradeClassicSubmissionAsync_ShouldThrowForbiddenException_WhenTheUserTeachesAnotherClass()
        {
            var test = AddTest(TestType.Classic);
            var submission = AddSubmission(test.Id, Student, string.Empty, OpensAt.AddMinutes(30));
            _currentUser.As(OtherTeacher, UserRole.Teacher);

            await Assert.ThrowsAsync<ForbiddenException>(() =>
                _context.GradeClassicSubmissionAsync(submission.Id, new GradeClassicRequest { Grade = 90 }));
            Assert.Empty(_grades.Grades);
        }
    }
}

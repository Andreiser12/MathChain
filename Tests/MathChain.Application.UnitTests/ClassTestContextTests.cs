using System.Text.Json;
using MathChain.Application.Contexts;
using MathChain.Application.DTOs;
using MathChain.Domain.Entities;
using MathChain.Domain.Enums;
using MathChain.Domain.Exceptions;
using MathChain.Tests.Shared.Fakes;

namespace MathChain.Application.UnitTests
{
    public class ClassTestContextTests
    {
        private const string Teacher = "0x1111111111111111111111111111111111111111";
        private const string OtherTeacher = "0x2222222222222222222222222222222222222222";
        private const string Student = "0x3333333333333333333333333333333333333333";
        private const string OtherStudent = "0x4444444444444444444444444444444444444444";
        private const string Outsider = "0x5555555555555555555555555555555555555555";

        private static readonly DateTime OpensAt = new(2026, 12, 12, 10, 7, 0, DateTimeKind.Utc);
        private static readonly DateTime ClosesAt = new(2026, 12, 12, 12, 10, 0, DateTimeKind.Utc);

        private readonly InMemoryClassRoomGateway _classRooms = new();
        private readonly InMemoryTestGateway _tests = new();
        private readonly InMemorySubmissionGateway _submissions = new();
        private readonly FakeCurrentUser _currentUser = new();
        private readonly ManualTimeProvider _time = new();
        private readonly ClassTestContext _context;
        private readonly ClassRoom _classRoom;

        public ClassTestContextTests()
        {
            _context = new ClassTestContext(_tests, _submissions, _classRooms, new AccessGuard(_currentUser, _classRooms), _time);

            _classRoom = new ClassRoom { Id = Guid.NewGuid(), Name = "Analiza", TeacherWallet = Teacher, JoinCode = "V67ECD" };
            _classRooms.ClassRooms.Add(_classRoom);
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

        private static CreateTestRequest MultipleChoiceRequest(params MultipleChoiceTestItem[] items)
        {
            return new CreateTestRequest
            {
                Title = "Test derivate partiale",
                Type = TestType.MultipleChoice,
                OpensAt = OpensAt,
                ClosesAt = ClosesAt,
                MultipleChoiceItems = items.Length > 0 ? items.ToList() : new List<MultipleChoiceTestItem> { Item("First", 1) }
            };
        }

        private Test AddMultipleChoiceTest(bool subtractsScore = true)
        {
            var test = new Test
            {
                Id = Guid.NewGuid(),
                ClassRoomId = _classRoom.Id,
                Title = "Grila",
                Type = TestType.MultipleChoice,
                OpensAt = OpensAt,
                ClosesAt = ClosesAt,
                SubtractsScore = subtractsScore,
                ItemsJson = JsonSerializer.Serialize(new[] { Item("First", 1, 10m, -3.33m), Item("Second", 0, 10m, -3.33m) }, new JsonSerializerOptions(JsonSerializerDefaults.Web))
            };
            _tests.Tests.Add(test);
            return test;
        }

        private Submission AddSubmission(Guid testId, string student, string content, DateTime submittedAt)
        {
            var submission = new Submission { Id = Guid.NewGuid(), AssignmentId = testId, StudentWallet = student, Content = content, SubmittedAt = submittedAt };
            _submissions.Submissions.Add(submission);
            return submission;
        }

        [Fact]
        public async Task CreateTestAsync_ShouldStoreTheItemsAndReturnTheSummary_WhenTheTeacherCreatesAMultipleChoiceTest()
        {
            var request = MultipleChoiceRequest(Item(" First ", 1, 10m, -3.33m));
            request.SubtractsScore = true;

            var summary = await _context.CreateTestAsync(_classRoom.Id, request);

            var stored = Assert.Single(_tests.Tests);
            Assert.Equal("Test derivate partiale", summary.Title);
            Assert.Equal(TestType.MultipleChoice, summary.Type);
            Assert.Equal(2, summary.StudentCount);
            Assert.Equal(0, summary.SubmissionCount);
            Assert.True(stored.SubtractsScore);
            Assert.Equal(_time.Now.UtcDateTime, stored.CreatedAt);
            var items = JsonSerializer.Deserialize<List<MultipleChoiceTestItem>>(stored.ItemsJson, new JsonSerializerOptions(JsonSerializerDefaults.Web))!;
            Assert.Equal("First", Assert.Single(items).Statement);
            Assert.Equal(new[] { -3.33m, 10m, -3.33m, -3.33m }, items[0].Answers.Select(a => a.Score));
        }

        [Fact]
        public async Task CreateTestAsync_ShouldStoreTheDatesAsUtc_WhenTheDatesHaveNoKind()
        {
            var request = MultipleChoiceRequest();
            request.OpensAt = DateTime.SpecifyKind(OpensAt, DateTimeKind.Unspecified);
            request.ClosesAt = DateTime.SpecifyKind(ClosesAt, DateTimeKind.Unspecified);

            await _context.CreateTestAsync(_classRoom.Id, request);

            var stored = Assert.Single(_tests.Tests);
            Assert.Equal(DateTimeKind.Utc, stored.OpensAt.Kind);
            Assert.Equal(OpensAt, stored.OpensAt);
        }

        [Fact]
        public async Task CreateTestAsync_ShouldThrowForbiddenException_WhenTheUserIsAStudent()
        {
            _currentUser.As(Student, UserRole.Student);

            await Assert.ThrowsAsync<ForbiddenException>(() => _context.CreateTestAsync(_classRoom.Id, MultipleChoiceRequest()));
            Assert.Empty(_tests.Tests);
        }

        [Fact]
        public async Task CreateTestAsync_ShouldThrowForbiddenException_WhenTheUserTeachesAnotherClass()
        {
            _currentUser.As(OtherTeacher, UserRole.Teacher);

            await Assert.ThrowsAsync<ForbiddenException>(() => _context.CreateTestAsync(_classRoom.Id, MultipleChoiceRequest()));
        }

        [Fact]
        public async Task CreateTestAsync_ShouldThrowBusinessRuleException_WhenTheTitleIsEmpty()
        {
            var request = MultipleChoiceRequest();
            request.Title = "  ";

            var error = await Assert.ThrowsAsync<BusinessRuleException>(() => _context.CreateTestAsync(_classRoom.Id, request));

            Assert.Equal("Enter the title of the test.", error.Message);
        }

        [Fact]
        public async Task CreateTestAsync_ShouldThrowBusinessRuleException_WhenTheTestClosesBeforeItOpens()
        {
            var request = MultipleChoiceRequest();
            request.ClosesAt = OpensAt;

            var error = await Assert.ThrowsAsync<BusinessRuleException>(() => _context.CreateTestAsync(_classRoom.Id, request));

            Assert.Equal("The test must close after it opens.", error.Message);
        }

        [Fact]
        public async Task CreateTestAsync_ShouldThrowBusinessRuleException_WhenAnItemHasNoCorrectAnswer()
        {
            var item = Item("Second", 0);
            item.Answers[0].IsCorrect = false;

            var error = await Assert.ThrowsAsync<BusinessRuleException>(() => _context.CreateTestAsync(_classRoom.Id, MultipleChoiceRequest(Item("First", 1), item)));

            Assert.Equal("Item 2: mark the correct answer.", error.Message);
        }

        [Fact]
        public async Task CreateTestAsync_ShouldThrowBusinessRuleException_WhenASingleChoiceItemHasTwoCorrectAnswers()
        {
            var item = Item("First", 0);
            item.Answers[1].IsCorrect = true;
            item.Answers[1].Score = 5m;

            var error = await Assert.ThrowsAsync<BusinessRuleException>(() => _context.CreateTestAsync(_classRoom.Id, MultipleChoiceRequest(item)));

            Assert.Equal("Item 1: a single-choice item has exactly one correct answer.", error.Message);
        }

        [Fact]
        public async Task CreateTestAsync_ShouldAcceptTwoCorrectAnswers_WhenSeveralCorrectAnswersAreAllowed()
        {
            var item = Item("First", 0, 5m);
            item.Answers[1].IsCorrect = true;
            item.Answers[1].Score = 5m;
            var request = MultipleChoiceRequest(item);
            request.AllowsSeveralCorrectAnswers = true;

            await _context.CreateTestAsync(_classRoom.Id, request);

            Assert.True(Assert.Single(_tests.Tests).AllowsSeveralCorrectAnswers);
        }

        [Fact]
        public async Task CreateTestAsync_ShouldThrowBusinessRuleException_WhenAWrongAnswerLosesPointsWithoutSubtraction()
        {
            var error = await Assert.ThrowsAsync<BusinessRuleException>(() =>
                _context.CreateTestAsync(_classRoom.Id, MultipleChoiceRequest(Item("First", 1, 10m, -3.33m))));

            Assert.Equal("Item 1: a wrong answer scores 0 when scores are not subtracted.", error.Message);
        }

        [Fact]
        public async Task CreateTestAsync_ShouldThrowBusinessRuleException_WhenAWrongAnswerAddsPoints()
        {
            var request = MultipleChoiceRequest(Item("First", 1, 10m, 2m));
            request.SubtractsScore = true;

            var error = await Assert.ThrowsAsync<BusinessRuleException>(() => _context.CreateTestAsync(_classRoom.Id, request));

            Assert.Equal("Item 1: a wrong answer cannot add points.", error.Message);
        }

        [Fact]
        public async Task CreateTestAsync_ShouldThrowBusinessRuleException_WhenTheCorrectAnswerHasNoPoints()
        {
            var error = await Assert.ThrowsAsync<BusinessRuleException>(() =>
                _context.CreateTestAsync(_classRoom.Id, MultipleChoiceRequest(Item("First", 1, 0m))));

            Assert.Equal("Item 1: a correct answer needs a positive score.", error.Message);
        }

        [Fact]
        public async Task CreateTestAsync_ShouldThrowBusinessRuleException_WhenAnItemHasTooFewAnswers()
        {
            var item = Item("First", 0);
            item.Answers.RemoveRange(1, 3);

            var error = await Assert.ThrowsAsync<BusinessRuleException>(() => _context.CreateTestAsync(_classRoom.Id, MultipleChoiceRequest(item)));

            Assert.Equal("Item 1: an item must have between 2 and 8 answers.", error.Message);
        }

        [Fact]
        public async Task CreateTestAsync_ShouldStoreTheFile_WhenTheTestIsClassic()
        {
            var request = new CreateTestRequest
            {
                Title = "Teza",
                Type = TestType.Classic,
                OpensAt = OpensAt,
                ClosesAt = ClosesAt,
                SubjectFileName = "subiecte.pdf",
                SubjectIpfsHash = "bafkreihdwdcefgh4dqkjv67uzcmw7ojee6xedzdetojuzjevtenxquvyku"
            };

            await _context.CreateTestAsync(_classRoom.Id, request);

            var stored = Assert.Single(_tests.Tests);
            Assert.Equal("subiecte.pdf", stored.SubjectFileName);
            Assert.Equal("bafkreihdwdcefgh4dqkjv67uzcmw7ojee6xedzdetojuzjevtenxquvyku", stored.SubjectIpfsHash);
        }

        [Fact]
        public async Task CreateTestAsync_ShouldThrowBusinessRuleException_WhenAClassicTestHasNoFile()
        {
            var request = new CreateTestRequest { Title = "Teza", Type = TestType.Classic, OpensAt = OpensAt, ClosesAt = ClosesAt };

            var error = await Assert.ThrowsAsync<BusinessRuleException>(() => _context.CreateTestAsync(_classRoom.Id, request));

            Assert.Equal("Choose the file with the test.", error.Message);
        }

        [Fact]
        public async Task CreateTestAsync_ShouldStoreTheTrimmedItems_WhenTheTestIsAnswerOnly()
        {
            var request = new CreateTestRequest
            {
                Title = "Calcul",
                Type = TestType.AnswerOnly,
                OpensAt = OpensAt,
                ClosesAt = ClosesAt,
                AnswerOnlyItems = new List<AnswerOnlyTestItem> { new() { Statement = " 7 * 8 ", CorrectAnswer = " 56 " } }
            };

            await _context.CreateTestAsync(_classRoom.Id, request);

            var items = JsonSerializer.Deserialize<List<AnswerOnlyTestItem>>(Assert.Single(_tests.Tests).ItemsJson, new JsonSerializerOptions(JsonSerializerDefaults.Web))!;
            Assert.Equal("7 * 8", Assert.Single(items).Statement);
            Assert.Equal("56", items[0].CorrectAnswer);
        }

        [Fact]
        public async Task CreateTestAsync_ShouldThrowBusinessRuleException_WhenAnAnswerOnlyItemHasNoAnswer()
        {
            var request = new CreateTestRequest
            {
                Title = "Calcul",
                Type = TestType.AnswerOnly,
                OpensAt = OpensAt,
                ClosesAt = ClosesAt,
                AnswerOnlyItems = new List<AnswerOnlyTestItem> { new() { Statement = "7 * 8" } }
            };

            var error = await Assert.ThrowsAsync<BusinessRuleException>(() => _context.CreateTestAsync(_classRoom.Id, request));

            Assert.Equal("Item 1: enter the correct answer.", error.Message);
        }

        [Fact]
        public async Task GetTestsAsync_ShouldCountTheSubmissionsAndTheStudents_WhenStudentsHaveSubmitted()
        {
            var test = AddMultipleChoiceTest();
            AddSubmission(test.Id, Student, "[[1],[0]]", OpensAt.AddMinutes(30));
            _currentUser.As(Student, UserRole.Student);

            var summary = Assert.Single(await _context.GetTestsAsync(_classRoom.Id));

            Assert.Equal(1, summary.SubmissionCount);
            Assert.Equal(2, summary.StudentCount);
        }

        [Fact]
        public async Task GetTestsAsync_ShouldThrowForbiddenException_WhenTheUserIsNotAMember()
        {
            _currentUser.As(Outsider, UserRole.Student);

            await Assert.ThrowsAsync<ForbiddenException>(() => _context.GetTestsAsync(_classRoom.Id));
        }

        [Fact]
        public async Task DeleteTestAsync_ShouldRemoveTheTest_WhenTheTeacherOwnsTheClass()
        {
            var test = AddMultipleChoiceTest();

            await _context.DeleteTestAsync(test.Id);

            Assert.Empty(_tests.Tests);
        }

        [Fact]
        public async Task DeleteTestAsync_ShouldThrowForbiddenException_WhenTheUserIsAStudent()
        {
            var test = AddMultipleChoiceTest();
            _currentUser.As(Student, UserRole.Student);

            await Assert.ThrowsAsync<ForbiddenException>(() => _context.DeleteTestAsync(test.Id));
            Assert.Single(_tests.Tests);
        }

        [Fact]
        public async Task DeleteTestAsync_ShouldThrowNotFoundException_WhenTheTestDoesNotExist()
        {
            await Assert.ThrowsAsync<NotFoundException>(() => _context.DeleteTestAsync(Guid.NewGuid()));
        }
    }
}

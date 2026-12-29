using System.Text.Json;
using MathChain.Application.Contexts;
using MathChain.Application.DTOs;
using MathChain.Domain.Entities;
using MathChain.Domain.Enums;
using MathChain.Domain.Exceptions;
using MathChain.Tests.Shared.Fakes;

namespace MathChain.Application.UnitTests
{
    public class StudentTestContextTests
    {
        private const string Teacher = "0x1111111111111111111111111111111111111111";
        private const string Student = "0x3333333333333333333333333333333333333333";
        private const string OtherStudent = "0x4444444444444444444444444444444444444444";
        private const string Stranger = "0x5555555555555555555555555555555555555555";
        private const string UploadedHash = "bafkreiavatauw2nkpwis5wiwbho3zqdmnvlkwwesx453xyuwozlvtr5uj4";

        private static readonly DateTime OpensAt = new(2026, 12, 12, 10, 7, 0, DateTimeKind.Utc);
        private static readonly DateTime ClosesAt = new(2026, 12, 12, 12, 10, 0, DateTimeKind.Utc);
        private static readonly JsonSerializerOptions ItemsJsonOptions = new(JsonSerializerDefaults.Web);

        private readonly InMemoryClassRoomGateway _classRooms = new();
        private readonly InMemoryTestGateway _tests = new();
        private readonly InMemorySubmissionFileGateway _files = new();
        private readonly InMemorySubmissionGateway _submissions;
        private readonly InMemoryTestAnswerAttemptGateway _attempts = new();
        private readonly InMemoryGradeGateway _grades = new();
        private readonly FakeIpfsStorageService _ipfs = new();
        private readonly FakeCurrentUser _currentUser = new();
        private readonly ManualTimeProvider _time = new();
        private readonly StudentTestContext _context;
        private readonly ClassRoom _classRoom;

        public StudentTestContextTests()
        {
            _submissions = new InMemorySubmissionGateway(_files);
            _context = new StudentTestContext(_tests, _submissions, _attempts, _grades, _ipfs, new AccessGuard(_currentUser, _classRooms), _time);

            _classRoom = new ClassRoom { Id = Guid.NewGuid(), Name = "Analiza", TeacherWallet = Teacher, JoinCode = "V67ECD" };
            _classRooms.ClassRooms.Add(_classRoom);
            _classRooms.Enrollments.Add(new Enrollment { Id = Guid.NewGuid(), ClassRoomId = _classRoom.Id, StudentWallet = Student });
            _classRooms.Enrollments.Add(new Enrollment { Id = Guid.NewGuid(), ClassRoomId = _classRoom.Id, StudentWallet = OtherStudent });
            _ipfs.ExistingFiles.Add(UploadedHash);
            _currentUser.As(Student, UserRole.Student);
            At(OpensAt.AddMinutes(10));
        }

        private void At(DateTime now)
        {
            _time.Now = new DateTimeOffset(now);
        }

        private Test AddTest(TestType type, string itemsJson = "[]", bool severalCorrect = false)
        {
            var test = new Test
            {
                Id = Guid.NewGuid(),
                ClassRoomId = _classRoom.Id,
                Title = "Test",
                Type = type,
                OpensAt = OpensAt,
                ClosesAt = ClosesAt,
                AllowsSeveralCorrectAnswers = severalCorrect,
                SubtractsScore = true,
                ItemsJson = itemsJson
            };
            _tests.Tests.Add(test);
            return test;
        }

        private Test AddMultipleChoiceTest(bool severalCorrect = false)
        {
            var items = new[] { "First", "Second" }.Select(statement => new MultipleChoiceTestItem
            {
                Statement = statement,
                Answers = Enumerable.Range(0, 3).Select(i => new MultipleChoiceTestAnswer
                {
                    Text = $"{statement} {i}",
                    IsCorrect = i == 1,
                    Score = i == 1 ? 10m : -5m
                }).ToList()
            }).ToList();

            return AddTest(TestType.MultipleChoice, JsonSerializer.Serialize(items, ItemsJsonOptions), severalCorrect);
        }

        private Test AddAnswerOnlyTest()
        {
            return AddTest(TestType.AnswerOnly, JsonSerializer.Serialize(new[]
            {
                new AnswerOnlyTestItem { Statement = "7 * 8", CorrectAnswer = "56" },
                new AnswerOnlyTestItem { Statement = "1 / 2", CorrectAnswer = "0.5" }
            }, ItemsJsonOptions));
        }

        private Test AddClassicTest()
        {
            var test = AddTest(TestType.Classic);
            test.SubjectFileName = "subiect.pdf";
            test.SubjectIpfsHash = "bafy-subject";
            return test;
        }

        private Submission AddSubmission(Guid testId, string student, DateTime submittedAt)
        {
            var submission = new Submission { Id = Guid.NewGuid(), AssignmentId = testId, StudentWallet = student, Content = "[]", SubmittedAt = submittedAt };
            _submissions.Submissions.Add(submission);
            return submission;
        }

        private Task<StudentAnswerOnlyItemDto> Save(Test test, int itemIndex, string answer)
        {
            return _context.SaveAnswerAsync(test.Id, new SaveTestAnswerRequest { ItemIndex = itemIndex, Answer = answer });
        }

        private static List<SubmittedFileDto> Files(params string[] names)
        {
            return names.Select(name => new SubmittedFileDto { FileName = name, IpfsHash = UploadedHash }).ToList();
        }

        [Fact]
        public async Task GetMyTestsAsync_ShouldShowTheStatusOfEveryTest_WhenTheStudentOpensTheTestsTab()
        {
            var notOpen = AddMultipleChoiceTest();
            notOpen.OpensAt = OpensAt.AddDays(1);
            notOpen.ClosesAt = ClosesAt.AddDays(1);
            var open = AddAnswerOnlyTest();
            var overdue = AddClassicTest();
            overdue.ClosesAt = OpensAt.AddMinutes(5);
            var submittedLate = AddMultipleChoiceTest();
            submittedLate.ClosesAt = OpensAt.AddMinutes(1);
            AddSubmission(submittedLate.Id, Student, OpensAt.AddMinutes(3));
            var graded = AddAnswerOnlyTest();
            var gradedSubmission = AddSubmission(graded.Id, Student, OpensAt.AddMinutes(4));
            _grades.Grades.Add(new Grade { Id = Guid.NewGuid(), SubmissionId = gradedSubmission.Id, Score = 66.5, GradedAt = ClosesAt });
            AddSubmission(open.Id, OtherStudent, OpensAt.AddMinutes(2));

            var tests = (await _context.GetMyTestsAsync(_classRoom.Id)).ToDictionary(t => t.Id);

            Assert.Equal(StudentTestStatus.NotOpen, tests[notOpen.Id].Status);
            Assert.Equal(StudentTestStatus.Open, tests[open.Id].Status);
            Assert.Null(tests[open.Id].SubmittedAt);
            Assert.Equal(StudentTestStatus.Overdue, tests[overdue.Id].Status);
            Assert.Equal(StudentTestStatus.Submitted, tests[submittedLate.Id].Status);
            Assert.True(tests[submittedLate.Id].IsLate);
            Assert.Equal(StudentTestStatus.Graded, tests[graded.Id].Status);
            Assert.False(tests[graded.Id].IsLate);
            Assert.Equal(67, tests[graded.Id].Grade);
        }

        [Fact]
        public async Task GetMyTestsAsync_ShouldThrowForbidden_WhenTheTeacherAsksForTheStudentList()
        {
            AddMultipleChoiceTest();
            _currentUser.As(Teacher, UserRole.Teacher);

            await Assert.ThrowsAsync<ForbiddenException>(() => _context.GetMyTestsAsync(_classRoom.Id));
        }

        [Fact]
        public async Task GetTestAsync_ShouldHideTheItems_WhenTheTestIsNotOpenYet()
        {
            var multipleChoice = AddMultipleChoiceTest();
            var classic = AddClassicTest();
            At(OpensAt.AddMinutes(-1));

            var test = await _context.GetTestAsync(multipleChoice.Id);
            var classicTest = await _context.GetTestAsync(classic.Id);

            Assert.Equal(StudentTestStatus.NotOpen, test.Status);
            Assert.Empty(test.MultipleChoiceItems);
            Assert.Equal(OpensAt.AddMinutes(-1), test.Now);
            Assert.Null(classicTest.SubjectIpfsHash);
            Assert.Null(classicTest.SubjectFileName);
        }

        [Fact]
        public async Task GetTestAsync_ShouldReturnTheStatementsAndAnswerTextsOnly_WhenAMultipleChoiceTestIsOpen()
        {
            var created = AddMultipleChoiceTest(severalCorrect: true);

            var test = await _context.GetTestAsync(created.Id);

            Assert.Equal(StudentTestStatus.Open, test.Status);
            Assert.True(test.AllowsSeveralCorrectAnswers);
            Assert.True(test.SubtractsScore);
            Assert.Equal(new[] { "First", "Second" }, test.MultipleChoiceItems.Select(i => i.Statement));
            Assert.Equal(new[] { "First 0", "First 1", "First 2" }, test.MultipleChoiceItems[0].Answers);
            Assert.DoesNotContain("isCorrect", JsonSerializer.Serialize(test, ItemsJsonOptions), StringComparison.OrdinalIgnoreCase);
            Assert.DoesNotContain("score", JsonSerializer.Serialize(test.MultipleChoiceItems, ItemsJsonOptions), StringComparison.OrdinalIgnoreCase);
        }

        [Fact]
        public async Task GetTestAsync_ShouldNotReturnTheCorrectAnswers_WhenAnAnswerOnlyTestIsOpen()
        {
            var created = AddAnswerOnlyTest();
            await Save(created, 0, "54");

            var test = await _context.GetTestAsync(created.Id);

            Assert.Equal(new[] { "7 * 8", "1 / 2" }, test.AnswerOnlyItems.Select(i => i.Statement));
            Assert.Equal("54", test.AnswerOnlyItems[0].SavedAnswer);
            Assert.Equal(1, test.AnswerOnlyItems[0].AttemptCount);
            Assert.Null(test.AnswerOnlyItems[1].SavedAnswer);
            Assert.DoesNotContain("56", JsonSerializer.Serialize(test, ItemsJsonOptions));
        }

        [Fact]
        public async Task GetTestAsync_ShouldReturnTheSubjectFile_WhenAClassicTestIsOverdue()
        {
            var created = AddClassicTest();
            At(ClosesAt.AddMinutes(1));

            var test = await _context.GetTestAsync(created.Id);

            Assert.Equal(StudentTestStatus.Overdue, test.Status);
            Assert.Equal("subiect.pdf", test.SubjectFileName);
            Assert.Equal("bafy-subject", test.SubjectIpfsHash);
        }

        [Fact]
        public async Task GetTestAsync_ShouldShowOnlyTheGrade_WhenTheTestIsGraded()
        {
            var created = AddMultipleChoiceTest();
            var submission = AddSubmission(created.Id, Student, OpensAt.AddMinutes(5));
            _grades.Grades.Add(new Grade { Id = Guid.NewGuid(), SubmissionId = submission.Id, Score = 80, GradedAt = ClosesAt });

            var test = await _context.GetTestAsync(created.Id);

            Assert.Equal(StudentTestStatus.Graded, test.Status);
            Assert.Equal(80, test.Grade);
            Assert.Equal(OpensAt.AddMinutes(5), test.SubmittedAt);
            Assert.Empty(test.MultipleChoiceItems);
        }

        [Fact]
        public async Task GetTestAsync_ShouldThrowForbidden_WhenTheUserIsNotEnrolled()
        {
            var created = AddMultipleChoiceTest();
            _currentUser.As(Stranger, UserRole.Student);

            await Assert.ThrowsAsync<ForbiddenException>(() => _context.GetTestAsync(created.Id));
        }

        [Fact]
        public async Task GetTestAsync_ShouldThrowNotFound_WhenTheTestDoesNotExist()
        {
            await Assert.ThrowsAsync<NotFoundException>(() => _context.GetTestAsync(Guid.NewGuid()));
        }

        [Fact]
        public async Task SaveAnswerAsync_ShouldRecordEveryChangedAnswerInOrder_WhenTheStudentSavesSeveralTimes()
        {
            var test = AddAnswerOnlyTest();

            await Save(test, 0, "54");
            await Save(test, 0, " 55 ");
            var item = await Save(test, 0, "56");
            await Save(test, 1, "0,5");

            Assert.Equal("56", item.SavedAnswer);
            Assert.Equal(3, item.AttemptCount);
            Assert.Equal(new[] { "54", "55", "56" }, _attempts.Attempts.Where(a => a.ItemIndex == 0).OrderBy(a => a.Number).Select(a => a.Answer));
            Assert.Equal(new[] { 1, 2, 3 }, _attempts.Attempts.Where(a => a.ItemIndex == 0).Select(a => a.Number).OrderBy(n => n));
            Assert.All(_attempts.Attempts, a => Assert.Equal(Student, a.StudentWallet));
        }

        [Fact]
        public async Task SaveAnswerAsync_ShouldNotRecordAnAttempt_WhenTheAnswerDidNotChange()
        {
            var test = AddAnswerOnlyTest();
            await Save(test, 0, "56");

            var item = await Save(test, 0, "56 ");

            Assert.Equal(1, item.AttemptCount);
            Assert.Single(_attempts.Attempts);
        }

        [Fact]
        public async Task SaveAnswerAsync_ShouldKeepTheAttemptsOfEachStudentApart_WhenTwoStudentsAnswer()
        {
            var test = AddAnswerOnlyTest();
            await Save(test, 0, "1");
            _currentUser.As(OtherStudent, UserRole.Student);

            var item = await Save(test, 0, "56");

            Assert.Equal(1, item.AttemptCount);
            Assert.Equal(2, _attempts.Attempts.Count);
        }

        [Theory]
        [InlineData("", "Enter an answer before saving it.")]
        [InlineData("   ", "Enter an answer before saving it.")]
        public async Task SaveAnswerAsync_ShouldThrow_WhenTheAnswerIsEmpty(string answer, string message)
        {
            var test = AddAnswerOnlyTest();

            var exception = await Assert.ThrowsAsync<BusinessRuleException>(() => Save(test, 0, answer));

            Assert.Equal(message, exception.Message);
        }

        [Fact]
        public async Task SaveAnswerAsync_ShouldThrow_WhenTheAnswerIsTooLong()
        {
            var test = AddAnswerOnlyTest();

            var exception = await Assert.ThrowsAsync<BusinessRuleException>(() => Save(test, 0, new string('7', StudentTestContext.MaximumAnswerLength + 1)));

            Assert.Equal("An answer can have at most 200 characters.", exception.Message);
            Assert.Empty(_attempts.Attempts);
        }

        [Fact]
        public async Task SaveAnswerAsync_ShouldStop_WhenTheItemReachedTheMaximumNumberOfAttempts()
        {
            var test = AddAnswerOnlyTest();

            for (var attempt = 1; attempt <= StudentTestContext.MaximumAttempts; attempt++)
            {
                await Save(test, 0, attempt.ToString());
            }

            var exception = await Assert.ThrowsAsync<BusinessRuleException>(() => Save(test, 0, "56"));

            Assert.Equal("You can save at most 50 answers for an item.", exception.Message);
            Assert.Equal(StudentTestContext.MaximumAttempts, _attempts.Attempts.Count);
        }

        [Theory]
        [InlineData(-1)]
        [InlineData(2)]
        public async Task SaveAnswerAsync_ShouldThrow_WhenTheItemDoesNotExist(int itemIndex)
        {
            var test = AddAnswerOnlyTest();

            var exception = await Assert.ThrowsAsync<BusinessRuleException>(() => Save(test, itemIndex, "56"));

            Assert.Equal("This item does not exist in the test.", exception.Message);
        }

        [Fact]
        public async Task SaveAnswerAsync_ShouldThrow_WhenTheTestIsNotOpenYet()
        {
            var test = AddAnswerOnlyTest();
            At(OpensAt.AddSeconds(-1));

            var exception = await Assert.ThrowsAsync<BusinessRuleException>(() => Save(test, 0, "56"));

            Assert.Equal("This test is not open yet.", exception.Message);
        }

        [Fact]
        public async Task SaveAnswerAsync_ShouldThrow_WhenTheStudentAlreadySubmitted()
        {
            var test = AddAnswerOnlyTest();
            AddSubmission(test.Id, Student, OpensAt.AddMinutes(5));

            var exception = await Assert.ThrowsAsync<BusinessRuleException>(() => Save(test, 0, "56"));

            Assert.Equal("You have already submitted this test.", exception.Message);
        }

        [Fact]
        public async Task SaveAnswerAsync_ShouldThrow_WhenTheTestIsNotAnswerOnly()
        {
            var test = AddMultipleChoiceTest();

            var exception = await Assert.ThrowsAsync<BusinessRuleException>(() => Save(test, 0, "56"));

            Assert.Equal("Only answer-only tests save answers one by one.", exception.Message);
        }

        [Fact]
        public async Task SubmitAsync_ShouldStoreTheSortedSelections_WhenAMultipleChoiceTestIsSubmitted()
        {
            var test = AddMultipleChoiceTest(severalCorrect: true);

            var result = await _context.SubmitAsync(test.Id, new SubmitTestRequest
            {
                Selections = new List<List<int>> { new() { 2, 0 }, new() }
            });

            var submission = Assert.Single(_submissions.Submissions);
            Assert.Equal("[[0,2],[]]", submission.Content);
            Assert.Equal(Student, submission.StudentWallet);
            Assert.Equal(OpensAt.AddMinutes(10), submission.SubmittedAt);
            Assert.Equal(StudentTestStatus.Submitted, result.Status);
            Assert.False(result.IsLate);
            Assert.Empty(result.MultipleChoiceItems);
        }

        [Fact]
        public async Task SubmitAsync_ShouldMarkTheSubmissionLate_WhenItArrivesAfterTheTestCloses()
        {
            var test = AddMultipleChoiceTest();
            At(ClosesAt.AddMinutes(2));

            var result = await _context.SubmitAsync(test.Id, new SubmitTestRequest
            {
                Selections = new List<List<int>> { new() { 1 }, new() { 1 } }
            });

            Assert.True(result.IsLate);
            Assert.Equal(ClosesAt.AddMinutes(2), result.SubmittedAt);
        }

        [Theory]
        [InlineData("[[1]]", "Send the selected answers for every item.")]
        [InlineData("[[3],[1]]", "Item 1: the selected answer does not exist.")]
        [InlineData("[[1],[-1]]", "Item 2: the selected answer does not exist.")]
        [InlineData("[[1,1],[1]]", "Item 1: an answer is selected more than once.")]
        [InlineData("[[1],[0,1]]", "Item 2: choose only one answer.")]
        public async Task SubmitAsync_ShouldRejectTheSelections_WhenTheyDoNotFitTheTest(string selections, string message)
        {
            var test = AddMultipleChoiceTest();

            var exception = await Assert.ThrowsAsync<BusinessRuleException>(() => _context.SubmitAsync(test.Id, new SubmitTestRequest
            {
                Selections = JsonSerializer.Deserialize<List<List<int>>>(selections)
            }));

            Assert.Equal(message, exception.Message);
            Assert.Empty(_submissions.Submissions);
        }

        [Fact]
        public async Task SubmitAsync_ShouldStoreEveryAttemptPerItem_WhenAnAnswerOnlyTestIsSubmitted()
        {
            var test = AddAnswerOnlyTest();
            await Save(test, 0, "54");
            await Save(test, 0, "56");
            await Save(test, 1, "0,5");
            _currentUser.As(OtherStudent, UserRole.Student);
            await Save(test, 0, "1");
            _currentUser.As(Student, UserRole.Student);

            await _context.SubmitAsync(test.Id, new SubmitTestRequest());

            var content = JsonSerializer.Deserialize<List<List<string>>>(Assert.Single(_submissions.Submissions).Content);
            Assert.Equal(new[] { "54", "56" }, content![0]);
            Assert.Equal(new[] { "0,5" }, content[1]);
        }

        [Fact]
        public async Task SubmitAsync_ShouldLetTheTeacherSeeTheLastAnswer_WhenTheStudentChangedIt()
        {
            var test = AddAnswerOnlyTest();
            await Save(test, 0, "56");
            await Save(test, 0, "57");
            await _context.SubmitAsync(test.Id, new SubmitTestRequest());
            _currentUser.As(Teacher, UserRole.Teacher);
            var review = new TestReviewContext(_tests, _submissions, _files, _grades, _classRooms, new AccessGuard(_currentUser, _classRooms), _time);

            var item = (await review.GetAnswerOnlyReviewAsync(_submissions.Submissions[0].Id)).Items[0];

            Assert.Equal("57", item.StudentAnswer);
            Assert.False(item.IsCorrect);
            Assert.Equal(new[] { "56", "57" }, item.Attempts);
        }

        [Fact]
        public async Task SubmitAsync_ShouldStoreTheFilesInOrder_WhenAClassicTestIsSubmitted()
        {
            var test = AddClassicTest();

            await _context.SubmitAsync(test.Id, new SubmitTestRequest { Files = Files(" page1.jpg ", "page2.jpg") });

            var submission = Assert.Single(_submissions.Submissions);
            Assert.Equal(string.Empty, submission.Content);
            var files = await _files.GetBySubmissionIdAsync(submission.Id);
            Assert.Equal(new[] { "page1.jpg", "page2.jpg" }, files.Select(f => f.FileName));
            Assert.Equal(new[] { 0, 1 }, files.Select(f => f.Position));
            Assert.All(files, f => Assert.Equal(UploadedHash, f.IpfsHash));
        }

        [Fact]
        public async Task SubmitAsync_ShouldThrow_WhenAClassicTestHasNoFiles()
        {
            var test = AddClassicTest();

            var exception = await Assert.ThrowsAsync<BusinessRuleException>(() => _context.SubmitAsync(test.Id, new SubmitTestRequest()));

            Assert.Equal("Upload at least one file with your solution.", exception.Message);
        }

        [Fact]
        public async Task SubmitAsync_ShouldThrow_WhenAClassicTestHasTooManyFiles()
        {
            var test = AddClassicTest();

            var exception = await Assert.ThrowsAsync<BusinessRuleException>(() => _context.SubmitAsync(test.Id, new SubmitTestRequest
            {
                Files = Files(Enumerable.Range(1, StudentTestContext.MaximumFiles + 1).Select(i => $"page{i}.jpg").ToArray())
            }));

            Assert.Equal("You can upload at most 10 files.", exception.Message);
        }

        [Fact]
        public async Task SubmitAsync_ShouldThrow_WhenAFileWasNotUploaded()
        {
            var test = AddClassicTest();
            var files = Files("page1.jpg", "page2.jpg");
            files[1].IpfsHash = "bafkreimissing";

            var exception = await Assert.ThrowsAsync<BusinessRuleException>(() => _context.SubmitAsync(test.Id, new SubmitTestRequest { Files = files }));

            Assert.Equal("File 2 was not uploaded. Upload it again.", exception.Message);
            Assert.Empty(_submissions.Submissions);
            Assert.Empty(_files.Files);
        }

        [Theory]
        [InlineData("  ", "File 1: the file name is missing.")]
        [InlineData(null, "File 1: the file name can have at most 255 characters.")]
        public async Task SubmitAsync_ShouldThrow_WhenAFileNameIsNotValid(string? fileName, string message)
        {
            var test = AddClassicTest();
            var files = Files(fileName ?? new string('a', StudentTestContext.MaximumFileNameLength + 1));

            var exception = await Assert.ThrowsAsync<BusinessRuleException>(() => _context.SubmitAsync(test.Id, new SubmitTestRequest { Files = files }));

            Assert.Equal(message, exception.Message);
        }

        [Fact]
        public async Task SubmitAsync_ShouldThrow_WhenTheStudentSubmitsTwice()
        {
            var test = AddMultipleChoiceTest();
            var request = new SubmitTestRequest { Selections = new List<List<int>> { new() { 1 }, new() { 1 } } };
            await _context.SubmitAsync(test.Id, request);

            var exception = await Assert.ThrowsAsync<BusinessRuleException>(() => _context.SubmitAsync(test.Id, request));

            Assert.Equal("You have already submitted this test.", exception.Message);
            Assert.Single(_submissions.Submissions);
        }

        [Fact]
        public async Task SubmitAsync_ShouldThrow_WhenTheTestIsNotOpenYet()
        {
            var test = AddMultipleChoiceTest();
            At(OpensAt.AddMinutes(-3));

            var exception = await Assert.ThrowsAsync<BusinessRuleException>(() => _context.SubmitAsync(test.Id, new SubmitTestRequest
            {
                Selections = new List<List<int>> { new() { 1 }, new() { 1 } }
            }));

            Assert.Equal("This test is not open yet.", exception.Message);
        }

        [Fact]
        public async Task SubmitAsync_ShouldThrowForbidden_WhenTheTeacherTriesToSubmit()
        {
            var test = AddMultipleChoiceTest();
            _currentUser.As(Teacher, UserRole.Teacher);

            await Assert.ThrowsAsync<ForbiddenException>(() => _context.SubmitAsync(test.Id, new SubmitTestRequest()));
        }
    }
}

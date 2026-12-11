using System.Net;
using System.Net.Http.Json;
using System.Text.Json;
using MathChain.Domain.Entities;
using MathChain.Domain.Enums;

namespace MathChain.API.IntegrationTests
{
    public class TestEndpointTests : IClassFixture<ApiFactory>
    {
        private const string Teacher = "0x7777777777777777777777777777777777777701";
        private const string Student = "0x7777777777777777777777777777777777777702";

        private readonly ApiFactory _factory;

        public TestEndpointTests(ApiFactory factory)
        {
            _factory = factory;
        }

        private static async Task<JsonElement> ReadEnvelopeAsync(HttpResponseMessage response)
        {
            using var document = JsonDocument.Parse(await response.Content.ReadAsStringAsync(TestContext.Current.CancellationToken));
            return document.RootElement.Clone();
        }

        private ClassRoom AddClassRoom()
        {
            var classRoom = new ClassRoom { Id = Guid.NewGuid(), Name = "Analiza", TeacherWallet = Teacher, JoinCode = Guid.NewGuid().ToString("N")[..6] };
            _factory.ClassRooms.ClassRooms.Add(classRoom);
            _factory.ClassRooms.Enrollments.Add(new Enrollment { Id = Guid.NewGuid(), ClassRoomId = classRoom.Id, StudentWallet = Student });
            return classRoom;
        }

        private static object MultipleChoiceBody(bool withCorrectAnswer = true)
        {
            return new
            {
                title = "Test derivate partiale",
                type = "MultipleChoice",
                opensAt = "2026-12-12T10:07:00Z",
                closesAt = "2026-12-12T12:10:00Z",
                subtractsScore = true,
                multipleChoiceItems = new[]
                {
                    new
                    {
                        statement = "f(x) = x^2, f'(x) = ?",
                        answers = new[]
                        {
                            new { text = "x", isCorrect = false, score = -3.33m },
                            new { text = "2x", isCorrect = withCorrectAnswer, score = withCorrectAnswer ? 10m : -3.33m },
                            new { text = "x^2", isCorrect = false, score = -3.33m },
                            new { text = "2", isCorrect = false, score = -3.33m }
                        }
                    }
                }
            };
        }

        [Fact]
        public async Task CreateThenList_ShouldShowTheTestToTheClass_WhenTheTeacherCreatesIt()
        {
            var classRoom = AddClassRoom();
            var teacher = _factory.CreateClientAs(Teacher, UserRole.Teacher);
            var token = TestContext.Current.CancellationToken;

            var created = await teacher.PostAsJsonAsync($"/api/classroom/{classRoom.Id}/tests", MultipleChoiceBody(), token);
            var list = await _factory.CreateClientAs(Student, UserRole.Student).GetAsync($"/api/classroom/{classRoom.Id}/tests", token);

            Assert.Equal(HttpStatusCode.Created, created.StatusCode);
            Assert.Equal(HttpStatusCode.OK, list.StatusCode);
            var test = Assert.Single((await ReadEnvelopeAsync(list)).GetProperty("data").EnumerateArray());
            Assert.Equal("Test derivate partiale", test.GetProperty("title").GetString());
            Assert.Equal("MultipleChoice", test.GetProperty("type").GetString());
            Assert.Equal(1, test.GetProperty("studentCount").GetInt32());
            Assert.Equal(new DateTime(2026, 12, 12, 10, 7, 0, DateTimeKind.Utc), test.GetProperty("opensAt").GetDateTime().ToUniversalTime());
        }

        [Fact]
        public async Task CreateTest_ShouldReturnBadRequestWithTheReason_WhenAnItemHasNoCorrectAnswer()
        {
            var classRoom = AddClassRoom();

            var response = await _factory.CreateClientAs(Teacher, UserRole.Teacher)
                .PostAsJsonAsync($"/api/classroom/{classRoom.Id}/tests", MultipleChoiceBody(withCorrectAnswer: false), TestContext.Current.CancellationToken);

            Assert.Equal(HttpStatusCode.BadRequest, response.StatusCode);
            Assert.Equal("Item 1: mark the correct answer.", (await ReadEnvelopeAsync(response)).GetProperty("message").GetString());
        }

        [Fact]
        public async Task TestEndpoints_ShouldRejectTheRequest_WhenTheUserIsAnonymousOrAStudent()
        {
            var classRoom = AddClassRoom();
            var token = TestContext.Current.CancellationToken;
            var test = new Test { Id = Guid.NewGuid(), ClassRoomId = classRoom.Id, Title = "Grila", Type = TestType.MultipleChoice, OpensAt = DateTime.UtcNow, ClosesAt = DateTime.UtcNow.AddHours(1) };
            _factory.Tests.Tests.Add(test);
            var anonymous = _factory.CreateClient();
            var student = _factory.CreateClientAs(Student, UserRole.Student);

            Assert.Equal(HttpStatusCode.Unauthorized, (await anonymous.GetAsync($"/api/classroom/{classRoom.Id}/tests", token)).StatusCode);
            Assert.Equal(HttpStatusCode.Forbidden, (await student.PostAsJsonAsync($"/api/classroom/{classRoom.Id}/tests", MultipleChoiceBody(), token)).StatusCode);
            Assert.Equal(HttpStatusCode.Forbidden, (await student.DeleteAsync($"/api/classroom/tests/{test.Id}", token)).StatusCode);
            Assert.Equal(HttpStatusCode.Forbidden, (await student.GetAsync($"/api/classroom/tests/{test.Id}/submissions", token)).StatusCode);
            Assert.Contains(_factory.Tests.Tests, t => t.Id == test.Id);
        }

        [Fact]
        public async Task ReviewThenGrade_ShouldStoreTheGradeAndShowItInTheSubmissions_WhenTheTeacherConfirms()
        {
            var classRoom = AddClassRoom();
            var token = TestContext.Current.CancellationToken;
            var teacher = _factory.CreateClientAs(Teacher, UserRole.Teacher);
            await teacher.PostAsJsonAsync($"/api/classroom/{classRoom.Id}/tests", MultipleChoiceBody(), token);
            var test = _factory.Tests.Tests.Single(t => t.ClassRoomId == classRoom.Id);
            var submission = new Submission { Id = Guid.NewGuid(), AssignmentId = test.Id, StudentWallet = Student, Content = "[[1]]", SubmittedAt = test.ClosesAt.AddMinutes(5) };
            _factory.Submissions.Submissions.Add(submission);

            var review = (await ReadEnvelopeAsync(await teacher.GetAsync($"/api/classroom/tests/submissions/{submission.Id}/multiple-choice", token))).GetProperty("data");
            var graded = await teacher.PostAsync($"/api/classroom/tests/submissions/{submission.Id}/multiple-choice/grade", null, token);
            var submissions = (await ReadEnvelopeAsync(await teacher.GetAsync($"/api/classroom/tests/{test.Id}/submissions", token))).GetProperty("data");

            Assert.True(review.GetProperty("items")[0].GetProperty("answers")[1].GetProperty("isSelected").GetBoolean());
            Assert.Equal(100, review.GetProperty("grade").GetInt32());
            Assert.Equal(HttpStatusCode.OK, graded.StatusCode);
            Assert.Equal(100, _factory.Grades.Grades.Single(g => g.SubmissionId == submission.Id).Score);
            var row = Assert.Single(submissions.GetProperty("submissions").EnumerateArray());
            Assert.True(row.GetProperty("isGraded").GetBoolean());
            Assert.True(row.GetProperty("isLate").GetBoolean());
            Assert.Equal(1, submissions.GetProperty("submissionCount").GetInt32());
        }

        [Fact]
        public async Task DeleteTest_ShouldRemoveTheTest_WhenTheTeacherDeletesIt()
        {
            var classRoom = AddClassRoom();
            var test = new Test { Id = Guid.NewGuid(), ClassRoomId = classRoom.Id, Title = "Grila", Type = TestType.MultipleChoice, OpensAt = DateTime.UtcNow, ClosesAt = DateTime.UtcNow.AddHours(1) };
            _factory.Tests.Tests.Add(test);

            var response = await _factory.CreateClientAs(Teacher, UserRole.Teacher).DeleteAsync($"/api/classroom/tests/{test.Id}", TestContext.Current.CancellationToken);

            Assert.Equal(HttpStatusCode.OK, response.StatusCode);
            Assert.DoesNotContain(_factory.Tests.Tests, t => t.Id == test.Id);
        }

        [Fact]
        public async Task GradeAnswerOnly_ShouldStoreTheEditedScores_WhenTheTeacherChangesAnItem()
        {
            var classRoom = AddClassRoom();
            var token = TestContext.Current.CancellationToken;
            var test = new Test
            {
                Id = Guid.NewGuid(),
                ClassRoomId = classRoom.Id,
                Title = "Calcul rapid",
                Type = TestType.AnswerOnly,
                OpensAt = DateTime.UtcNow,
                ClosesAt = DateTime.UtcNow.AddHours(1),
                ItemsJson = "[{\"statement\":\"7 * 8\",\"correctAnswer\":\"56\"},{\"statement\":\"1 / 2\",\"correctAnswer\":\"0.5\"}]"
            };
            _factory.Tests.Tests.Add(test);
            var submission = new Submission { Id = Guid.NewGuid(), AssignmentId = test.Id, StudentWallet = Student, Content = "[[\"1\",\"2\",\"56\"],[\"0,5\"]]", SubmittedAt = DateTime.UtcNow };
            _factory.Submissions.Submissions.Add(submission);
            var teacher = _factory.CreateClientAs(Teacher, UserRole.Teacher);

            var review = (await ReadEnvelopeAsync(await teacher.GetAsync($"/api/classroom/tests/submissions/{submission.Id}/answer-only", token))).GetProperty("data");
            var graded = await teacher.PostAsJsonAsync($"/api/classroom/tests/submissions/{submission.Id}/answer-only/grade", new { itemScores = new[] { 0.5m, 1m } }, token);
            var rejected = await teacher.PostAsJsonAsync($"/api/classroom/tests/submissions/{submission.Id}/answer-only/grade", new { itemScores = new[] { 2m, 1m } }, token);

            var first = review.GetProperty("items")[0];
            Assert.True(first.GetProperty("isCorrect").GetBoolean());
            Assert.Equal("56", first.GetProperty("studentAnswer").GetString());
            Assert.Equal(3, first.GetProperty("attempts").GetArrayLength());
            Assert.Equal(100, review.GetProperty("grade").GetInt32());
            Assert.Equal(HttpStatusCode.OK, graded.StatusCode);
            Assert.Equal(75, (await ReadEnvelopeAsync(graded)).GetProperty("data").GetProperty("grade").GetInt32());
            Assert.Equal(HttpStatusCode.BadRequest, rejected.StatusCode);
            Assert.Equal("Item 1: the score must be between 0 and 1.", (await ReadEnvelopeAsync(rejected)).GetProperty("message").GetString());
            Assert.Equal(75, _factory.Grades.Grades.Single(g => g.SubmissionId == submission.Id).Score);
        }

        [Fact]
        public async Task GradeClassic_ShouldStoreTheGradeAndListTheFiles_WhenTheTeacherConfirms()
        {
            var classRoom = AddClassRoom();
            var token = TestContext.Current.CancellationToken;
            var test = new Test { Id = Guid.NewGuid(), ClassRoomId = classRoom.Id, Title = "Teza", Type = TestType.Classic, OpensAt = DateTime.UtcNow, ClosesAt = DateTime.UtcNow.AddHours(1) };
            _factory.Tests.Tests.Add(test);
            var submission = new Submission { Id = Guid.NewGuid(), AssignmentId = test.Id, StudentWallet = Student, SubmittedAt = DateTime.UtcNow };
            _factory.Submissions.Submissions.Add(submission);
            _factory.SubmissionFiles.Files.Add(new SubmissionFile { Id = Guid.NewGuid(), SubmissionId = submission.Id, Position = 0, FileName = "page1.pdf", IpfsHash = "bafy-page1" });
            var teacher = _factory.CreateClientAs(Teacher, UserRole.Teacher);
            var student = _factory.CreateClientAs(Student, UserRole.Student);

            var review = (await ReadEnvelopeAsync(await teacher.GetAsync($"/api/classroom/tests/submissions/{submission.Id}/classic", token))).GetProperty("data");
            var forbidden = await student.PostAsJsonAsync($"/api/classroom/tests/submissions/{submission.Id}/classic/grade", new { grade = 100 }, token);
            var graded = await teacher.PostAsJsonAsync($"/api/classroom/tests/submissions/{submission.Id}/classic/grade", new { grade = 87 }, token);
            var wrongType = await teacher.GetAsync($"/api/classroom/tests/submissions/{submission.Id}/multiple-choice", token);

            Assert.Equal("page1.pdf", Assert.Single(review.GetProperty("files").EnumerateArray()).GetProperty("fileName").GetString());
            Assert.Equal(HttpStatusCode.Forbidden, forbidden.StatusCode);
            Assert.Equal(HttpStatusCode.OK, graded.StatusCode);
            Assert.Equal(87, _factory.Grades.Grades.Single(g => g.SubmissionId == submission.Id).Score);
            Assert.Equal(HttpStatusCode.BadRequest, wrongType.StatusCode);
        }
    }
}

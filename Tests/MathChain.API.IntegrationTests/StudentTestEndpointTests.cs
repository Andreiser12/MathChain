using System.Net;
using System.Net.Http.Json;
using System.Text.Json;
using MathChain.Domain.Entities;
using MathChain.Domain.Enums;

namespace MathChain.API.IntegrationTests
{
    public class StudentTestEndpointTests : IClassFixture<ApiFactory>
    {
        private const string Teacher = "0x7777777777777777777777777777777777777711";
        private const string Student = "0x7777777777777777777777777777777777777712";

        private readonly ApiFactory _factory;

        public StudentTestEndpointTests(ApiFactory factory)
        {
            _factory = factory;
        }

        private static async Task<JsonElement> ReadDataAsync(HttpResponseMessage response)
        {
            using var document = JsonDocument.Parse(await response.Content.ReadAsStringAsync(TestContext.Current.CancellationToken));
            return document.RootElement.GetProperty("data").Clone();
        }

        private static async Task<string?> ReadMessageAsync(HttpResponseMessage response)
        {
            using var document = JsonDocument.Parse(await response.Content.ReadAsStringAsync(TestContext.Current.CancellationToken));
            return document.RootElement.GetProperty("message").GetString();
        }

        private Test AddTest(TestType type, string itemsJson = "[]")
        {
            var classRoom = new ClassRoom { Id = Guid.NewGuid(), Name = "Analiza", TeacherWallet = Teacher, JoinCode = Guid.NewGuid().ToString("N")[..6] };
            _factory.ClassRooms.ClassRooms.Add(classRoom);
            _factory.ClassRooms.Enrollments.Add(new Enrollment { Id = Guid.NewGuid(), ClassRoomId = classRoom.Id, StudentWallet = Student });

            var test = new Test
            {
                Id = Guid.NewGuid(),
                ClassRoomId = classRoom.Id,
                Title = "Test",
                Type = type,
                OpensAt = DateTime.UtcNow.AddMinutes(-10),
                ClosesAt = DateTime.UtcNow.AddHours(1),
                ItemsJson = itemsJson,
                SubjectFileName = type == TestType.Classic ? "subiect.pdf" : null,
                SubjectIpfsHash = type == TestType.Classic ? "bafy-subject" : null
            };
            _factory.Tests.Tests.Add(test);
            return test;
        }

        [Fact]
        public async Task AnswerOnlyFlow_ShouldSaveEveryAttemptAndShowTheLastOneToTheTeacher_WhenTheStudentSubmits()
        {
            var test = AddTest(TestType.AnswerOnly, "[{\"statement\":\"7 * 8\",\"correctAnswer\":\"56\"},{\"statement\":\"1 / 2\",\"correctAnswer\":\"0.5\"}]");
            var student = _factory.CreateClientAs(Student, UserRole.Student);
            var token = TestContext.Current.CancellationToken;

            var mine = await ReadDataAsync(await student.GetAsync($"/api/classroom/{test.ClassRoomId}/tests/mine", token));
            await student.PostAsJsonAsync($"/api/classroom/tests/{test.Id}/answers", new { itemIndex = 0, answer = "54" }, token);
            var saved = await student.PostAsJsonAsync($"/api/classroom/tests/{test.Id}/answers", new { itemIndex = 0, answer = "56" }, token);
            var take = await student.GetAsync($"/api/classroom/tests/{test.Id}/take", token);
            var takeItem = (await ReadDataAsync(take)).GetProperty("answerOnlyItems")[0];
            var submitted = await student.PostAsJsonAsync($"/api/classroom/tests/{test.Id}/submit", new { }, token);
            var submissionId = _factory.Submissions.Submissions.Single(s => s.AssignmentId == test.Id).Id;
            var review = await ReadDataAsync(await _factory.CreateClientAs(Teacher, UserRole.Teacher)
                .GetAsync($"/api/classroom/tests/submissions/{submissionId}/answer-only", token));

            Assert.Equal("Open", Assert.Single(mine.EnumerateArray()).GetProperty("status").GetString());
            Assert.Equal(HttpStatusCode.OK, saved.StatusCode);
            Assert.Equal(2, (await ReadDataAsync(saved)).GetProperty("attemptCount").GetInt32());
            Assert.Equal(HttpStatusCode.OK, take.StatusCode);
            Assert.Equal(new[] { "attemptCount", "savedAnswer", "statement" }, takeItem.EnumerateObject().Select(p => p.Name).OrderBy(n => n, StringComparer.Ordinal));
            Assert.Equal("56", takeItem.GetProperty("savedAnswer").GetString());
            Assert.Equal(HttpStatusCode.OK, submitted.StatusCode);
            Assert.Equal("Submitted", (await ReadDataAsync(submitted)).GetProperty("status").GetString());
            var item = review.GetProperty("items")[0];
            Assert.Equal("56", item.GetProperty("studentAnswer").GetString());
            Assert.Equal(new[] { "54", "56" }, item.GetProperty("attempts").EnumerateArray().Select(a => a.GetString()));
        }

        [Fact]
        public async Task ClassicSubmit_ShouldAcceptAFileUploadedToIpfs_WhenTheStudentSubmits()
        {
            var test = AddTest(TestType.Classic);
            var student = _factory.CreateClientAs(Student, UserRole.Student);
            var token = TestContext.Current.CancellationToken;
            using var form = new MultipartFormDataContent { { new ByteArrayContent("rezolvare pagina 1"u8.ToArray()), "File", "page1.jpg" } };

            var upload = await student.PostAsync("/api/ipfs/upload", form, token);
            var hash = (await ReadDataAsync(upload)).GetString();
            var submitted = await student.PostAsJsonAsync($"/api/classroom/tests/{test.Id}/submit",
                new { files = new[] { new { fileName = "page1.jpg", ipfsHash = hash } } }, token);

            Assert.Equal(HttpStatusCode.OK, upload.StatusCode);
            Assert.Equal(HttpStatusCode.OK, submitted.StatusCode);
            var submission = _factory.Submissions.Submissions.Single(s => s.AssignmentId == test.Id);
            var file = Assert.Single(_factory.SubmissionFiles.Files, f => f.SubmissionId == submission.Id);
            Assert.Equal("page1.jpg", file.FileName);
            Assert.Equal(hash, file.IpfsHash);
        }

        [Fact]
        public async Task ClassicSubmit_ShouldReturnBadRequest_WhenTheFileWasNeverUploaded()
        {
            var test = AddTest(TestType.Classic);

            var response = await _factory.CreateClientAs(Student, UserRole.Student).PostAsJsonAsync($"/api/classroom/tests/{test.Id}/submit",
                new { files = new[] { new { fileName = "page1.jpg", ipfsHash = "bafkreiavatauw2nkpwis5wiwbho3zqdmnvlkwwesx453xyuwozlvtr5uj4" } } },
                TestContext.Current.CancellationToken);

            Assert.Equal(HttpStatusCode.BadRequest, response.StatusCode);
            Assert.Equal("File 1 was not uploaded. Upload it again.", await ReadMessageAsync(response));
            Assert.DoesNotContain(_factory.Submissions.Submissions, s => s.AssignmentId == test.Id);
        }

        [Fact]
        public async Task StudentEndpoints_ShouldRejectTheRequest_WhenTheUserIsAnonymousOrTheTeacher()
        {
            var test = AddTest(TestType.MultipleChoice, "[{\"statement\":\"2 + 2\",\"answers\":[{\"text\":\"3\"},{\"text\":\"4\",\"isCorrect\":true,\"score\":10}]}]");
            var token = TestContext.Current.CancellationToken;
            var teacher = _factory.CreateClientAs(Teacher, UserRole.Teacher);

            Assert.Equal(HttpStatusCode.Unauthorized, (await _factory.CreateClient().GetAsync($"/api/classroom/tests/{test.Id}/take", token)).StatusCode);
            Assert.Equal(HttpStatusCode.Forbidden, (await teacher.GetAsync($"/api/classroom/{test.ClassRoomId}/tests/mine", token)).StatusCode);
            Assert.Equal(HttpStatusCode.Forbidden, (await teacher.GetAsync($"/api/classroom/tests/{test.Id}/take", token)).StatusCode);
            Assert.Equal(HttpStatusCode.Forbidden, (await teacher.PostAsJsonAsync($"/api/classroom/tests/{test.Id}/submit", new { selections = new[] { new[] { 1 } } }, token)).StatusCode);
            Assert.DoesNotContain(_factory.Submissions.Submissions, s => s.AssignmentId == test.Id);
        }

        [Fact]
        public async Task MultipleChoiceSubmit_ShouldReturnBadRequest_WhenTheStudentSubmitsTwice()
        {
            var test = AddTest(TestType.MultipleChoice, "[{\"statement\":\"2 + 2\",\"answers\":[{\"text\":\"3\"},{\"text\":\"4\",\"isCorrect\":true,\"score\":10}]}]");
            var student = _factory.CreateClientAs(Student, UserRole.Student);
            var token = TestContext.Current.CancellationToken;
            var body = new { selections = new[] { new[] { 1 } } };

            var first = await student.PostAsJsonAsync($"/api/classroom/tests/{test.Id}/submit", body, token);
            var second = await student.PostAsJsonAsync($"/api/classroom/tests/{test.Id}/submit", body, token);

            Assert.Equal(HttpStatusCode.OK, first.StatusCode);
            Assert.Equal(HttpStatusCode.BadRequest, second.StatusCode);
            Assert.Equal("You have already submitted this test.", await ReadMessageAsync(second));
            Assert.Equal("[[1]]", Assert.Single(_factory.Submissions.Submissions, s => s.AssignmentId == test.Id).Content);
        }
    }
}

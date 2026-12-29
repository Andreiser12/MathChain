using MathChain.Domain.Entities;
using MathChain.Domain.Enums;
using MathChain.Gateway.Repositories;

namespace MathChain.Gateway.IntegrationTests
{
    public class TestRepositoryTests : InMemoryDatabaseTests
    {
        private static Test NewTest(Guid classRoomId, string title, DateTime opensAt)
        {
            return new Test
            {
                Id = Guid.NewGuid(),
                ClassRoomId = classRoomId,
                Title = title,
                Type = TestType.AnswerOnly,
                OpensAt = opensAt,
                ClosesAt = opensAt.AddHours(2),
                ItemsJson = "[{\"statement\":\"7 * 8\",\"correctAnswer\":\"56\"}]",
                CreatedAt = DateTime.UtcNow
            };
        }

        [Fact]
        public async Task GetByClassRoomIdAsync_ShouldReturnOnlyTheTestsNewestFirst_WhenTheClassAlsoHasHomework()
        {
            var classRoomId = Guid.NewGuid();
            var older = NewTest(classRoomId, "Older", new DateTime(2026, 12, 1, 8, 0, 0, DateTimeKind.Utc));
            var newer = NewTest(classRoomId, "Newer", new DateTime(2026, 12, 12, 8, 0, 0, DateTimeKind.Utc));

            await using (var dbContext = CreateDbContext())
            {
                var repository = new TestRepository(dbContext);
                await repository.CreateAsync(older);
                await repository.CreateAsync(newer);
                await new AssignmentRepository(dbContext).CreateAsync(new Assignment { Id = Guid.NewGuid(), ClassRoomId = classRoomId, Title = "Homework", CreatedAt = DateTime.UtcNow });
                await repository.CreateAsync(NewTest(Guid.NewGuid(), "Other class", DateTime.UtcNow));
            }

            await using (var dbContext = CreateDbContext())
            {
                var tests = await new TestRepository(dbContext).GetByClassRoomIdAsync(classRoomId);
                var homework = await new AssignmentRepository(dbContext).GetByClassRoomIdAsync(classRoomId);

                Assert.Equal(new[] { "Newer", "Older" }, tests.Select(t => t.Title));
                Assert.Equal("Homework", Assert.Single(homework).Title);
                Assert.Equal(TestType.AnswerOnly, tests[0].Type);
                Assert.Contains("56", tests[0].ItemsJson);
            }
        }

        [Fact]
        public async Task GetByIdAsync_ShouldReturnNothing_WhenTheIdBelongsToHomework()
        {
            var homeworkId = Guid.NewGuid();

            await using (var dbContext = CreateDbContext())
            {
                await new AssignmentRepository(dbContext).CreateAsync(new Assignment { Id = homeworkId, ClassRoomId = Guid.NewGuid(), Title = "Homework", CreatedAt = DateTime.UtcNow });
            }

            await using (var dbContext = CreateDbContext())
            {
                Assert.Null(await new TestRepository(dbContext).GetByIdAsync(homeworkId));
            }
        }

        [Fact]
        public async Task DeleteAsync_ShouldRemoveTheSubmissionsWithTheirGradesFilesAndAttempts_WhenTheTestIsDeleted()
        {
            var test = NewTest(Guid.NewGuid(), "Test", DateTime.UtcNow);
            var submission = new Submission { Id = Guid.NewGuid(), AssignmentId = test.Id, StudentWallet = "0xstudent", Content = "[]", SubmittedAt = DateTime.UtcNow };
            var otherSubmission = new Submission { Id = Guid.NewGuid(), AssignmentId = Guid.NewGuid(), StudentWallet = "0xstudent", Content = "[]", SubmittedAt = DateTime.UtcNow };

            await using (var dbContext = CreateDbContext())
            {
                await new TestRepository(dbContext).CreateAsync(test);
                dbContext.Submissions.AddRange(submission, otherSubmission);
                dbContext.Grades.Add(new Grade { Id = Guid.NewGuid(), SubmissionId = submission.Id, Score = 80, GradedAt = DateTime.UtcNow });
                dbContext.SubmissionFiles.Add(new SubmissionFile { Id = Guid.NewGuid(), SubmissionId = submission.Id, FileName = "page1.pdf", IpfsHash = "bafy-page1" });
                dbContext.SubmissionFiles.Add(new SubmissionFile { Id = Guid.NewGuid(), SubmissionId = otherSubmission.Id, FileName = "other.pdf", IpfsHash = "bafy-other" });
                dbContext.TestAnswerAttempts.Add(new TestAnswerAttempt { Id = Guid.NewGuid(), TestId = test.Id, StudentWallet = "0xstudent", ItemIndex = 0, Number = 1, Answer = "56", CreatedAt = DateTime.UtcNow });
                dbContext.TestAnswerAttempts.Add(new TestAnswerAttempt { Id = Guid.NewGuid(), TestId = otherSubmission.AssignmentId, StudentWallet = "0xstudent", ItemIndex = 0, Number = 1, Answer = "7", CreatedAt = DateTime.UtcNow });
                await dbContext.SaveChangesAsync();
            }

            await using (var dbContext = CreateDbContext())
            {
                await new TestRepository(dbContext).DeleteAsync(test.Id);
            }

            await using (var dbContext = CreateDbContext())
            {
                Assert.Null(await new TestRepository(dbContext).GetByIdAsync(test.Id));
                Assert.Equal(otherSubmission.Id, Assert.Single(dbContext.Submissions).Id);
                Assert.Empty(dbContext.Grades);
                Assert.Equal(otherSubmission.Id, Assert.Single(dbContext.SubmissionFiles).SubmissionId);
                Assert.Equal("7", Assert.Single(dbContext.TestAnswerAttempts).Answer);
            }
        }
    }
}

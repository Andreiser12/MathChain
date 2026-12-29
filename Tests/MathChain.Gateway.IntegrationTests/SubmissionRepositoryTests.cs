using MathChain.Domain.Entities;
using MathChain.Gateway.Repositories;

namespace MathChain.Gateway.IntegrationTests
{
    public class SubmissionRepositoryTests : InMemoryDatabaseTests
    {
        private static Submission NewSubmission(Guid assignmentId, string wallet)
        {
            return new Submission { Id = Guid.NewGuid(), AssignmentId = assignmentId, StudentWallet = wallet, Content = string.Empty, SubmittedAt = DateTime.UtcNow };
        }

        [Fact]
        public async Task CreateWithFilesAsync_ShouldStoreTheSubmissionAndItsFiles_WhenTheStudentSubmitsForTheFirstTime()
        {
            var submission = NewSubmission(Guid.NewGuid(), "0xstudent");

            await using (var dbContext = CreateDbContext())
            {
                var created = await new SubmissionRepository(dbContext).CreateWithFilesAsync(submission, new[]
                {
                    new SubmissionFile { Id = Guid.NewGuid(), SubmissionId = submission.Id, Position = 0, FileName = "page1.jpg", IpfsHash = "bafy-page1" },
                    new SubmissionFile { Id = Guid.NewGuid(), SubmissionId = submission.Id, Position = 1, FileName = "page2.jpg", IpfsHash = "bafy-page2" }
                });

                Assert.True(created);
            }

            await using (var dbContext = CreateDbContext())
            {
                Assert.Equal(submission.Id, Assert.Single(dbContext.Submissions).Id);
                Assert.Equal(new[] { "page1.jpg", "page2.jpg" }, (await new SubmissionFileRepository(dbContext).GetBySubmissionIdAsync(submission.Id)).Select(f => f.FileName));
            }
        }

        [Fact]
        public async Task CreateWithFilesAsync_ShouldReturnFalseAndKeepTheFirstSubmission_WhenTheStudentAlreadySubmitted()
        {
            var assignmentId = Guid.NewGuid();
            var first = NewSubmission(assignmentId, "0xstudent");
            var second = NewSubmission(assignmentId, "0xstudent");

            await using (var dbContext = CreateDbContext())
            {
                var repository = new SubmissionRepository(dbContext);

                Assert.True(await repository.CreateWithFilesAsync(first, Array.Empty<SubmissionFile>()));
                Assert.False(await repository.CreateWithFilesAsync(second, new[]
                {
                    new SubmissionFile { Id = Guid.NewGuid(), SubmissionId = second.Id, Position = 0, FileName = "late.jpg", IpfsHash = "bafy-late" }
                }));
            }

            await using (var dbContext = CreateDbContext())
            {
                Assert.Equal(first.Id, Assert.Single(dbContext.Submissions).Id);
                Assert.Empty(dbContext.SubmissionFiles);
            }
        }
    }
}

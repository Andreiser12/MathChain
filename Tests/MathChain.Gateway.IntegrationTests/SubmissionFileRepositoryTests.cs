using MathChain.Domain.Entities;
using MathChain.Gateway.Repositories;

namespace MathChain.Gateway.IntegrationTests
{
    public class SubmissionFileRepositoryTests : InMemoryDatabaseTests
    {
        [Fact]
        public async Task GetBySubmissionIdAsync_ShouldReturnOnlyTheFilesOfTheSubmissionInOrder_WhenSeveralSubmissionsHaveFiles()
        {
            var submissionId = Guid.NewGuid();
            await using (var dbContext = CreateDbContext())
            {
                dbContext.SubmissionFiles.AddRange(
                    new SubmissionFile { Id = Guid.NewGuid(), SubmissionId = submissionId, Position = 1, FileName = "page2.pdf", IpfsHash = "bafy-page2" },
                    new SubmissionFile { Id = Guid.NewGuid(), SubmissionId = Guid.NewGuid(), Position = 0, FileName = "other.pdf", IpfsHash = "bafy-other" },
                    new SubmissionFile { Id = Guid.NewGuid(), SubmissionId = submissionId, Position = 0, FileName = "page1.pdf", IpfsHash = "bafy-page1" });
                await dbContext.SaveChangesAsync();
            }

            await using (var dbContext = CreateDbContext())
            {
                var files = await new SubmissionFileRepository(dbContext).GetBySubmissionIdAsync(submissionId);

                Assert.Equal(new[] { "page1.pdf", "page2.pdf" }, files.Select(f => f.FileName));
            }
        }
    }
}

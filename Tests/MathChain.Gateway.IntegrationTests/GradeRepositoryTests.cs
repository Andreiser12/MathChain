using MathChain.Domain.Entities;
using MathChain.Gateway.Repositories;

namespace MathChain.Gateway.IntegrationTests
{
    public class GradeRepositoryTests : InMemoryDatabaseTests
    {
        [Fact]
        public async Task SaveAsync_ShouldReplaceTheScoreAndTheItemScores_WhenTheSubmissionIsGradedAgain()
        {
            var submissionId = Guid.NewGuid();
            await using (var dbContext = CreateDbContext())
            {
                await new GradeRepository(dbContext).SaveAsync(new Grade { Id = Guid.NewGuid(), SubmissionId = submissionId, Score = 100, ItemScoresJson = "[1,1]", GradedAt = DateTime.UtcNow });
            }

            await using (var dbContext = CreateDbContext())
            {
                await new GradeRepository(dbContext).SaveAsync(new Grade { Id = Guid.NewGuid(), SubmissionId = submissionId, Score = 25, ItemScoresJson = "[0.5,0]", GradedAt = DateTime.UtcNow });
            }

            await using (var dbContext = CreateDbContext())
            {
                var grade = Assert.Single(dbContext.Grades);
                Assert.Equal(25, grade.Score);
                Assert.Equal("[0.5,0]", grade.ItemScoresJson);
            }
        }
    }
}

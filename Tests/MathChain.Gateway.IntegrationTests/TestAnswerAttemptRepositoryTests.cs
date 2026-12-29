using MathChain.Domain.Entities;
using MathChain.Gateway.Repositories;

namespace MathChain.Gateway.IntegrationTests
{
    public class TestAnswerAttemptRepositoryTests : InMemoryDatabaseTests
    {
        private static TestAnswerAttempt Attempt(Guid testId, string wallet, int itemIndex, int number, string answer)
        {
            return new TestAnswerAttempt
            {
                Id = Guid.NewGuid(),
                TestId = testId,
                StudentWallet = wallet,
                ItemIndex = itemIndex,
                Number = number,
                Answer = answer,
                CreatedAt = DateTime.UtcNow
            };
        }

        [Fact]
        public async Task GetAsync_ShouldReturnOnlyTheAttemptsOfTheStudentInOrder_WhenSeveralStudentsAnswered()
        {
            var testId = Guid.NewGuid();

            await using (var dbContext = CreateDbContext())
            {
                var repository = new TestAnswerAttemptRepository(dbContext);
                await repository.AddAsync(Attempt(testId, "0xstudent", 1, 1, "0,5"));
                await repository.AddAsync(Attempt(testId, "0xstudent", 0, 2, "56"));
                await repository.AddAsync(Attempt(testId, "0xstudent", 0, 1, "54"));
                await repository.AddAsync(Attempt(testId, "0xother", 0, 1, "1"));
                await repository.AddAsync(Attempt(Guid.NewGuid(), "0xstudent", 0, 1, "2"));
            }

            await using (var dbContext = CreateDbContext())
            {
                var attempts = await new TestAnswerAttemptRepository(dbContext).GetAsync(testId, "0xstudent");

                Assert.Equal(new[] { "54", "56", "0,5" }, attempts.Select(a => a.Answer));
            }
        }

        [Fact]
        public async Task AddAsync_ShouldReturnFalse_WhenTheAttemptNumberIsAlreadyTaken()
        {
            var testId = Guid.NewGuid();

            await using (var dbContext = CreateDbContext())
            {
                var repository = new TestAnswerAttemptRepository(dbContext);

                Assert.True(await repository.AddAsync(Attempt(testId, "0xstudent", 0, 1, "54")));
                Assert.False(await repository.AddAsync(Attempt(testId, "0xstudent", 0, 1, "56")));
            }

            await using (var dbContext = CreateDbContext())
            {
                Assert.Equal("54", Assert.Single(dbContext.TestAnswerAttempts).Answer);
            }
        }
    }
}

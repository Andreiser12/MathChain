using MathChain.Domain.Entities;
using MathChain.Domain.Gateways;

namespace MathChain.Tests.Shared.Fakes
{
    public class InMemoryTestAnswerAttemptGateway : ITestAnswerAttemptGateway
    {
        public List<TestAnswerAttempt> Attempts { get; } = new();

        public Task<List<TestAnswerAttempt>> GetAsync(Guid testId, string studentWallet)
        {
            return Task.FromResult(Attempts
                .Where(a => a.TestId == testId && a.StudentWallet == studentWallet)
                .OrderBy(a => a.ItemIndex)
                .ThenBy(a => a.Number)
                .Select(a => EntityCopy.Detached(a)!)
                .ToList());
        }

        public Task<bool> AddAsync(TestAnswerAttempt attempt)
        {
            if (Attempts.Any(a => a.TestId == attempt.TestId
                && a.StudentWallet == attempt.StudentWallet
                && a.ItemIndex == attempt.ItemIndex
                && a.Number == attempt.Number))
            {
                return Task.FromResult(false);
            }

            Attempts.Add(EntityCopy.Detached(attempt)!);

            return Task.FromResult(true);
        }
    }
}

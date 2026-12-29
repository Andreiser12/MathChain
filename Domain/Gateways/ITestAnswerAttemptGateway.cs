using MathChain.Domain.Entities;

namespace MathChain.Domain.Gateways
{
    public interface ITestAnswerAttemptGateway
    {
        Task<List<TestAnswerAttempt>> GetAsync(Guid testId, string studentWallet);
        Task<bool> AddAsync(TestAnswerAttempt attempt);
    }
}

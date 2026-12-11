using MathChain.Domain.Entities;

namespace MathChain.Domain.Gateways
{
    public interface ISubmissionFileGateway
    {
        Task<List<SubmissionFile>> GetBySubmissionIdAsync(Guid submissionId);
    }
}

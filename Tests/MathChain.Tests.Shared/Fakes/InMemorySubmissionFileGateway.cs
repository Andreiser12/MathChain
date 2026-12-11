using MathChain.Domain.Entities;
using MathChain.Domain.Gateways;

namespace MathChain.Tests.Shared.Fakes
{
    public class InMemorySubmissionFileGateway : ISubmissionFileGateway
    {
        public List<SubmissionFile> Files { get; } = new();

        public Task<List<SubmissionFile>> GetBySubmissionIdAsync(Guid submissionId)
        {
            return Task.FromResult(Files
                .Where(f => f.SubmissionId == submissionId)
                .OrderBy(f => f.Position)
                .Select(f => EntityCopy.Detached(f)!)
                .ToList());
        }
    }
}

using MathChain.Domain.Entities;
using MathChain.Domain.Gateways;
using MathChain.Persistence.Context;
using Microsoft.EntityFrameworkCore;

namespace MathChain.Gateway.Repositories
{
    public class SubmissionFileRepository : BaseRepository, ISubmissionFileGateway
    {
        public SubmissionFileRepository(MathChainDbContext context) : base(context)
        {
        }

        public async Task<List<SubmissionFile>> GetBySubmissionIdAsync(Guid submissionId)
        {
            return await _context.SubmissionFiles
                .AsNoTracking()
                .Where(f => f.SubmissionId == submissionId)
                .OrderBy(f => f.Position)
                .ToListAsync();
        }
    }
}

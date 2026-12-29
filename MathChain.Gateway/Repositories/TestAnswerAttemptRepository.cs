using MathChain.Domain.Entities;
using MathChain.Domain.Gateways;
using MathChain.Persistence.Context;
using Microsoft.EntityFrameworkCore;
using Npgsql;

namespace MathChain.Gateway.Repositories
{
    public class TestAnswerAttemptRepository : BaseRepository, ITestAnswerAttemptGateway
    {
        public TestAnswerAttemptRepository(MathChainDbContext context) : base(context)
        {
        }

        public async Task<List<TestAnswerAttempt>> GetAsync(Guid testId, string studentWallet)
        {
            return await _context.TestAnswerAttempts
                .AsNoTracking()
                .Where(a => a.TestId == testId && a.StudentWallet == studentWallet)
                .OrderBy(a => a.ItemIndex)
                .ThenBy(a => a.Number)
                .ToListAsync();
        }

        public async Task<bool> AddAsync(TestAnswerAttempt attempt)
        {
            if (await _context.TestAnswerAttempts.AnyAsync(a => a.TestId == attempt.TestId
                && a.StudentWallet == attempt.StudentWallet
                && a.ItemIndex == attempt.ItemIndex
                && a.Number == attempt.Number))
            {
                return false;
            }

            _context.TestAnswerAttempts.Add(attempt);

            try
            {
                await _context.SaveChangesAsync();

                return true;
            }
            catch (DbUpdateException exception) when (exception.InnerException is PostgresException { SqlState: PostgresErrorCodes.UniqueViolation })
            {
                _context.ChangeTracker.Clear();

                return false;
            }
        }
    }
}

using MathChain.Domain.Entities;
using MathChain.Domain.Gateways;
using MathChain.Persistence.Context;
using Microsoft.EntityFrameworkCore;

namespace MathChain.Gateway.Repositories
{
    public class TestRepository : BaseRepository, ITestGateway
    {
        public TestRepository(MathChainDbContext context) : base(context)
        {
        }

        public async Task<List<Test>> GetByClassRoomIdAsync(Guid classRoomId)
        {
            return await _context.Assignments
                .OfType<Test>()
                .AsNoTracking()
                .Where(t => t.ClassRoomId == classRoomId)
                .OrderByDescending(t => t.OpensAt)
                .ToListAsync();
        }

        public async Task<Test?> GetByIdAsync(Guid id)
        {
            return await _context.Assignments
                .OfType<Test>()
                .AsNoTracking()
                .FirstOrDefaultAsync(t => t.Id == id);
        }

        public async Task<Test> CreateAsync(Test test)
        {
            _context.Assignments.Add(test);

            await _context.SaveChangesAsync();

            return test;
        }

        public async Task DeleteAsync(Guid id)
        {
            var test = await _context.Assignments
                .OfType<Test>()
                .FirstOrDefaultAsync(t => t.Id == id);

            if (test == null)
            {
                return;
            }

            var submissionIds = await _context.Submissions
                .Where(s => s.AssignmentId == id)
                .Select(s => s.Id)
                .ToListAsync();

            _context.SubmissionFiles.RemoveRange(await _context.SubmissionFiles.Where(f => submissionIds.Contains(f.SubmissionId)).ToListAsync());
            _context.Grades.RemoveRange(await _context.Grades.Where(g => submissionIds.Contains(g.SubmissionId)).ToListAsync());
            _context.Submissions.RemoveRange(await _context.Submissions.Where(s => s.AssignmentId == id).ToListAsync());
            _context.TestAnswerAttempts.RemoveRange(await _context.TestAnswerAttempts.Where(a => a.TestId == id).ToListAsync());
            _context.Assignments.Remove(test);

            await _context.SaveChangesAsync();
        }
    }
}

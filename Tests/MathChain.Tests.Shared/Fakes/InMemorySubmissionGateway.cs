using MathChain.Domain.Entities;
using MathChain.Domain.Gateways;

namespace MathChain.Tests.Shared.Fakes
{
    public class InMemorySubmissionGateway : ISubmissionGateway
    {
        private readonly InMemorySubmissionFileGateway? _files;

        public InMemorySubmissionGateway(InMemorySubmissionFileGateway? files = null)
        {
            _files = files;
        }

        public List<Submission> Submissions { get; } = new();

        public Task<List<Submission>> GetByAssignmentIdAsync(Guid assignmentId)
        {
            return Task.FromResult(Submissions.Where(s => s.AssignmentId == assignmentId).OrderBy(s => s.SubmittedAt).Select(s => EntityCopy.Detached(s)!).ToList());
        }

        public Task<Submission?> GetByIdAsync(Guid id)
        {
            return Task.FromResult(EntityCopy.Detached(Submissions.FirstOrDefault(s => s.Id == id)));
        }

        public Task<Submission?> GetByStudentAndAssignmentAsync(Guid assignmentId, string studentWallet)
        {
            return Task.FromResult(EntityCopy.Detached(Submissions.FirstOrDefault(s => s.AssignmentId == assignmentId && s.StudentWallet == studentWallet)));
        }

        public Task<Submission> SaveAsync(Submission submission)
        {
            var existing = Submissions.FirstOrDefault(s => s.AssignmentId == submission.AssignmentId && s.StudentWallet == submission.StudentWallet);

            if (existing != null)
            {
                existing.FileName = submission.FileName;
                existing.IpfsHash = submission.IpfsHash;
                existing.Content = submission.Content;
                existing.SubmittedAt = DateTime.UtcNow;
                return Task.FromResult(existing);
            }

            Submissions.Add(submission);
            return Task.FromResult(submission);
        }

        public Task<bool> CreateWithFilesAsync(Submission submission, IReadOnlyList<SubmissionFile> files)
        {
            if (Submissions.Any(s => s.AssignmentId == submission.AssignmentId && s.StudentWallet == submission.StudentWallet))
            {
                return Task.FromResult(false);
            }

            Submissions.Add(EntityCopy.Detached(submission)!);
            _files?.Files.AddRange(files.Select(f => EntityCopy.Detached(f)!));

            return Task.FromResult(true);
        }

        public Task<List<Submission>> GetAllAsync()
        {
            return Task.FromResult(Submissions.ToList());
        }

        public Task<List<Submission>> GetByAssignmentIdsAsync(List<Guid> assignmentIds)
        {
            return Task.FromResult(Submissions.Where(s => assignmentIds.Contains(s.AssignmentId)).ToList());
        }

        public Task<int> CountByStudentWalletAsync(string studentWallet)
        {
            var wallet = studentWallet.Trim().ToLower();
            return Task.FromResult(Submissions.Count(s => s.StudentWallet.ToLower() == wallet));
        }
    }
}

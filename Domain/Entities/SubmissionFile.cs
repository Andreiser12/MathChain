namespace MathChain.Domain.Entities
{
    public class SubmissionFile
    {
        public Guid Id { get; set; }
        public Guid SubmissionId { get; set; }
        public int Position { get; set; }
        public string FileName { get; set; } = string.Empty;
        public string IpfsHash { get; set; } = string.Empty;
    }
}

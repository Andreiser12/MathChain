namespace MathChain.Domain.Entities
{
    public class TestAnswerAttempt
    {
        public Guid Id { get; set; }
        public Guid TestId { get; set; }
        public string StudentWallet { get; set; } = string.Empty;
        public int ItemIndex { get; set; }
        public int Number { get; set; }
        public string Answer { get; set; } = string.Empty;
        public DateTime CreatedAt { get; set; }
    }
}

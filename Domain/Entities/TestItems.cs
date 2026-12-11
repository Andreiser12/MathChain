namespace MathChain.Domain.Entities
{
    public class MultipleChoiceTestItem
    {
        public string Statement { get; set; } = string.Empty;
        public List<MultipleChoiceTestAnswer> Answers { get; set; } = new();
    }

    public class MultipleChoiceTestAnswer
    {
        public string Text { get; set; } = string.Empty;
        public bool IsCorrect { get; set; }
        public decimal Score { get; set; }
    }

    public class AnswerOnlyTestItem
    {
        public string Statement { get; set; } = string.Empty;
        public string CorrectAnswer { get; set; } = string.Empty;
    }
}

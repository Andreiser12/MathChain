using MathChain.Domain.Enums;

namespace MathChain.Blazor.Assessments
{
    public abstract class TestDraft
    {
        public abstract TestType Type { get; }
    }

    public sealed class MultipleChoiceTestDraft : TestDraft
    {
        public override TestType Type => TestType.MultipleChoice;
        public bool AllowsSeveralCorrectAnswers { get; init; }
        public bool SubtractsScore { get; init; }
        public IReadOnlyList<MultipleChoiceItemDraft> Items { get; init; } = Array.Empty<MultipleChoiceItemDraft>();
    }

    public sealed record MultipleChoiceItemDraft(string Statement, IReadOnlyList<MultipleChoiceAnswerDraft> Answers);

    public sealed record MultipleChoiceAnswerDraft(string Text, bool IsCorrect, decimal Score);

    public sealed class ClassicTestDraft : TestDraft
    {
        public ClassicTestDraft(string fileName, string contentType, byte[] content)
        {
            FileName = fileName;
            ContentType = contentType;
            Content = content;
        }

        public override TestType Type => TestType.Classic;
        public string FileName { get; }
        public string ContentType { get; }
        public byte[] Content { get; }
    }

    public sealed class AnswerOnlyTestDraft : TestDraft
    {
        public override TestType Type => TestType.AnswerOnly;
        public IReadOnlyList<AnswerOnlyItemDraft> Items { get; init; } = Array.Empty<AnswerOnlyItemDraft>();
    }

    public sealed record AnswerOnlyItemDraft(string Statement, string CorrectAnswer);

    public sealed record TestEditorError(int ItemIndex, string Message);
}

using MathChain.Domain.Enums;
using Microsoft.AspNetCore.Components.Forms;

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
        public ClassicTestDraft(IBrowserFile file)
        {
            File = file;
        }

        public override TestType Type => TestType.Classic;
        public IBrowserFile File { get; }
    }

    public sealed class AnswerOnlyTestDraft : TestDraft
    {
        public override TestType Type => TestType.AnswerOnly;
        public IReadOnlyList<AnswerOnlyItemDraft> Items { get; init; } = Array.Empty<AnswerOnlyItemDraft>();
    }

    public sealed record AnswerOnlyItemDraft(string Statement, string CorrectAnswer);

    public sealed record TestEditorError(int ItemIndex, string Message);
}

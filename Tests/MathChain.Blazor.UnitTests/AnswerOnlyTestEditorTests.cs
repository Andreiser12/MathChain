using MathChain.Blazor.Assessments;

namespace MathChain.Blazor.UnitTests
{
    public class AnswerOnlyTestEditorTests
    {
        [Fact]
        public void Constructor_ShouldStartWithOneEmptyItem_WhenTheEditorIsCreated()
        {
            var editor = new AnswerOnlyTestEditor();

            Assert.Equal(1, editor.ItemCount);
            Assert.Equal(string.Empty, editor.CurrentStatement);
            Assert.Equal(string.Empty, editor.CurrentCorrectAnswer);
        }

        [Theory]
        [InlineData(0, 1)]
        [InlineData(12, 12)]
        [InlineData(80, 50)]
        public void SetItemCount_ShouldKeepTheCountInTheAllowedRange_WhenAnyCountIsTyped(int typed, int expected)
        {
            var editor = new AnswerOnlyTestEditor();

            editor.SetItemCount(typed);

            Assert.Equal(expected, editor.ItemCount);
        }

        [Fact]
        public void SetItemCount_ShouldKeepTheTextOfHiddenItems_WhenTheCountShrinksAndGrowsAgain()
        {
            var editor = new AnswerOnlyTestEditor();
            editor.SetItemCount(2);
            editor.GoForward();
            editor.CurrentStatement = "2 + 2";
            editor.CurrentCorrectAnswer = "4";

            editor.SetItemCount(1);
            editor.SetItemCount(2);
            editor.GoForward();

            Assert.Equal("2 + 2", editor.CurrentStatement);
            Assert.Equal("4", editor.CurrentCorrectAnswer);
        }

        [Fact]
        public void GoForward_ShouldShowTheNextItem_WhenEachItemHasItsOwnText()
        {
            var editor = new AnswerOnlyTestEditor();
            editor.SetItemCount(2);
            editor.CurrentStatement = "First";

            editor.GoForward();
            editor.CurrentStatement = "Second";
            editor.GoBack();

            Assert.Equal("First", editor.CurrentStatement);
            Assert.False(editor.CanGoBack);
            Assert.True(editor.CanGoForward);
        }

        [Fact]
        public void Validate_ShouldPointToTheItem_WhenTheCorrectAnswerIsMissing()
        {
            var editor = new AnswerOnlyTestEditor();
            editor.SetItemCount(2);
            editor.CurrentStatement = "First";
            editor.CurrentCorrectAnswer = "1";
            editor.GoForward();
            editor.CurrentStatement = "Second";

            var error = editor.Validate();

            Assert.NotNull(error);
            Assert.Equal(1, error.ItemIndex);
            Assert.Equal("Item 2: enter the correct answer.", error.Message);
        }

        [Fact]
        public void Validate_ShouldAskForTheStatement_WhenItIsBlank()
        {
            var editor = new AnswerOnlyTestEditor();
            editor.CurrentStatement = "   ";
            editor.CurrentCorrectAnswer = "1";

            Assert.Equal("Item 1: enter the statement.", editor.Validate()?.Message);
        }

        [Fact]
        public void Build_ShouldReturnTheTrimmedVisibleItems_WhenTheTestIsValid()
        {
            var editor = new AnswerOnlyTestEditor();
            editor.SetItemCount(2);
            editor.CurrentStatement = " 3 * 3 ";
            editor.CurrentCorrectAnswer = " 9 ";
            editor.GoForward();
            editor.CurrentStatement = "Hidden later";
            editor.SetItemCount(1);

            var draft = editor.Build();

            Assert.Equal(new[] { new AnswerOnlyItemDraft("3 * 3", "9") }, draft.Items);
        }

        [Fact]
        public void Build_ShouldThrowInvalidOperationException_WhenTheTestIsIncomplete()
        {
            var editor = new AnswerOnlyTestEditor();

            Assert.Throws<InvalidOperationException>(() => editor.Build());
        }
    }
}

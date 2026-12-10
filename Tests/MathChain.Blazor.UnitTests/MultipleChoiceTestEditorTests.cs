using MathChain.Blazor.Assessments;

namespace MathChain.Blazor.UnitTests
{
    public class MultipleChoiceTestEditorTests
    {
        private static void FillCurrentItem(MultipleChoiceTestEditor editor, string statement, int correctAnswer = 0)
        {
            editor.CurrentStatement = statement;

            for (var i = 0; i < editor.CurrentAnswerCount; i++)
            {
                editor.CurrentAnswers[i].Text = $"{statement} answer {i}";
            }

            editor.ToggleCorrect(correctAnswer);
        }

        [Fact]
        public void Constructor_ShouldStartWithOneSingleChoiceItemOfFourAnswers_WhenTheEditorIsCreated()
        {
            var editor = new MultipleChoiceTestEditor();

            Assert.Equal(1, editor.ItemCount);
            Assert.Equal(4, editor.CurrentAnswerCount);
            Assert.False(editor.AllowsSeveralCorrectAnswers);
            Assert.False(editor.SubtractsScore);
            Assert.All(editor.CurrentAnswers, answer => Assert.Equal(0m, answer.Score));
        }

        [Theory]
        [InlineData(0, 1)]
        [InlineData(-5, 1)]
        [InlineData(9, 9)]
        [InlineData(51, 50)]
        public void SetItemCount_ShouldKeepTheCountInTheAllowedRange_WhenAnyCountIsTyped(int typed, int expected)
        {
            var editor = new MultipleChoiceTestEditor();

            editor.SetItemCount(typed);

            Assert.Equal(expected, editor.ItemCount);
        }

        [Fact]
        public void SetItemCount_ShouldKeepTheTextOfHiddenItems_WhenTheCountShrinksAndGrowsAgain()
        {
            var editor = new MultipleChoiceTestEditor();
            editor.SetItemCount(3);
            editor.GoTo(2);
            editor.CurrentStatement = "Third";

            editor.SetItemCount(1);
            editor.SetItemCount(3);
            editor.GoTo(2);

            Assert.Equal("Third", editor.CurrentStatement);
        }

        [Fact]
        public void SetItemCount_ShouldMoveToTheLastItem_WhenTheCurrentItemIsRemoved()
        {
            var editor = new MultipleChoiceTestEditor();
            editor.SetItemCount(5);
            editor.GoTo(4);

            editor.SetItemCount(2);

            Assert.Equal(1, editor.CurrentIndex);
        }

        [Fact]
        public void GoForward_ShouldStopAtTheLastItem_WhenThereIsNoNextItem()
        {
            var editor = new MultipleChoiceTestEditor();
            editor.SetItemCount(2);

            editor.GoForward();
            editor.GoForward();

            Assert.Equal(1, editor.CurrentIndex);
            Assert.False(editor.CanGoForward);
            Assert.True(editor.CanGoBack);
        }

        [Fact]
        public void GoBack_ShouldStayOnTheFirstItem_WhenThereIsNoPreviousItem()
        {
            var editor = new MultipleChoiceTestEditor();

            editor.GoBack();

            Assert.Equal(0, editor.CurrentIndex);
            Assert.False(editor.CanGoBack);
        }

        [Fact]
        public void ToggleCorrect_ShouldGiveTheDefaultScore_WhenAnAnswerIsMarkedCorrect()
        {
            var editor = new MultipleChoiceTestEditor();

            editor.ToggleCorrect(1);

            Assert.True(editor.CurrentAnswers[1].IsCorrect);
            Assert.Equal(MultipleChoiceTestEditor.DefaultCorrectScore, editor.CurrentAnswers[1].Score);
        }

        [Fact]
        public void ToggleCorrect_ShouldMoveTheMark_WhenOnlyOneAnswerCanBeCorrect()
        {
            var editor = new MultipleChoiceTestEditor();
            editor.ToggleCorrect(1);

            editor.ToggleCorrect(2);

            Assert.Equal(new[] { false, false, true, false }, editor.CurrentAnswers.Select(a => a.IsCorrect));
        }

        [Fact]
        public void ToggleCorrect_ShouldKeepTheMark_WhenTheCorrectAnswerIsClickedAgainInSingleChoice()
        {
            var editor = new MultipleChoiceTestEditor();
            editor.ToggleCorrect(1);

            editor.ToggleCorrect(1);

            Assert.True(editor.CurrentAnswers[1].IsCorrect);
        }

        [Fact]
        public void ToggleCorrect_ShouldMarkAndUnmarkSeveralAnswers_WhenSeveralCanBeCorrect()
        {
            var editor = new MultipleChoiceTestEditor();
            editor.SetAllowsSeveralCorrectAnswers(true);

            editor.ToggleCorrect(0);
            editor.ToggleCorrect(2);
            editor.ToggleCorrect(3);
            editor.ToggleCorrect(3);

            Assert.Equal(new[] { true, false, true, false }, editor.CurrentAnswers.Select(a => a.IsCorrect));
        }

        [Fact]
        public void SetSubtractsScore_ShouldGiveWrongAnswersTheGuessingPenalty_WhenScoresAreSubtracted()
        {
            var editor = new MultipleChoiceTestEditor();
            editor.ToggleCorrect(1);

            editor.SetSubtractsScore(true);

            Assert.Equal(new[] { -3.33m, 10m, -3.33m, -3.33m }, editor.CurrentAnswers.Select(a => a.Score));
        }

        [Fact]
        public void SetSubtractsScore_ShouldResetWrongAnswersToZero_WhenScoresAreNoLongerSubtracted()
        {
            var editor = new MultipleChoiceTestEditor();
            editor.ToggleCorrect(1);
            editor.SetSubtractsScore(true);

            editor.SetSubtractsScore(false);

            Assert.Equal(new[] { 0m, 10m, 0m, 0m }, editor.CurrentAnswers.Select(a => a.Score));
        }

        [Fact]
        public void SetScore_ShouldRecomputeThePenalty_WhenTheScoreOfTheCorrectAnswerChanges()
        {
            var editor = new MultipleChoiceTestEditor();
            editor.SetSubtractsScore(true);
            editor.ToggleCorrect(0);

            editor.SetScore(0, 6m);

            Assert.Equal(new[] { 6m, -2m, -2m, -2m }, editor.CurrentAnswers.Select(a => a.Score));
        }

        [Fact]
        public void SetScore_ShouldMakeChoosingEveryAnswerWorthZero_WhenSeveralAnswersAreCorrect()
        {
            var editor = new MultipleChoiceTestEditor();
            editor.SetAllowsSeveralCorrectAnswers(true);
            editor.SetSubtractsScore(true);
            editor.ToggleCorrect(0);
            editor.ToggleCorrect(1);

            editor.SetScore(0, 5m);
            editor.SetScore(1, 5m);

            Assert.Equal(new[] { 5m, 5m, -5m, -5m }, editor.CurrentAnswers.Select(a => a.Score));
            Assert.Equal(0m, editor.CurrentAnswers.Sum(a => a.Score));
        }

        [Fact]
        public void SetScore_ShouldKeepAWrongAnswerAtZero_WhenScoresAreNotSubtracted()
        {
            var editor = new MultipleChoiceTestEditor();
            editor.ToggleCorrect(0);

            editor.SetScore(1, -2m);

            Assert.Equal(0m, editor.CurrentAnswers[1].Score);
        }

        [Fact]
        public void SetScore_ShouldKeepAManualPenalty_WhenScoresAreSubtracted()
        {
            var editor = new MultipleChoiceTestEditor();
            editor.SetSubtractsScore(true);
            editor.ToggleCorrect(0);

            editor.SetScore(1, -1m);

            Assert.Equal(new[] { 10m, -1m, -3.33m, -3.33m }, editor.CurrentAnswers.Select(a => a.Score));
        }

        [Fact]
        public void SetScore_ShouldNotGiveAWrongAnswerPositivePoints_WhenScoresAreSubtracted()
        {
            var editor = new MultipleChoiceTestEditor();
            editor.SetSubtractsScore(true);
            editor.ToggleCorrect(0);

            editor.SetScore(1, 3m);

            Assert.Equal(0m, editor.CurrentAnswers[1].Score);
        }

        [Theory]
        [InlineData("10.005", "10.01")]
        [InlineData("7.444", "7.44")]
        public void SetScore_ShouldRoundToTwoDecimals_WhenTheScoreHasMoreDecimals(string typed, string expected)
        {
            var editor = new MultipleChoiceTestEditor();
            editor.ToggleCorrect(0);

            editor.SetScore(0, decimal.Parse(typed, System.Globalization.CultureInfo.InvariantCulture));

            Assert.Equal(decimal.Parse(expected, System.Globalization.CultureInfo.InvariantCulture), editor.CurrentAnswers[0].Score);
        }

        [Fact]
        public void SetAllowsSeveralCorrectAnswers_ShouldKeepOnlyTheFirstCorrectAnswer_WhenSwitchingToSingleChoice()
        {
            var editor = new MultipleChoiceTestEditor();
            editor.SetAllowsSeveralCorrectAnswers(true);
            editor.SetSubtractsScore(true);
            editor.ToggleCorrect(1);
            editor.ToggleCorrect(3);

            editor.SetAllowsSeveralCorrectAnswers(false);

            Assert.Equal(new[] { false, true, false, false }, editor.CurrentAnswers.Select(a => a.IsCorrect));
            Assert.Equal(new[] { -3.33m, 10m, -3.33m, -3.33m }, editor.CurrentAnswers.Select(a => a.Score));
        }

        [Fact]
        public void SetCurrentAnswerCount_ShouldChangeOnlyTheCurrentItem_WhenItIsNotSavedForAll()
        {
            var editor = new MultipleChoiceTestEditor();
            editor.SetItemCount(2);

            editor.SetCurrentAnswerCount(6);
            editor.GoForward();

            Assert.Equal(4, editor.CurrentAnswerCount);
        }

        [Theory]
        [InlineData(1, 2)]
        [InlineData(9, 8)]
        public void SetCurrentAnswerCount_ShouldKeepTheCountInTheAllowedRange_WhenAnyCountIsTyped(int typed, int expected)
        {
            var editor = new MultipleChoiceTestEditor();

            editor.SetCurrentAnswerCount(typed);

            Assert.Equal(expected, editor.CurrentAnswerCount);
        }

        [Fact]
        public void SetCurrentAnswerCount_ShouldUnmarkAndRecomputeHiddenAnswers_WhenTheCountShrinks()
        {
            var editor = new MultipleChoiceTestEditor();
            editor.SetSubtractsScore(true);
            editor.ToggleCorrect(3);

            editor.SetCurrentAnswerCount(3);
            editor.SetCurrentAnswerCount(4);

            Assert.All(editor.CurrentAnswers, answer => Assert.False(answer.IsCorrect));
            Assert.All(editor.CurrentAnswers, answer => Assert.Equal(0m, answer.Score));
        }

        [Fact]
        public void ApplyCurrentAnswerCountToAllItems_ShouldGiveEveryItemTheSameNumberOfAnswers_WhenSavedForAll()
        {
            var editor = new MultipleChoiceTestEditor();
            editor.SetItemCount(2);
            editor.SetCurrentAnswerCount(3);

            editor.ApplyCurrentAnswerCountToAllItems();
            editor.SetItemCount(3);

            for (var index = 0; index < 3; index++)
            {
                editor.GoTo(index);
                Assert.Equal(3, editor.CurrentAnswerCount);
            }
        }

        [Fact]
        public void Validate_ShouldReturnNothing_WhenEveryItemIsComplete()
        {
            var editor = new MultipleChoiceTestEditor();
            FillCurrentItem(editor, "First");

            Assert.Null(editor.Validate());
        }

        [Fact]
        public void Validate_ShouldPointToTheItem_WhenAStatementIsMissing()
        {
            var editor = new MultipleChoiceTestEditor();
            editor.SetItemCount(2);
            FillCurrentItem(editor, "First");

            var error = editor.Validate();

            Assert.NotNull(error);
            Assert.Equal(1, error.ItemIndex);
            Assert.Equal("Item 2: enter the statement.", error.Message);
        }

        [Fact]
        public void Validate_ShouldNameTheAnswer_WhenAnAnswerIsEmpty()
        {
            var editor = new MultipleChoiceTestEditor();
            FillCurrentItem(editor, "First");
            editor.CurrentAnswers[2].Text = " ";

            Assert.Equal("Item 1: answer c) is empty.", editor.Validate()?.Message);
        }

        [Fact]
        public void Validate_ShouldAskForTheCorrectAnswer_WhenNoAnswerIsMarked()
        {
            var editor = new MultipleChoiceTestEditor();
            editor.CurrentStatement = "First";

            foreach (var answer in editor.CurrentAnswers)
            {
                answer.Text = "value";
            }

            Assert.Equal("Item 1: mark the correct answer.", editor.Validate()?.Message);
        }

        [Fact]
        public void Validate_ShouldRejectTheItem_WhenTheCorrectAnswerHasNoPositiveScore()
        {
            var editor = new MultipleChoiceTestEditor();
            FillCurrentItem(editor, "First");

            editor.SetScore(0, 0m);

            Assert.Equal("Item 1: a correct answer needs a positive score.", editor.Validate()?.Message);
        }

        [Fact]
        public void Build_ShouldReturnOnlyTheVisibleItemsAndAnswers_WhenTheTestIsValid()
        {
            var editor = new MultipleChoiceTestEditor();
            editor.SetItemCount(3);
            editor.GoTo(2);
            editor.CurrentStatement = "Hidden later";
            editor.GoTo(0);
            FillCurrentItem(editor, " First ", 1);
            editor.GoForward();
            editor.SetCurrentAnswerCount(2);
            FillCurrentItem(editor, "Second");
            editor.SetItemCount(2);

            var draft = editor.Build();

            Assert.Equal(2, draft.Items.Count);
            Assert.Equal("First", draft.Items[0].Statement);
            Assert.Equal(4, draft.Items[0].Answers.Count);
            Assert.True(draft.Items[0].Answers[1].IsCorrect);
            Assert.Equal(2, draft.Items[1].Answers.Count);
            Assert.DoesNotContain(draft.Items, item => item.Statement == "Hidden later");
        }

        [Fact]
        public void Build_ShouldThrowInvalidOperationException_WhenTheTestIsIncomplete()
        {
            var editor = new MultipleChoiceTestEditor();

            var exception = Assert.Throws<InvalidOperationException>(() => editor.Build());

            Assert.Equal("Item 1: enter the statement.", exception.Message);
        }
    }
}

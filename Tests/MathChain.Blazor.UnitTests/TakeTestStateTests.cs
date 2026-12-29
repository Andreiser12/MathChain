using MathChain.Blazor.Assessments;
using MathChain.Blazor.DTOs;
using MathChain.Domain.Enums;

namespace MathChain.Blazor.UnitTests
{
    public class TakeTestStateTests
    {
        private static StudentTestDto MultipleChoice(bool severalCorrect)
        {
            return new StudentTestDto
            {
                Type = TestType.MultipleChoice,
                AllowsSeveralCorrectAnswers = severalCorrect,
                MultipleChoiceItems = Enumerable.Range(1, 3).Select(i => new StudentMultipleChoiceItemDto
                {
                    Statement = $"Item {i}",
                    Answers = new List<string> { "a", "b", "c", "d" }
                }).ToList()
            };
        }

        private static StudentTestDto AnswerOnly()
        {
            return new StudentTestDto
            {
                Type = TestType.AnswerOnly,
                AnswerOnlyItems = new List<StudentAnswerOnlyItemDto>
                {
                    new() { Statement = "7 * 8", SavedAnswer = "56", AttemptCount = 2 },
                    new() { Statement = "1 / 2" },
                    new() { Statement = "Capital of France" }
                }
            };
        }

        private static StudentTestDto Classic(int maximumFiles = 10)
        {
            return new StudentTestDto { Type = TestType.Classic, MaximumFiles = maximumFiles };
        }

        [Fact]
        public void Choose_ShouldKeepOnlyTheLastAnswer_WhenTheItemHasASingleCorrectAnswer()
        {
            var state = new TakeTestState(MultipleChoice(severalCorrect: false));

            state.Choose(0, 1);
            state.Choose(0, 3);

            Assert.False(state.IsSelected(0, 1));
            Assert.True(state.IsSelected(0, 3));
            Assert.Equal(new List<int> { 3 }, state.SelectionsToSubmit()[0]);
        }

        [Fact]
        public void Choose_ShouldToggleEachAnswer_WhenTheItemAllowsSeveralCorrectAnswers()
        {
            var state = new TakeTestState(MultipleChoice(severalCorrect: true));

            state.Choose(1, 3);
            state.Choose(1, 0);
            state.Choose(1, 2);
            state.Choose(1, 3);

            Assert.Equal(new List<int> { 0, 2 }, state.SelectionsToSubmit()[1]);
            Assert.Empty(state.SelectionsToSubmit()[0]);
        }

        [Fact]
        public void Clear_ShouldLeaveTheItemUnanswered_WhenTheStudentChangesTheirMind()
        {
            var state = new TakeTestState(MultipleChoice(severalCorrect: false));
            state.Choose(0, 2);
            state.Choose(2, 1);

            state.Clear(0);

            Assert.False(state.IsAnswered(0));
            Assert.Equal(2, state.UnansweredCount);
        }

        [Fact]
        public void HasUnsavedAnswer_ShouldCompareTheTrimmedDraftWithTheSavedAnswer_WhenTheStudentTypes()
        {
            var state = new TakeTestState(AnswerOnly());

            Assert.Equal("56", state.Draft(0));
            Assert.False(state.HasUnsavedAnswer(0));

            state.SetDraft(0, " 56 ");
            state.SetDraft(1, "   ");
            state.SetDraft(2, "Paris");

            Assert.False(state.HasUnsavedAnswer(0));
            Assert.False(state.HasUnsavedAnswer(1));
            Assert.True(state.HasUnsavedAnswer(2));
            Assert.Equal(new[] { 2 }, state.UnsavedItems);
            Assert.Equal(1, state.UnansweredCount);
        }

        [Fact]
        public void ApplySaved_ShouldShowTheSavedAnswer_WhenTheServerConfirmsIt()
        {
            var state = new TakeTestState(AnswerOnly());
            state.SetDraft(1, " 0,5 ");

            state.ApplySaved(1, new StudentAnswerOnlyItemDto { Statement = "1 / 2", SavedAnswer = "0,5", AttemptCount = 1 });

            Assert.Equal("0,5", state.Draft(1));
            Assert.False(state.HasUnsavedAnswer(1));
            Assert.Equal(1, state.Test.AnswerOnlyItems[1].AttemptCount);
        }

        [Fact]
        public void AddFile_ShouldRefuseTheFile_WhenTheLimitIsReachedOrTheFileIsEmpty()
        {
            var state = new TakeTestState(Classic(maximumFiles: 2));

            Assert.Null(state.AddFile(new ChosenTestFile("page1.jpg", "image/jpeg", new byte[] { 1 })));
            Assert.Equal("page2.jpg is empty.", state.AddFile(new ChosenTestFile("page2.jpg", "image/jpeg", Array.Empty<byte>())));
            Assert.Null(state.AddFile(new ChosenTestFile("page2.jpg", "image/jpeg", new byte[] { 2 })));
            Assert.Equal("You can upload at most 2 files.", state.AddFile(new ChosenTestFile("page3.jpg", "image/jpeg", new byte[] { 3 })));
            Assert.Equal(new[] { "page1.jpg", "page2.jpg" }, state.Files.Select(f => f.Name));
        }

        [Fact]
        public void RemoveFile_ShouldFreeASlot_WhenTheStudentRemovesAFile()
        {
            var state = new TakeTestState(Classic(maximumFiles: 1));
            var first = new ChosenTestFile("page1.jpg", "image/jpeg", new byte[] { 1 });
            state.AddFile(first);

            state.RemoveFile(first);

            Assert.Null(state.AddFile(new ChosenTestFile("page2.jpg", "image/jpeg", new byte[] { 2 })));
            Assert.Equal("page2.jpg", Assert.Single(state.Files).Name);
        }

        [Theory]
        [InlineData(0, 0, 5, 7, "00:05:07")]
        [InlineData(0, 2, 3, 4, "02:03:04")]
        [InlineData(1, 2, 0, 0, "1d 02:00:00")]
        public void FormatRemaining_ShouldShowHoursMinutesAndSeconds_WhenTimeIsLeft(int days, int hours, int minutes, int seconds, string expected)
        {
            Assert.Equal(expected, TakeTestState.FormatRemaining(new TimeSpan(days, hours, minutes, seconds)));
        }

        [Fact]
        public void FormatRemaining_ShouldShowZero_WhenTheTimeHasPassed()
        {
            Assert.Equal("00:00:00", TakeTestState.FormatRemaining(TimeSpan.FromSeconds(-30)));
        }
    }
}

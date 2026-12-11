using MathChain.Application.Assessment;
using MathChain.Domain.Entities;

namespace MathChain.Application.UnitTests
{
    public class TestScoringTests
    {
        private static MultipleChoiceTestItem Item(params decimal[] scores)
        {
            return new MultipleChoiceTestItem
            {
                Statement = "Item",
                Answers = scores.Select((score, index) => new MultipleChoiceTestAnswer { Text = $"answer {index}", IsCorrect = score > 0, Score = score }).ToList()
            };
        }

        [Fact]
        public void ItemScore_ShouldAddTheScoresOfTheChosenAnswers_WhenSeveralAnswersAreChosen()
        {
            var item = Item(5m, 5m, -5m, -5m);

            Assert.Equal(5m, TestScoring.ItemScore(item, new[] { 0 }));
            Assert.Equal(10m, TestScoring.ItemScore(item, new[] { 0, 1 }));
            Assert.Equal(0m, TestScoring.ItemScore(item, new[] { 0, 1, 2, 3 }));
        }

        [Fact]
        public void ItemScore_ShouldIgnoreRepeatedAndUnknownAnswers_WhenTheSubmissionIsMalformed()
        {
            var item = Item(-3.33m, 10m, -3.33m, -3.33m);

            Assert.Equal(10m, TestScoring.ItemScore(item, new[] { 1, 1, 7, -1 }));
        }

        [Fact]
        public void ItemScore_ShouldBeZero_WhenNothingIsChosen()
        {
            Assert.Equal(0m, TestScoring.ItemScore(Item(10m, -3.33m), null));
        }

        [Fact]
        public void MaximumScore_ShouldAddOnlyTheCorrectAnswers_WhenItemsHavePenalties()
        {
            var items = new[] { Item(-3.33m, 10m, -3.33m, -3.33m), Item(5m, 5m, -5m, -5m) };

            Assert.Equal(20m, TestScoring.MaximumScore(items));
        }

        [Theory]
        [InlineData("15", "20", 75)]
        [InlineData("2", "3", 67)]
        [InlineData("1", "8", 13)]
        [InlineData("20", "20", 100)]
        public void Grade_ShouldBeProportionalToTheMaximumScore_WhenTheScoreIsPositive(string total, string maximum, int expected)
        {
            var grade = TestScoring.Grade(decimal.Parse(total), decimal.Parse(maximum));

            Assert.Equal(expected, grade);
        }

        [Theory]
        [InlineData("-5", "10", 0)]
        [InlineData("12", "10", 100)]
        public void Grade_ShouldStayBetweenZeroAndOneHundred_WhenTheTotalIsOutsideTheRange(string total, string maximum, int expected)
        {
            Assert.Equal(expected, TestScoring.Grade(decimal.Parse(total), decimal.Parse(maximum)));
        }

        [Fact]
        public void Grade_ShouldBeZero_WhenTheTestHasNoPoints()
        {
            Assert.Equal(0, TestScoring.Grade(5m, 0m));
        }

        [Theory]
        [InlineData("")]
        [InlineData("not json")]
        [InlineData("[[1]]")]
        [InlineData("[null,[2]]")]
        public void ParseSelections_ShouldReturnOneListPerItem_WhenTheContentIsShortOrInvalid(string content)
        {
            var selections = TestScoring.ParseSelections(content, 3);

            Assert.Equal(3, selections.Count);
            Assert.Empty(selections[2]);
        }

        [Fact]
        public void ParseSelections_ShouldReadTheChosenAnswers_WhenTheContentIsValid()
        {
            var selections = TestScoring.ParseSelections("[[1],[0,2]]", 2);

            Assert.Equal(new[] { 1 }, selections[0]);
            Assert.Equal(new[] { 0, 2 }, selections[1]);
        }

        [Fact]
        public void ParseAttempts_ShouldReadTheAttemptsOfEachItem_WhenTheContentIsValid()
        {
            var attempts = TestScoring.ParseAttempts("[[\"54\",\"56\"],[\"0,5\"]]", 3);

            Assert.Equal(new[] { "54", "56" }, attempts[0]);
            Assert.Equal(new[] { "0,5" }, attempts[1]);
            Assert.Empty(attempts[2]);
        }

        [Theory]
        [InlineData("")]
        [InlineData("not json")]
        [InlineData("[[1,2]]")]
        [InlineData("[null,[\"x\",null]]")]
        public void ParseAttempts_ShouldReturnOneListPerItem_WhenTheContentIsShortOrInvalid(string content)
        {
            var attempts = TestScoring.ParseAttempts(content, 2);

            Assert.Equal(2, attempts.Count);
            Assert.Empty(attempts[0]);
            Assert.DoesNotContain(null, attempts[1]);
        }

        [Fact]
        public void ParseItemScores_ShouldReadTheScores_WhenThereIsOneScoreForEveryItem()
        {
            Assert.Equal(new[] { 0.5m, 1m, 0m }, TestScoring.ParseItemScores("[0.5,1,0]", 3));
        }

        [Theory]
        [InlineData(null)]
        [InlineData("")]
        [InlineData("[1,1]")]
        [InlineData("not json")]
        public void ParseItemScores_ShouldReturnNull_WhenTheScoresAreMissingOrDoNotMatchTheItems(string? json)
        {
            Assert.Null(TestScoring.ParseItemScores(json, 3));
        }
    }
}

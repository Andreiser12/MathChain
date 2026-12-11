using MathChain.Application.Assessment;

namespace MathChain.Application.UnitTests
{
    public class AnswerMatcherTests
    {
        [Theory]
        [InlineData("56", "56")]
        [InlineData(" 5 6 ", "56")]
        [InlineData("PARIS", "Paris")]
        [InlineData("2.0", "2")]
        [InlineData("2,5", "2.5")]
        [InlineData(".5", "0.5")]
        [InlineData("+3", "3")]
        [InlineData("−4", "-4")]
        [InlineData("x^2 + 1", "X^2+1")]
        public void IsCorrect_ShouldAcceptTheAnswer_WhenItDiffersOnlyInSpacesCaseOrNumberFormat(string answer, string correctAnswer)
        {
            Assert.True(AnswerMatcher.IsCorrect(answer, correctAnswer));
        }

        [Theory]
        [InlineData("55", "56")]
        [InlineData("x2", "x²")]
        [InlineData("1,000.5", "1000.5")]
        [InlineData("2.0.1", "2.01")]
        [InlineData("", "56")]
        [InlineData("   ", "56")]
        [InlineData(null, "56")]
        [InlineData("56", "")]
        public void IsCorrect_ShouldRejectTheAnswer_WhenItIsDifferentOrEmpty(string? answer, string correctAnswer)
        {
            Assert.False(AnswerMatcher.IsCorrect(answer, correctAnswer));
        }
    }
}

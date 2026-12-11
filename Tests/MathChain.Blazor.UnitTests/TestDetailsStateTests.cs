using MathChain.Blazor.Assessments;

namespace MathChain.Blazor.UnitTests
{
    public class TestDetailsStateTests
    {
        [Theory]
        [InlineData(10, 7, 10, 10)]
        [InlineData(10, 0, 10, 5)]
        [InlineData(10, 55, 11, 0)]
        public void StartingSoon_ShouldOpenAtTheNextFiveMinutesAndCloseAnHourLater_WhenTheTeacherStartsATest(int hour, int minute, int openHour, int openMinute)
        {
            var state = TestDetailsState.StartingSoon(new DateTime(2026, 12, 12, hour, minute, 30));

            Assert.Equal(new DateTime(2026, 12, 12, openHour, openMinute, 0), state.OpensAt);
            Assert.Equal(state.OpensAt.AddHours(1), state.ClosesAt);
            Assert.Equal(string.Empty, state.Title);
        }

        [Fact]
        public void StartingSoon_ShouldMoveToTheNextDay_WhenItIsJustBeforeMidnight()
        {
            var state = TestDetailsState.StartingSoon(new DateTime(2026, 12, 31, 23, 58, 0));

            Assert.Equal(new DateTime(2027, 1, 1, 0, 0, 0), state.OpensAt);
        }
    }
}

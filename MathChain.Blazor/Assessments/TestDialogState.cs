namespace MathChain.Blazor.Assessments
{
    public sealed class TestDialogBack
    {
        public static readonly TestDialogBack Instance = new();

        private TestDialogBack()
        {
        }
    }

    public sealed class ClassicTestState
    {
        public string? FileName { get; set; }
        public string? ContentType { get; set; }
        public byte[]? Content { get; set; }

        public bool HasFile => FileName is not null && Content is not null;
    }

    public sealed class TestDetailsState
    {
        public string Title { get; set; } = string.Empty;
        public DateTime OpensAt { get; set; }
        public DateTime ClosesAt { get; set; }

        public static TestDetailsState StartingSoon(DateTime localNow)
        {
            var minutes = (localNow.Minute / 5 + 1) * 5;
            var opensAt = new DateTime(localNow.Year, localNow.Month, localNow.Day, localNow.Hour, 0, 0, localNow.Kind).AddMinutes(minutes);

            return new TestDetailsState { OpensAt = opensAt, ClosesAt = opensAt.AddHours(1) };
        }
    }
}

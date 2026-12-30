using MathChain.Blazor.DTOs;
using MathChain.Blazor.Services;
using MathChain.Domain.Enums;

namespace MathChain.Blazor.Layout
{
    // Cover of a class card: squared notebook paper in a colour picked from the class id, so a class keeps its colour.
    public static class ClassCovers
    {
        private static readonly string[] Colours =
        {
            "#3F6FE0", "#17A389", "#7357E0", "#D9A23A", "#D45F7E", "#2B95D6", "#4F9D58", "#8A5CC9"
        };

        public static string Colour(Guid id)
        {
            uint hash = 2166136261;
            foreach (var b in id.ToByteArray())
            {
                hash ^= b;
                hash *= 16777619;
            }

            return Colours[hash % (uint)Colours.Length];
        }
    }

    public enum ClassWorkKind
    {
        Test,
        Homework
    }

    // One test or homework of a class, as the signed-in student sees it.
    public sealed class ClassWorkItem
    {
        public Guid Id { get; init; }
        public ClassRoomDto ClassRoom { get; init; } = new();
        public ClassWorkKind Kind { get; init; }
        public string Title { get; init; } = string.Empty;
        public string Detail { get; init; } = string.Empty;
        public DateTime? OpensAt { get; init; }
        public DateTime? DueAt { get; init; }
        public StudentTestStatus? TestStatus { get; init; }
        public bool Submitted { get; init; }
        public bool Late { get; init; }
        public DateTime? SubmittedAt { get; init; }
        public double? Grade { get; init; }
        public DateTime? GradedAt { get; init; }

        public bool IsGraded => Grade.HasValue;

        // Still to do: an open or overdue test, or homework that has not been turned in.
        public bool IsToDo => Kind == ClassWorkKind.Test
            ? TestStatus is StudentTestStatus.Open or StudentTestStatus.Overdue
            : !Submitted && (OpensAt == null || OpensAt <= DateTime.UtcNow);

        public bool IsUpcoming => Kind == ClassWorkKind.Test && TestStatus == StudentTestStatus.NotOpen;
    }

    // Tests and homework of the student's classes, read from the endpoints the class tabs already use.
    public static class ClassFeed
    {
        public static async Task<List<ClassWorkItem>> LoadAsync(ApiService api, ClassRoomDto classRoom, string wallet)
        {
            var items = new List<ClassWorkItem>();

            var tests = await api.GetMyTestsAsync(classRoom.Id);
            foreach (var t in tests.Data ?? new List<StudentTestSummaryDto>())
            {
                items.Add(new ClassWorkItem
                {
                    Id = t.Id,
                    ClassRoom = classRoom,
                    Kind = ClassWorkKind.Test,
                    Title = t.Title,
                    Detail = $"Test, {TypeName(t.Type)}",
                    OpensAt = ServerUtc(t.OpensAt),
                    DueAt = ServerUtc(t.ClosesAt),
                    TestStatus = t.Status,
                    Submitted = t.SubmittedAt.HasValue,
                    Late = t.IsLate,
                    SubmittedAt = t.SubmittedAt,
                    Grade = t.Status == StudentTestStatus.Graded ? t.Grade : null,
                    GradedAt = t.Status == StudentTestStatus.Graded ? t.SubmittedAt : null
                });
            }

            var homework = await api.GetAssignmentAsync(classRoom.Id);
            var mine = await Task.WhenAll(homework.Select(async hw =>
            {
                if (hw.SubmissionCount == 0 || string.IsNullOrWhiteSpace(wallet))
                {
                    return (hw, (SubmissionItemDto?)null);
                }

                var list = await api.GetAssignmentSubmissionsAsync(hw.Id);
                return (hw, list.FirstOrDefault(s => s.StudentWallet.Equals(wallet, StringComparison.OrdinalIgnoreCase)));
            }));

            foreach (var (hw, sub) in mine)
            {
                items.Add(new ClassWorkItem
                {
                    Id = hw.Id,
                    ClassRoom = classRoom,
                    Kind = ClassWorkKind.Homework,
                    Title = hw.Title,
                    Detail = "Homework",
                    OpensAt = HomeworkUtc(hw.StartTime),
                    DueAt = hw.DueTime is { } due ? HomeworkUtc(due) : null,
                    Submitted = sub != null,
                    Late = sub != null && TurnedInLate(hw, sub),
                    SubmittedAt = sub != null ? ServerUtc(sub.SubmittedAt) : null,
                    Grade = sub?.Score,
                    GradedAt = sub?.Score != null ? sub.SubmittedAt : null
                });
            }

            return items;
        }

        // Homework times are typed by the teacher as local wall-clock time and stored without a time zone.
        public static DateTime HomeworkUtc(DateTime value) => value.Kind switch
        {
            DateTimeKind.Utc => value,
            _ => DateTime.SpecifyKind(value, DateTimeKind.Local).ToUniversalTime()
        };

        // Server timestamps (SubmittedAt, test times) are UTC, even when they arrive without a time zone.
        public static DateTime ServerUtc(DateTime value) => value.Kind switch
        {
            DateTimeKind.Local => value.ToUniversalTime(),
            _ => DateTime.SpecifyKind(value, DateTimeKind.Utc)
        };

        public static bool TurnedInLate(AssignmentItemDto hw, SubmissionItemDto sub) =>
            hw.DueTime is { } due && ServerUtc(sub.SubmittedAt) > HomeworkUtc(due);

        public static string TypeName(TestType type) => type switch
        {
            TestType.MultipleChoice => "multiple-choice",
            TestType.Classic => "classic",
            _ => "answer-only"
        };

        // "Jan 8, 18:00" in the browser's time zone.
        public static string When(DateTime value) => value.ToLocalTime().ToString("MMM d, HH:mm", System.Globalization.CultureInfo.InvariantCulture);

        public static string Day(DateTime value) => value.ToLocalTime().ToString("MMM d", System.Globalization.CultureInfo.InvariantCulture);

        public static string Period(ClassRoomDto c)
        {
            if (c.StartDate is not { } start || c.EndDate is not { } end)
            {
                return string.Empty;
            }

            var culture = System.Globalization.CultureInfo.InvariantCulture;
            return start.Year == end.Year
                ? $"{start.ToString("MMM d", culture)} to {end.ToString("MMM d, yyyy", culture)}"
                : $"{start.ToString("MMM d, yyyy", culture)} to {end.ToString("MMM d, yyyy", culture)}";
        }

        public static string ShortWallet(string? wallet) =>
            string.IsNullOrEmpty(wallet) || wallet.Length <= 12 ? wallet ?? string.Empty : $"{wallet[..6]}…{wallet[^4..]}";
    }
}

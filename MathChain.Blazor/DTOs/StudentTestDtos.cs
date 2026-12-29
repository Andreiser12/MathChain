using MathChain.Domain.Enums;

namespace MathChain.Blazor.DTOs
{
    public enum StudentTestStatus
    {
        NotOpen,
        Open,
        Overdue,
        Submitted,
        Graded
    }

    public class StudentTestSummaryDto
    {
        public Guid Id { get; set; }
        public Guid ClassRoomId { get; set; }
        public string Title { get; set; } = string.Empty;
        public TestType Type { get; set; }
        public DateTime OpensAt { get; set; }
        public DateTime ClosesAt { get; set; }
        public StudentTestStatus Status { get; set; }
        public DateTime? SubmittedAt { get; set; }
        public bool IsLate { get; set; }
        public int? Grade { get; set; }
    }

    public class StudentTestDto
    {
        public Guid Id { get; set; }
        public Guid ClassRoomId { get; set; }
        public string Title { get; set; } = string.Empty;
        public TestType Type { get; set; }
        public DateTime OpensAt { get; set; }
        public DateTime ClosesAt { get; set; }
        public DateTime Now { get; set; }
        public StudentTestStatus Status { get; set; }
        public bool AllowsSeveralCorrectAnswers { get; set; }
        public bool SubtractsScore { get; set; }
        public int MaximumAttempts { get; set; }
        public int MaximumAnswerLength { get; set; }
        public int MaximumFiles { get; set; }
        public List<StudentMultipleChoiceItemDto> MultipleChoiceItems { get; set; } = new();
        public List<StudentAnswerOnlyItemDto> AnswerOnlyItems { get; set; } = new();
        public string? SubjectFileName { get; set; }
        public string? SubjectIpfsHash { get; set; }
        public DateTime? SubmittedAt { get; set; }
        public bool IsLate { get; set; }
        public int? Grade { get; set; }
    }

    public class StudentMultipleChoiceItemDto
    {
        public string Statement { get; set; } = string.Empty;
        public List<string> Answers { get; set; } = new();
    }

    public class StudentAnswerOnlyItemDto
    {
        public string Statement { get; set; } = string.Empty;
        public string? SavedAnswer { get; set; }
        public int AttemptCount { get; set; }
    }

    public class SaveTestAnswerRequestDto
    {
        public int ItemIndex { get; set; }
        public string Answer { get; set; } = string.Empty;
    }

    public class SubmitTestRequestDto
    {
        public List<List<int>>? Selections { get; set; }
        public List<SubmittedFileDto>? Files { get; set; }
    }
}

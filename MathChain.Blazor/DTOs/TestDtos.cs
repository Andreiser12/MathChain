using MathChain.Domain.Entities;
using MathChain.Domain.Enums;

namespace MathChain.Blazor.DTOs
{
    public class CreateTestRequestDto
    {
        public string Title { get; set; } = string.Empty;
        public TestType Type { get; set; }
        public DateTime OpensAt { get; set; }
        public DateTime ClosesAt { get; set; }
        public bool AllowsSeveralCorrectAnswers { get; set; }
        public bool SubtractsScore { get; set; }
        public List<MultipleChoiceTestItem> MultipleChoiceItems { get; set; } = new();
        public List<AnswerOnlyTestItem> AnswerOnlyItems { get; set; } = new();
        public string? SubjectFileName { get; set; }
        public string? SubjectIpfsHash { get; set; }
    }

    public class TestSummaryDto
    {
        public Guid Id { get; set; }
        public Guid ClassRoomId { get; set; }
        public string Title { get; set; } = string.Empty;
        public TestType Type { get; set; }
        public DateTime OpensAt { get; set; }
        public DateTime ClosesAt { get; set; }
        public int SubmissionCount { get; set; }
        public int StudentCount { get; set; }
    }

    public class TestSubmissionsDto
    {
        public Guid TestId { get; set; }
        public Guid ClassRoomId { get; set; }
        public string Title { get; set; } = string.Empty;
        public TestType Type { get; set; }
        public DateTime ClosesAt { get; set; }
        public int SubmissionCount { get; set; }
        public int StudentCount { get; set; }
        public List<TestSubmissionDto> Submissions { get; set; } = new();
    }

    public class TestSubmissionDto
    {
        public Guid Id { get; set; }
        public string StudentWallet { get; set; } = string.Empty;
        public string StudentName { get; set; } = string.Empty;
        public DateTime SubmittedAt { get; set; }
        public bool IsLate { get; set; }
        public bool IsGraded { get; set; }
        public double? Grade { get; set; }
    }

    public class MultipleChoiceReviewDto
    {
        public Guid SubmissionId { get; set; }
        public Guid TestId { get; set; }
        public string StudentName { get; set; } = string.Empty;
        public List<MultipleChoiceReviewItemDto> Items { get; set; } = new();
        public decimal TotalScore { get; set; }
        public decimal MaximumScore { get; set; }
        public int Grade { get; set; }
        public bool IsGraded { get; set; }
    }

    public class MultipleChoiceReviewItemDto
    {
        public string Statement { get; set; } = string.Empty;
        public decimal ItemScore { get; set; }
        public List<MultipleChoiceReviewAnswerDto> Answers { get; set; } = new();
    }

    public class MultipleChoiceReviewAnswerDto
    {
        public string Text { get; set; } = string.Empty;
        public bool IsCorrect { get; set; }
        public decimal Score { get; set; }
        public bool IsSelected { get; set; }
    }

    public class AnswerOnlyReviewDto
    {
        public Guid SubmissionId { get; set; }
        public Guid TestId { get; set; }
        public string StudentName { get; set; } = string.Empty;
        public List<AnswerOnlyReviewItemDto> Items { get; set; } = new();
        public decimal TotalScore { get; set; }
        public decimal MaximumScore { get; set; }
        public int Grade { get; set; }
        public bool IsGraded { get; set; }
    }

    public class AnswerOnlyReviewItemDto
    {
        public string Statement { get; set; } = string.Empty;
        public string? StudentAnswer { get; set; }
        public bool IsCorrect { get; set; }
        public List<string> Attempts { get; set; } = new();
        public decimal AutomaticScore { get; set; }
        public decimal ItemScore { get; set; }
    }

    public class GradeAnswerOnlyRequestDto
    {
        public List<decimal> ItemScores { get; set; } = new();
    }

    public class ClassicReviewDto
    {
        public Guid SubmissionId { get; set; }
        public Guid TestId { get; set; }
        public string StudentName { get; set; } = string.Empty;
        public List<SubmittedFileDto> Files { get; set; } = new();
        public int? Grade { get; set; }
        public bool IsGraded { get; set; }
    }

    public class SubmittedFileDto
    {
        public string FileName { get; set; } = string.Empty;
        public string IpfsHash { get; set; } = string.Empty;
    }

    public class GradeClassicRequestDto
    {
        public int Grade { get; set; }
    }
}

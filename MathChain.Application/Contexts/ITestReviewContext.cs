using MathChain.Application.DTOs;

namespace MathChain.Application.Contexts
{
    public interface ITestReviewContext
    {
        Task<TestSubmissionsDto> GetSubmissionsAsync(Guid testId);
        Task<MultipleChoiceReviewDto> GetMultipleChoiceReviewAsync(Guid submissionId);
        Task<MultipleChoiceReviewDto> GradeMultipleChoiceSubmissionAsync(Guid submissionId);
        Task<AnswerOnlyReviewDto> GetAnswerOnlyReviewAsync(Guid submissionId);
        Task<AnswerOnlyReviewDto> GradeAnswerOnlySubmissionAsync(Guid submissionId, GradeAnswerOnlyRequest request);
        Task<ClassicReviewDto> GetClassicReviewAsync(Guid submissionId);
        Task<ClassicReviewDto> GradeClassicSubmissionAsync(Guid submissionId, GradeClassicRequest request);
    }
}

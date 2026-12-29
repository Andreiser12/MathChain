using MathChain.Application.DTOs;

namespace MathChain.Application.Contexts
{
    public interface IStudentTestContext
    {
        Task<List<StudentTestSummaryDto>> GetMyTestsAsync(Guid classRoomId);
        Task<StudentTestDto> GetTestAsync(Guid testId);
        Task<StudentAnswerOnlyItemDto> SaveAnswerAsync(Guid testId, SaveTestAnswerRequest request);
        Task<StudentTestDto> SubmitAsync(Guid testId, SubmitTestRequest request);
    }
}

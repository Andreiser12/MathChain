using MathChain.Application.DTOs;

namespace MathChain.Application.Contexts
{
    public interface IClassTestContext
    {
        Task<List<TestSummaryDto>> GetTestsAsync(Guid classRoomId);
        Task<TestSummaryDto> CreateTestAsync(Guid classRoomId, CreateTestRequest request);
        Task DeleteTestAsync(Guid testId);
    }
}

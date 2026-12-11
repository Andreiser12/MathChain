using MathChain.Domain.Entities;

namespace MathChain.Domain.Gateways
{
    public interface ITestGateway
    {
        Task<List<Test>> GetByClassRoomIdAsync(Guid classRoomId);
        Task<Test?> GetByIdAsync(Guid id);
        Task<Test> CreateAsync(Test test);
        Task DeleteAsync(Guid id);
    }
}

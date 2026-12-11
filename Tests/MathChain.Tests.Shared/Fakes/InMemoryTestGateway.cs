using MathChain.Domain.Entities;
using MathChain.Domain.Gateways;

namespace MathChain.Tests.Shared.Fakes
{
    public class InMemoryTestGateway : ITestGateway
    {
        public List<Test> Tests { get; } = new();

        public Task<List<Test>> GetByClassRoomIdAsync(Guid classRoomId)
        {
            return Task.FromResult(Tests
                .Where(t => t.ClassRoomId == classRoomId)
                .OrderByDescending(t => t.OpensAt)
                .Select(t => EntityCopy.Detached(t)!)
                .ToList());
        }

        public Task<Test?> GetByIdAsync(Guid id)
        {
            return Task.FromResult(EntityCopy.Detached(Tests.FirstOrDefault(t => t.Id == id)));
        }

        public Task<Test> CreateAsync(Test test)
        {
            Tests.Add(test);
            return Task.FromResult(test);
        }

        public Task DeleteAsync(Guid id)
        {
            Tests.RemoveAll(t => t.Id == id);
            return Task.CompletedTask;
        }
    }
}

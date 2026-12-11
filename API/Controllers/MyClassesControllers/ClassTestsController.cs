using MathChain.Application.Contexts;
using MathChain.Application.DTOs;
using Microsoft.AspNetCore.Mvc;

namespace MathChain.API.Controllers.MyClassesControllers
{
    [ApiController]
    [Route("api/classroom")]
    public class ClassTestsController : ApiControllerBase
    {
        private readonly IClassTestContext _classTestContext;

        public ClassTestsController(IClassTestContext classTestContext)
        {
            _classTestContext = classTestContext;
        }

        [HttpGet("{classRoomId:guid}/tests")]
        public async Task<IActionResult> GetTests(Guid classRoomId)
        {
            return Success(await _classTestContext.GetTestsAsync(classRoomId));
        }

        [HttpPost("{classRoomId:guid}/tests")]
        public async Task<IActionResult> CreateTest(Guid classRoomId, [FromBody] CreateTestRequest request)
        {
            var test = await _classTestContext.CreateTestAsync(classRoomId, request);

            return Success(test, "Test created successfully.", StatusCodes.Status201Created);
        }

        [HttpDelete("tests/{testId:guid}")]
        public async Task<IActionResult> DeleteTest(Guid testId)
        {
            await _classTestContext.DeleteTestAsync(testId);

            return SuccessMessage("Test deleted successfully.");
        }
    }
}

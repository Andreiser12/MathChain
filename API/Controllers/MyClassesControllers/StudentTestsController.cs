using MathChain.Application.Contexts;
using MathChain.Application.DTOs;
using Microsoft.AspNetCore.Mvc;

namespace MathChain.API.Controllers.MyClassesControllers
{
    [ApiController]
    [Route("api/classroom")]
    public class StudentTestsController : ApiControllerBase
    {
        private readonly IStudentTestContext _studentTestContext;

        public StudentTestsController(IStudentTestContext studentTestContext)
        {
            _studentTestContext = studentTestContext;
        }

        [HttpGet("{classRoomId:guid}/tests/mine")]
        public async Task<IActionResult> GetMyTests(Guid classRoomId)
        {
            return Success(await _studentTestContext.GetMyTestsAsync(classRoomId));
        }

        [HttpGet("tests/{testId:guid}/take")]
        public async Task<IActionResult> GetTest(Guid testId)
        {
            return Success(await _studentTestContext.GetTestAsync(testId));
        }

        [HttpPost("tests/{testId:guid}/answers")]
        public async Task<IActionResult> SaveAnswer(Guid testId, [FromBody] SaveTestAnswerRequest request)
        {
            return Success(await _studentTestContext.SaveAnswerAsync(testId, request), "Answer saved.");
        }

        [HttpPost("tests/{testId:guid}/submit")]
        public async Task<IActionResult> Submit(Guid testId, [FromBody] SubmitTestRequest request)
        {
            return Success(await _studentTestContext.SubmitAsync(testId, request), "Test submitted successfully.");
        }
    }
}

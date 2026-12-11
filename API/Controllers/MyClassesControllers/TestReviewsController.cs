using MathChain.Application.Contexts;
using MathChain.Application.DTOs;
using Microsoft.AspNetCore.Mvc;

namespace MathChain.API.Controllers.MyClassesControllers
{
    [ApiController]
    [Route("api/classroom/tests")]
    public class TestReviewsController : ApiControllerBase
    {
        private const string Graded = "Test graded successfully.";

        private readonly ITestReviewContext _testReviewContext;

        public TestReviewsController(ITestReviewContext testReviewContext)
        {
            _testReviewContext = testReviewContext;
        }

        [HttpGet("{testId:guid}/submissions")]
        public async Task<IActionResult> GetSubmissions(Guid testId)
        {
            return Success(await _testReviewContext.GetSubmissionsAsync(testId));
        }

        [HttpGet("submissions/{submissionId:guid}/multiple-choice")]
        public async Task<IActionResult> GetMultipleChoiceReview(Guid submissionId)
        {
            return Success(await _testReviewContext.GetMultipleChoiceReviewAsync(submissionId));
        }

        [HttpPost("submissions/{submissionId:guid}/multiple-choice/grade")]
        public async Task<IActionResult> GradeMultipleChoice(Guid submissionId)
        {
            return Success(await _testReviewContext.GradeMultipleChoiceSubmissionAsync(submissionId), Graded);
        }

        [HttpGet("submissions/{submissionId:guid}/answer-only")]
        public async Task<IActionResult> GetAnswerOnlyReview(Guid submissionId)
        {
            return Success(await _testReviewContext.GetAnswerOnlyReviewAsync(submissionId));
        }

        [HttpPost("submissions/{submissionId:guid}/answer-only/grade")]
        public async Task<IActionResult> GradeAnswerOnly(Guid submissionId, [FromBody] GradeAnswerOnlyRequest request)
        {
            return Success(await _testReviewContext.GradeAnswerOnlySubmissionAsync(submissionId, request), Graded);
        }

        [HttpGet("submissions/{submissionId:guid}/classic")]
        public async Task<IActionResult> GetClassicReview(Guid submissionId)
        {
            return Success(await _testReviewContext.GetClassicReviewAsync(submissionId));
        }

        [HttpPost("submissions/{submissionId:guid}/classic/grade")]
        public async Task<IActionResult> GradeClassic(Guid submissionId, [FromBody] GradeClassicRequest request)
        {
            return Success(await _testReviewContext.GradeClassicSubmissionAsync(submissionId, request), Graded);
        }
    }
}

using System.Net.Http.Json;
using MathChain.Blazor.DTOs;

namespace MathChain.Blazor.Services
{
    public partial class ApiService
    {
        public Task<ApiResult<List<TestSummaryDto>>> GetTestsAsync(Guid classRoomId)
        {
            return SendForResultAsync<List<TestSummaryDto>>(() =>
                _httpClient.GetAsync($"{_baseUrl}/classroom/{classRoomId}/tests"));
        }

        public Task<ApiResult<TestSummaryDto>> CreateTestAsync(Guid classRoomId, CreateTestRequestDto request)
        {
            return SendForResultAsync<TestSummaryDto>(() =>
                _httpClient.PostAsJsonAsync($"{_baseUrl}/classroom/{classRoomId}/tests", request, _jsonOptions));
        }

        public Task<ApiResult<object>> DeleteTestAsync(Guid testId)
        {
            return SendForResultAsync<object>(() =>
                _httpClient.DeleteAsync($"{_baseUrl}/classroom/tests/{testId}"));
        }

        public Task<ApiResult<TestSubmissionsDto>> GetTestSubmissionsAsync(Guid testId)
        {
            return SendForResultAsync<TestSubmissionsDto>(() =>
                _httpClient.GetAsync($"{_baseUrl}/classroom/tests/{testId}/submissions"));
        }

        public Task<ApiResult<MultipleChoiceReviewDto>> GetMultipleChoiceReviewAsync(Guid submissionId)
        {
            return SendForResultAsync<MultipleChoiceReviewDto>(() =>
                _httpClient.GetAsync($"{_baseUrl}/classroom/tests/submissions/{submissionId}/multiple-choice"));
        }

        public Task<ApiResult<MultipleChoiceReviewDto>> GradeMultipleChoiceSubmissionAsync(Guid submissionId)
        {
            return SendForResultAsync<MultipleChoiceReviewDto>(() =>
                _httpClient.PostAsync($"{_baseUrl}/classroom/tests/submissions/{submissionId}/multiple-choice/grade", null));
        }

        public Task<ApiResult<AnswerOnlyReviewDto>> GetAnswerOnlyReviewAsync(Guid submissionId)
        {
            return SendForResultAsync<AnswerOnlyReviewDto>(() =>
                _httpClient.GetAsync($"{_baseUrl}/classroom/tests/submissions/{submissionId}/answer-only"));
        }

        public Task<ApiResult<AnswerOnlyReviewDto>> GradeAnswerOnlySubmissionAsync(Guid submissionId, GradeAnswerOnlyRequestDto request)
        {
            return SendForResultAsync<AnswerOnlyReviewDto>(() =>
                _httpClient.PostAsJsonAsync($"{_baseUrl}/classroom/tests/submissions/{submissionId}/answer-only/grade", request, _jsonOptions));
        }

        public Task<ApiResult<ClassicReviewDto>> GetClassicReviewAsync(Guid submissionId)
        {
            return SendForResultAsync<ClassicReviewDto>(() =>
                _httpClient.GetAsync($"{_baseUrl}/classroom/tests/submissions/{submissionId}/classic"));
        }

        public Task<ApiResult<List<StudentTestSummaryDto>>> GetMyTestsAsync(Guid classRoomId)
        {
            return SendForResultAsync<List<StudentTestSummaryDto>>(() =>
                _httpClient.GetAsync($"{_baseUrl}/classroom/{classRoomId}/tests/mine"));
        }

        public Task<ApiResult<StudentTestDto>> GetTestToTakeAsync(Guid testId)
        {
            return SendForResultAsync<StudentTestDto>(() =>
                _httpClient.GetAsync($"{_baseUrl}/classroom/tests/{testId}/take"));
        }

        public Task<ApiResult<StudentAnswerOnlyItemDto>> SaveTestAnswerAsync(Guid testId, SaveTestAnswerRequestDto request)
        {
            return SendForResultAsync<StudentAnswerOnlyItemDto>(() =>
                _httpClient.PostAsJsonAsync($"{_baseUrl}/classroom/tests/{testId}/answers", request, _jsonOptions));
        }

        public Task<ApiResult<StudentTestDto>> SubmitTestAsync(Guid testId, SubmitTestRequestDto request)
        {
            return SendForResultAsync<StudentTestDto>(() =>
                _httpClient.PostAsJsonAsync($"{_baseUrl}/classroom/tests/{testId}/submit", request, _jsonOptions));
        }

        public Task<ApiResult<ClassicReviewDto>> GradeClassicSubmissionAsync(Guid submissionId, GradeClassicRequestDto request)
        {
            return SendForResultAsync<ClassicReviewDto>(() =>
                _httpClient.PostAsJsonAsync($"{_baseUrl}/classroom/tests/submissions/{submissionId}/classic/grade", request, _jsonOptions));
        }
    }
}

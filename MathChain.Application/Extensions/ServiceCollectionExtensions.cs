using MathChain.Application.Contexts;
using MathChain.Application.Curriculum;
using MathChain.Application.Practice;
using Microsoft.Extensions.DependencyInjection;

namespace MathChain.Application.Extensions
{
    public static class ServiceCollectionExtensions
    {
        public static IServiceCollection AddApplicationLayer(this IServiceCollection services)
        {
            services.AddScoped<AccessGuard>();
            services.AddScoped<ChapterUnlockService>();
            services.AddScoped<ICurriculumContext, CurriculumContext>();
            services.AddScoped<IUserContext, UserContext>();
            services.AddScoped<IClassRoomContext, ClassRoomContext>();
            services.AddScoped<IClassContentContext, ClassContentContext>();
            services.AddScoped<IAssignmentContext, AssignmentContext>();
            services.AddScoped<IClassTestContext, ClassTestContext>();
            services.AddScoped<ITestReviewContext, TestReviewContext>();
            services.AddScoped<IStudentTestContext, StudentTestContext>();
            services.AddScoped<IDashboardContext, DashboardContext>();
            services.AddScoped<IGradebookContext, GradebookContext>();
            services.AddScoped<IClassStatisticsContext, ClassStatisticsContext>();
            services.AddScoped<IAuthenticationContext, AuthenticationContext>();
            services.AddScoped<ICertificateContext, CertificateContext>();
            services.AddScoped<IPracticeContext, PracticeContext>();
            services.AddScoped<ISolutionContext, SolutionContext>();
            services.AddScoped<ICurriculumPublicationContext, CurriculumPublicationContext>();
            services.AddSingleton(new SolutionPaymentOptions());
            services.AddSingleton<PracticeRandom>();

            return services;
        }
    }
}

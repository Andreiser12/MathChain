using System.Net.Http.Headers;
using MathChain.API.Controllers;
using MathChain.Domain.Entities;
using MathChain.Domain.Enums;
using MathChain.Domain.Gateways;
using MathChain.Domain.Interfaces;
using MathChain.Tests.Shared.Fakes;
using Microsoft.AspNetCore.Hosting;
using Microsoft.AspNetCore.Mvc.Testing;
using Microsoft.AspNetCore.TestHost;
using Microsoft.Extensions.DependencyInjection;
using Microsoft.IdentityModel.Protocols;
using Microsoft.IdentityModel.Protocols.OpenIdConnect;

namespace MathChain.API.IntegrationTests
{
    public class ApiFactory : WebApplicationFactory<UserController>
    {
        public InMemoryUserGateway Users { get; } = new();
        public InMemoryClassRoomGateway ClassRooms { get; } = new();
        public InMemoryExternalLoginGateway ExternalLogins { get; }
        public GoogleTokenFactory Google { get; } = new();
        public InMemoryCertificateGateway Certificates { get; } = new();
        public FakeCertificateRegistry CertificateRegistry { get; } = new();
        public InMemoryCurriculumGateway Curriculum { get; } = new();
        public InMemoryPracticeExerciseGateway Practice { get; } = new();
        public InMemorySolutionPurchaseGateway SolutionPurchases { get; } = new();
        public FakeSolutionPaymentRegistry SolutionRegistry { get; } = new();
        public InMemoryContentBlockGateway ContentBlocks { get; } = new();
        public FakeCurriculumRegistry CurriculumRegistry { get; } = new();
        public FakeChainIndexGateway ChainIndex { get; } = new();
        public InMemoryTestGateway Tests { get; } = new();
        public InMemorySubmissionGateway Submissions { get; }
        public InMemoryGradeGateway Grades { get; } = new();
        public InMemorySubmissionFileGateway SubmissionFiles { get; } = new();
        public InMemoryTestAnswerAttemptGateway AnswerAttempts { get; } = new();

        public ApiFactory()
        {
            Environment.SetEnvironmentVariable("ConnectionStrings__MathchainDB", "Host=localhost;Database=tests;Username=tests;Password=tests");
            Environment.SetEnvironmentVariable("Jwt__Key", "integration-tests-key-with-at-least-32-bytes");
            Environment.SetEnvironmentVariable("Google__ClientId", GoogleTokenFactory.ClientId);
            Environment.SetEnvironmentVariable("Custody__MasterSecret", "integration-tests-master-secret-with-32-bytes");
            Environment.SetEnvironmentVariable("Indexer__Enabled", "false");
            ExternalLogins = new InMemoryExternalLoginGateway(Users);
            Submissions = new InMemorySubmissionGateway(SubmissionFiles);
        }

        public HttpClient CreateClientAs(string walletAddress, UserRole role)
        {
            var token = Services.GetRequiredService<IAccessTokenService>()
                .CreateToken(new User { WalletAddress = walletAddress, Role = role });

            var client = CreateClient();
            client.DefaultRequestHeaders.Authorization = new AuthenticationHeaderValue("Bearer", token.Value);
            return client;
        }

        protected override void ConfigureWebHost(IWebHostBuilder builder)
        {
            builder.ConfigureTestServices(services =>
            {
                services.AddSingleton<IUserGateway>(Users);
                services.AddSingleton<IClassRoomGateway>(ClassRooms);
                services.AddSingleton<IExternalLoginGateway>(ExternalLogins);
                services.AddSingleton<ICertificateGateway>(Certificates);
                services.AddSingleton<ICertificateRegistry>(CertificateRegistry);
                services.AddSingleton<ICurriculumGateway>(Curriculum);
                services.AddSingleton<IPracticeExerciseGateway>(Practice);
                services.AddSingleton<ISolutionPurchaseGateway>(SolutionPurchases);
                services.AddSingleton<ISolutionPaymentRegistry>(SolutionRegistry);
                services.AddSingleton<IContentBlockGateway>(ContentBlocks);
                services.AddSingleton<ICurriculumRegistry>(CurriculumRegistry);
                services.AddSingleton<IChainIndexGateway>(ChainIndex);
                services.AddSingleton<ITestGateway>(Tests);
                services.AddSingleton<ISubmissionGateway>(Submissions);
                services.AddSingleton<IGradeGateway>(Grades);
                services.AddSingleton<ISubmissionFileGateway>(SubmissionFiles);
                services.AddSingleton<ITestAnswerAttemptGateway>(AnswerAttempts);
                services.AddSingleton<IConfigurationManager<OpenIdConnectConfiguration>>(
                    new StaticConfigurationManager<OpenIdConnectConfiguration>(Google.CreateConfiguration()));
            });
        }
    }
}

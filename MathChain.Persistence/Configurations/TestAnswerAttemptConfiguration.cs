using MathChain.Domain.Entities;
using Microsoft.EntityFrameworkCore;
using Microsoft.EntityFrameworkCore.Metadata.Builders;

namespace MathChain.Persistence.Configurations
{
    public class TestAnswerAttemptConfiguration : IEntityTypeConfiguration<TestAnswerAttempt>
    {
        public void Configure(EntityTypeBuilder<TestAnswerAttempt> builder)
        {
            builder.ToTable("TestAnswerAttempts");

            builder.HasKey(a => a.Id);

            builder.Property(a => a.StudentWallet)
                .IsRequired()
                .HasMaxLength(100);

            builder.Property(a => a.Answer)
                .IsRequired()
                .HasMaxLength(200);

            builder.HasIndex(a => new { a.TestId, a.StudentWallet, a.ItemIndex, a.Number })
                .IsUnique();

            builder.HasOne<Test>()
                .WithMany()
                .HasForeignKey(a => a.TestId)
                .OnDelete(DeleteBehavior.Cascade);
        }
    }
}

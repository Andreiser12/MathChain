using MathChain.Domain.Entities;
using Microsoft.EntityFrameworkCore;
using Microsoft.EntityFrameworkCore.Metadata.Builders;

namespace MathChain.Persistence.Configurations
{
    public class TestConfiguration : IEntityTypeConfiguration<Test>
    {
        public void Configure(EntityTypeBuilder<Test> builder)
        {
            builder.Property(t => t.ItemsJson)
                .IsRequired();

            builder.Property(t => t.SubjectFileName)
                .HasMaxLength(255);

            builder.Property(t => t.SubjectIpfsHash)
                .HasMaxLength(100);
        }
    }
}

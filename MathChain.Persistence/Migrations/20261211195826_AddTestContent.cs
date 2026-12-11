using Microsoft.EntityFrameworkCore.Migrations;

#nullable disable

namespace MathChain.Persistence.Migrations
{
    /// <inheritdoc />
    public partial class AddTestContent : Migration
    {
        /// <inheritdoc />
        protected override void Up(MigrationBuilder migrationBuilder)
        {
            migrationBuilder.AddColumn<bool>(
                name: "AllowsSeveralCorrectAnswers",
                table: "Assignments",
                type: "boolean",
                nullable: true);

            migrationBuilder.AddColumn<string>(
                name: "ItemsJson",
                table: "Assignments",
                type: "text",
                nullable: true);

            migrationBuilder.AddColumn<string>(
                name: "SubjectFileName",
                table: "Assignments",
                type: "character varying(255)",
                maxLength: 255,
                nullable: true);

            migrationBuilder.AddColumn<string>(
                name: "SubjectIpfsHash",
                table: "Assignments",
                type: "character varying(100)",
                maxLength: 100,
                nullable: true);

            migrationBuilder.AddColumn<bool>(
                name: "SubtractsScore",
                table: "Assignments",
                type: "boolean",
                nullable: true);

            migrationBuilder.AddColumn<int>(
                name: "Type",
                table: "Assignments",
                type: "integer",
                nullable: true);
        }

        /// <inheritdoc />
        protected override void Down(MigrationBuilder migrationBuilder)
        {
            migrationBuilder.DropColumn(
                name: "AllowsSeveralCorrectAnswers",
                table: "Assignments");

            migrationBuilder.DropColumn(
                name: "ItemsJson",
                table: "Assignments");

            migrationBuilder.DropColumn(
                name: "SubjectFileName",
                table: "Assignments");

            migrationBuilder.DropColumn(
                name: "SubjectIpfsHash",
                table: "Assignments");

            migrationBuilder.DropColumn(
                name: "SubtractsScore",
                table: "Assignments");

            migrationBuilder.DropColumn(
                name: "Type",
                table: "Assignments");
        }
    }
}

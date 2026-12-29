using System;
using Microsoft.EntityFrameworkCore.Migrations;

#nullable disable

namespace MathChain.Persistence.Migrations
{
    /// <inheritdoc />
    public partial class AddStudentTests : Migration
    {
        /// <inheritdoc />
        protected override void Up(MigrationBuilder migrationBuilder)
        {
            migrationBuilder.CreateTable(
                name: "TestAnswerAttempts",
                columns: table => new
                {
                    Id = table.Column<Guid>(type: "uuid", nullable: false),
                    TestId = table.Column<Guid>(type: "uuid", nullable: false),
                    StudentWallet = table.Column<string>(type: "character varying(100)", maxLength: 100, nullable: false),
                    ItemIndex = table.Column<int>(type: "integer", nullable: false),
                    Number = table.Column<int>(type: "integer", nullable: false),
                    Answer = table.Column<string>(type: "character varying(200)", maxLength: 200, nullable: false),
                    CreatedAt = table.Column<DateTime>(type: "timestamp with time zone", nullable: false)
                },
                constraints: table =>
                {
                    table.PrimaryKey("PK_TestAnswerAttempts", x => x.Id);
                    table.ForeignKey(
                        name: "FK_TestAnswerAttempts_Assignments_TestId",
                        column: x => x.TestId,
                        principalTable: "Assignments",
                        principalColumn: "Id",
                        onDelete: ReferentialAction.Cascade);
                });

            migrationBuilder.CreateIndex(
                name: "IX_Submissions_AssignmentId_StudentWallet",
                table: "Submissions",
                columns: new[] { "AssignmentId", "StudentWallet" },
                unique: true);

            migrationBuilder.CreateIndex(
                name: "IX_TestAnswerAttempts_TestId_StudentWallet_ItemIndex_Number",
                table: "TestAnswerAttempts",
                columns: new[] { "TestId", "StudentWallet", "ItemIndex", "Number" },
                unique: true);
        }

        /// <inheritdoc />
        protected override void Down(MigrationBuilder migrationBuilder)
        {
            migrationBuilder.DropTable(
                name: "TestAnswerAttempts");

            migrationBuilder.DropIndex(
                name: "IX_Submissions_AssignmentId_StudentWallet",
                table: "Submissions");
        }
    }
}

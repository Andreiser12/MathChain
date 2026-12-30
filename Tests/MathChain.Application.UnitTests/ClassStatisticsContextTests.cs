using MathChain.Application.Contexts;
using MathChain.Domain.Entities;
using MathChain.Domain.Enums;
using MathChain.Domain.Exceptions;
using MathChain.Tests.Shared.Fakes;

namespace MathChain.Application.UnitTests
{
    public class ClassStatisticsContextTests
    {
        private readonly Guid _classRoomId = Guid.NewGuid();
        private readonly InMemoryClassRoomGateway _classRooms = new();
        private readonly InMemoryAssignmentGateway _assignments = new();
        private readonly InMemorySubmissionGateway _submissions = new();
        private readonly InMemoryGradeGateway _grades = new();
        private readonly FakeCurrentUser _currentUser = new();
        private readonly ClassStatisticsContext _context;

        public ClassStatisticsContextTests()
        {
            _context = new ClassStatisticsContext(_classRooms, _assignments, _submissions, _grades, new AccessGuard(_currentUser, _classRooms));
            _classRooms.ClassRooms.Add(new ClassRoom { Id = _classRoomId, TeacherWallet = "0xteacher" });
            _currentUser.As("0xteacher", UserRole.Teacher);
        }

        private void Enroll(string wallet)
        {
            _classRooms.Enrollments.Add(new Enrollment { Id = Guid.NewGuid(), ClassRoomId = _classRoomId, StudentWallet = wallet });
        }

        private Assignment AddAssignment(DateTime? dueTime)
        {
            var assignment = new Assignment { Id = Guid.NewGuid(), ClassRoomId = _classRoomId, DueTime = dueTime };
            _assignments.Assignments.Add(assignment);
            return assignment;
        }

        private void Submit(Assignment assignment, string wallet, DateTime submittedAt, double score)
        {
            var submission = new Submission { Id = Guid.NewGuid(), AssignmentId = assignment.Id, StudentWallet = wallet, SubmittedAt = submittedAt };
            _submissions.Submissions.Add(submission);
            _grades.Grades.Add(new Grade { Id = Guid.NewGuid(), SubmissionId = submission.Id, Score = score, GradedAt = submittedAt });
        }

        [Fact]
        public async Task GetClassStatisticsAsync_ShouldCountOnTimeLateAndMissingSubmissions_WhenTheSubmissionsAreMixed()
        {
            Enroll("0xa");
            Enroll("0xb");
            Enroll("0xc");
            var homework1 = AddAssignment(new DateTime(2026, 1, 10, 12, 0, 0));
            var homework2 = AddAssignment(new DateTime(2026, 1, 20, 12, 0, 0));
            Submit(homework1, "0xa", new DateTime(2026, 1, 9), 95);
            Submit(homework1, "0xb", new DateTime(2026, 1, 10, 18, 0, 0), 40);

            var stats = await _context.GetClassStatisticsAsync(_classRoomId);

            Assert.Equal(3, stats.TotalEnrolledStudents);
            Assert.Equal(2, stats.TotalAssignments);
            Assert.Equal(1, stats.SubmissionsOnTime);
            Assert.Equal(1, stats.SubmissionsLate);
            Assert.Equal(4, stats.SubmissionsMissing);
            Assert.Equal(33.3, stats.SubmissionRate);
            Assert.Equal(67.5, stats.ClassAverage);
            Assert.Equal(95, stats.HighestGrade);
        }

        [Fact]
        public async Task GetClassStatisticsAsync_ShouldGroupGradesIntoRangesOutOf100_WhenGradesCoverEveryRange()
        {
            Enroll("0xa");
            var homework = AddAssignment(null);
            foreach (var score in new[] { 100, 90, 89.5, 80, 75, 65, 50, 49.9, 0 })
            {
                Submit(homework, "0xa", new DateTime(2026, 1, 9), score);
            }

            var stats = await _context.GetClassStatisticsAsync(_classRoomId);

            Assert.Equal(new[] { "90 - 100", "80 - 89", "70 - 79", "60 - 69", "50 - 59", "0 - 49" }, stats.GradeDistributionLabels);
            Assert.Equal(new[] { 2, 2, 1, 1, 1, 2 }, stats.GradeDistributionCounts);
        }

        [Fact]
        public async Task GetClassStatisticsAsync_ShouldListTopAndAtRiskStudentsOnThe100Scale_WhenAveragesDiffer()
        {
            Enroll("0xtop");
            Enroll("0xlow");
            Enroll("0xmid");
            var homework = AddAssignment(null);
            Submit(homework, "0xtop", new DateTime(2026, 1, 9), 92);
            Submit(homework, "0xlow", new DateTime(2026, 1, 9), 45);
            Submit(homework, "0xmid", new DateTime(2026, 1, 9), 70);

            var stats = await _context.GetClassStatisticsAsync(_classRoomId);

            Assert.Equal("0xtop", Assert.Single(stats.TopPerformers).StudentWallet);
            Assert.Equal("0xlow", Assert.Single(stats.AtRiskStudents).StudentWallet);
            Assert.Equal(1, stats.StudentsAtRiskCount);
        }

        [Fact]
        public async Task GetClassStatisticsAsync_ShouldNotCountTestsAsAssignments_WhenTheClassHasTests()
        {
            Enroll("0xa");
            AddAssignment(null);
            _assignments.Assignments.Add(new Test { Id = Guid.NewGuid(), ClassRoomId = _classRoomId });

            var stats = await _context.GetClassStatisticsAsync(_classRoomId);

            Assert.Equal(1, stats.TotalAssignments);
        }

        [Fact]
        public async Task GetClassStatisticsAsync_ShouldReturnEmptyStatistics_WhenTheClassRoomIsEmpty()
        {
            var stats = await _context.GetClassStatisticsAsync(_classRoomId);

            Assert.Equal(0, stats.TotalEnrolledStudents);
            Assert.Equal(0, stats.SubmissionRate);
            Assert.Empty(stats.WeeklyLabels);
        }

        [Fact]
        public async Task GetClassStatisticsAsync_ShouldThrowNotFoundException_WhenTheClassRoomDoesNotExist()
        {
            await Assert.ThrowsAsync<NotFoundException>(() => _context.GetClassStatisticsAsync(Guid.NewGuid()));
        }

        [Fact]
        public async Task GetClassStatisticsAsync_ShouldThrowForbiddenException_WhenTheUserIsAnEnrolledStudent()
        {
            Enroll("0xa");
            _currentUser.As("0xa", UserRole.Student);

            await Assert.ThrowsAsync<ForbiddenException>(() => _context.GetClassStatisticsAsync(_classRoomId));
        }
    }
}

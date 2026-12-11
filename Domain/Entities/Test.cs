using System;
using System.Collections.Generic;
using System.Linq;
using System.Text;
using System.Threading.Tasks;
using MathChain.Domain.Enums;

namespace MathChain.Domain.Entities
{
    public class Test : AssignmentBase
    {
        public DateTime OpensAt { get; set; }
        public DateTime ClosesAt { get; set; }
        public TimeSpan TimeLimit { get; set; }
        public TestType Type { get; set; }
        public bool AllowsSeveralCorrectAnswers { get; set; }
        public bool SubtractsScore { get; set; }
        public string ItemsJson { get; set; } = "[]";
        public string? SubjectFileName { get; set; }
        public string? SubjectIpfsHash { get; set; }
    }
}

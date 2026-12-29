using System.Globalization;
using MathChain.Blazor.DTOs;
using MathChain.Blazor.Services;
using MathChain.Domain.Enums;

namespace MathChain.Blazor.Assessments
{
    public class ChosenTestFile
    {
        public ChosenTestFile(string name, string contentType, byte[] content)
        {
            Name = name;
            ContentType = contentType;
            Content = content;
        }

        public string Name { get; }
        public string ContentType { get; }
        public byte[] Content { get; }
        public string? UploadedHash { get; set; }
    }

    public class TakeTestState
    {
        private readonly List<HashSet<int>> _selections;
        private readonly List<string> _drafts;
        private readonly List<ChosenTestFile> _files = new();

        public TakeTestState(StudentTestDto test)
        {
            Test = test;
            _selections = test.MultipleChoiceItems.Select(_ => new HashSet<int>()).ToList();
            _drafts = test.AnswerOnlyItems.Select(item => item.SavedAnswer ?? string.Empty).ToList();
        }

        public StudentTestDto Test { get; }

        public IReadOnlyList<ChosenTestFile> Files => _files;

        public int ItemCount => Test.Type switch
        {
            TestType.MultipleChoice => Test.MultipleChoiceItems.Count,
            TestType.AnswerOnly => Test.AnswerOnlyItems.Count,
            _ => 0
        };

        public int UnansweredCount => Enumerable.Range(0, ItemCount).Count(index => !IsAnswered(index));

        public IReadOnlyList<int> UnsavedItems => Enumerable.Range(0, Test.AnswerOnlyItems.Count).Where(HasUnsavedAnswer).ToList();

        public bool IsSelected(int item, int answer)
        {
            return _selections[item].Contains(answer);
        }

        public void Choose(int item, int answer)
        {
            var selected = _selections[item];

            if (Test.AllowsSeveralCorrectAnswers)
            {
                if (!selected.Remove(answer))
                {
                    selected.Add(answer);
                }

                return;
            }

            selected.Clear();
            selected.Add(answer);
        }

        public void Clear(int item)
        {
            _selections[item].Clear();
        }

        public bool IsAnswered(int item)
        {
            return Test.Type switch
            {
                TestType.MultipleChoice => _selections[item].Count > 0,
                TestType.AnswerOnly => Test.AnswerOnlyItems[item].SavedAnswer is not null || _drafts[item].Trim().Length > 0,
                _ => true
            };
        }

        public string Draft(int item)
        {
            return _drafts[item];
        }

        public void SetDraft(int item, string? value)
        {
            _drafts[item] = value ?? string.Empty;
        }

        public bool HasUnsavedAnswer(int item)
        {
            var draft = _drafts[item].Trim();

            return draft.Length > 0 && !string.Equals(draft, Test.AnswerOnlyItems[item].SavedAnswer, StringComparison.Ordinal);
        }

        public void ApplySaved(int item, StudentAnswerOnlyItemDto saved)
        {
            Test.AnswerOnlyItems[item] = saved;
            _drafts[item] = saved.SavedAnswer ?? string.Empty;
        }

        public List<List<int>> SelectionsToSubmit()
        {
            return _selections.Select(selected => selected.OrderBy(answer => answer).ToList()).ToList();
        }

        public string? AddFile(ChosenTestFile file)
        {
            if (_files.Count >= Test.MaximumFiles)
            {
                return $"You can upload at most {Test.MaximumFiles} files.";
            }

            if (file.Content.LongLength > IpfsService.MaximumFileSize)
            {
                return $"{file.Name} is larger than 10 MB.";
            }

            if (file.Content.LongLength == 0)
            {
                return $"{file.Name} is empty.";
            }

            _files.Add(file);

            return null;
        }

        public void RemoveFile(ChosenTestFile file)
        {
            _files.Remove(file);
        }

        public static string FormatRemaining(TimeSpan remaining)
        {
            if (remaining < TimeSpan.Zero)
            {
                remaining = TimeSpan.Zero;
            }

            var clock = remaining.ToString(@"hh\:mm\:ss", CultureInfo.InvariantCulture);

            return remaining.Days > 0 ? $"{remaining.Days}d {clock}" : clock;
        }
    }
}

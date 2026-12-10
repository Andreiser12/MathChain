namespace MathChain.Blazor.Assessments
{
    public sealed class MultipleChoiceAnswerState
    {
        public string Text { get; set; } = string.Empty;
        public bool IsCorrect { get; internal set; }
        public decimal Score { get; internal set; }
    }

    public sealed class MultipleChoiceTestEditor
    {
        public const int MinimumItems = 1;
        public const int MaximumItems = 50;
        public const int MinimumAnswers = 2;
        public const int MaximumAnswers = 8;
        public const int DefaultAnswerCount = 4;
        public const decimal DefaultCorrectScore = 10m;

        private readonly List<ItemState> _items = new();
        private int _answerCountForNewItems = DefaultAnswerCount;

        public MultipleChoiceTestEditor()
        {
            SetItemCount(MinimumItems);
        }

        public int ItemCount { get; private set; }
        public int CurrentIndex { get; private set; }
        public bool AllowsSeveralCorrectAnswers { get; private set; }
        public bool SubtractsScore { get; private set; }

        public bool CanGoBack => CurrentIndex > 0;
        public bool CanGoForward => CurrentIndex < ItemCount - 1;

        public string CurrentStatement
        {
            get => Current.Statement;
            set => Current.Statement = value ?? string.Empty;
        }

        public int CurrentAnswerCount => Current.AnswerCount;

        public IReadOnlyList<MultipleChoiceAnswerState> CurrentAnswers => Current.ActiveAnswers;

        private ItemState Current => _items[CurrentIndex];

        public static char Letter(int answerIndex)
        {
            return (char)('a' + answerIndex);
        }

        public static decimal RoundScore(decimal score)
        {
            return Math.Round(score, 2, MidpointRounding.AwayFromZero);
        }

        public void SetItemCount(int count)
        {
            ItemCount = Math.Clamp(count, MinimumItems, MaximumItems);

            while (_items.Count < ItemCount)
            {
                _items.Add(new ItemState(_answerCountForNewItems));
            }

            CurrentIndex = Math.Min(CurrentIndex, ItemCount - 1);
        }

        public void GoBack()
        {
            if (CanGoBack)
            {
                CurrentIndex--;
            }
        }

        public void GoForward()
        {
            if (CanGoForward)
            {
                CurrentIndex++;
            }
        }

        public void GoTo(int itemIndex)
        {
            CurrentIndex = Math.Clamp(itemIndex, 0, ItemCount - 1);
        }

        public void SetCurrentAnswerCount(int count)
        {
            Current.SetAnswerCount(Math.Clamp(count, MinimumAnswers, MaximumAnswers));
            UpdateWrongAnswerScores(Current);
        }

        public void ApplyCurrentAnswerCountToAllItems()
        {
            _answerCountForNewItems = Current.AnswerCount;

            foreach (var item in _items)
            {
                item.SetAnswerCount(_answerCountForNewItems);
                UpdateWrongAnswerScores(item);
            }
        }

        public void SetAllowsSeveralCorrectAnswers(bool allows)
        {
            AllowsSeveralCorrectAnswers = allows;

            if (!allows)
            {
                foreach (var item in _items)
                {
                    foreach (var answer in item.ActiveAnswers.Where(a => a.IsCorrect).Skip(1))
                    {
                        answer.IsCorrect = false;
                    }

                    UpdateWrongAnswerScores(item);
                }
            }
        }

        public void SetSubtractsScore(bool subtracts)
        {
            SubtractsScore = subtracts;

            foreach (var item in _items)
            {
                UpdateWrongAnswerScores(item);
            }
        }

        public void ToggleCorrect(int answerIndex)
        {
            var answer = Current.ActiveAnswers[answerIndex];

            if (AllowsSeveralCorrectAnswers)
            {
                answer.IsCorrect = !answer.IsCorrect;
            }
            else
            {
                if (answer.IsCorrect)
                {
                    return;
                }

                foreach (var other in Current.ActiveAnswers)
                {
                    other.IsCorrect = false;
                }

                answer.IsCorrect = true;
            }

            if (answer.IsCorrect && answer.Score <= 0)
            {
                answer.Score = DefaultCorrectScore;
            }

            UpdateWrongAnswerScores(Current);
        }

        public void SetScore(int answerIndex, decimal score)
        {
            var answer = Current.ActiveAnswers[answerIndex];
            var rounded = RoundScore(score);

            if (answer.IsCorrect)
            {
                answer.Score = rounded;
                UpdateWrongAnswerScores(Current);
            }
            else
            {
                answer.Score = SubtractsScore ? Math.Min(rounded, 0) : 0;
            }
        }

        public TestEditorError? Validate()
        {
            for (var index = 0; index < ItemCount; index++)
            {
                var item = _items[index];
                var number = index + 1;

                if (string.IsNullOrWhiteSpace(item.Statement))
                {
                    return new TestEditorError(index, $"Item {number}: enter the statement.");
                }

                for (var answerIndex = 0; answerIndex < item.AnswerCount; answerIndex++)
                {
                    if (string.IsNullOrWhiteSpace(item.ActiveAnswers[answerIndex].Text))
                    {
                        return new TestEditorError(index, $"Item {number}: answer {Letter(answerIndex)}) is empty.");
                    }
                }

                var correct = item.ActiveAnswers.Where(a => a.IsCorrect).ToList();

                if (correct.Count == 0)
                {
                    return new TestEditorError(index, $"Item {number}: mark the correct answer.");
                }

                if (correct.Any(a => a.Score <= 0))
                {
                    return new TestEditorError(index, $"Item {number}: a correct answer needs a positive score.");
                }
            }

            return null;
        }

        public MultipleChoiceTestDraft Build()
        {
            if (Validate() is { } error)
            {
                throw new InvalidOperationException(error.Message);
            }

            return new MultipleChoiceTestDraft
            {
                AllowsSeveralCorrectAnswers = AllowsSeveralCorrectAnswers,
                SubtractsScore = SubtractsScore,
                Items = _items
                    .Take(ItemCount)
                    .Select(item => new MultipleChoiceItemDraft(
                        item.Statement.Trim(),
                        item.ActiveAnswers.Select(a => new MultipleChoiceAnswerDraft(a.Text.Trim(), a.IsCorrect, a.Score)).ToList()))
                    .ToList()
            };
        }

        private void UpdateWrongAnswerScores(ItemState item)
        {
            var active = item.ActiveAnswers;
            var correctTotal = active.Where(a => a.IsCorrect).Sum(a => a.Score);
            var wrong = active.Where(a => !a.IsCorrect).ToList();
            var penalty = SubtractsScore && wrong.Count > 0 && correctTotal > 0
                ? -RoundScore(correctTotal / wrong.Count)
                : 0m;

            foreach (var answer in wrong)
            {
                answer.Score = penalty;
            }
        }

        private sealed class ItemState
        {
            private readonly List<MultipleChoiceAnswerState> _answers = new();

            public ItemState(int answerCount)
            {
                SetAnswerCount(answerCount);
            }

            public string Statement { get; set; } = string.Empty;
            public int AnswerCount { get; private set; }
            public IReadOnlyList<MultipleChoiceAnswerState> ActiveAnswers => _answers.GetRange(0, AnswerCount);

            public void SetAnswerCount(int count)
            {
                while (_answers.Count < count)
                {
                    _answers.Add(new MultipleChoiceAnswerState());
                }

                foreach (var hidden in _answers.Skip(count))
                {
                    hidden.IsCorrect = false;
                    hidden.Score = 0;
                }

                AnswerCount = count;
            }
        }
    }
}

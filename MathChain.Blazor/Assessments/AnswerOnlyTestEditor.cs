namespace MathChain.Blazor.Assessments
{
    public sealed class AnswerOnlyTestEditor
    {
        public const int MinimumItems = 1;
        public const int MaximumItems = 50;

        private readonly List<ItemState> _items = new();

        public AnswerOnlyTestEditor()
        {
            SetItemCount(MinimumItems);
        }

        public int ItemCount { get; private set; }
        public int CurrentIndex { get; private set; }

        public bool CanGoBack => CurrentIndex > 0;
        public bool CanGoForward => CurrentIndex < ItemCount - 1;

        public string CurrentStatement
        {
            get => _items[CurrentIndex].Statement;
            set => _items[CurrentIndex].Statement = value ?? string.Empty;
        }

        public string CurrentCorrectAnswer
        {
            get => _items[CurrentIndex].CorrectAnswer;
            set => _items[CurrentIndex].CorrectAnswer = value ?? string.Empty;
        }

        public void SetItemCount(int count)
        {
            ItemCount = Math.Clamp(count, MinimumItems, MaximumItems);

            while (_items.Count < ItemCount)
            {
                _items.Add(new ItemState());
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

        public TestEditorError? Validate()
        {
            for (var index = 0; index < ItemCount; index++)
            {
                var item = _items[index];

                if (string.IsNullOrWhiteSpace(item.Statement))
                {
                    return new TestEditorError(index, $"Item {index + 1}: enter the statement.");
                }

                if (string.IsNullOrWhiteSpace(item.CorrectAnswer))
                {
                    return new TestEditorError(index, $"Item {index + 1}: enter the correct answer.");
                }
            }

            return null;
        }

        public AnswerOnlyTestDraft Build()
        {
            if (Validate() is { } error)
            {
                throw new InvalidOperationException(error.Message);
            }

            return new AnswerOnlyTestDraft
            {
                Items = _items
                    .Take(ItemCount)
                    .Select(item => new AnswerOnlyItemDraft(item.Statement.Trim(), item.CorrectAnswer.Trim()))
                    .ToList()
            };
        }

        private sealed class ItemState
        {
            public string Statement { get; set; } = string.Empty;
            public string CorrectAnswer { get; set; } = string.Empty;
        }
    }
}

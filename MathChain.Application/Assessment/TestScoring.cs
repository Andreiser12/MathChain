using System.Text.Json;
using MathChain.Domain.Entities;

namespace MathChain.Application.Assessment
{
    public static class TestScoring
    {
        public const decimal AnswerOnlyItemScore = 1m;

        public static IReadOnlyList<int> ValidSelections(MultipleChoiceTestItem item, IEnumerable<int>? selections)
        {
            return (selections ?? Enumerable.Empty<int>())
                .Where(index => index >= 0 && index < item.Answers.Count)
                .Distinct()
                .OrderBy(index => index)
                .ToList();
        }

        public static decimal ItemScore(MultipleChoiceTestItem item, IEnumerable<int>? selections)
        {
            return ValidSelections(item, selections).Sum(index => item.Answers[index].Score);
        }

        public static decimal MaximumScore(IEnumerable<MultipleChoiceTestItem> items)
        {
            return items.Sum(item => item.Answers.Where(a => a.IsCorrect && a.Score > 0).Sum(a => a.Score));
        }

        public static int Grade(decimal totalScore, decimal maximumScore)
        {
            if (maximumScore <= 0)
            {
                return 0;
            }

            var grade = Math.Round(totalScore * 100m / maximumScore, MidpointRounding.AwayFromZero);

            return (int)Math.Clamp(grade, 0m, 100m);
        }

        public static IReadOnlyList<IReadOnlyList<int>> ParseSelections(string? content, int itemCount)
        {
            return ParsePerItem<int>(content, itemCount);
        }

        public static IReadOnlyList<IReadOnlyList<string>> ParseAttempts(string? content, int itemCount)
        {
            return ParsePerItem<string?>(content, itemCount)
                .Select(attempts => (IReadOnlyList<string>)attempts.Where(a => a != null).Select(a => a!).ToList())
                .ToList();
        }

        public static IReadOnlyList<decimal>? ParseItemScores(string? json, int itemCount)
        {
            if (string.IsNullOrWhiteSpace(json))
            {
                return null;
            }

            try
            {
                var scores = JsonSerializer.Deserialize<List<decimal>>(json);

                return scores != null && scores.Count == itemCount ? scores : null;
            }
            catch (JsonException)
            {
                return null;
            }
        }

        private static IReadOnlyList<IReadOnlyList<T>> ParsePerItem<T>(string? content, int itemCount)
        {
            List<List<T>?>? parsed = null;

            if (!string.IsNullOrWhiteSpace(content))
            {
                try
                {
                    parsed = JsonSerializer.Deserialize<List<List<T>?>>(content);
                }
                catch (JsonException)
                {
                    parsed = null;
                }
            }

            return Enumerable.Range(0, itemCount)
                .Select(index => (IReadOnlyList<T>)(parsed != null && index < parsed.Count && parsed[index] is { } item ? item : new List<T>()))
                .ToList();
        }
    }
}

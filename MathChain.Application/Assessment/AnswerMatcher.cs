using System.Globalization;
using System.Text;

namespace MathChain.Application.Assessment
{
    public static class AnswerMatcher
    {
        private const NumberStyles NumberStyle = NumberStyles.AllowLeadingSign | NumberStyles.AllowDecimalPoint;

        public static bool IsCorrect(string? answer, string? correctAnswer)
        {
            var given = Normalize(answer);
            var expected = Normalize(correctAnswer);

            if (given.Length == 0 || expected.Length == 0)
            {
                return false;
            }

            if (TryParseNumber(given, out var givenNumber) && TryParseNumber(expected, out var expectedNumber))
            {
                return givenNumber == expectedNumber;
            }

            return given == expected;
        }

        public static string Normalize(string? value)
        {
            if (string.IsNullOrEmpty(value))
            {
                return string.Empty;
            }

            var builder = new StringBuilder(value.Length);

            foreach (var character in value.Normalize(NormalizationForm.FormC))
            {
                if (char.IsWhiteSpace(character))
                {
                    continue;
                }

                builder.Append(character == '−' ? '-' : char.ToLowerInvariant(character));
            }

            return builder.ToString();
        }

        private static bool TryParseNumber(string value, out decimal number)
        {
            if (value.Contains('.') && value.Contains(','))
            {
                number = 0m;
                return false;
            }

            return decimal.TryParse(value.Replace(',', '.'), NumberStyle, CultureInfo.InvariantCulture, out number);
        }
    }
}

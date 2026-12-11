using System.Text.Json;

namespace MathChain.Application.Assessment
{
    public static class TestItemsJson
    {
        private static readonly JsonSerializerOptions Options = new(JsonSerializerDefaults.Web);

        public static string Serialize<T>(List<T> items)
        {
            return JsonSerializer.Serialize(items, Options);
        }

        public static List<T> Deserialize<T>(string? json)
        {
            if (string.IsNullOrWhiteSpace(json))
            {
                return new List<T>();
            }

            try
            {
                return JsonSerializer.Deserialize<List<T>>(json, Options) ?? new List<T>();
            }
            catch (JsonException)
            {
                return new List<T>();
            }
        }
    }
}

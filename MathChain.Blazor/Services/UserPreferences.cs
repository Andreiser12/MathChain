using Microsoft.JSInterop;

namespace MathChain.Blazor.Services
{
    /// <summary>
    /// Preferences kept in this browser's localStorage. Each one is read where it takes effect:
    /// the leaderboard choice on the Dashboard, the inactivity timeout in js/idle.js, the turn-in check in Assignments.
    /// </summary>
    public static class UserPreferences
    {
        public const string LeaderboardKey = "mathchain_setting_leaderboard_visibility";
        public const string AutoLogoutKey = "mathchain_setting_autologout";
        public const string ConfirmSubmitKey = "mathchain_setting_confirm_submit";

        // Keys of settings that never had an effect (notifications, language). Removed when Settings opens.
        public static readonly string[] RetiredKeys =
        {
            "mathchain_setting_notify_hw",
            "mathchain_setting_notify_grades",
            "mathchain_setting_notify_announcements",
            "mathchain_setting_language"
        };

        public const string DefaultLeaderboard = "Public";
        public const int DefaultAutoLogoutMinutes = 0;
        public const bool DefaultConfirmSubmit = true;

        public static readonly int[] AutoLogoutChoices = { 0, 15, 30, 60 };

        public static async Task<string?> GetAsync(IJSRuntime js, string key)
        {
            try
            {
                return await js.InvokeAsync<string?>("localStorage.getItem", key);
            }
            catch
            {
                return null;
            }
        }

        public static async Task SetAsync(IJSRuntime js, string key, string value)
        {
            await js.InvokeVoidAsync("localStorage.setItem", key, value);
        }

        public static async Task<bool> GetConfirmSubmitAsync(IJSRuntime js)
        {
            var raw = await GetAsync(js, ConfirmSubmitKey);
            return bool.TryParse(raw, out var value) ? value : DefaultConfirmSubmit;
        }

        public static async Task<int> GetAutoLogoutMinutesAsync(IJSRuntime js)
        {
            var raw = await GetAsync(js, AutoLogoutKey);
            return int.TryParse(raw, out var value) && AutoLogoutChoices.Contains(value) ? value : DefaultAutoLogoutMinutes;
        }

        public static async Task<string> GetLeaderboardAsync(IJSRuntime js)
        {
            var raw = await GetAsync(js, LeaderboardKey);
            return raw is "Public" or "Anonymous" or "Hidden" ? raw : DefaultLeaderboard;
        }
    }
}

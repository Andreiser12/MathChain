using MudBlazor;

namespace MathChain.Blazor.Layout
{
    /// <summary>
    /// The MathChain theme: the existing blues (#1A1A2E, #16213E, #0F3460, #005EA6) refined into one scale,
    /// one blue for primary actions, cyan for on-chain information, and borders instead of heavy shadows.
    /// The same values are exposed as CSS variables (--mc-*) in wwwroot/css/app.css.
    /// </summary>
    public static class AppTheme
    {
        public const string Ink = "#0F1730";
        public const string Surface = "#16213E";
        public const string Surface2 = "#1C2B52";
        public const string Rule = "#2A3D6A";
        public const string RuleSoft = "#20305A";
        public const string Chalk = "#EAF0FB";
        public const string Muted = "#95A4C6";
        public const string Faint = "#64759E";
        public const string PrimaryFill = "#2370E8";
        public const string PrimaryText = "#3D8BFF";
        public const string Chain = "#62D2FF";
        public const string Easy = "#4FC99A";
        public const string Medium = "#F2B84B";
        public const string Hard = "#F0776B";

        private static readonly string[] SansFamily = { "Instrument Sans", "Segoe UI", "Helvetica Neue", "Arial", "sans-serif" };
        private static readonly string[] SerifFamily = { "Newsreader", "Georgia", "serif" };

        public static MudTheme Theme { get; } = new MudTheme
        {
            PaletteDark = new PaletteDark
            {
                Primary = PrimaryFill,
                PrimaryContrastText = "#FFFFFF",
                PrimaryLighten = PrimaryText,
                PrimaryDarken = "#1A5CC4",
                Secondary = Chain,
                SecondaryContrastText = Ink,
                Tertiary = "#8FA8FF",
                Info = Chain,
                InfoContrastText = Ink,
                Success = Easy,
                SuccessContrastText = Ink,
                Warning = Medium,
                WarningContrastText = Ink,
                Error = Hard,
                ErrorContrastText = Ink,
                Dark = Ink,

                Black = Ink,
                Background = Ink,
                BackgroundGray = Surface2,
                Surface = Surface,
                DrawerBackground = Ink,
                DrawerText = Muted,
                DrawerIcon = Muted,
                AppbarBackground = Ink,
                AppbarText = Chalk,

                TextPrimary = Chalk,
                TextSecondary = Muted,
                TextDisabled = Faint,
                ActionDefault = Muted,
                ActionDisabled = Faint,
                ActionDisabledBackground = RuleSoft,

                Divider = RuleSoft,
                DividerLight = Rule,
                LinesDefault = Rule,
                LinesInputs = Rule,
                TableLines = RuleSoft,
                TableStriped = "rgba(255,255,255,0.02)",
                TableHover = "rgba(61,139,255,0.08)",
                Skeleton = "rgba(255,255,255,0.06)",
                OverlayDark = "rgba(8,12,26,0.72)",
                HoverOpacity = 0.08
            },

            Typography = new Typography
            {
                Default = new DefaultTypography { FontFamily = SansFamily, FontSize = "0.9375rem", LineHeight = "1.5", LetterSpacing = "normal" },
                H1 = new H1Typography { FontFamily = SerifFamily, FontWeight = "500", FontSize = "3rem", LineHeight = "1.1", LetterSpacing = "-0.015em" },
                H2 = new H2Typography { FontFamily = SerifFamily, FontWeight = "500", FontSize = "2.5rem", LineHeight = "1.1", LetterSpacing = "-0.015em" },
                H3 = new H3Typography { FontFamily = SerifFamily, FontWeight = "500", FontSize = "2.125rem", LineHeight = "1.15", LetterSpacing = "-0.01em" },
                H4 = new H4Typography { FontFamily = SerifFamily, FontWeight = "500", FontSize = "2rem", LineHeight = "1.15", LetterSpacing = "-0.01em" },
                H5 = new H5Typography { FontFamily = SerifFamily, FontWeight = "500", FontSize = "1.5rem", LineHeight = "1.2", LetterSpacing = "normal" },
                H6 = new H6Typography { FontFamily = SerifFamily, FontWeight = "500", FontSize = "1.25rem", LineHeight = "1.25", LetterSpacing = "normal" },
                Subtitle1 = new Subtitle1Typography { FontFamily = SansFamily, FontWeight = "600", FontSize = "1rem", LineHeight = "1.5", LetterSpacing = "normal" },
                Subtitle2 = new Subtitle2Typography { FontFamily = SansFamily, FontWeight = "600", FontSize = "0.875rem", LineHeight = "1.5", LetterSpacing = "normal" },
                Body1 = new Body1Typography { FontFamily = SansFamily, FontSize = "0.9375rem", LineHeight = "1.55", LetterSpacing = "normal" },
                Body2 = new Body2Typography { FontFamily = SansFamily, FontSize = "0.875rem", LineHeight = "1.5", LetterSpacing = "normal" },
                Button = new ButtonTypography { FontFamily = SansFamily, FontWeight = "600", FontSize = "0.9rem", LineHeight = "1.75", LetterSpacing = "normal", TextTransform = "none" },
                Caption = new CaptionTypography { FontFamily = SansFamily, FontSize = "0.8rem", LineHeight = "1.45", LetterSpacing = "normal" }
            },

            LayoutProperties = new LayoutProperties
            {
                DefaultBorderRadius = "8px",
                DrawerWidthLeft = "240px",
                AppbarHeight = "56px"
            },

            Shadows = new Shadow { Elevation = BuildElevations() }
        };

        /// <summary>
        /// Elevations 1-7 (cards, papers, buttons) are flat: panels are separated by borders and surface tones.
        /// From 8 up (menus, popovers, dialogs) a soft shadow is kept, so floating layers still read as floating.
        /// </summary>
        private static string[] BuildElevations()
        {
            var elevations = new string[26];
            elevations[0] = "none";

            for (int i = 1; i < 8; i++)
            {
                elevations[i] = "none";
            }

            for (int i = 8; i < elevations.Length; i++)
            {
                elevations[i] = "0 12px 32px rgba(4, 8, 20, 0.45), 0 2px 6px rgba(4, 8, 20, 0.30)";
            }

            return elevations;
        }
    }
}

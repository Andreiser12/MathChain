namespace MathChain.Blazor.Layout
{
    /// <summary>
    /// Which formula each 3D model in wwwroot/Assets/3DModels really depicts.
    /// Many formulas still point at a model made for another formula (247 of 360 use inta.glb), so a model path
    /// alone does not mean the formula has its own model. A model is shown only for the formula it was built for.
    /// When new models are exported from mate.blend, add them here with the LaTeX of their formula.
    /// </summary>
    public static class FormulaModels
    {
        private static readonly Dictionary<string, string> Depicted = new(StringComparer.OrdinalIgnoreCase)
        {
            [@"LR1.glb"] = Normalize(@"\lim_{n\to\infty}\left( 1 + \frac{1}{n}\right)^n=e"),
            [@"LR2.glb"] = Normalize(@"\lim_{n\to 0}\left( 1 + n\right)^\frac{1}{n}=e"),
            [@"LR3.glb"] = Normalize(@"\lim_{x\to 0}\frac{\ln{\left(1+x\right)}}{x}=1"),
            [@"LR4.glb"] = Normalize(@"\lim_{x\to 0}\frac{a^x-1}{x}=\ln{a}"),
            [@"LR5.glb"] = Normalize(@"\lim_{x\to 0}\frac{\left(1+x\right)^r - 1}{x}=r"),
            [@"LR6.glb"] = Normalize(@"\lim_{x\to 0}\frac{\sin{x}}{x}=1"),
            [@"LR7.glb"] = Normalize(@"\lim_{x\to 0}\frac{\tan{x}}{x}=1"),
            [@"LR8.glb"] = Normalize(@"\lim_{x\to 0}\frac{\arcsin{x}}{x}=1"),
            [@"LR9.glb"] = Normalize(@"\lim_{x\to 0}\frac{\arctan{x}}{x}=1"),
            [@"inta.glb"] = Normalize(@"\int a \,dx = ax + C"),
            [@"intxlan.glb"] = Normalize(@"\int x^n \,dx = \frac{x^{n+1}}{n+1} + C"),
            [@"int1pex.glb"] = Normalize(@"\int \frac{1}{x} \,dx = \ln|x| + C"),
            [@"intalax.glb"] = Normalize(@"\int a^x \,dx = \frac{a^x}{\ln a} + C"),
            [@"intelax.glb"] = Normalize(@"\int e^x \,dx = e^x + C"),
            [@"int1pexla2minusala2.glb"] = Normalize(@"\int \frac{1}{x^2-a^2} \,dx = \frac{1}{2a} \ln \left|\frac{x-a}{x+a}\right| + C"),
            [@"int1pexla2plusala2(2).glb"] = Normalize(@"\int \frac{1}{x^2+a^2} \,dx = \frac{1}{a} \arctan{\frac{x}{a}} + C"),
            [@"int1peradala2minusxla2.glb"] = Normalize(@"\int \frac{1}{\sqrt{a^2-x^2}} \,dx = \arcsin{\frac{x}{a}} + C"),
            [@"int1peradxla2plusala2.glb"] = Normalize(@"\int \frac{1}{\sqrt{x^2+a^2}} \,dx = \ln|x + \sqrt{x^2 + a^2}| + C"),
            [@"int1peradxla2minusala2.glb"] = Normalize(@"\int \frac{1}{\sqrt{x^2-a^2}} \,dx = \ln|x + \sqrt{x^2 - a^2}| + C"),
            [@"intsinx.glb"] = Normalize(@"\int \sin x \,dx = -\cos x + C"),
            [@"intcosx.glb"] = Normalize(@"\int \cos x \,dx = \sin x + C"),
            [@"inttanx.glb"] = Normalize(@"\int \tan x \,dx = -\ln|\cos x| + C"),
            [@"intcotx.glb"] = Normalize(@"\int \cot x \,dx = \ln|\sin x| + C"),
            [@"int1pecosla2x.glb"] = Normalize(@"\int \frac{1}{cos^2{x}} \,dx = \tan x + C"),
            [@"int1pesinla2x.glb"] = Normalize(@"\int \frac{1}{\sin^2{x}} \,dx = -\cot x + C"),
        };

        /// <summary>True when <paramref name="modelPath"/> is the model built for the formula with this LaTeX.</summary>
        public static bool Depicts(string? modelPath, string? latex)
        {
            if (string.IsNullOrWhiteSpace(modelPath) || string.IsNullOrWhiteSpace(latex))
            {
                return false;
            }

            var file = modelPath.Replace('\\', '/');
            file = file[(file.LastIndexOf('/') + 1)..];

            return Depicted.TryGetValue(file, out var expected) && expected == Normalize(latex);
        }

        /// <summary>The model path when it depicts this formula, otherwise null. Leaves the formula itself untouched.</summary>
        public static string? OwnModel(MathChain.Domain.Entities.Formula? formula)
        {
            return formula != null && Depicts(formula.ModelPath, formula.Latex) ? formula.ModelPath : null;
        }

        private static string Normalize(string latex)
        {
            var chars = latex.Where(c => c != '$' && !char.IsWhiteSpace(c)).ToArray();
            return new string(chars);
        }
    }
}

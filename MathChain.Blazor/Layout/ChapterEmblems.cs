using MathChain.Blazor.DTOs;

namespace MathChain.Blazor.Layout
{
    // The formula drawn at the top of a chapter card, on squared notebook paper. It is the chapter's best-known
    // formula, picked by keywords in its slug or title; a chapter with no match takes its subject's formula.
    public static class ChapterEmblems
    {
        private static readonly (string[] Keys, string Latex)[] ByTopic =
        {
            (new[] { "remarcable", "remarkable" }, @"\lim_{n\to\infty}\left(1+\frac{1}{n}\right)^{n}=e"),
            (new[] { "indeterminate" }, @"\frac{0}{0},\ \frac{\infty}{\infty}"),
            (new[] { "asymptote" }, @"y=mx+n"),
            (new[] { "continuity" }, @"\lim_{x\to a}f(x)=f(a)"),
            (new[] { "sequence" }, @"a_{n+1}\geq a_n"),
            (new[] { "limit" }, @"\lim_{x\to a}f(x)"),
            (new[] { "integrationparts", "parts" }, @"\int f\,g'=fg-\int f'g"),
            (new[] { "substitution" }, @"\int f(u(x))\,u'(x)\,dx"),
            (new[] { "integral", "basicformri", "stepsri", "primitive" }, @"\int f(x)\,dx=F(x)+C"),
            (new[] { "deriv", "rules", "operations", "compositefunctions", "basicfunctions", "definition" }, @"f'(x)=\lim_{h\to 0}\frac{f(x+h)-f(x)}{h}"),
            (new[] { "theorem" }, @"f'(c)=\frac{f(b)-f(a)}{b-a}"),
            (new[] { "rationalfunctions" }, @"\int\frac{dx}{x-a}=\ln|x-a|+C"),
            (new[] { "power" }, @"a^m\cdot a^n=a^{m+n}"),
            (new[] { "radical" }, @"\sqrt[n]{a^m}=a^{\frac{m}{n}}"),
            (new[] { "logarithm", "changebase" }, @"\log_a(xy)=\log_a x+\log_a y"),
            (new[] { "cuberoots" }, @"\varepsilon^3=1"),
            (new[] { "trigonometricinterpretation" }, @"z=r(\cos t+i\sin t)"),
            (new[] { "complex" }, @"z=a+bi"),
            (new[] { "determinantsgeometry" }, @"\mathcal{A}=\frac{1}{2}|\Delta|"),
            (new[] { "determinant" }, @"\det A=ad-bc"),
            (new[] { "matri" }, @"A\cdot A^{-1}=I_n"),
            (new[] { "partialpermutations", "arrangement" }, @"A_n^k=\frac{n!}{(n-k)!}"),
            (new[] { "permutation" }, @"P_n=n!"),
            (new[] { "combination" }, @"C_n^k=\frac{n!}{k!(n-k)!}"),
            (new[] { "newton", "benome", "binom" }, @"(a+b)^n=\sum C_n^k a^{n-k}b^k"),
            (new[] { "aritmetic", "arithmetic" }, @"a_n=a_1+(n-1)r"),
            (new[] { "geometricprogression" }, @"b_n=b_1q^{n-1}"),
            (new[] { "absval", "absolute" }, @"|x|"),
            (new[] { "fractionalpart" }, @"\{x\}=x-[x]"),
            (new[] { "wholepart" }, @"[x]\leq x<[x]+1"),
            (new[] { "sets", "subset" }, @"A\subseteq B"),
            (new[] { "calcul_prescurtat", "abbreviated" }, @"(a+b)^2=a^2+2ab+b^2"),
            (new[] { "coposition", "composition" }, @"x\ast y"),
            (new[] { "bijection" }, @"f:A\to B"),
            (new[] { "monotony" }, @"x_1<x_2\Rightarrow f(x_1)<f(x_2)"),
            (new[] { "paritiy", "parity" }, @"f(-x)=f(x)"),
            (new[] { "symmetry" }, @"f(2a-x)=f(x)"),
            (new[] { "fundamentalformula" }, @"\sin^2 x+\cos^2 x=1"),
            (new[] { "fundamentalequations" }, @"\sin x=a"),
            (new[] { "inversetrigonometric" }, @"\arcsin x+\arccos x=\frac{\pi}{2}"),
            (new[] { "multiangle" }, @"\sin 2x=2\sin x\cos x"),
            (new[] { "periodicity" }, @"\sin(x+2\pi)=\sin x"),
            (new[] { "productstosums" }, @"2\sin a\cos b"),
            (new[] { "sumstoproducts" }, @"\sin a+\sin b"),
            (new[] { "referenceangle" }, @"\sin(\pi-x)=\sin x"),
            (new[] { "weierstrass" }, @"t=\tan\frac{x}{2}"),
            (new[] { "applicationstrigonometry" }, @"\frac{a}{\sin A}=2R"),
            (new[] { "sums" }, @"\sin(a+b)"),
            (new[] { "centroid" }, @"G\left(\frac{x_1+x_2+x_3}{3},\frac{y_1+y_2+y_3}{3}\right)"),
            (new[] { "distance" }, @"AB=\sqrt{(x_2-x_1)^2+(y_2-y_1)^2}"),
            (new[] { "lineinplane", "line" }, @"ax+by+c=0"),
            (new[] { "middlepoint", "midpoint" }, @"M\left(\frac{x_1+x_2}{2},\frac{y_1+y_2}{2}\right)"),
            (new[] { "planexoy" }, @"P(x,y)"),
            (new[] { "vector" }, @"\vec{u}\cdot\vec{v}"),
        };

        private static readonly (string Subject, string Latex)[] BySubject =
        {
            ("algebra", @"z=a+bi"),
            ("calculus", @"\int_a^b f(x)\,dx"),
            ("analysis", @"\int_a^b f(x)\,dx"),
            ("trigonometry", @"\sin^2\theta+\cos^2\theta"),
            ("geometry", @"\vec{u}\cdot\vec{v}"),
        };

        public static string For(CurriculumChapterDto chapter)
        {
            var slug = (chapter.ChapterSlug ?? string.Empty).ToLowerInvariant();
            var title = (chapter.Title ?? string.Empty).ToLowerInvariant().Replace(" ", string.Empty);

            // A subject's own card (Algebra, Calculus...) shows the subject formula.
            if (chapter.ParentId == null)
            {
                foreach (var (subject, latex) in BySubject)
                {
                    if (slug.Contains(subject) || title.Contains(subject)) return latex;
                }
            }

            foreach (var (keys, latex) in ByTopic)
            {
                if (keys.Any(k => slug.Contains(k) || title.Contains(k))) return latex;
            }

            var category = (chapter.Category ?? string.Empty).ToLowerInvariant();
            foreach (var (subject, latex) in BySubject)
            {
                if (category.Contains(subject) || slug.StartsWith(subject)) return latex;
            }

            return @"f(x)";
        }
    }
}

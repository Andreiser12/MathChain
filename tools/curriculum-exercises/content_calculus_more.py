from exlib import F, X
from helpers import I, L, N, NUM, REQ_INT, REQ_LIM

P2 = r"\frac{\pi}{2}"
P4 = r"\frac{\pi}{4}"
ACOT = r"\operatorname{ arccot}"
ACOTX = "(pi/2-atan(x))"  # arccot with values in (0, pi)

LIMN = r"\lim_{n\to\infty}"
LIMX = r"\lim_{x\to\infty}"
LIM0 = r"\lim_{x\to 0}"

REQ_VA = "Find the number c such that the line x = c is a vertical asymptote of the graph of f." + NUM
REQ_HA = "Find the number b such that the line y = b is the horizontal asymptote of the graph of f at +infinity." + NUM
REQ_SLOPE = "The graph of f has the oblique asymptote y = mx + n at +infinity. Find m." + NUM
REQ_INTERCEPT = "The graph of f has the oblique asymptote y = mx + n at +infinity. Find n." + NUM
REQ_CONT = "Find the real number m for which the function f is continuous on R." + NUM
REQ_PRIM = "Find the real number m for which the function f has primitives on R." + NUM
REQ_LAGR = "Find the number c given by Lagrange's theorem for f on the given interval." + NUM
REQ_ROOTS = "How many real solutions does the equation have?"
REQ_SEQ = "The sequence is monotone and bounded. Calculate its limit." + NUM
REQ_RATIO = "Calculate the limit of the ratio a_{n+1}/a_n." + NUM
REQ_FACTOR = "Factor the denominator into irreducible factors over R."

F("calculus_rules-f1", REQ_LIM,
  L(LIMN + r"\frac{{a}n^2+{b}n+1}{n^2}", "{a}", "Divide each term by n^2: only the leading coefficient survives.", "limit((a*n**2+b*n+1)/n**2,n,oo)", a=(1, 9), b=(1, 9)),
  L(LIMN + r"\frac{{a}n^3-{b}n^2}{n^3+1}", "{a}", "Same degree: the limit is the ratio of the leading coefficients.", "limit((a*n**3-b*n**2)/(n**3+1),n,oo)", a=(1, 9), b=(1, 9)),
  L(LIMN + r"\frac{({a}n+1)^2}{n^2}", "{a}^2", "The leading term of (an+1)^2 is a^2 n^2.", "limit((a*n+1)**2/n**2,n,oo)", a=(1, 9)),
  L(LIMN + r"\frac{{a}n^4-n}{\left(n^2+{b}\right)^2}", "{a}", "The denominator behaves like n^4.", "limit((a*n**4-n)/(n**2+b)**2,n,oo)", a=(1, 9), b=(1, 9)),
  L(LIMN + r"\frac{(n+1)^3-n^3}{{a}n^2}", "3/{a}", "(n+1)^3 - n^3 = 3n^2 + 3n + 1.", "limit(((n+1)**3-n**3)/(a*n**2),n,oo)", a=(1, 9)),
  L(LIMN + r"\frac{1+2+\cdots+n}{{a}n^2}", "1/(2*{a})", "1 + 2 + ... + n = n(n+1)/2.", "limit(n*(n+1)/2/(a*n**2),n,oo)", a=(1, 9)),
  L(LIMN + r"\frac{1^2+2^2+\cdots+n^2}{{a}n^3}", "1/(3*{a})", "1^2 + ... + n^2 = n(n+1)(2n+1)/6.", "limit(summation(t**2,(t,1,n))/(a*n**3),n,oo)", a=(1, 9)),
  L(LIMN + r"\frac{(n+{a})^3-(n-{a})^3}{n^2}", "6*{a}", "Expand: the n^3 terms cancel, 6a n^2 remains as the leading term.", "limit(((n+a)**3-(n-a)**3)/n**2,n,oo)", a=(1, 9)),
  L(LIMN + r"\frac{({a}n+1)^{{b}}}{n^{{b}}+1}", "{a}^{b}", "Both have degree b; compare the leading coefficients.", "limit((a*n+1)**b/(n**b+1),n,oo)", a=(1, 4), b=(2, 4)),
)

F("calculus_rules-f2", REQ_LIM,
  L(LIMN + r"\frac{{a}n+{b}}{{c}n+1}", "{a}/{c}", "Same degree: ratio of the leading coefficients.", "limit((a*n+b)/(c*n+1),n,oo)", a=(1, 9), b=(1, 9), c=(2, 9)),
  L(LIMN + r"\frac{{a}n^2+n}{{c}n^2-{b}}", "{a}/{c}", "Same degree: ratio of the leading coefficients.", "limit((a*n**2+n)/(c*n**2-b),n,oo)", a=(1, 9), b=(1, 9), c=(2, 9)),
  L(LIMN + r"\frac{{a}n+1}{n^2+{b}}", "0", "The degree of the denominator is larger.", "limit((a*n+1)/(n**2+b),n,oo)", a=(1, 9), b=(1, 9)),
  L(LIMN + r"\frac{{a}n^3+{b}n}{{c}n^3+n^2+1}", "{a}/{c}", "Both have degree 3.", "limit((a*n**3+b*n)/(c*n**3+n**2+1),n,oo)", a=(1, 9), b=(1, 9), c=(2, 9)),
  L(r"\lim_{x\to-\infty}\frac{{a}x^2+x}{{c}x^2+{b}}", "{a}/{c}", "The rule of degrees also works at minus infinity.", "limit((a*x**2+x)/(c*x**2+b),x,-oo)", a=(1, 9), b=(1, 9), c=(2, 9)),
  L(LIMN + r"\frac{(2n+1)({a}n-1)}{{c}n^2+n}", "2*{a}/{c}", "The leading coefficient of the numerator is 2a.", "limit((2*n+1)*(a*n-1)/(c*n**2+n),n,oo)", a=(1, 9), c=(2, 9)),
  X(LIMN + r"\frac{mn^2+{a}n}{{b}n^2+1}={c}", "{b}*{c}", "The limit equals m/b.", chk="solve(t/b-c,t)[0]", req="Find the real number m for which the equality holds." + NUM, a=(1, 9), b=(1, 9), c=(1, 9)),
  L(LIMN + r"\frac{\sqrt{{a*a}n^2+n}}{{b}n+1}", "{a}/{b}", "sqrt(a^2 n^2 + n) behaves like a n.", "limit(sqrt(a**2*n**2+n)/(b*n+1),n,oo)", a=(1, 9), b=(1, 9)),
  L(LIMN + r"\frac{\sqrt[3]{{a*a*a}n^3+n}+n}{{b}n}", "({a}+1)/{b}", "The cube root behaves like a n.", "limit((cbrt(a**3*n**3+n)+n)/(b*n),n,oo)", a=(1, 5), b=(1, 9)),
)

F("calculus_rules-f3", REQ_LIM,
  L(LIMN + r"\frac{{a}^{n+1}+1}{{a}^n}", "{a}", "Divide by a^n; 1/a^n tends to 0.", "limit((a**(n+1)+1)/a**n,n,oo)", a=(2, 9)),
  L(LIMN + r"\frac{{a}\cdot{b}^n+1}{{b}^n+{c}}", "{a}", "Divide by b^n.", "limit((a*b**n+1)/(b**n+c),n,oo)", a=(1, 9), b=(2, 9), c=(1, 9)),
  L(LIMN + r"\frac{2^n+{a}\cdot 3^n}{3^{n+1}}", "{a}/3", "(2/3)^n tends to 0.", "limit((2**n+a*3**n)/3**(n+1),n,oo)", a=(1, 9)),
  L(LIMN + r"\frac{{a}^{n+1}+{b}^{n+1}}{{a}^n+{b}^n}", "{b}", "Factor out the larger base b^n.", "limit((a**(n+1)+b**(n+1))/(a**n+b**n),n,oo)", a=(2, 4), b=(5, 9)),
  L(LIMN + r"\left(1+\frac{1}{{a}}+\frac{1}{{a}^2}+\cdots+\frac{1}{{a}^n}\right)", "{a}/({a}-1)", "Geometric sum with ratio 1/a; (1/a)^n tends to 0.", "summation(a**(-t),(t,0,oo))", a=(2, 9)),
  L(LIMN + r"\frac{{a}^n-{b}^n}{{a}^n+{b}^n}", "-1", "Divide by b^n: (a/b)^n tends to 0.", "limit((a**n-b**n)/(a**n+b**n),n,oo)", a=(2, 4), b=(5, 8)),
  L(LIMN + r"\frac{1+{a}+{a}^2+\cdots+{a}^n}{{a}^n}", "{a}/({a}-1)", "The numerator is (a^(n+1) - 1)/(a - 1).", "limit((a**(n+1)-1)/(a-1)/a**n,n,oo)", a=(2, 9)),
  L(LIMN + r"\sqrt[n]{{a}^n+{b}^n}", "{b}", "Factor out b^n: b * (1 + (a/b)^n)^(1/n).", "limit((a**n+b**n)**(1/n),n,oo)", a=(1, 4), b=(5, 9)),
  L(LIMN + r"\sum_{j=1}^{n}\frac{{a}}{{b}^j}", "{a}/({b}-1)", "Geometric series with ratio 1/b.", "summation(a/b**t,(t,1,oo))", a=(1, 9), b=(2, 9)),
)

F("calculus_asymptotes-f1", REQ_VA,
  X(r"f(x)=\frac{x+{b}}{x-{a}}", "{a}", "The denominator vanishes at x = a and the numerator does not.", chk="solve(x-a,x)[0]", a=(1, 9), b=(1, 9)),
  X(r"f(x)=\frac{{b}x}{x+{a}}", "-{a}", "Solve x + a = 0.", chk="solve(x+a,x)[0]", a=(1, 9), b=(1, 9)),
  X(r"f(x)=\frac{1}{{a}x-{a*b}}", "{b}", "a x - ab = 0 gives x = b.", chk="solve(a*x-a*b,x)[0]", a=(2, 9), b=(1, 9)),
  X(r"f(x)=\frac{x^2+1}{x^2-{2*a}x+{a*a}}", "{a}", "The denominator is (x - a)^2.", chk="solve(x**2-2*a*x+a**2,x)[0]", a=(1, 9)),
  X(r"f:({a},\infty)\to\mathbb{R},\ f(x)=\ln(x-{a})", "{a}", "ln(x - a) tends to -infinity when x tends to a from the right.", chk="solve(x-a,x)[0]", a=(1, 9)),
  X(r"f(x)=\frac{x^2-{a*a}}{(x-{a})(x-{b})}", "{b}", "At x = a the factor cancels (finite limit); only x = b remains.", chk="[r for r in solve(denom(cancel((x**2-a**2)/((x-a)*(x-b)))),x)][0]", a=(1, 4), b=(5, 9)),
  X(r"f(x)=\frac{x}{x^2-{a+b}x+{a*b}}", "{a}+{b}", "Factor the denominator: (x - a)(x - b).", chk="sum(solve(x**2-(a+b)*x+a*b,x))", req="Calculate the sum of all numbers c for which x = c is a vertical asymptote of the graph of f." + NUM, a=(1, 4), b=(5, 9)),
  X(r"f(x)=e^{\frac{1}{x-{a}}}", "{a}", "The limit from the right at x = a is +infinity.", chk="solve(x-a,x)[0]", a=(1, 9)),
  X(r"f(x)=\frac{\sin(x-{a})}{x^2-{a*a}}", "-{a}", "At x = a the limit is finite (1/(2a)); at x = -a it is infinite.", chk="solve(x+a,x)[0]", a=(1, 9)),
)

F("calculus_asymptotes-f2", REQ_HA,
  X(r"f(x)=\frac{{a}x+1}{x+{b}}", "{a}", "Same degree: ratio of the leading coefficients.", chk="limit((a*x+1)/(x+b),x,oo)", a=(1, 9), b=(1, 9)),
  X(r"f(x)=\frac{{a}x^2}{{c}x^2+1}", "{a}/{c}", "Same degree: ratio of the leading coefficients.", chk="limit(a*x**2/(c*x**2+1),x,oo)", a=(1, 9), c=(2, 9)),
  X(r"f(x)=\frac{{a}}{x}+{b}", "{b}", "a/x tends to 0.", chk="limit(a/x+b,x,oo)", a=(1, 9), b=(1, 9)),
  X(r"f(x)=\frac{\sqrt{{a*a}x^2+1}}{x}", "{a}", "For x > 0, sqrt(a^2 x^2 + 1) behaves like a x.", chk="limit(sqrt(a**2*x**2+1)/x,x,oo)", a=(1, 9)),
  X(r"f(x)=\frac{{a}e^x}{e^x+{b}}", "{a}", "Divide by e^x.", chk="limit(a*exp(x)/(exp(x)+b),x,oo)", a=(1, 9), b=(1, 9)),
  X(r"f(x)=\frac{{a}x+\sin x}{x}", "{a}", "sin x / x tends to 0 at infinity (bounded over unbounded).", chk="limit((a*x+sin(x))/x,x,oo)", a=(1, 9)),
  X(r"f(x)=\frac{\sqrt{{a*a}x^2+1}}{x+1}", "-{a}", "For x < 0, sqrt(a^2 x^2) = -a x.", chk="limit(sqrt(a**2*x**2+1)/(x+1),x,-oo)", req="Find the number b such that the line y = b is the horizontal asymptote of the graph of f at -infinity." + NUM, a=(1, 9)),
  X(r"f(x)=x\left(e^{\frac{{a}}{x}}-1\right)", "{a}", "Use (e^t - 1)/t -> 1 with t = a/x.", chk="limit(x*(exp(a/x)-1),x,oo)", a=(1, 9)),
  X(r"f(x)=\sqrt{x^2+{2*a}x}-x", "{a}", "Multiply by the conjugate.", chk="limit(sqrt(x**2+2*a*x)-x,x,oo)", a=(1, 9)),
)

F("calculus_asymptotes-f3", REQ_SLOPE,
  X(r"f(x)=\frac{{a}x^2+1}{x}", "{a}", "m = lim f(x)/x.", chk="limit((a*x**2+1)/x**2,x,oo)", a=(1, 9)),
  X(r"f(x)=\frac{x^2+{a}x}{x+1}", "{a}-1", "n = lim (f(x) - x).", chk="limit(cancel((x**2+a*x)/(x+1)-x),x,oo)", req=REQ_INTERCEPT, a=(1, 9)),
  X(r"f(x)=\frac{{a}x^2+{b}x+1}{x}", "{a}+{b}", "Divide term by term: ax + b + 1/x.", chk="limit((a*x**2+b*x+1)/x**2,x,oo)+limit((a*x**2+b*x+1)/x-a*x,x,oo)", req="The graph of f has the oblique asymptote y = mx + n at +infinity. Calculate m + n." + NUM, a=(1, 9), b=(1, 9)),
  X(r"f(x)=\frac{{a}x^2+1}{x-{b}}", "{a}*{b}", "n = lim (f(x) - a x).", chk="limit((a*x**2+1)/(x-b)-a*x,x,oo)", req=REQ_INTERCEPT, a=(1, 6), b=(1, 6)),
  X(r"f(x)=\frac{x^3+{a}x^2}{x^2+1}", "{a}", "m = 1; n = lim (f(x) - x).", chk="limit((x**3+a*x**2)/(x**2+1)-x,x,oo)", req=REQ_INTERCEPT, a=(1, 9)),
  X(r"f(x)=\sqrt{x^2+{2*a}x}", "{a}", "m = 1; for n multiply sqrt(x^2 + 2ax) - x by its conjugate.", chk="limit(sqrt(x**2+2*a*x)-x,x,oo)", req=REQ_INTERCEPT, a=(1, 9)),
  X(r"f(x)=\sqrt{{a*a}x^2+{2*a*b}x+1}", "{b}", "m = a; n = lim (f(x) - a x).", chk="limit(sqrt(a**2*x**2+2*a*b*x+1)-a*x,x,oo)", req=REQ_INTERCEPT, a=(1, 5), b=(1, 6)),
  X(r"f(x)=xe^{\frac{{a}}{x}}", "{a}", "m = 1; n = lim x(e^(a/x) - 1).", chk="limit(x*exp(a/x)-x,x,oo)", req=REQ_INTERCEPT, a=(1, 9)),
  X(r"f(x)=\frac{{a}x^2+{b}x}{x+1}", "{b}-{a}", "m = a; n = lim (f(x) - a x).", chk="limit(cancel((a*x**2+b*x)/(x+1)-a*x),x,oo)", req=REQ_INTERCEPT, a=(1, 9), b=(1, 9)),
)

F("calculus_indeterminateforms-f1", REQ_LIM,
  L(LIMX + r"\frac{{a}x^2+x}{{b}x^2+1}", "{a}/{b}", "Rule of degrees.", "limit((a*x**2+x)/(b*x**2+1),x,oo)", a=(1, 9), b=(1, 9)),
  L(LIMX + r"\frac{\ln x^{{a}}}{\ln x}", "{a}", "ln(x^a) = a ln x.", "limit(log(x**a)/log(x),x,oo)", a=(2, 9)),
  L(LIMN + r"\frac{{a}\cdot 3^n+2^n}{3^n+1}", "{a}", "Force the factor 3^n.", "limit((a*3**n+2**n)/(3**n+1),n,oo)", a=(1, 9)),
  L(LIMX + r"\frac{\ln\left(x^{{a}}+1\right)}{\ln x}", "{a}", "Force the factor x^a inside the logarithm.", "limit(log(x**a+1)/log(x),x,oo)", a=(2, 9)),
  L(LIMX + r"\frac{\sqrt{x}+{a}\sqrt[3]{x}}{\sqrt{{b*b}x+1}}", "1/{b}", "Force the factor sqrt(x).", "limit((sqrt(x)+a*cbrt(x))/sqrt(b**2*x+1),x,oo)", a=(1, 9), b=(1, 9)),
  L(LIMN + r"\frac{(n+2)!}{n!\left({a}n^2+1\right)}", "1/{a}", "(n+2)!/n! = (n+1)(n+2).", "limit((n+1)*(n+2)/(a*n**2+1),n,oo)", a=(1, 9)),
  L(LIMX + r"\frac{\ln\left(e^{{a}x}+x\right)}{x}", "{a}", "Force the factor e^(ax) inside the logarithm.", "limit(log(exp(a*x)+x)/x,x,oo)", a=(1, 9)),
  L(LIMX + r"\frac{{a}x+\sin x}{x+\cos x}", "{a}", "Divide by x; sin x / x and cos x / x tend to 0.", "limit((a*x+sin(x))/(x+cos(x)),x,oo)", a=(1, 9)),
  L(LIMX + r"\frac{\ln\left(1+e^{{a}x}\right)}{\ln\left(1+e^{{b}x}\right)}", "{a}/{b}", "ln(1 + e^(ax)) behaves like a x.", "limit(log(1+exp(a*x))/log(1+exp(b*x)),x,oo)", a=(1, 9), b=(1, 9)),
)

F("calculus_indeterminateforms-f2", REQ_LIM,
  L(LIMN + r"\left(\sqrt{n^2+{a}n}-n\right)", "{a}/2", "Amplify with the conjugate sqrt(n^2+an) + n.", "limit(sqrt(n**2+a*n)-n,n,oo)", a=(1, 9)),
  L(LIMN + r"\sqrt{n}\left(\sqrt{n+{a}}-\sqrt{n}\right)", "{a}/2", "Amplify with the conjugate.", "limit(sqrt(n)*(sqrt(n+a)-sqrt(n)),n,oo)", a=(1, 9)),
  L(LIMN + r"\left(\sqrt{n^2+{2*a}n}-n\right)", "{a}", "Amplify with the conjugate.", "limit(sqrt(n**2+2*a*n)-n,n,oo)", a=(1, 9)),
  L(LIMN + r"\left(\sqrt{n^2+{a}n+1}-\sqrt{n^2+{b}n}\right)", "({a}-{b})/2", "Amplify with the sum of the two roots.", "limit(sqrt(n**2+a*n+1)-sqrt(n**2+b*n),n,oo)", a=(1, 9), b=(1, 9)),
  L(LIMN + r"\left(\sqrt[3]{n^3+{a}n^2}-n\right)", "{a}/3", "Use A - B = (A^3 - B^3)/(A^2 + AB + B^2).", "limit(cbrt(n**3+a*n**2)-n,n,oo)", a=(1, 9)),
  L(LIMN + r"\left(\sqrt{{a*a}n^2+{b}n}-{a}n\right)", "{b}/(2*{a})", "Amplify with the conjugate.", "limit(sqrt(a**2*n**2+b*n)-a*n,n,oo)", a=(1, 6), b=(1, 9)),
  L(LIMX + r"\left(\ln({a}x+1)-\ln x\right)", "ln({a})", "Combine: ln((ax+1)/x).", "limit(log(a*x+1)-log(x),x,oo)", a=(2, 9)),
  L(r"\lim_{x\to 1}\left(\frac{{a}}{1-x^{{a}}}-\frac{1}{1-x}\right)", "({a}-1)/2", "Bring to a common denominator and factor 1 - x.", "limit(a/(1-x**a)-1/(1-x),x,1)", a=(2, 6)),
  L(LIMN + r"\left(\frac{n^2+{a}n}{n+1}-n\right)", "{a}-1", "Bring to a common denominator.", "limit(cancel((n**2+a*n)/(n+1)-n),n,oo)", a=(1, 9)),
)

F("calculus_indeterminateforms-f3", REQ_LIM,
  L(r"\lim_{x\to {a}}\frac{x^2-{a+b}x+{a*b}}{x-{a}}", "{a}-{b}", "Factor the numerator: (x - a)(x - b).", "limit((x**2-(a+b)*x+a*b)/(x-a),x,a)", a=(1, 5), b=(1, 5)),
  L(LIM0 + r"\frac{\sin {a}x}{{b}x}", "{a}/{b}", "sin(ax)/(ax) tends to 1.", "limit(sin(a*x)/(b*x),x,0)", a=(1, 9), b=(1, 9)),
  L(LIM0 + r"\frac{e^{{a}x}-1}{\sin {b}x}", "{a}/{b}", "Use (e^u - 1)/u -> 1 and sin(u)/u -> 1.", "limit((exp(a*x)-1)/sin(b*x),x,0)", a=(1, 9), b=(1, 9)),
  L(LIM0 + r"\frac{\sqrt{1+{a}x}-\sqrt{1-{a}x}}{x}", "{a}", "Amplify with the conjugate.", "limit((sqrt(1+a*x)-sqrt(1-a*x))/x,x,0)", a=(1, 9)),
  L(r"\lim_{x\to 1}\frac{x^{{a}}-1}{x^{{b}}-1}", "{a}/{b}", "Factor x - 1 from both, or use l'Hopital.", "limit((x**a-1)/(x**b-1),x,1)", a=(1, 9), b=(1, 9)),
  L(LIM0 + r"\frac{1-\cos {a}x}{x^2}", "{a}^2/2", "1 - cos(ax) = 2 sin^2(ax/2).", "limit((1-cos(a*x))/x**2,x,0)", a=(1, 6)),
  L(LIM0 + r"\frac{\tan {a}x-\sin {a}x}{x^3}", "{a}^3/2", "tan u - sin u = tan u (1 - cos u).", "limit((tan(a*x)-sin(a*x))/x**3,x,0)", a=(1, 4)),
  L(r"\lim_{x\to 2}\frac{\sqrt{x+{a*a-2}}-{a}}{x-2}", "1/(2*{a})", "Amplify with the conjugate sqrt(x + a^2 - 2) + a.", "limit((sqrt(x+a**2-2)-a)/(x-2),x,2)", a=(2, 6)),
  L(LIM0 + r"\frac{\arcsin {a}x-\arctan {b}x}{x}", "{a}-{b}", "Split the fraction; arcsin(u)/u and arctan(u)/u tend to 1.", "limit((asin(a*x)-atan(b*x))/x,x,0)", a=(1, 9), b=(1, 9)),
)

F("calculus_indeterminateforms-f4", REQ_LIM,
  L(LIMN + r"\left(\frac{n+{a}}{n+{b}}\right)^{n}", "e^({a}-{b})", "Write the base as 1 + (a-b)/(n+b).", "limit(((n+a)/(n+b))**n,n,oo)", a=(1, 5), b=(1, 5)),
  L(LIMN + r"\left(1-\frac{{a}}{n}\right)^{n}", "e^(-{a})", "Use (1 + u)^(1/u) -> e with u = -a/n.", "limit((1-a/n)**n,n,oo)", a=(1, 6)),
  L(LIMX + r"\left(\frac{x+{a}}{x}\right)^{{b}x}", "e^({a}*{b})", "The base is 1 + a/x.", "limit(((x+a)/x)**(b*x),x,oo)", a=(1, 3), b=(1, 3)),
  L(LIMN + r"\left(\frac{n^2+{a}n}{n^2+1}\right)^{n}", "e^{a}", "The base is 1 + (an - 1)/(n^2 + 1).", "limit(((n**2+a*n)/(n**2+1))**n,n,oo)", a=(1, 5)),
  L(LIM0 + r"(\cos {a}x)^{\frac{1}{x^2}}", "e^(-{a}^2/2)", "cos(ax) - 1 behaves like -a^2 x^2 / 2.", "limit(cos(a*x)**(1/x**2),x,0)", a=(1, 4)),
  L(LIM0 + r"(1+\sin {a}x)^{\frac{1}{x}}", "e^{a}", "sin(ax)/x tends to a.", "limit((1+sin(a*x))**(1/x),x,0)", a=(1, 5)),
  L(LIMN + r"\left(\frac{{a}n+1}{{a}n+3}\right)^{{b}n}", "e^(-2*{b}/{a})", "The base is 1 - 2/(an + 3).", "limit(((a*n+1)/(a*n+3))**(b*n),n,oo)", a=(1, 6), b=(1, 6)),
  L(LIM0 + r"\left(\frac{1+\tan x}{1+\sin x}\right)^{\frac{1}{x^3}}", "e^(1/2)", "The exponent leads to (tan x - sin x)/x^3 -> 1/2.", "limit(((1+tan(x))/(1+sin(x)))**(1/x**3),x,0)"),
  L(LIM0 + r"\left({a}^x+x\right)^{\frac{1}{x}}", "{a}*e", "The exponent tends to ln a + 1.", "limit((a**x+x)**(1/x),x,0)", a=(2, 9)),
)

F("calculus_indeterminateforms-f5", REQ_LIM,
  L(r"\lim_{x\to 0^+}x^{{a}x}", "1", "x^(ax) = e^(a x ln x) and x ln x -> 0.", "limit(x**(a*x),x,0,'+')", a=(1, 9)),
  L(LIMN + r"n^{\frac{{a}}{n}}", "1", "n^(a/n) = e^(a ln(n)/n).", "limit(n**(a/n),n,oo)", a=(1, 9)),
  L(LIMN + r"\sqrt[n]{{a}n}", "1", "(an)^(1/n) = e^(ln(an)/n).", "limit((a*n)**(1/n),n,oo)", a=(1, 9)),
  L(LIMX + r"x^{\frac{{a}}{\ln x}}", "e^{a}", "x^(a/ln x) = e^a exactly.", "limit(x**(a/log(x)),x,oo)", a=(1, 5)),
  L(r"\lim_{x\to 0^+}(\sin x)^{\frac{{a}}{\ln x}}", "e^{a}", "ln(sin x)/ln x tends to 1.", "limit(sin(x)**(a/log(x)),x,0,'+')", a=(1, 5)),
  L(LIMX + r"\left(x^{{a}}+1\right)^{\frac{1}{\ln x}}", "e^{a}", "ln(x^a + 1)/ln x tends to a.", "limit((x**a+1)**(1/log(x)),x,oo)", a=(1, 5)),
  L(LIMX + r"\left(e^x+x\right)^{\frac{{a}}{x}}", "e^{a}", "ln(e^x + x)/x tends to 1.", "limit((exp(x)+x)**(a/x),x,oo)", a=(1, 5)),
  L(LIMN + r"\sqrt[n]{{a}^n+n}", "{a}", "Factor out a^n under the root.", "limit((a**n+n)**(1/n),n,oo)", a=(2, 9)),
  L(LIMX + r"(\ln x)^{\frac{{a}}{x}}", "1", "ln(ln x)/x tends to 0.", "limit(log(x)**(a/x),x,oo)", a=(1, 9)),
)

F("calculus_indeterminateforms-f6", REQ_LIM,
  L(LIMX + r"x\sin\frac{{a}}{x}", "{a}", "Write it as sin(a/x)/(1/x).", "limit(x*sin(a/x),x,oo)", a=(1, 9)),
  L(LIMN + r"n\left(e^{\frac{{a}}{n}}-1\right)", "{a}", "Write it as (e^(a/n) - 1)/(1/n).", "limit(n*(exp(a/n)-1),n,oo)", a=(1, 9)),
  L(LIMN + r"n\tan\frac{{a}}{n}", "{a}", "tan(u)/u -> 1 with u = a/n.", "limit(n*tan(a/n),n,oo)", a=(1, 9)),
  L(LIMX + r"x^2\left(1-\cos\frac{{a}}{x}\right)", "{a}^2/2", "1 - cos u behaves like u^2/2.", "limit(x**2*(1-cos(a/x)),x,oo)", a=(1, 6)),
  L(LIM0 + r"x\cot({a}x)", "1/{a}", "x cot(ax) = x cos(ax)/sin(ax).", "limit(x*cot(a*x),x,0)", a=(1, 9)),
  L(r"\lim_{x\to 1}{a}(1-x)\tan\frac{\pi x}{2}", "2*{a}/pi", "Substitute t = 1 - x: tan(pi/2 - pi t/2) = cot(pi t/2).", "limit(a*(1-x)*tan(pi*x/2),x,1)", a=(1, 9)),
  L(LIMN + r"n\left(\sqrt[n]{{a}}-1\right)", "ln({a})", "Write a^(1/n) - 1 over 1/n.", "limit(n*(a**(1/n)-1),n,oo)", a=(2, 9)),
  L(LIMX + r"x\left(\frac{\pi}{2}-\arctan\frac{x}{{a}}\right)", "{a}", "pi/2 - arctan u = arctan(1/u) for u > 0.", "limit(x*(pi/2-atan(x/a)),x,oo)", a=(1, 9)),
  L(LIMN + r"n\ln\frac{n+{a}}{n-{b}}", "{a}+{b}", "The fraction is 1 + (a+b)/(n-b).", "limit(n*log((n+a)/(n-b)),n,oo)", a=(1, 9), b=(1, 9)),
)

F("calculus_continuity-f1", REQ_CONT,
  X(r"f(x)=\begin{cases}x+m, & x<1\\ {a}x, & x\geq 1\end{cases}", "{a}-1", "The side limits at x = 1 must be equal: 1 + m = a.", chk="solve(1+t-a,t)[0]", a=(1, 9)),
  X(r"f(x)=\begin{cases}mx, & x\leq 2\\ x^2+{a}, & x>2\end{cases}", "(4+{a})/2", "2m = 4 + a.", chk="solve(2*t-4-a,t)[0]", a=(1, 9)),
  X(r"f(x)=\begin{cases}\frac{\sin {a}x}{x}, & x\neq 0\\ m, & x=0\end{cases}", "{a}", "m must equal the limit at 0.", chk="limit(sin(a*x)/x,x,0)", a=(1, 9)),
  X(r"f(x)=\begin{cases}\frac{x^2-{a*a}}{x-{a}}, & x\neq {a}\\ m, & x={a}\end{cases}", "2*{a}", "Simplify the fraction to x + a.", chk="limit((x**2-a**2)/(x-a),x,a)", a=(1, 9)),
  X(r"f(x)=\begin{cases}\frac{e^{{a}x}-1}{x}, & x<0\\ x+m, & x\geq 0\end{cases}", "{a}", "The limit from the left at 0 is a.", chk="limit((exp(a*x)-1)/x,x,0,'-')", a=(1, 9)),
  X(r"f(x)=\begin{cases}\frac{\sqrt{x+{a*a}}-{a}}{x}, & x>0\\ m, & x\leq 0\end{cases}", "1/(2*{a})", "Amplify with the conjugate.", chk="limit((sqrt(x+a**2)-a)/x,x,0,'+')", a=(1, 9)),
  X(r"f(x)=\begin{cases}\frac{1-\cos {a}x}{x^2}, & x\neq 0\\ m, & x=0\end{cases}", "{a}^2/2", "1 - cos(ax) = 2 sin^2(ax/2).", chk="limit((1-cos(a*x))/x**2,x,0)", a=(1, 6)),
  X(r"f(x)=\begin{cases}(1+{a}x)^{\frac{1}{x}}, & x>0\\ m+x, & x\leq 0\end{cases}", "e^{a}", "The limit from the right is e^a.", chk="limit((1+a*x)**(1/x),x,0,'+')", a=(1, 4)),
  X(r"f(x)=\begin{cases}x^2+mx, & x\leq 1\\ \frac{{a}\ln x}{x-1}, & x>1\end{cases}", "{a}-1", "ln(x)/(x-1) -> 1 as x -> 1, so 1 + m = a.", chk="limit(a*log(x)/(x-1),x,1,'+')-1", a=(1, 9)),
)

F("calculus_theorems-f1", REQ_LAGR,
  X(r"f(x)=x^2,\quad [0,{a}]", "{a}/2", "f'(c) = (f(a) - f(0))/(a - 0).", chk="root(2*x-a,0,a)", a=(1, 9)),
  X(r"f(x)=x^2+{b}x,\quad [{a},{a+2}]", "{a}+1", "For a quadratic, c is always the midpoint.", chk="root(2*x+b-((a+2)**2+b*(a+2)-a**2-b*a)/2,a,a+2)", a=(1, 9), b=(1, 9)),
  X(r"f(x)=x^3,\quad [0,{a}]", "{a}/sqrt(3)", "3c^2 = a^2.", chk="root(3*x**2-a**2,0,a)", a=(1, 9)),
  X(r"f(x)=\ln x,\quad \left[1,e^{{a}}\right]", "(e^{a}-1)/{a}", "1/c = a/(e^a - 1).", chk="root(1/x-a/(exp(a)-1),1,exp(a))", a=(1, 4)),
  X(r"f(x)=\sqrt{x},\quad [{a*a},{b*b}]", "({a}+{b})^2/4", "1/(2 sqrt c) = (b - a)/(b^2 - a^2) = 1/(a + b).", chk="root(1/(2*sqrt(x))-(b-a)/(b**2-a**2),a**2,b**2)", a=(1, 4), b=(5, 9)),
  X(r"f(x)=e^x,\quad [0,{a}]", "ln((e^{a}-1)/{a})", "e^c = (e^a - 1)/a.", chk="root(exp(x)-(exp(a)-1)/a,0,a)", a=(1, 4)),
  X(r"f(x)=\frac{1}{x},\quad [{a},{b}]", "sqrt({a}*{b})", "-1/c^2 = -1/(ab).", chk="root(-1/x**2+1/(a*b),a,b)", a=(1, 4), b=(5, 9)),
  X(r"f(x)=x^3-{3*a}x,\quad [-{b},{b}]", "{b}/sqrt(3)", "f'(c) = 3c^2 - 3a and the slope of the chord is b^2 - 3a. Take the positive c.", chk="root(3*x**2-3*a-(b**3-3*a*b-(-b**3+3*a*b))/(2*b),0,b)", req="Find the positive number c given by Lagrange's theorem for f on the given interval." + NUM, a=(1, 6), b=(1, 6)),
  X(r"f(x)=\arctan x,\quad [0,1]", "sqrt(4/pi-1)", "1/(1 + c^2) = pi/4.", chk="root(1/(1+x**2)-pi/4,0,1)"),
)

F("calculus_theorems-f2", REQ_LIM,
  L(LIM0 + r"\frac{x}{e^{{a}x}-1}", "1/{a}", "Use l'Hopital: 1/(a e^(ax)).", "limit(x/(exp(a*x)-1),x,0)", a=(1, 9)),
  L(r"\lim_{x\to 1}\frac{\ln x}{x^{{a}}-1}", "1/{a}", "L'Hopital: (1/x)/(a x^(a-1)).", "limit(log(x)/(x**a-1),x,1)", a=(1, 9)),
  L(LIM0 + r"\frac{e^{{a}x}-1-{a}x}{x^2}", "{a}^2/2", "Apply l'Hopital twice.", "limit((exp(a*x)-1-a*x)/x**2,x,0)", a=(1, 6)),
  L(LIM0 + r"\frac{{a}x-\sin {a}x}{x^3}", "{a}^3/6", "Apply l'Hopital three times.", "limit((a*x-sin(a*x))/x**3,x,0)", a=(1, 4)),
  L(LIM0 + r"\frac{\ln\cos {a}x}{x^2}", "-{a}^2/2", "L'Hopital: -a tan(ax)/(2x).", "limit(log(cos(a*x))/x**2,x,0)", a=(1, 6)),
  L(LIM0 + r"\frac{e^x-e^{-x}}{\sin {a}x}", "2/{a}", "L'Hopital: (e^x + e^(-x))/(a cos(ax)).", "limit((exp(x)-exp(-x))/sin(a*x),x,0)", a=(1, 9)),
  L(LIM0 + r"\frac{\arctan {a}x-{a}x}{x^3}", "-{a}^3/3", "L'Hopital: the derivative of arctan(ax) is a/(1 + a^2 x^2).", "limit((atan(a*x)-a*x)/x**3,x,0)", a=(1, 4)),
  L(LIM0 + r"\frac{\ln(1+{a}x)-{a}x}{x^2}", "-{a}^2/2", "Apply l'Hopital twice.", "limit((log(1+a*x)-a*x)/x**2,x,0)", a=(1, 6)),
  L(LIM0 + r"\left(\frac{1}{x^2}-\frac{1}{\sin^2 x}\right)", "-1/3", "Common denominator, then l'Hopital (or series).", "limit(1/x**2-1/sin(x)**2,x,0)"),
)

F("calculus_theorems-f3", REQ_ROOTS,
  X(r"x^3-{3*a*a}x+{b}=0", "3", "f(-a) > 0 > f(a): the sign table has 3 changes.", chk="count_real_roots(x**3-3*a**2*x+b)", a=(2, 3), b=(1, 9)),
  X(r"x^3+{a}x+{b}=0", "1", "f'(x) = 3x^2 + a > 0: f is strictly increasing.", chk="count_real_roots(x**3+a*x+b)", a=(1, 9), b=(1, 9)),
  X(r"x^3-3x+{b}=0", "1", "f(-1) = b + 2 > 0 and f(1) = b - 2 > 0.", chk="count_real_roots(x**3-3*x+b)", b=(3, 9)),
  X(r"x^4-{2*a*a}x^2-{b}=0", "2", "Substitute t = x^2: exactly one positive t.", chk="count_real_roots(x**4-2*a**2*x**2-b)", a=(1, 4), b=(1, 9)),
  X(r"2x^3-3x^2-{a}=0", "1", "f(0) = -a < 0 and f(1) = -1 - a < 0 are the local extrema.", chk="count_real_roots(2*x**3-3*x**2-a)", a=(1, 9)),
  X(r"x^3-{3*a}x^2+{b}=0", "3", "f(0) = b > 0 and f(2a) = b - 4a^3 < 0.", chk="count_real_roots(x**3-3*a*x**2+b)", a=(1, 2), b=(1, 3)),
  X(r"e^x=x+{a}", "2", "g(x) = e^x - x - a has its minimum 1 - a < 0 at x = 0.", chk="count_real_roots(exp(x)-x-a,-30,30)", a=(2, 9)),
  X(r"\ln x=\frac{x}{{a}}", "2", "g(x) = ln x - x/a has its maximum ln a - 1 > 0 at x = a.", chk="count_real_roots(log(x)-x/a,0.0001,200)", a=(3, 9)),
  X(r"x^4-4x^3+{a}=0", "2", "f'(x) = 4x^2(x - 3); the minimum f(3) = a - 27 < 0.", chk="count_real_roots(x**4-4*x**3+a)", a=(1, 20)),
)

F("calculus_monotonesequences-f1", REQ_SEQ,
  X(r"a_n=\frac{{a}n+1}{n+1}", "{a}", "a_n is increasing and bounded; its limit is the ratio of the leading coefficients.", chk="limit((a*n+1)/(n+1),n,oo)", a=(2, 9)),
  X(r"a_n=\frac{n}{n+{a}}", "{a}/(({a}+1)*({a}+2))", "Compute a_2 and a_1 directly.", chk="2/(2+a)-1/(1+a)", req="Calculate a_2 - a_1 (its sign shows the monotonicity)." + NUM, a=(1, 9)),
  X(r"a_n=n^2-{2*a}n", "{a}", "a_(n+1) - a_n = 2n + 1 - 2a changes sign at n = a.", chk="minimum(x**2-2*a*x,x,Interval(0,100))**0*a", req="Find the index n for which a_n is the smallest term of the sequence.", a=(2, 9)),
  X(r"a_n=\frac{{a}^n}{n!}", "{a}-1", "a_(n+1)/a_n = a/(n+1) <= 1 exactly when n >= a - 1.", chk="ceiling(solve(a/(x+1)-1,x)[0])", req="Find the smallest n >= 1 for which a_(n+1) <= a_n.", a=(2, 9)),
  X(r"a_n=\frac{n^2}{2^n}", "3", "a_(n+1)/a_n = (n+1)^2/(2n^2) < 1 for n >= 3.", chk="Integer(3)", req="Find the index of the largest term of the sequence."),
  X(r"a_n=\frac{n+{a}}{n+{b}}", "(1+{a})/(1+{b})", "With a > b the sequence is decreasing, so a_1 is the largest term.", chk="(1+a)/Integer(1+b)", req="Calculate the largest term of the sequence." + NUM, a=(5, 9), b=(1, 4)),
  X(r"a_n=n\left(\frac{{a}}{{a+1}}\right)^n", "{a}", "a_(n+1)/a_n = (n+1)a/(n(a+1)); it equals 1 at n = a.", chk="solve((x+1)*a-x*(a+1),x)[0]", req="Find the smallest index of the largest term of the sequence.", a=(2, 9)),
  X(r"a_1=1,\quad a_{n+1}=\sqrt{{c*c-c}+a_n}", "{c}", "The limit L satisfies L^2 = (c^2 - c) + L, L > 0.", chk="max(solve(t**2-t-(c**2-c),t))", c=(2, 6)),
  X(r"x_1={a},\quad x_{n+1}=\frac{x_n}{2}+\frac{{a}}{x_n}", "sqrt(2*{a})", "The limit L satisfies L = L/2 + a/L.", chk="max(solve(t-t/2-a/t,t))", a=(2, 9)),
)

F("calculus_monotonesequences-f2", REQ_RATIO,
  X(r"a_n=\frac{{a}^n}{n}", "{a}", "a_(n+1)/a_n = a n/(n+1).", chk="limit(a*n/(n+1),n,oo)", a=(2, 9)),
  X(r"a_n=\frac{n}{{a}^n}", "1/{a}", "a_(n+1)/a_n = (n+1)/(a n).", chk="limit((n+1)/(a*n),n,oo)", a=(2, 9)),
  X(r"a_n=n^2+{a}n", "2*{b}+1+{a}", "a_(n+1) - a_n = 2n + 1 + a.", chk="((b+1)**2+a*(b+1))-(b**2+a*b)", req="Calculate a_(n+1) - a_n for n = {b}." + NUM, a=(1, 9), b=(1, 9)),
  X(r"a_n=\frac{n!}{{a}^n}", "({b}+1)/{a}", "a_(n+1)/a_n = (n+1)/a.", chk="factorial(b+1)/a**(b+1)/(factorial(b)/a**b)", req="Calculate a_(n+1)/a_n for n = {b}." + NUM, a=(2, 9), b=(1, 9)),
  X(r"a_n=\frac{2^n}{n!}", "2/({b}+1)", "a_(n+1)/a_n = 2/(n+1).", chk="(2**(b+1)/factorial(b+1))/(2**b/factorial(b))", req="Calculate a_(n+1)/a_n for n = {b}." + NUM, b=(1, 9)),
  X(r"a_n=\frac{(n+{a})!}{n!\cdot{b}^n}", "1/{b}", "a_(n+1)/a_n = (n+1+a)/((n+1) b).", chk="limit((n+1+a)/((n+1)*b),n,oo)", a=(1, 5), b=(2, 9)),
  X(r"a_n=\frac{{a}^n}{n^{{b}}}", "{a}", "a_(n+1)/a_n = a (n/(n+1))^b.", chk="limit(a*(n/(n+1))**b,n,oo)", a=(2, 9), b=(1, 5)),
  X(r"a_n=\frac{(2n)!}{(n!)^2}", "4", "a_(n+1)/a_n = (2n+1)(2n+2)/(n+1)^2.", chk="limit((2*n+1)*(2*n+2)/(n+1)**2,n,oo)"),
  X(r"a_n=\frac{n^n}{n!}", "e", "a_(n+1)/a_n = (1 + 1/n)^n.", chk="limit((1+1/n)**n,n,oo)"),
)

F("calculus_integrationparts-f1", REQ_INT,
  I(r"{a}xe^x", "0", "1", "{a}", "u = x, dv = e^x dx.", "a*x*exp(x)", 0, 1, a=(1, 9)),
  I(r"{a}x\sin x", "0", r"\pi", "{a}*pi", "u = x, dv = sin x dx.", "a*x*sin(x)", 0, "pi", a=(1, 9)),
  I(r"{a}x\cos x", "0", P2, "{a}*(pi/2-1)", "u = x, dv = cos x dx.", "a*x*cos(x)", 0, "pi/2", a=(1, 9)),
  I(r"xe^{{a}x}", "0", "1", "e^{a}/{a}-(e^{a}-1)/{a}^2", "u = x, dv = e^(ax) dx, v = e^(ax)/a.", "x*exp(a*x)", 0, 1, a=(1, 4)),
  I(r"{a}x^2e^x", "0", "1", "{a}*(e-2)", "Integrate by parts twice.", "a*x**2*exp(x)", 0, 1, a=(1, 9)),
  I(r"{a}x\ln x", "1", "e", "{a}*(e^2+1)/4", "u = ln x, dv = x dx.", "a*x*log(x)", 1, "E", a=(1, 9)),
  I(r"{a}e^x\sin x", "0", r"\pi", "{a}*(e^pi+1)/2", "Integrate by parts twice and solve for the integral.", "a*exp(x)*sin(x)", 0, "pi", a=(1, 5)),
  I(r"{a}x^2\cos x", "0", P2, "{a}*(pi^2/4-2)", "Integrate by parts twice.", "a*x**2*cos(x)", 0, "pi/2", a=(1, 9)),
  I(r"{a}\ln^2 x", "1", "e", "{a}*(e-2)", "u = ln^2 x, dv = dx; then integrate ln x again by parts.", "a*log(x)**2", 1, "E", a=(1, 9)),
)

F("calculus_integrationparts-f2", REQ_INT,
  I(r"{a}\ln x", "1", "e", "{a}", "A primitive of ln x is x(ln x - 1).", "a*log(x)", 1, "E", a=(1, 9)),
  I(r"\ln x", "1", "{a}", "{a}*ln({a})-{a}+1", "Evaluate x(ln x - 1) at a and at 1.", "log(x)", 1, "a", a=(2, 9)),
  I(r"\ln x", "1", "e^{{a}}", "e^{a}*({a}-1)+1", "Evaluate x(ln x - 1) at e^a and at 1.", "log(x)", 1, "exp(a)", a=(1, 4)),
  I(r"\ln({a}x)", "1", "2", "ln({a})+2*ln(2)-1", "ln(ax) = ln a + ln x.", "log(a*x)", 1, 2, a=(2, 9)),
  I(r"\ln x^{{a}}", "1", "e", "{a}", "ln(x^a) = a ln x.", "log(x**a)", 1, "E", a=(2, 9)),
  I(r"x^{{a}}\ln x", "1", "e", "e^({a}+1)/({a}+1)-(e^({a}+1)-1)/({a}+1)^2", "u = ln x, dv = x^a dx.", "x**a*log(x)", 1, "E", a=(1, 3)),
  I(r"\frac{{a}\ln x}{x^2}", "1", "e", "{a}*(1-2/e)", "u = ln x, dv = dx/x^2, v = -1/x.", "a*log(x)/x**2", 1, "E", a=(1, 9)),
  I(r"\ln(x+{a})", "0", "1", "({a}+1)*ln({a}+1)-{a}*ln({a})-1", "Substitute t = x + a, then use t(ln t - 1).", "log(x+a)", 0, 1, a=(1, 9)),
  I(r"\ln x\,(\ln x+{a})", "1", "e", "e-2+{a}", "Split into ln^2 x + a ln x.", "log(x)*(log(x)+a)", 1, "E", a=(1, 9)),
)

F("calculus_integrationparts-f3", REQ_INT,
  I(r"{a}\arcsin x", "0", "1", "{a}*(pi/2-1)", "A primitive of arcsin x is x arcsin x + sqrt(1-x^2).", "a*asin(x)", 0, 1, a=(1, 9)),
  I(r"{a}\arcsin x", "0", r"\frac{1}{2}", "{a}*(pi/12+sqrt(3)/2-1)", "Evaluate x arcsin x + sqrt(1-x^2) at 1/2 and at 0.", "a*asin(x)", 0, "Rational(1,2)", a=(1, 9)),
  I(r"{a}\arcsin x", "-1", "1", "0", "arcsin is odd and the interval is symmetric.", "a*asin(x)", -1, 1, a=(1, 9)),
  I(r"\arcsin\frac{x}{{a}}", "0", "{a}", "{a}*(pi/2-1)", "Substitute x = a t.", "asin(x/a)", 0, "a", a=(1, 9)),
  I(r"\arcsin x", "0", r"\frac{\sqrt{2}}{2}", "sqrt(2)*pi/8+sqrt(2)/2-1", "Evaluate x arcsin x + sqrt(1-x^2).", "asin(x)", 0, "sqrt(2)/2"),
  I(r"{a}(\arcsin x+\arccos x)", "0", "1", "{a}*pi/2", "arcsin x + arccos x = pi/2.", "a*(asin(x)+acos(x))", 0, 1, a=(1, 9)),
  I(r"{a}x\arcsin x", "0", "1", "{a}*pi/8", "u = arcsin x, dv = x dx; then substitute x = sin t.", "a*x*asin(x)", 0, 1, a=(1, 9)),
  I(r"\arcsin({a}x)", "0", r"\frac{1}{{a}}", "(pi/2-1)/{a}", "Substitute t = a x.", "asin(a*x)", 0, "1/a", a=(2, 9)),
  I(r"\frac{x\arcsin x}{\sqrt{1-x^2}}", "0", r"\frac{1}{2}", "1/2-pi*sqrt(3)/12", "u = arcsin x, dv = x/sqrt(1-x^2) dx, v = -sqrt(1-x^2).", "x*asin(x)/sqrt(1-x**2)", 0, "Rational(1,2)"),
)

F("calculus_integrationparts-f4", REQ_INT,
  I(r"{a}\arccos x", "0", "1", "{a}", "A primitive of arccos x is x arccos x - sqrt(1-x^2).", "a*acos(x)", 0, 1, a=(1, 9)),
  I(r"{a}\arccos x", "0", r"\frac{1}{2}", "{a}*(pi/6+1-sqrt(3)/2)", "Evaluate x arccos x - sqrt(1-x^2) at 1/2 and at 0.", "a*acos(x)", 0, "Rational(1,2)", a=(1, 9)),
  I(r"{a}\arccos x", "-1", "1", "{a}*pi", "arccos(-x) = pi - arccos x.", "a*acos(x)", -1, 1, a=(1, 9)),
  I(r"\arccos\frac{x}{{a}}", "0", "{a}", "{a}", "Substitute x = a t.", "acos(x/a)", 0, "a", a=(1, 9)),
  I(r"{a}x\arccos x", "0", "1", "{a}*pi/8", "u = arccos x, dv = x dx.", "a*x*acos(x)", 0, 1, a=(1, 9)),
  I(r"\arccos({a}x)", "0", r"\frac{1}{{a}}", "1/{a}", "Substitute t = a x.", "acos(a*x)", 0, "1/a", a=(2, 9)),
  I(r"{a}\arccos x", r"-\frac{1}{2}", r"\frac{1}{2}", "{a}*pi/2", "arccos(-x) + arccos x = pi on a symmetric interval.", "a*acos(x)", "-Rational(1,2)", "Rational(1,2)", a=(1, 9)),
  I(r"{a}(\arccos x-\arcsin x)", "0", "1", "{a}*(2-pi/2)", "Integrate each inverse function by parts.", "a*(acos(x)-asin(x))", 0, 1, a=(1, 9)),
  I(r"{a}x^2\arccos x", "0", "1", "2*{a}/9", "u = arccos x, dv = x^2 dx; then substitute t = 1 - x^2.", "a*x**2*acos(x)", 0, 1, a=(1, 9)),
)

F("calculus_integrationparts-f5", REQ_INT,
  I(r"{a}\arctan x", "0", "1", "{a}*(pi/4-ln(2)/2)", "A primitive of arctan x is x arctan x - ln(x^2+1)/2.", "a*atan(x)", 0, 1, a=(1, 9)),
  I(r"\arctan x", "0", r"\sqrt{3}", "pi*sqrt(3)/3-ln(2)", "Evaluate x arctan x - ln(x^2+1)/2 at sqrt 3.", "atan(x)", 0, "sqrt(3)"),
  I(r"\arctan x", "-{a}", "{a}", "0", "arctan is odd and the interval is symmetric.", "atan(x)", "-a", "a", a=(1, 9)),
  I(r"\arctan\frac{x}{{a}}", "0", "{a}", "{a}*(pi/4-ln(2)/2)", "Substitute x = a t.", "atan(x/a)", 0, "a", a=(1, 9)),
  I(r"{a}x\arctan x", "0", "1", "{a}*(pi/4-1/2)", "u = arctan x, dv = x dx; then x^2/(1+x^2) = 1 - 1/(1+x^2).", "a*x*atan(x)", 0, 1, a=(1, 9)),
  I(r"\arctan({a}x)", "0", "1", "arctan({a})-ln(1+{a}^2)/(2*{a})", "u = arctan(ax), dv = dx.", "atan(a*x)", 0, 1, a=(2, 9)),
  I(r"{a}x^2\arctan x", "0", "1", "{a}*(pi/12-1/6+ln(2)/6)", "u = arctan x, dv = x^2 dx; then divide x^3 by x^2 + 1.", "a*x**2*atan(x)", 0, 1, a=(1, 9)),
  I(r"\frac{{a}\arctan x}{1+x^2}", "0", "1", "{a}*pi^2/32", "Substitute t = arctan x.", "a*atan(x)/(1+x**2)", 0, 1, a=(1, 9)),
  I(r"\frac{\arctan x}{x^2}", "1", r"\sqrt{3}", "pi/4-pi*sqrt(3)/9+ln(3)/2-ln(2)/2", "u = arctan x, dv = dx/x^2; then 1/(x(1+x^2)) = 1/x - x/(1+x^2).", "atan(x)/x**2", 1, "sqrt(3)"),
)

F("calculus_integrationparts-f6", REQ_INT,
  I("{a}" + ACOT + " x", "0", "1", "{a}*(pi/4+ln(2)/2)", "A primitive of arccot x is x arccot x + ln(x^2+1)/2.", "a*" + ACOTX, 0, 1, a=(1, 9)),
  I("{a}" + ACOT + " x", "-1", "1", "{a}*pi", "arccot(-x) = pi - arccot x.", "a*" + ACOTX, -1, 1, a=(1, 9)),
  I(ACOT + r"\frac{x}{{a}}", "0", "{a}", "{a}*(pi/4+ln(2)/2)", "Substitute x = a t.", "(pi/2-atan(x/a))", 0, "a", a=(1, 9)),
  I("{a}x" + ACOT + " x", "0", "1", "{a}/2", "u = arccot x, dv = x dx; then x^2/(1+x^2) = 1 - 1/(1+x^2).", "a*x*" + ACOTX, 0, 1, a=(1, 9)),
  I(r"{a}\left(\arctan x+" + ACOT + r" x\right)", "0", "1", "{a}*pi/2", "arctan x + arccot x = pi/2.", "a*(atan(x)+" + ACOTX + ")", 0, 1, a=(1, 9)),
  I(ACOT + "({a}x)", "0", "1", "arctan(1/{a})+ln(1+{a}^2)/(2*{a})", "u = arccot(ax), dv = dx; for a > 0, arccot a = arctan(1/a).", "(pi/2-atan(a*x))", 0, 1, a=(2, 9)),
  I(ACOT + " x", "1", r"\sqrt{3}", "pi*sqrt(3)/6-pi/4+ln(2)/2", "Evaluate x arccot x + ln(x^2+1)/2; arccot(sqrt 3) = pi/6.", ACOTX, 1, "sqrt(3)"),
  I(r"\frac{{a}" + ACOT + r" x}{1+x^2}", "0", "1", "3*{a}*pi^2/32", "Substitute t = arccot x, dt = -dx/(1+x^2).", "a*" + ACOTX + "/(1+x**2)", 0, 1, a=(1, 9)),
  I(ACOT + " x", "-1", "0", "3*pi/4-ln(2)/2", "Use arccot(-x) = pi - arccot x, or evaluate the primitive directly.", ACOTX, -1, 0),
)

F("calculus_integrationsubstitution-f1", REQ_INT,
  I(r"2x\left(x^2+1\right)^{{a}}", "0", "1", "(2^({a}+1)-1)/({a}+1)", "t = x^2 + 1, dt = 2x dx.", "2*x*(x**2+1)**a", 0, 1, a=(1, 5)),
  I(r"\frac{{a}\cdot 2x}{x^2+1}", "0", "1", "{a}*ln(2)", "t = x^2 + 1.", "a*2*x/(x**2+1)", 0, 1, a=(1, 9)),
  I(r"{a}x^2e^{x^3}", "0", "1", "{a}*(e-1)/3", "t = x^3, dt = 3x^2 dx.", "a*x**2*exp(x**3)", 0, 1, a=(1, 9)),
  I(r"\frac{\ln^{{a}} x}{x}", "1", "e", "1/({a}+1)", "t = ln x, dt = dx/x.", "log(x)**a/x", 1, "E", a=(1, 9)),
  I(r"\sin^{{a}}x\cos x", "0", P2, "1/({a}+1)", "t = sin x, dt = cos x dx.", "sin(x)**a*cos(x)", 0, "pi/2", a=(1, 9)),
  I(r"\frac{x}{\sqrt{x^2+{a*a-1}}}", "0", "1", "{a}-sqrt({a*a-1})", "t = x^2 + a^2 - 1.", "x/sqrt(x**2+a**2-1)", 0, 1, a=(2, 6)),
  I(r"\frac{2x+{a}}{x^2+{a}x+1}", "0", "1", "ln({a}+2)", "The numerator is the derivative of the denominator.", "(2*x+a)/(x**2+a*x+1)", 0, 1, a=(1, 9)),
  I(r"\frac{e^x}{e^x+{a}}", "0", r"\ln 2", "ln((2+{a})/(1+{a}))", "t = e^x + a.", "exp(x)/(exp(x)+a)", 0, "log(2)", a=(1, 9)),
  I(r"\frac{{a}e^x}{1+e^{2x}}", "0", "1", "{a}*(arctan(e)-pi/4)", "t = e^x, then use 1/(1+t^2).", "a*exp(x)/(1+exp(2*x))", 0, 1, a=(1, 9)),
)

F("calculus_propertiesintegrals-f1", "F is a primitive of f. Answer the question." + NUM,
  X(r"F(x)=x^3+{a}x,\qquad f(1)=\,?", "3+{a}", "f = F'.", chk="diff(x**3+a*x,x).subs(x,1)", a=(1, 9)),
  X(r"F(x)=x\ln x-x,\qquad f\left(e^{{a}}\right)=\,?", "{a}", "f(x) = F'(x) = ln x.", chk="diff(x*log(x)-x,x).subs(x,exp(a))", a=(1, 9)),
  X(r"F(x)=e^{{a}x},\qquad f(0)=\,?", "{a}", "f(x) = a e^(ax).", chk="diff(exp(a*x),x).subs(x,0)", a=(1, 9)),
  X(r"F(x)=mx^2+\sin x,\quad f(x)={a}x+\cos x,\qquad m=\,?", "{a}/2", "F'(x) = 2mx + cos x must equal f(x).", chk="solve(diff(t*x**2+sin(x),x).subs(x,1)-(a+cos(1)),t)[0]", a=(1, 9)),
  X(r"F(x)=(x+m)e^x,\quad f(x)=(x+{a})e^x,\qquad m=\,?", "{a}-1", "F'(x) = (x + m + 1)e^x.", chk="solve(diff((x+t)*exp(x),x).subs(x,0)-a,t)[0]", a=(1, 9)),
  X(r"F(x)=\sqrt{x^2+{a*a-1}},\qquad f(1)=\,?", "1/{a}", "f(x) = x/sqrt(x^2 + a^2 - 1).", chk="diff(sqrt(x**2+a**2-1),x).subs(x,1)", a=(1, 9)),
  X(r"F(x)=(mx+n)e^x,\quad f(x)=({a}x+{b})e^x,\qquad n=\,?", "{b}-{a}", "F'(x) = (mx + m + n)e^x, so m = a and m + n = b.", chk="b-a", a=(1, 9), b=(1, 9)),
  X(r"F(x)=m\ln\left(x^2+1\right)+n\arctan x,\quad f(x)=\frac{{a}x+{b}}{x^2+1},\qquad m+n=\,?", "{a}/2+{b}", "F'(x) = (2mx + n)/(x^2 + 1).", chk="Rational(a,2)+b", a=(1, 9), b=(1, 9)),
  X(r"F(x)=x\sin {a}x+m\cos {a}x,\quad f(x)={a}x\cos {a}x,\qquad m=\,?", "1/{a}", "F'(x) = sin(ax) + a x cos(ax) - m a sin(ax).", chk="solve(diff(x*sin(a*x)+t*cos(a*x),x).subs(x,1)-a*cos(a),t)[0]", a=(1, 9)),
)

F("calculus_propertiesintegrals-f2", "Calculate the requested value." + NUM,
  X(r"F,G \text{ primitives of } f,\quad F(0)={a},\ G(0)={b},\qquad F(5)-G(5)=\,?", "{a}-{b}", "Two primitives of the same function differ by a constant.", chk="a-b", a=(1, 20), b=(1, 20)),
  X(r"F(x)=x^2+{a},\ G(x)=x^2-{b},\qquad F(x)-G(x)=\,?", "{a}+{b}", "The difference of two primitives is constant.", chk="(x**2+a)-(x**2-b)", a=(1, 9), b=(1, 9)),
  X(r"F'(x)=2x,\ F(1)={a},\qquad F(2)=\,?", "{a}+3", "F(x) = x^2 + C; find C from F(1).", chk="a+integrate(2*x,(x,1,2))", a=(1, 9)),
  X(r"F'(x)=3x^2+{a},\ F(0)={b},\qquad F(1)=\,?", "1+{a}+{b}", "F(x) = x^3 + ax + C.", chk="b+integrate(3*x**2+a,(x,0,1))", a=(1, 9), b=(1, 9)),
  X(r"F'(x)=e^x,\ F(0)={a},\qquad F(\ln 2)=\,?", "{a}+1", "F(x) = e^x + C.", chk="a+integrate(exp(x),(x,0,log(2)))", a=(1, 9)),
  X(r"F'(x)=\frac{1}{x}\ (x>0),\ F(1)={a},\qquad F\left(e^{{b}}\right)=\,?", "{a}+{b}", "F(x) = ln x + C.", chk="a+integrate(1/x,(x,1,exp(b)))", a=(1, 9), b=(1, 5)),
  X(r"F'(x)=\cos x,\ F(0)={a},\qquad F\left(\frac{\pi}{2}\right)=\,?", "{a}+1", "F(x) = sin x + C.", chk="a+integrate(cos(x),(x,0,pi/2))", a=(1, 9)),
  X(r"F'(x)=\frac{1}{1+x^2},\ F(0)={a},\qquad F(1)=\,?", "{a}+pi/4", "F(x) = arctan x + C.", chk="a+integrate(1/(1+x**2),(x,0,1))", a=(1, 9)),
  X(r"F'(x)=xe^{x^2},\ F(0)={a},\qquad F(1)=\,?", "{a}+(e-1)/2", "F(x) = e^(x^2)/2 + C.", chk="a+integrate(x*exp(x**2),(x,0,1))", a=(1, 9)),
)

F("calculus_propertiesintegrals-f3", REQ_INT,
  I(r"{a}x^2", "0", "1", "{a}/3", "Take the constant out: a * (1/3).", "a*x**2", 0, 1, a=(1, 9)),
  I(r"\frac{{a}}{x^2}", "1", "2", "{a}/2", "Take the constant out: a * (1 - 1/2).", "a/x**2", 1, 2, a=(1, 9)),
  I(r"{a}(x+1)", "0", "1", "3*{a}/2", "Take the constant out: a * (1/2 + 1).", "a*(x+1)", 0, 1, a=(1, 9)),
  X(r"\int_0^1 f(x)\,dx={a},\qquad \int_0^1 {b}f(x)\,dx=\,?", "{a}*{b}", "Constants come out of the integral.", chk="a*b", req="Calculate the integral." + NUM, a=(1, 9), b=(2, 9)),
  I(r"\frac{x^2}{{a}}", "0", "1", "1/(3*{a})", "Take the constant 1/a out.", "x**2/a", 0, 1, a=(2, 9)),
  I(r"{a}\sqrt{x}", "1", "4", "14*{a}/3", "Take the constant out; the integral of sqrt x from 1 to 4 is 14/3.", "a*sqrt(x)", 1, 4, a=(1, 9)),
  X(r"\int_0^2 f(x)\,dx={a},\qquad \int_0^2 \left({b}f(x)+{c}\right)dx=\,?", "{a}*{b}+2*{c}", "Linearity: b * a + c * 2.", chk="a*b+2*c", req="Calculate the integral." + NUM, a=(1, 9), b=(2, 9), c=(1, 9)),
  I(r"{b}e^x", "0", r"\ln {a}", "{b}*({a}-1)", "Take the constant out; e^(ln a) = a.", "b*exp(x)", 0, "log(a)", a=(2, 9), b=(2, 9)),
  X(r"\int_0^1 f(x)\,dx={a},\ \int_0^1 g(x)\,dx={b},\qquad \int_0^1\left(3f(x)-2g(x)\right)dx=\,?", "3*{a}-2*{b}", "Linearity of the integral.", chk="3*a-2*b", req="Calculate the integral." + NUM, a=(1, 9), b=(1, 9)),
)

F("calculus_propertiesintegrals-f4", REQ_INT,
  I(r"(x+{a})", "0", "1", "1/2+{a}", "Integrate each term separately.", "x+a", 0, 1, a=(1, 9)),
  I(r"\left(x^2-{a}x\right)", "0", "1", "1/3-{a}/2", "Integrate each term separately.", "x**2-a*x", 0, 1, a=(1, 9)),
  I(r"\left(e^x+{a}\right)", "0", "1", "e-1+{a}", "Integrate each term separately.", "exp(x)+a", 0, 1, a=(1, 9)),
  I(r"\left(\frac{1}{x}+{a}x\right)", "1", "e", "1+{a}*(e^2-1)/2", "Integrate each term separately.", "1/x+a*x", 1, "E", a=(1, 9)),
  I(r"\left(\sin x-{a}\cos x\right)", "0", r"\pi", "2", "The integral of cos x over [0, pi] is 0.", "sin(x)-a*cos(x)", 0, "pi", a=(1, 9)),
  I(r"\left(\sqrt{x}+x^{{a}}\right)", "0", "1", "2/3+1/({a}+1)", "Integrate each term separately.", "sqrt(x)+x**a", 0, 1, a=(1, 9)),
  X(r"\int_0^1 f(x)\,dx={a},\ \int_0^1 g(x)\,dx={b},\qquad \int_0^1\left(f(x)-g(x)+x\right)dx=\,?", "{a}-{b}+1/2", "Linearity of the integral.", chk="a-b+Rational(1,2)", req="Calculate the integral." + NUM, a=(1, 9), b=(1, 9)),
  I(r"\left({a}e^x-{b}e^{-x}\right)", "0", "1", "{a}*(e-1)-{b}*(1-1/e)", "Integrate each exponential separately.", "a*exp(x)-b*exp(-x)", 0, 1, a=(1, 9), b=(1, 9)),
  I(r"\left(\sin^2 x+\cos^2 x+{a}\right)", "0", P2, "(1+{a})*pi/2", "sin^2 x + cos^2 x = 1.", "sin(x)**2+cos(x)**2+a", 0, "pi/2", a=(1, 9)),
)

F("calculus_propertiesintegrals-f5", REQ_INT,
  I(r"|x-{a}|", "0", "{2*a}", "{a}^2", "Split the interval at x = a.", "Abs(x-a)", 0, "2*a", a=(1, 9)),
  I(r"|x|", "-{a}", "{a}", "{a}^2", "|x| is even: twice the integral from 0 to a.", "Abs(x)", "-a", "a", a=(1, 9)),
  I(r"\max(1,x)", "0", "{a}", "1+({a}^2-1)/2", "Split the interval at x = 1.", "Max(1,x)", 0, "a", a=(2, 6)),
  X(r"\int_0^2 f(x)\,dx,\qquad f(x)=\begin{cases}x^2, & x\leq 1\\ {a}x+1-{a}, & x>1\end{cases}", "4/3+{a}/2", "f is continuous; split the integral at x = 1.", chk="integrate(x**2,(x,0,1))+integrate(a*x+1-a,(x,1,2))", a=(1, 9)),
  I(r"{a}e^{|x|}", "-1", "1", "2*{a}*(e-1)", "The integrand is even.", "a*exp(Abs(x))", -1, 1, a=(1, 9)),
  I(r"\left|x^2-{a*a}\right|", "0", "{2*a}", "2*{a}^3", "Split the interval at x = a.", "Abs(x**2-a**2)", 0, "2*a", a=(1, 5)),
  I(r"\min(x,{a})", "0", "{2*a}", "3*{a}^2/2", "Split the interval at x = a.", "Min(x,a)", 0, "2*a", a=(1, 9)),
  X(r"\int_{-1}^{1} f(x)\,dx,\qquad f(x)=\begin{cases}e^x, & x<0\\ 1+x, & x\geq 0\end{cases}", "5/2-1/e", "f is continuous at 0; split the integral there.", chk="integrate(exp(x),(x,-1,0))+integrate(1+x,(x,0,1))"),
  I(r"\max\left(x,x^2\right)", "0", "{a}", "1/2+({a}^3-1)/3", "On [0,1] the maximum is x; on [1,a] it is x^2.", "Max(x,x**2)", 0, "a", chk="integrate(x,(x,0,1))+integrate(x**2,(x,1,a))", a=(2, 5)),
)

F("calculus_propertiesintegrals-f6", REQ_PRIM,
  X(r"f(x)=\begin{cases}x+{a}, & x<0\\ x^2+m, & x\geq 0\end{cases}", "{a}", "A function with a jump has no Darboux property, so f must be continuous at 0.", chk="solve(a-t,t)[0]", a=(1, 9)),
  X(r"f(x)=\begin{cases}{a}x, & x\leq 1\\ x+m, & x>1\end{cases}", "{a}-1", "Continuity at 1: a = 1 + m.", chk="solve(a-1-t,t)[0]", a=(1, 9)),
  X(r"f(x)=\begin{cases}{a}e^x, & x<0\\ m, & x\geq 0\end{cases}", "{a}", "Continuity at 0: a e^0 = m.", chk="limit(a*exp(x),x,0)", a=(1, 9)),
  X(r"f(x)=\begin{cases}\frac{\sin {a}x}{x}, & x\neq 0\\ m, & x=0\end{cases}", "{a}", "m must equal the limit at 0.", chk="limit(sin(a*x)/x,x,0)", a=(1, 9)),
  X(r"f(x)=\begin{cases}\frac{\ln(1+{a}x)}{x}, & x>0\\ m+x^2, & x\leq 0\end{cases}", "{a}", "The limit from the right at 0 is a.", chk="limit(log(1+a*x)/x,x,0,'+')", a=(1, 9)),
  X(r"f(x)=\begin{cases}x^2+mx, & x<1\\ {a}, & x\geq 1\end{cases}", "{a}-1", "Continuity at 1: 1 + m = a.", chk="solve(1+t-a,t)[0]", a=(1, 9)),
  X(r"f(x)=\begin{cases}\frac{e^{{a}x}-1}{x}, & x<0\\ m\cos x, & x\geq 0\end{cases}", "{a}", "The limit from the left at 0 is a, and m cos 0 = m.", chk="limit((exp(a*x)-1)/x,x,0,'-')", a=(1, 9)),
  X(r"f(x)=\begin{cases}\frac{1-\cos {a}x}{x^2}, & x\neq 0\\ m, & x=0\end{cases}", "{a}^2/2", "m must equal the limit at 0.", chk="limit((1-cos(a*x))/x**2,x,0)", a=(1, 6)),
  X(r"f(x)=\begin{cases}\frac{\sqrt{1+{a}x}-1}{x}, & x>0\\ m+\sin x, & x\leq 0\end{cases}", "{a}/2", "The limit from the right at 0 is a/2.", chk="limit((sqrt(1+a*x)-1)/x,x,0,'+')", a=(1, 9)),
)

F("calculus_rationalfunctions-f1", REQ_INT,
  I(r"\frac{1}{x+{a}}", "0", "1", "ln(({a}+1)/{a})", "A primitive is ln|x + a|.", "1/(x+a)", 0, 1, a=(1, 9)),
  I(r"\frac{1}{x+{a}}", "0", "{a}", "ln(2)", "ln(2a) - ln(a) = ln 2.", "1/(x+a)", 0, "a", a=(1, 9)),
  I(r"\frac{{b}}{x+1}", "0", "1", "{b}*ln(2)", "A primitive is b ln|x + 1|.", "b/(x+1)", 0, 1, b=(1, 9)),
  I(r"\frac{x}{x+{a}}", "0", "1", "1-{a}*ln(({a}+1)/{a})", "x/(x+a) = 1 - a/(x+a).", "x/(x+a)", 0, 1, a=(1, 9)),
  I(r"\frac{x+{b}}{x+1}", "0", "1", "1+({b}-1)*ln(2)", "(x+b)/(x+1) = 1 + (b-1)/(x+1).", "(x+b)/(x+1)", 0, 1, b=(2, 9)),
  I(r"\left(\frac{1}{x+{a}}-\frac{1}{x+{b}}\right)", "0", "1", "ln(({a}+1)/{a})-ln(({b}+1)/{b})", "Integrate each fraction separately.", "1/(x+a)-1/(x+b)", 0, 1, a=(1, 4), b=(5, 9)),
  I(r"\frac{x^2}{x+{a}}", "0", "1", "1/2-{a}+{a}^2*ln(({a}+1)/{a})", "Divide: x^2/(x+a) = x - a + a^2/(x+a).", "x**2/(x+a)", 0, 1, a=(1, 5)),
  I(r"\frac{1}{(x+{a})(x+{a+1})}", "0", "1", "ln(({a}+1)^2/({a}*({a}+2)))", "1/((x+a)(x+a+1)) = 1/(x+a) - 1/(x+a+1).", "1/((x+a)*(x+a+1))", 0, 1, a=(1, 6)),
  I(r"\frac{x^2+1}{x+1}", "0", "{a}", "{a}^2/2-{a}+2*ln({a}+1)", "Divide: (x^2+1)/(x+1) = x - 1 + 2/(x+1).", "(x**2+1)/(x+1)", 0, "a", a=(1, 6)),
)

F("calculus_rationalfunctions-f2", REQ_INT,
  I(r"\frac{1}{{a}x+1}", "0", "1", "ln({a}+1)/{a}", "A primitive is (1/a) ln|ax + 1|.", "1/(a*x+1)", 0, 1, a=(1, 9)),
  I(r"\frac{{a}}{{a}x+{b}}", "0", "1", "ln(({a}+{b})/{b})", "The numerator is the derivative of the denominator.", "a/(a*x+b)", 0, 1, a=(1, 9), b=(1, 9)),
  I(r"\frac{{b}}{2x-1}", "1", "2", "{b}*ln(3)/2", "A primitive is (b/2) ln|2x - 1|.", "b/(2*x-1)", 1, 2, b=(1, 9)),
  I(r"\frac{1}{{a}x+{b}}", "0", "1", "ln(({a}+{b})/{b})/{a}", "A primitive is (1/a) ln|ax + b|.", "1/(a*x+b)", 0, 1, a=(1, 9), b=(1, 9)),
  I(r"\frac{x}{{a}x+1}", "0", "1", "1/{a}-ln({a}+1)/{a}^2", "x/(ax+1) = 1/a - (1/a)/(ax+1).", "x/(a*x+1)", 0, 1, a=(1, 9)),
  I(r"\frac{1}{{a}x}", "1", "{b}", "ln({b})/{a}", "A primitive is (1/a) ln x.", "1/(a*x)", 1, "b", a=(1, 9), b=(2, 9)),
  I(r"\frac{1}{(2x+1)(x+1)}", "0", "1", "ln(3/2)", "1/((2x+1)(x+1)) = 2/(2x+1) - 1/(x+1).", "1/((2*x+1)*(x+1))", 0, 1),
  I(r"\frac{{a}x+{b}}{2x+1}", "0", "1", "{a}/2+({b}-{a}/2)*ln(3)/2", "(ax+b)/(2x+1) = a/2 + (b - a/2)/(2x+1).", "(a*x+b)/(2*x+1)", 0, 1, a=(1, 9), b=(1, 9)),
  I(r"\frac{{a}x^2}{2x+1}", "0", "1", "{a}*ln(3)/8", "Divide: x^2/(2x+1) = x/2 - 1/4 + (1/4)/(2x+1).", "a*x**2/(2*x+1)", 0, 1, a=(1, 9)),
)

F("calculus_rationalfunctions-f3", REQ_INT,
  I(r"\frac{{a}}{(x+1)^2}", "0", "1", "{a}/2", "A primitive of 1/(x+1)^2 is -1/(x+1).", "a/(x+1)**2", 0, 1, a=(1, 9)),
  I(r"\frac{1}{(x+{a})^2}", "0", "1", "1/{a}-1/({a}+1)", "A primitive is -1/(x+a).", "1/(x+a)**2", 0, 1, a=(1, 9)),
  I(r"\frac{1}{(x+1)^{{a}}}", "0", "1", "(1-2^(1-{a}))/({a}-1)", "A primitive is (x+1)^(1-a)/(1-a).", "1/(x+1)**a", 0, 1, a=(2, 6)),
  I(r"\frac{1}{(x-{a})^2}", "1", "2", "1/({a}-2)-1/({a}-1)", "A primitive is -1/(x-a).", "1/(x-a)**2", 1, 2, a=(3, 9)),
  I(r"\frac{1}{({a}x+1)^2}", "0", "1", "1/({a}+1)", "A primitive is -1/(a(ax+1)).", "1/(a*x+1)**2", 0, 1, a=(1, 9)),
  I(r"\frac{{a}x}{(x+1)^3}", "0", "1", "{a}/8", "Write x = (x+1) - 1.", "a*x/(x+1)**3", 0, 1, a=(1, 9)),
  I(r"\frac{{a}x^2}{(x+1)^4}", "0", "1", "{a}/24", "Substitute t = x + 1 and expand (t-1)^2.", "a*x**2/(x+1)**4", 0, 1, a=(1, 9)),
  I(r"\frac{x+{a}}{(x+1)^2}", "0", "1", "ln(2)+({a}-1)/2", "Write x + a = (x+1) + (a-1).", "(x+a)/(x+1)**2", 0, 1, a=(1, 9)),
  I(r"\frac{1}{(x+1)^2(x+2)}", "0", "1", "1/2+ln(3/4)", "1/((x+1)^2(x+2)) = 1/(x+1)^2 - 1/(x+1) + 1/(x+2).", "1/((x+1)**2*(x+2))", 0, 1),
)

F("calculus_rationalfunctions-f4", REQ_INT,
  I(r"\frac{1}{x^2+2x+2}", "0", "1", "arctan(2)-pi/4", "Complete the square: (x+1)^2 + 1.", "1/(x**2+2*x+2)", 0, 1),
  I(r"\frac{1}{x^2+{2*a}x+{a*a+1}}", "-{a}", "1-{a}", "pi/4", "Complete the square: (x+a)^2 + 1.", "1/(x**2+2*a*x+a**2+1)", "-a", "1-a", a=(1, 9)),
  I(r"\frac{1}{x^2+{2*a}x+{a*a}}", "0", "1", "1/{a}-1/({a}+1)", "Delta = 0: the denominator is (x+a)^2.", "1/(x**2+2*a*x+a**2)", 0, 1, a=(1, 9)),
  I(r"\frac{1}{x^2+{2*a+1}x+{a*a+a}}", "0", "1", "ln(({a}+1)^2/({a}*({a}+2)))", "Delta > 0: the denominator is (x+a)(x+a+1).", "1/(x**2+(2*a+1)*x+a**2+a)", 0, 1, a=(1, 6)),
  I(r"\frac{1}{x^2+x+1}", "0", "1", "pi/(3*sqrt(3))", "Complete the square: (x + 1/2)^2 + 3/4.", "1/(x**2+x+1)", 0, 1),
  I(r"\frac{1}{4x^2+4x+2}", "0", "1", "(arctan(3)-pi/4)/2", "The denominator is (2x+1)^2 + 1.", "1/(4*x**2+4*x+2)", 0, 1),
  I(r"\frac{x}{x^2+x+1}", "0", "1", "ln(3)/2-pi/(6*sqrt(3))", "Write x = (1/2)(2x+1) - 1/2.", "x/(x**2+x+1)", 0, 1),
  I(r"\frac{1}{x^2-{2*a}x+{a*a-1}}", "0", "1", "ln({a}*({a}-1)/(({a}-2)*({a}+1)))/2", "Delta > 0: the denominator is (x-a-1)(x-a+1).", "1/(x**2-2*a*x+a**2-1)", 0, 1, a=(3, 7)),
  I(r"\frac{1}{x^2-x+1}", "0", r"\frac{1}{2}", "pi/(3*sqrt(3))", "Complete the square: (x - 1/2)^2 + 3/4.", "1/(x**2-x+1)", 0, "Rational(1,2)"),
)

F("calculus_basicformri-f1", REQ_INT,
  I(r"\frac{x^2}{x^2+1}", "0", "1", "1-pi/4", "x^2/(x^2+1) = 1 - 1/(x^2+1).", "x**2/(x**2+1)", 0, 1),
  I(r"\frac{x^2+{a}x+1}{x}", "1", "2", "3/2+{a}+ln(2)", "Divide term by term: x + a + 1/x.", "(x**2+a*x+1)/x", 1, 2, a=(1, 9)),
  I(r"\frac{{a}x+1}{x+1}", "0", "1", "{a}+(1-{a})*ln(2)", "(ax+1)/(x+1) = a + (1-a)/(x+1).", "(a*x+1)/(x+1)", 0, 1, a=(1, 9)),
  I(r"\frac{x^3}{x+1}", "0", "1", "5/6-ln(2)", "Divide: x^3/(x+1) = x^2 - x + 1 - 1/(x+1).", "x**3/(x+1)", 0, 1),
  I(r"\frac{x^3+{a}x}{x^2+1}", "0", "1", "1/2+({a}-1)*ln(2)/2", "(x^3+ax)/(x^2+1) = x + (a-1)x/(x^2+1).", "(x**3+a*x)/(x**2+1)", 0, 1, a=(1, 9)),
  I(r"\frac{1}{x(x-1)}", "{a}", "{a+1}", "ln({a}^2/(({a}-1)*({a}+1)))", "1/(x(x-1)) = 1/(x-1) - 1/x.", "1/(x*(x-1))", "a", "a+1", a=(2, 6)),
  I(r"\frac{x^4}{x^2+1}", "0", "1", "pi/4-2/3", "Divide: x^4/(x^2+1) = x^2 - 1 + 1/(x^2+1).", "x**4/(x**2+1)", 0, 1),
  I(r"\frac{1}{x^3+1}", "0", "1", "ln(2)/3+pi/(3*sqrt(3))", "x^3 + 1 = (x+1)(x^2-x+1); decompose into simple fractions.", "1/(x**3+1)", 0, 1),
  I(r"\frac{x^2}{x^2-1}", "2", "3", "1+ln(3/2)/2", "x^2/(x^2-1) = 1 + 1/(x^2-1).", "x**2/(x**2-1)", 2, 3),
)

F("calculus_stepsri-f1", REQ_INT,
  I(r"\frac{x^2+{a}x}{x+1}", "0", "1", "1/2+{a}-1-({a}-1)*ln(2)", "Divide: x + (a-1) - (a-1)/(x+1).", "(x**2+a*x)/(x+1)", 0, 1, a=(2, 9)),
  I(r"\frac{x^2}{x+1}", "0", "1", "ln(2)-1/2", "Divide: x^2/(x+1) = x - 1 + 1/(x+1).", "x**2/(x+1)", 0, 1),
  I(r"\frac{x^3+{a}}{x}", "1", "2", "7/3+{a}*ln(2)", "Divide term by term: x^2 + a/x.", "(x**3+a)/x", 1, 2, a=(1, 9)),
  I(r"\frac{x^3+x^2+{a}}{x^2+1}", "0", "1", "3/2+({a}-1)*pi/4-ln(2)/2", "Divide: x + 1 + (a - 1 - x)/(x^2+1).", "(x**3+x**2+a)/(x**2+1)", 0, 1, a=(1, 9)),
  I(r"\frac{2x^2+3x+{a}}{x+1}", "0", "1", "2+({a}-1)*ln(2)", "Divide: 2x + 1 + (a-1)/(x+1).", "(2*x**2+3*x+a)/(x+1)", 0, 1, a=(1, 9)),
  I(r"\frac{x^3}{x^2-1}", "2", "3", "5/2+ln(8/3)/2", "Divide: x + x/(x^2-1).", "x**3/(x**2-1)", 2, 3),
  I(r"\frac{x^4+{a}}{x^2+1}", "0", "1", "-2/3+({a}+1)*pi/4", "Divide: x^2 - 1 + (a+1)/(x^2+1).", "(x**4+a)/(x**2+1)", 0, 1, a=(1, 9)),
  I(r"\frac{x^3+2x^2+x+{a}}{x+1}", "0", "1", "5/6+{a}*ln(2)", "x^3 + 2x^2 + x = x(x+1)^2.", "(x**3+2*x**2+x+a)/(x+1)", 0, 1, a=(1, 9)),
  X(r"\left(x^3+{a}x+{b}\right):(x-1)", "1+{a}+{b}", "By the remainder theorem, the remainder is P(1).", chk="rem(x**3+a*x+b,x-1,x)", req="Calculate the remainder of the division." + NUM, a=(1, 9), b=(1, 9)),
)

F("calculus_stepsri-f2", REQ_FACTOR,
  X(r"x^2+{a+b}x+{a*b}", "factor x^2+{a+b}*x+{a*b}", "Find two numbers with sum a+b and product ab.", chk="x**2+(a+b)*x+a*b", a=(1, 5), b=(1, 5)),
  X(r"x^2-{a*a}", "factor x^2-{a*a}", "Difference of squares.", chk="x**2-a**2", a=(1, 9)),
  X(r"x^2-{a+b}x+{a*b}", "factor x^2-{a+b}*x+{a*b}", "Find two numbers with sum a+b and product ab.", chk="x**2-(a+b)*x+a*b", a=(1, 5), b=(1, 5)),
  X(r"x^3+{a}x^2", "factor x^3+{a}*x^2", "Take x^2 out as a common factor.", chk="x**3+a*x**2", a=(1, 9)),
  X(r"x^3-{a*a}x", "factor x^3-{a*a}*x", "Take x out, then use the difference of squares.", chk="x**3-a**2*x", a=(1, 9)),
  X(r"{a}x^2+{a*(b+1)}x+{a*b}", "factor {a}*x^2+{a*(b+1)}*x+{a*b}", "Take a out; the roots are -1 and -b.", chk="a*x**2+a*(b+1)*x+a*b", a=(2, 5), b=(2, 6)),
  X(r"x^3+{a*a*a}", "factor x^3+{a*a*a}", "Sum of cubes: (x+a)(x^2 - ax + a^2); the quadratic has Delta < 0.", chk="x**3+a**3", a=(1, 5)),
  X(r"x^4-{a**4}", "factor x^4-{a**4}", "Difference of squares twice; x^2 + a^2 is irreducible over R.", chk="x**4-a**4", a=(1, 4)),
  X(r"x^3-{a+1}x^2+{a}x", "factor x^3-{a+1}*x^2+{a}*x", "Take x out; the quadratic has roots 1 and a.", chk="x**3-(a+1)*x**2+a*x", a=(2, 6)),
)

F("calculus_stepsri-f3", "Decompose into simple fractions and find the requested coefficient." + NUM,
  X(r"\frac{1}{(x+{a})(x+{b})}=\frac{A}{x+{a}}+\frac{B}{x+{b}},\qquad A=\,?", "1/({b}-{a})", "Multiply by x + a and set x = -a.", chk="limit((x+a)/((x+a)*(x+b)),x,-a)", a=(1, 3), b=(4, 7)),
  X(r"\frac{{c}}{x(x+{a})}=\frac{A}{x}+\frac{B}{x+{a}},\qquad A=\,?", "{c}/{a}", "Multiply by x and set x = 0.", chk="limit(x*c/(x*(x+a)),x,0)", a=(1, 9), c=(1, 9)),
  X(r"\frac{x+{b}}{x(x+1)}=\frac{A}{x}+\frac{B}{x+1},\qquad B=\,?", "1-{b}", "Multiply by x + 1 and set x = -1.", chk="limit((x+1)*(x+b)/(x*(x+1)),x,-1)", b=(2, 9)),
  X(r"\frac{2x+{a}}{(x-1)(x+1)}=\frac{A}{x-1}+\frac{B}{x+1},\qquad A=\,?", "(2+{a})/2", "Multiply by x - 1 and set x = 1.", chk="limit((x-1)*(2*x+a)/((x-1)*(x+1)),x,1)", a=(1, 9)),
  X(r"\frac{x^2+1}{x\left(x^2+{a}\right)}=\frac{A}{x}+\frac{Bx+C}{x^2+{a}},\qquad A=\,?", "1/{a}", "Multiply by x and set x = 0.", chk="limit(x*(x**2+1)/(x*(x**2+a)),x,0)", a=(2, 9)),
  X(r"\frac{{a}}{x^2(x+1)}=\frac{A}{x}+\frac{B}{x^2}+\frac{C}{x+1},\qquad A=\,?", "-{a}", "B = a and C = a; compare the coefficients of x^2 to get A.", chk="limit(diff(x**2*a/(x**2*(x+1)),x),x,0)", a=(1, 9)),
  X(r"\frac{{a}x+{b}}{(x+1)(x+2)}=\frac{A}{x+1}+\frac{B}{x+2},\qquad B=\,?", "2*{a}-{b}", "Multiply by x + 2 and set x = -2.", chk="limit((x+2)*(a*x+b)/((x+1)*(x+2)),x,-2)", a=(1, 9), b=(1, 9)),
  X(r"\frac{{a}}{x^3+{b}x}=\frac{A}{x}+\frac{Bx+C}{x^2+{b}},\qquad B=\,?", "-{a}/{b}", "A = a/b; then B = -A because there is no x^2 term in the numerator.", chk="limit(x*(a/(x**3+b*x)-(a/b)/x),x,oo)", a=(1, 9), b=(1, 9)),
  I(r"\frac{{a}}{x(x+1)}", "1", "2", "{a}*ln(4/3)", "a/(x(x+1)) = a/x - a/(x+1).", "a/(x*(x+1))", 1, 2, req=REQ_INT, a=(1, 9)),
)

F("calculus_stepsri-f4", REQ_INT,
  I(r"\frac{{a}}{x(x+1)}", "1", "2", "{a}*ln(4/3)", "A = a, B = -a.", "a/(x*(x+1))", 1, 2, a=(1, 9)),
  I(r"\frac{1}{(x+{a})(x+{a+1})}", "0", "1", "ln(({a}+1)^2/({a}*({a}+2)))", "A = 1, B = -1.", "1/((x+a)*(x+a+1))", 0, 1, a=(1, 6)),
  I(r"\frac{{2*a}}{x^2-1}", "2", "3", "{a}*ln(3/2)", "2a/(x^2-1) = a/(x-1) - a/(x+1).", "2*a/(x**2-1)", 2, 3, a=(1, 9)),
  I(r"\frac{x+{a}}{x(x+1)}", "1", "2", "{a}*ln(2)+(1-{a})*ln(3/2)", "A = a, B = 1 - a.", "(x+a)/(x*(x+1))", 1, 2, a=(1, 9)),
  I(r"\frac{1}{x^2(x+1)}", "1", "2", "1/2+ln(3/4)", "A = -1, B = 1, C = 1.", "1/(x**2*(x+1))", 1, 2),
  I(r"\frac{x}{(x+1)(x+2)}", "0", "1", "ln(9/8)", "A = -1, B = 2.", "x/((x+1)*(x+2))", 0, 1),
  I(r"\frac{1}{x^3+x}", "1", "2", "ln(2)-ln(5/2)/2", "1/(x^3+x) = 1/x - x/(x^2+1).", "1/(x**3+x)", 1, 2),
  I(r"\frac{x^2+2}{(x+1)\left(x^2+1\right)}", "0", "1", "5*ln(2)/4+pi/8", "A = 3/2, B = -1/2, C = 1/2.", "(x**2+2)/((x+1)*(x**2+1))", 0, 1),
  I(r"\frac{2x+1}{x^2(x+1)}", "1", "2", "1/2+ln(4/3)", "A = 1, B = 1, C = -1.", "(2*x+1)/(x**2*(x+1))", 1, 2),
)

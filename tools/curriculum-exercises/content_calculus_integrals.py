from exlib import F
from helpers import I, REQ_INT

P2 = r"\frac{\pi}{2}"
P3 = r"\frac{\pi}{3}"
P4 = r"\frac{\pi}{4}"
P6 = r"\frac{\pi}{6}"

F("calculus_basicformulas-f2", REQ_INT,
  I(r"x^{{a}}", "0", "1", "1/({a}+1)", "A primitive of x^n is x^(n+1)/(n+1).", "x**a", 0, 1, a=(2, 9)),
  I(r"x^{{a}}", "0", "2", "2^({a}+1)/({a}+1)", "Evaluate x^(n+1)/(n+1) at 2 and at 0.", "x**a", 0, 2, a=(1, 5)),
  I(r"{a}x^2", "1", "2", "7*{a}/3", "A primitive of x^2 is x^3/3; the constant comes out of the integral.", "a*x**2", 1, 2, a=(1, 9)),
  I(r"\left(x^{{a}}+x^{{b}}\right)", "0", "1", "1/({a}+1)+1/({b}+1)", "Integrate each power separately.", "x**a+x**b", 0, 1, a=(1, 4), b=(5, 9)),
  I(r"\sqrt{x}", "0", "{a*a}", "2*{a}^3/3", "Write sqrt(x) as x^(1/2); its primitive is (2/3)x^(3/2).", "sqrt(x)", 0, "a**2", a=(1, 5)),
  I(r"\frac{1}{x^{{a}}}", "1", "2", "(1-2^(1-{a}))/({a}-1)", "Write 1/x^n as x^(-n); a primitive is x^(1-n)/(1-n).", "x**(-a)", 1, 2, a=(2, 6)),
  I(r"\left(x+{a}\right)^2", "0", "1", "(({a}+1)^3-{a}^3)/3", "A primitive of (x+a)^2 is (x+a)^3/3.", "(x+a)**2", 0, 1, a=(1, 6)),
  I(r"x\sqrt{x}", "1", "{a}", "2*({a}^(5/2)-1)/5", "x*sqrt(x) = x^(3/2); a primitive is (2/5)x^(5/2).", "x*sqrt(x)", 1, "a", a=(2, 6)),
  I(r"x^{{a}}(1-x)", "0", "1", "1/({a}+1)-1/({a}+2)", "Expand: x^a - x^(a+1), then integrate term by term.", "x**a*(1-x)", 0, 1, a=(1, 8)),
)

F("calculus_basicformulas-f3", REQ_INT,
  I(r"\frac{1}{x}", "1", "{a}", "ln({a})", "A primitive of 1/x is ln|x|.", "1/x", 1, "a", a=(2, 9)),
  I(r"\frac{{a}}{x}", "1", "e", "{a}", "ln(e) = 1 and ln(1) = 0.", "a/x", 1, "E", a=(2, 9)),
  I(r"\frac{1}{x}", "{a}", "{a*b}", "ln({b})", "ln(ab) - ln(a) = ln(b).", "1/x", "a", "a*b", a=(1, 4), b=(2, 6)),
  I(r"\frac{1}{x}", "1", "e^{{a}}", "{a}", "ln(e^a) = a.", "1/x", 1, "exp(a)", a=(2, 7)),
  I(r"\frac{x+{a}}{x}", "1", "2", "1+{a}*ln(2)", "Split the fraction: 1 + a/x.", "(x+a)/x", 1, 2, a=(1, 9)),
  I(r"\frac{x^2+{a}}{x}", "1", "e", "(e^2-1)/2+{a}", "Split the fraction: x + a/x.", "(x**2+a)/x", 1, "E", a=(1, 9)),
  I(r"\frac{{a}x^2+{b}}{x^3}", "1", "2", "{a}*ln(2)+3*{b}/8", "Split into a/x + b*x^(-3).", "(a*x**2+b)/x**3", 1, 2, a=(1, 6), b=(1, 8)),
  I(r"\frac{(x+{a})^2}{x}", "1", "e", "(e^2-1)/2+2*{a}*(e-1)+{a}^2", "Expand the numerator, then divide each term by x.", "(x+a)**2/x", 1, "E", a=(1, 5)),
  I(r"\frac{x-1}{x^2}", "1", "{a}", "ln({a})-1+1/{a}", "Split into 1/x - 1/x^2.", "(x-1)/x**2", 1, "a", a=(2, 9)),
)

F("calculus_basicformulas-f4", REQ_INT,
  I(r"{a}^x", "0", "1", "({a}-1)/ln({a})", "A primitive of a^x is a^x / ln(a).", "a**x", 0, 1, a=(2, 9)),
  I(r"{a}^x", "0", "2", "({a}^2-1)/ln({a})", "Evaluate a^x / ln(a) at 2 and at 0.", "a**x", 0, 2, a=(2, 6)),
  I(r"{a}\cdot 2^x", "0", "1", "{a}/ln(2)", "A primitive of 2^x is 2^x / ln 2.", "a*2**x", 0, 1, a=(1, 9)),
  I(r"\left({a}^x+{b}^x\right)", "0", "1", "({a}-1)/ln({a})+({b}-1)/ln({b})", "Integrate each exponential separately.", "a**x+b**x", 0, 1, a=(2, 5), b=(6, 9)),
  I(r"{a}^{2x}", "0", "1", "({a}^2-1)/(2*ln({a}))", "a^(2x) = (a^2)^x, so its primitive is a^(2x) / (2 ln a).", "a**(2*x)", 0, 1, a=(2, 6)),
  I(r"{a}^x", "-1", "1", "({a}-1/{a})/ln({a})", "Evaluate a^x / ln(a) at 1 and at -1.", "a**x", -1, 1, a=(2, 9)),
  I(r"{a}^x\cdot {b}^x", "0", "1", "({a}*{b}-1)/ln({a}*{b})", "a^x * b^x = (ab)^x.", "a**x*b**x", 0, 1, a=(2, 4), b=(2, 5)),
  I(r"\frac{{a}^x}{{b}^x}", "0", "1", "({a}/{b}-1)/ln({a}/{b})", "a^x / b^x = (a/b)^x.", "a**x/b**x", 0, 1, a=(2, 4), b=(5, 8)),
  I(r"\left({a}^x+1\right)^2", "0", "1", "({a}^2-1)/(2*ln({a}))+2*({a}-1)/ln({a})+1", "Expand: a^(2x) + 2a^x + 1.", "(a**x+1)**2", 0, 1, a=(2, 6)),
)

F("calculus_basicformulas-f5", REQ_INT,
  I(r"e^x", "0", "{a}", "e^{a}-1", "e^x is its own primitive.", "exp(x)", 0, "a", a=(1, 4)),
  I(r"{a}e^x", "0", "1", "{a}*(e-1)", "Take the constant out, then use e^x.", "a*exp(x)", 0, 1, a=(1, 9)),
  I(r"e^{{a}x}", "0", "1", "(e^{a}-1)/{a}", "A primitive of e^(ax) is e^(ax)/a.", "exp(a*x)", 0, 1, a=(2, 5)),
  I(r"\left(e^x+{a}x\right)", "0", "1", "e-1+{a}/2", "Integrate each term separately.", "exp(x)+a*x", 0, 1, a=(1, 9)),
  I(r"e^x", "0", r"\ln {a}", "{a}-1", "e^(ln a) = a.", "exp(x)", 0, "log(a)", a=(2, 9)),
  I(r"e^{-{a}x}", "0", "1", "(1-e^(-{a}))/{a}", "A primitive of e^(-ax) is -e^(-ax)/a.", "exp(-a*x)", 0, 1, a=(1, 5)),
  I(r"e^{2x}", "0", r"\ln {a}", "({a}^2-1)/2", "A primitive of e^(2x) is e^(2x)/2, and e^(2 ln a) = a^2.", "exp(2*x)", 0, "log(a)", a=(2, 7)),
  I(r"\left(e^x+{a}\right)^2", "0", "1", "(e^2-1)/2+2*{a}*(e-1)+{a}^2", "Expand the square before integrating.", "(exp(x)+a)**2", 0, 1, a=(1, 5)),
  I(r"\frac{e^{2x}-{a*a}}{e^x+{a}}", "0", "1", "e-1-{a}", "Difference of squares: the fraction simplifies to e^x - a.", "(exp(2*x)-a**2)/(exp(x)+a)", 0, 1, a=(1, 6)),
)

F("calculus_basicformulas-f6", REQ_INT,
  I(r"\frac{1}{x^2-{a*a}}", "{2*a}", "{3*a}", "ln(3/2)/(2*{a})", "Use (1/2a) ln|(x-a)/(x+a)|.", "1/(x**2-a**2)", "2*a", "3*a", a=(1, 4)),
  I(r"\frac{1}{x^2-{a*a}}", "0", "1", "ln(({a}-1)/({a}+1))/(2*{a})", "Use (1/2a) ln|(x-a)/(x+a)|; at x = 0 the logarithm is ln 1 = 0.", "1/(x**2-a**2)", 0, 1, a=(2, 6)),
  I(r"\frac{1}{x^2-{a*a}}", "{a+1}", "{a+2}", "ln((2*{a}+1)/({a}+1))/(2*{a})", "Use (1/2a) ln|(x-a)/(x+a)| at both bounds.", "1/(x**2-a**2)", "a+1", "a+2", a=(1, 5)),
  I(r"\frac{{b}}{x^2-1}", "2", "3", "{b}*ln(3/2)/2", "Here a = 1: the primitive is (1/2) ln|(x-1)/(x+1)|.", "b/(x**2-1)", 2, 3, b=(2, 8)),
  I(r"\frac{1}{{a*a}-x^2}", "0", "1", "ln(({a}+1)/({a}-1))/(2*{a})", "1/(a^2-x^2) = -1/(x^2-a^2).", "1/(a**2-x**2)", 0, 1, a=(2, 6)),
  I(r"\frac{1}{x^2-{2*a}x+{a*a-1}}", "{a+2}", "{a+3}", "ln(3/2)/2", "Complete the square: (x-a)^2 - 1, then substitute t = x - a.", "1/(x**2-2*a*x+a**2-1)", "a+2", "a+3", a=(1, 6)),
  I(r"\frac{1}{x^2-{a*a}}", "{a+1}", "{a+3}", "ln(3*(2*{a}+1)/(2*{a}+3))/(2*{a})", "Evaluate (1/2a) ln|(x-a)/(x+a)| carefully at both bounds.", "1/(x**2-a**2)", "a+1", "a+3", a=(1, 4)),
  I(r"\frac{x+{b}}{x^2-1}", "2", "3", "ln(8/3)/2+{b}*ln(3/2)/2", "Split: x/(x^2-1) gives (1/2)ln(x^2-1); b/(x^2-1) uses the formula.", "(x+b)/(x**2-1)", 2, 3, b=(1, 6)),
  I(r"\frac{1}{4x^2-1}", "1", "{a}", "ln(3*(2*{a}-1)/(2*{a}+1))/4", "Factor out 4: 1/(4(x^2 - 1/4)), so the formula applies with a = 1/2.", "1/(4*x**2-1)", 1, "a", a=(2, 6)),
)

F("calculus_basicformulas-f7", REQ_INT,
  I(r"\frac{1}{x^2+{a*a}}", "0", "{a}", "pi/(4*{a})", "Use (1/a) arctan(x/a); arctan(1) = pi/4.", "1/(x**2+a**2)", 0, "a", a=(1, 6)),
  I(r"\frac{{a}}{x^2+1}", "0", "1", "{a}*pi/4", "A primitive of 1/(x^2+1) is arctan x.", "a/(x**2+1)", 0, 1, a=(1, 9)),
  I(r"\frac{1}{x^2+{a*a}}", "0", r"{a}\sqrt{3}", "pi/(3*{a})", "arctan(sqrt 3) = pi/3.", "1/(x**2+a**2)", 0, "a*sqrt(3)", a=(1, 5)),
  I(r"\frac{1}{x^2+{a*a}}", "-{a}", "{a}", "pi/(2*{a})", "arctan is odd: arctan(1) - arctan(-1) = pi/2.", "1/(x**2+a**2)", "-a", "a", a=(1, 6)),
  I(r"\frac{1}{{a*a}x^2+1}", "0", "1", "arctan({a})/{a}", "Substitute t = ax: a primitive is (1/a) arctan(ax).", "1/(a**2*x**2+1)", 0, 1, a=(2, 5)),
  I(r"\frac{1}{x^2+{a*a}}", "{a}", r"{a}\sqrt{3}", "pi/(12*{a})", "(1/a)(arctan(sqrt 3) - arctan 1) = (1/a)(pi/3 - pi/4).", "1/(x**2+a**2)", "a", "a*sqrt(3)", a=(1, 5)),
  I(r"\frac{x^2+{b}}{x^2+1}", "0", "1", "1+({b}-1)*pi/4", "Write the fraction as 1 + (b-1)/(x^2+1).", "(x**2+b)/(x**2+1)", 0, 1, b=(2, 7)),
  I(r"\frac{1}{x^2-{2*a}x+{a*a+1}}", "{a}", "{a+b}", "arctan({b})", "Complete the square: (x-a)^2 + 1.", "1/(x**2-2*a*x+a**2+1)", "a", "a+b", a=(1, 5), b=(1, 4)),
  I(r"\frac{x^3+x+{a}}{x^2+1}", "0", "1", "1/2+{a}*pi/4", "x^3 + x = x(x^2+1), so the fraction is x + a/(x^2+1).", "(x**3+x+a)/(x**2+1)", 0, 1, a=(1, 8)),
)

F("calculus_basicformulas-f8", REQ_INT,
  I(r"\frac{1}{\sqrt{{b*b}-x^2}}", "0", "{a}", "arcsin({a}/{b})", "Use arcsin(x/b).", "1/sqrt(b**2-x**2)", 0, "a", a=(1, 3), b=(4, 7)),
  I(r"\frac{1}{\sqrt{{a*a}-x^2}}", "0", r"\frac{{a}}{2}", "pi/6", "arcsin(1/2) = pi/6.", "1/sqrt(a**2-x**2)", 0, "a/2", a=(1, 9)),
  I(r"\frac{{a}}{\sqrt{1-x^2}}", "0", r"\frac{1}{2}", "{a}*pi/6", "A primitive of 1/sqrt(1-x^2) is arcsin x.", "a/sqrt(1-x**2)", 0, "Rational(1,2)", a=(1, 9)),
  I(r"\frac{1}{\sqrt{{a*a}-x^2}}", "0", "1", "arcsin(1/{a})", "Use arcsin(x/a) with the bounds 0 and 1.", "1/sqrt(a**2-x**2)", 0, 1, a=(2, 6)),
  I(r"\frac{1}{\sqrt{1-{a*a}x^2}}", "0", r"\frac{1}{{2*a}}", "pi/(6*{a})", "Substitute t = ax: a primitive is (1/a) arcsin(ax).", "1/sqrt(1-a**2*x**2)", 0, "1/(2*a)", a=(2, 6)),
  I(r"\frac{x+{a}}{\sqrt{4-x^2}}", "0", "1", "2-sqrt(3)+{a}*pi/6", "Split: x/sqrt(4-x^2) has primitive -sqrt(4-x^2); a/sqrt(4-x^2) gives a*arcsin(x/2).", "(x+a)/sqrt(4-x**2)", 0, 1, a=(1, 6)),
  I(r"\frac{1}{\sqrt{4-(x-{a})^2}}", "{a}", "{a+1}", "pi/6", "Substitute t = x - a.", "1/sqrt(4-(x-a)**2)", "a", "a+1", a=(1, 8)),
  I(r"\frac{x}{\sqrt{{a*a}-x^2}}", "0", r"\frac{{a}}{2}", "{a}*(1-sqrt(3)/2)", "A primitive of x/sqrt(a^2-x^2) is -sqrt(a^2-x^2).", "x/sqrt(a**2-x**2)", 0, "a/2", a=(1, 8)),
  I(r"\frac{{a}\arcsin x}{\sqrt{1-x^2}}", "0", r"\frac{1}{2}", "{a}*pi^2/72", "Substitute t = arcsin x; then dt = dx/sqrt(1-x^2).", "a*asin(x)/sqrt(1-x**2)", 0, "Rational(1,2)", a=(1, 9)),
)

F("calculus_basicformulas-f9", REQ_INT,
  I(r"\frac{1}{\sqrt{x^2+{a*a}}}", "0", "{a}", "ln(1+sqrt(2))", "Use ln(x + sqrt(x^2+a^2)); the a's cancel inside the logarithm.", "1/sqrt(x**2+a**2)", 0, "a", a=(1, 6)),
  I(r"\frac{1}{\sqrt{x^2+{16*a*a}}}", "0", "{3*a}", "ln(2)", "At x = 3a the square root is 5a.", "1/sqrt(x**2+16*a**2)", 0, "3*a", a=(1, 4)),
  I(r"\frac{1}{\sqrt{x^2+{9*a*a}}}", "0", "{4*a}", "ln(3)", "At x = 4a the square root is 5a.", "1/sqrt(x**2+9*a**2)", 0, "4*a", a=(1, 4)),
  I(r"\frac{1}{\sqrt{x^2+1}}", "0", "{b}", "ln({b}+sqrt({b*b+1}))", "Use ln(x + sqrt(x^2+1)); at x = 0 it is ln 1 = 0.", "1/sqrt(x**2+1)", 0, "b", b=(1, 5)),
  I(r"\frac{{b}}{\sqrt{x^2+{a*a}}}", "0", "{a}", "{b}*ln(1+sqrt(2))", "Take the constant out of the integral.", "b/sqrt(x**2+a**2)", 0, "a", a=(1, 5), b=(2, 7)),
  I(r"\frac{1}{\sqrt{4x^2+{9*a*a}}}", "0", "{2*a}", "ln(3)/2", "Factor 2 out of the root: 1/(2 sqrt(x^2 + 9a^2/4)).", "1/sqrt(4*x**2+9*a**2)", 0, "2*a", a=(1, 4)),
  I(r"\frac{x+{a}}{\sqrt{x^2+1}}", "0", "1", "sqrt(2)-1+{a}*ln(1+sqrt(2))", "Split: x/sqrt(x^2+1) has primitive sqrt(x^2+1).", "(x+a)/sqrt(x**2+1)", 0, 1, a=(1, 6)),
  I(r"\frac{1}{\sqrt{x^2+{16*a*a}}}", "-{3*a}", "{3*a}", "2*ln(2)", "The integrand is even: integrate from 0 to 3a and double.", "1/sqrt(x**2+16*a**2)", "-3*a", "3*a", a=(1, 4)),
  I(r"\frac{1}{\sqrt{x^2+{2*a}x+{2*a*a}}}", "0", "{a}", "ln((2+sqrt(5))/(1+sqrt(2)))", "Complete the square: (x+a)^2 + a^2, then substitute t = x + a.", "1/sqrt(x**2+2*a*x+2*a**2)", 0, "a", a=(1, 5)),
)

F("calculus_basicformulas-f10", REQ_INT,
  I(r"\frac{1}{\sqrt{x^2-{a*a}}}", "{a}", r"\frac{{5*a}}{4}", "ln(2)", "At x = 5a/4 the square root is 3a/4.", "1/sqrt(x**2-a**2)", "a", "5*a/4", a=(1, 4)),
  I(r"\frac{1}{\sqrt{x^2-{9*a*a}}}", "{3*a}", "{5*a}", "ln(3)", "At x = 5a the square root is 4a; at x = 3a it is 0.", "1/sqrt(x**2-9*a**2)", "3*a", "5*a", a=(1, 4)),
  I(r"\frac{1}{\sqrt{x^2-{16*a*a}}}", "{4*a}", "{5*a}", "ln(2)", "At x = 5a the square root is 3a.", "1/sqrt(x**2-16*a**2)", "4*a", "5*a", a=(1, 4)),
  I(r"\frac{1}{\sqrt{x^2-1}}", "1", "{b}", "ln({b}+sqrt({b*b-1}))", "Use ln|x + sqrt(x^2-1)|; at x = 1 it is ln 1 = 0.", "1/sqrt(x**2-1)", 1, "b", b=(2, 6)),
  I(r"\frac{{b}}{\sqrt{x^2-{a*a}}}", "{a}", r"\frac{{5*a}}{4}", "{b}*ln(2)", "Take the constant out of the integral.", "b/sqrt(x**2-a**2)", "a", "5*a/4", a=(1, 4), b=(2, 7)),
  I(r"\frac{1}{\sqrt{x^2-4}}", "2", "{a}", "ln(({a}+sqrt({a*a-4}))/2)", "Use ln|x + sqrt(x^2-4)|; at x = 2 it equals ln 2.", "1/sqrt(x**2-4)", 2, "a", a=(3, 7)),
  I(r"\frac{x+{a}}{\sqrt{x^2-1}}", "2", "3", "2*sqrt(2)-sqrt(3)+{a}*ln((3+2*sqrt(2))/(2+sqrt(3)))", "Split: x/sqrt(x^2-1) has primitive sqrt(x^2-1).", "(x+a)/sqrt(x**2-1)", 2, 3, a=(1, 5)),
  I(r"\frac{1}{\sqrt{x^2-{2*a}x+{a*a-1}}}", "{a+1}", "{a+2}", "ln(2+sqrt(3))", "Complete the square: (x-a)^2 - 1, then substitute t = x - a.", "1/sqrt(x**2-2*a*x+a**2-1)", "a+1", "a+2", a=(1, 6)),
  I(r"\frac{1}{\sqrt{{a*a}x^2-{a*a}}}", "1", r"\frac{5}{4}", "ln(2)/{a}", "Factor a out of the root: (1/a) * 1/sqrt(x^2-1).", "1/sqrt(a**2*x**2-a**2)", 1, "Rational(5,4)", a=(2, 6)),
)

F("calculus_basicformulas-f11", REQ_INT,
  I(r"{a}\sin x", "0", r"\pi", "2*{a}", "A primitive of sin x is -cos x; cos(pi) = -1.", "a*sin(x)", 0, "pi", a=(1, 9)),
  I(r"{a}\sin x", "0", P2, "{a}", "-cos(pi/2) + cos 0 = 1.", "a*sin(x)", 0, "pi/2", a=(1, 9)),
  I(r"{a}\sin x", "0", P3, "{a}/2", "-cos(pi/3) + cos 0 = 1/2.", "a*sin(x)", 0, "pi/3", a=(1, 9)),
  I(r"\sin({a}x)", "0", r"\pi", "(1-cos({a}*pi))/{a}", "A primitive of sin(ax) is -cos(ax)/a.", "sin(a*x)", 0, "pi", a=(2, 7)),
  I(r"\left(\sin x+{a}x\right)", "0", P2, "1+{a}*pi^2/8", "Integrate each term separately.", "sin(x)+a*x", 0, "pi/2", a=(1, 6)),
  I(r"\sin({a}x)", "0", r"\frac{\pi}{{a}}", "2/{a}", "On [0, pi/a], ax runs over [0, pi].", "sin(a*x)", 0, "pi/a", a=(2, 6)),
  I(r"|\sin x|", "0", r"{a}\pi", "2*{a}", "|sin x| has period pi and its integral over one period is 2.", "Abs(sin(x))", 0, "a*pi", chk="a*integrate(sin(x),(x,0,pi))", a=(1, 5)),
  I(r"\left(\sin({a}x)+{b}\right)", r"-\pi", r"\pi", "2*{b}*pi", "sin(ax) is odd, so its integral over [-pi, pi] is 0.", "sin(a*x)+b", "-pi", "pi", a=(1, 5), b=(1, 6)),
  I(r"\sin x\,({a}+\cos x)", "0", r"\pi", "2*{a}", "Split: a*sin x, plus sin x cos x = sin(2x)/2, whose integral over [0, pi] is 0.", "sin(x)*(a+cos(x))", 0, "pi", a=(1, 9)),
)

F("calculus_basicformulas-f12", REQ_INT,
  I(r"{a}\cos x", "0", P2, "{a}", "A primitive of cos x is sin x.", "a*cos(x)", 0, "pi/2", a=(1, 9)),
  I(r"{a}\cos x", "0", P6, "{a}/2", "sin(pi/6) = 1/2.", "a*cos(x)", 0, "pi/6", a=(1, 9)),
  I(r"{a}\cos x", r"-\frac{\pi}{2}", P2, "2*{a}", "sin(pi/2) - sin(-pi/2) = 2.", "a*cos(x)", "-pi/2", "pi/2", a=(1, 9)),
  I(r"\cos({a}x)", "0", P2, "sin({a}*pi/2)/{a}", "A primitive of cos(ax) is sin(ax)/a.", "cos(a*x)", 0, "pi/2", a=(2, 7)),
  I(r"\left(\cos x+{a}\right)", "0", r"\pi", "{a}*pi", "The integral of cos x over [0, pi] is 0.", "cos(x)+a", 0, "pi", a=(1, 9)),
  I(r"\cos({a}x)", "0", r"\frac{\pi}{{2*a}}", "1/{a}", "On [0, pi/(2a)], ax runs over [0, pi/2].", "cos(a*x)", 0, "pi/(2*a)", a=(2, 6)),
  I(r"|\cos x|", "0", r"{a}\pi", "2*{a}", "|cos x| has period pi and its integral over one period is 2.", "Abs(cos(x))", 0, "a*pi", chk="2*a*integrate(cos(x),(x,0,pi/2))", a=(1, 5)),
  I(r"\left({a}\cos x+{b}\sin x\right)", "0", P2, "{a}+{b}", "Each of sin x and cos x integrates to 1 over [0, pi/2].", "a*cos(x)+b*sin(x)", 0, "pi/2", a=(1, 7), b=(1, 7)),
  I(r"\cos x\,(1+\sin x)^{{a}}", "0", P2, "(2^({a}+1)-1)/({a}+1)", "Substitute t = 1 + sin x, dt = cos x dx.", "cos(x)*(1+sin(x))**a", 0, "pi/2", a=(1, 4)),
)

F("calculus_basicformulas-f13", REQ_INT,
  I(r"{a}\tan x", "0", P4, "{a}*ln(2)/2", "A primitive of tan x is -ln|cos x|; cos(pi/4) = sqrt(2)/2.", "a*tan(x)", 0, "pi/4", a=(1, 9)),
  I(r"{a}\tan x", "0", P3, "{a}*ln(2)", "cos(pi/3) = 1/2, so -ln(1/2) = ln 2.", "a*tan(x)", 0, "pi/3", a=(1, 9)),
  I(r"{a}\tan x", P6, P3, "{a}*ln(3)/2", "-ln cos(pi/3) + ln cos(pi/6) = ln(sqrt 3).", "a*tan(x)", "pi/6", "pi/3", a=(1, 9)),
  I(r"\tan({a}x)", "0", r"\frac{\pi}{{4*a}}", "ln(2)/(2*{a})", "A primitive of tan(ax) is -(1/a) ln|cos(ax)|.", "tan(a*x)", 0, "pi/(4*a)", a=(2, 6)),
  I(r"\left(\tan x+{a}\right)", "0", P4, "ln(2)/2+{a}*pi/4", "Integrate each term separately.", "tan(x)+a", 0, "pi/4", a=(1, 8)),
  I(r"\left(\tan x+{a}x^2\right)", "-" + P4, P4, "{a}*pi^3/96", "tan x is odd, so it contributes 0 on a symmetric interval.", "tan(x)+a*x**2", "-pi/4", "pi/4", a=(1, 8)),
  I(r"{a}\tan^3 x", "0", P4, "{a}*(1-ln(2))/2", "tan^3 x = tan x (1/cos^2 x - 1).", "a*tan(x)**3", 0, "pi/4", a=(1, 8)),
  I(r"\frac{{a}\sin x+{b}\cos x}{\cos x}", "0", P4, "{a}*ln(2)/2+{b}*pi/4", "Split the fraction: a tan x + b.", "(a*sin(x)+b*cos(x))/cos(x)", 0, "pi/4", a=(1, 6), b=(1, 6)),
  I(r"\frac{{a}\sin 2x}{\cos^2 x}", "0", P4, "{a}*ln(2)", "sin 2x = 2 sin x cos x, so the fraction is 2a tan x.", "a*sin(2*x)/cos(x)**2", 0, "pi/4", a=(1, 8)),
)

F("calculus_basicformulas-f14", REQ_INT,
  I(r"{a}\cot x", P4, P2, "{a}*ln(2)/2", "A primitive of cot x is ln|sin x|.", "a*cot(x)", "pi/4", "pi/2", a=(1, 9)),
  I(r"{a}\cot x", P6, P2, "{a}*ln(2)", "ln sin(pi/2) - ln sin(pi/6) = ln 2.", "a*cot(x)", "pi/6", "pi/2", a=(1, 9)),
  I(r"{a}\cot x", P6, P3, "{a}*ln(3)/2", "ln(sqrt(3)/2) - ln(1/2) = ln(sqrt 3).", "a*cot(x)", "pi/6", "pi/3", a=(1, 9)),
  I(r"\cot({a}x)", r"\frac{\pi}{{4*a}}", r"\frac{\pi}{{2*a}}", "ln(2)/(2*{a})", "A primitive of cot(ax) is (1/a) ln|sin(ax)|.", "cot(a*x)", "pi/(4*a)", "pi/(2*a)", a=(2, 6)),
  I(r"\left(\cot x+{a}\right)", P4, P2, "ln(2)/2+{a}*pi/4", "Integrate each term separately.", "cot(x)+a", "pi/4", "pi/2", a=(1, 8)),
  I(r"\frac{{a}\cos x}{\sin x}", P6, P2, "{a}*ln(2)", "cos x / sin x = cot x.", "a*cos(x)/sin(x)", "pi/6", "pi/2", a=(1, 9)),
  I(r"{a}\cot^3 x", P4, P2, "{a}*(1-ln(2))/2", "cot^3 x = cot x (1/sin^2 x - 1).", "a*cot(x)**3", "pi/4", "pi/2", a=(1, 8)),
  I(r"\frac{{a}\cos x+{b}\sin x}{\sin x}", P4, P2, "{a}*ln(2)/2+{b}*pi/4", "Split the fraction: a cot x + b.", "(a*cos(x)+b*sin(x))/sin(x)", "pi/4", "pi/2", a=(1, 6), b=(1, 6)),
  I(r"\frac{{a}\sin 2x}{\sin^2 x}", P6, P2, "2*{a}*ln(2)", "sin 2x = 2 sin x cos x, so the fraction is 2a cot x.", "a*sin(2*x)/sin(x)**2", "pi/6", "pi/2", a=(1, 8)),
)

F("calculus_basicformulas-f15", REQ_INT,
  I(r"\frac{{a}}{\cos^2 x}", "0", P4, "{a}", "A primitive of 1/cos^2 x is tan x.", "a/cos(x)**2", 0, "pi/4", a=(1, 9)),
  I(r"\frac{{a}}{\cos^2 x}", "0", P3, "{a}*sqrt(3)", "tan(pi/3) = sqrt 3.", "a/cos(x)**2", 0, "pi/3", a=(1, 9)),
  I(r"\frac{{a}}{\cos^2 x}", P6, P4, "{a}*(1-sqrt(3)/3)", "tan(pi/4) - tan(pi/6) = 1 - sqrt(3)/3.", "a/cos(x)**2", "pi/6", "pi/4", a=(1, 9)),
  I(r"{a}\tan^2 x", "0", P4, "{a}*(1-pi/4)", "tan^2 x = 1/cos^2 x - 1.", "a*tan(x)**2", 0, "pi/4", a=(1, 9)),
  I(r"\frac{1}{\cos^2({a}x)}", "0", r"\frac{\pi}{{4*a}}", "1/{a}", "A primitive of 1/cos^2(ax) is tan(ax)/a.", "1/cos(a*x)**2", 0, "pi/(4*a)", a=(2, 6)),
  I(r"\left(\frac{1}{\cos^2 x}+{a}\right)", "0", P4, "1+{a}*pi/4", "Integrate each term separately.", "1/cos(x)**2+a", 0, "pi/4", a=(1, 8)),
  I(r"\frac{{a}+\sin^2 x}{\cos^2 x}", "0", P4, "{a}+1-pi/4", "Split: a/cos^2 x + tan^2 x, and tan^2 x = 1/cos^2 x - 1.", "(a+sin(x)**2)/cos(x)**2", 0, "pi/4", a=(1, 8)),
  I(r"\frac{{a}\tan x}{\cos^2 x}", "0", P4, "{a}/2", "Substitute t = tan x, dt = dx/cos^2 x.", "a*tan(x)/cos(x)**2", 0, "pi/4", a=(1, 9)),
  I(r"\frac{(1+{a}\tan x)^2}{\cos^2 x}", "0", P4, "1+{a}+{a}^2/3", "Substitute t = tan x: the integral of (1+at)^2 from 0 to 1.", "(1+a*tan(x))**2/cos(x)**2", 0, "pi/4", a=(1, 6)),
)

F("calculus_basicformulas-f16", REQ_INT,
  I(r"\frac{{a}}{\sin^2 x}", P4, P2, "{a}", "A primitive of 1/sin^2 x is -cot x.", "a/sin(x)**2", "pi/4", "pi/2", a=(1, 9)),
  I(r"\frac{{a}}{\sin^2 x}", P6, P2, "{a}*sqrt(3)", "cot(pi/6) = sqrt 3 and cot(pi/2) = 0.", "a/sin(x)**2", "pi/6", "pi/2", a=(1, 9)),
  I(r"\frac{{a}}{\sin^2 x}", P4, P3, "{a}*(1-sqrt(3)/3)", "cot(pi/4) - cot(pi/3) = 1 - sqrt(3)/3.", "a/sin(x)**2", "pi/4", "pi/3", a=(1, 9)),
  I(r"{a}\cot^2 x", P4, P2, "{a}*(1-pi/4)", "cot^2 x = 1/sin^2 x - 1.", "a*cot(x)**2", "pi/4", "pi/2", a=(1, 9)),
  I(r"\frac{1}{\sin^2({a}x)}", r"\frac{\pi}{{4*a}}", r"\frac{\pi}{{2*a}}", "1/{a}", "A primitive of 1/sin^2(ax) is -cot(ax)/a.", "1/sin(a*x)**2", "pi/(4*a)", "pi/(2*a)", a=(2, 6)),
  I(r"\left(\frac{1}{\sin^2 x}+{a}\right)", P4, P2, "1+{a}*pi/4", "Integrate each term separately.", "1/sin(x)**2+a", "pi/4", "pi/2", a=(1, 8)),
  I(r"\frac{{a}+\cos^2 x}{\sin^2 x}", P4, P2, "{a}+1-pi/4", "Split: a/sin^2 x + cot^2 x, and cot^2 x = 1/sin^2 x - 1.", "(a+cos(x)**2)/sin(x)**2", "pi/4", "pi/2", a=(1, 8)),
  I(r"\frac{{a}\cot x}{\sin^2 x}", P4, P2, "{a}/2", "Substitute t = cot x, dt = -dx/sin^2 x.", "a*cot(x)/sin(x)**2", "pi/4", "pi/2", a=(1, 9)),
  I(r"\frac{{a}}{\sin^2 x\cos^2 x}", P6, P4, "2*{a}*sqrt(3)/3", "1/(sin^2 x cos^2 x) = 1/cos^2 x + 1/sin^2 x, since sin^2 + cos^2 = 1.", "a/(sin(x)**2*cos(x)**2)", "pi/6", "pi/4", a=(1, 8)),
)

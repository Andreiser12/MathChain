from exlib import F, X
from helpers import NUM

REQ = "Calculate the requested value." + NUM
REQ_ARG = "Calculate the requested value (arguments are taken in [0, 2pi))." + NUM
RE = r"\mathrm{Re}\,"
IM = r"\mathrm{Im}\,"
W = r"\omega^2+\omega+1=0,\ \omega\notin\mathbb{R},\qquad "
OMEGA = "(-1+I*sqrt(3))/2"


def Z(latex, answer, hint, chk, req=REQ, **v):
    return X(latex, answer, hint, chk=chk, req=req, **v)


def A(latex, answer, hint, chk, **v):
    return X(latex, answer, hint, chk=chk, req=REQ_ARG, **v)


def re_(expr):
    return "re(expand(" + expr + "))"


def im_(expr):
    return "im(expand(" + expr + "))"


def arg_(expr):
    return "Mod(arg(" + expr + "),2*pi)"


# ---------------------------------------------------------------- algebraic form
F("algebra_propertiescomplex-f1", REQ,
  Z(r"z={a}+{b}i,\qquad " + RE + "z", "{a}", "z = a + ib: a is the real part.", re_("a+b*I"), a=(1, 20), b=(1, 20)),
  Z(r"z={a}-{b}i,\qquad " + IM + "z", "-{b}", "The imaginary part is the coefficient of i.", im_("a-b*I"), a=(1, 20), b=(1, 20)),
  Z(r"z=({a}+i)+({b}-2i),\qquad " + RE + "z+" + IM + "z", "{a}+{b}-1", "z = (a + b) - i.", re_("a+I+b-2*I") + "+" + im_("a+I+b-2*I"), a=(1, 20), b=(1, 20)),
  Z(r"z=(1+i)^2,\qquad " + IM + "z", "2", "1 + 2i + i^2 = 2i.", im_("(1+I)**2")),
  Z(r"z=(2+3i)(1-i),\qquad " + RE + "z", "5", "2 - 2i + 3i - 3i^2.", re_("(2+3*I)*(1-I)")),
  Z(r"z=({a}+i)({a}-i),\qquad " + IM + "z", "0", "The product equals a^2 + 1.", im_("(a+I)*(a-I)"), a=(1, 20)),
  Z(r"z=\frac{1+i}{1-i},\qquad " + IM + "z", "1", "Multiply by the conjugate 1 + i: z = i.", im_("(1+I)/(1-I)")),
  Z(r"(m-{a})+(m+{b})i\in\mathbb{R},\qquad m", "-{b}", "A complex number is real when its imaginary part is 0.", "solve(t+b,t)[0]", a=(1, 20), b=(1, 20)),
  Z(r"z=(1+i)^4,\qquad " + RE + "z", "-4", "(1 + i)^2 = 2i, so z = (2i)^2.", re_("(1+I)**4")),
)

F("algebra_propertiescomplex-f2", REQ,
  Z(r"\sqrt{-{a*a}}=bi,\ b>0,\qquad b", "{a}", "sqrt(-a^2) = a i.", im_("sqrt(-a*a)"), a=(1, 20)),
  Z(r"\sqrt{-4}+\sqrt{-9}=bi,\qquad b", "5", "2i + 3i.", im_("sqrt(-4)+sqrt(-9)")),
  Z(r"\sqrt{-{a*a}}\cdot i", "-{a}", "a i * i = -a.", re_("sqrt(-a*a)*I"), a=(1, 20)),
  Z(r"x^2+{a*a}=0,\qquad \text{product of the solutions}", "{a}^2", "x = ai or x = -ai.", re_("Mul(*solve(t**2+a*a,t))"), a=(1, 20)),
  Z(r"x^2-2x+{a*a+1}=0,\qquad \text{the imaginary part of the solution with positive imaginary part}", "{a}", "x = 1 + ai or x = 1 - ai.", "max(im(r) for r in solve(t**2-2*t+a*a+1,t))", a=(1, 20)),
  Z(r"\sqrt{-2}\cdot\sqrt{-8}", "-4", "Write each root with i: (i sqrt 2)(i sqrt 8) = -4.", re_("I*sqrt(2)*I*sqrt(8)")),
  Z(r"x^2+x+1=0,\qquad |x_1|", "1", "x = (-1 +- i sqrt 3)/2.", "Abs(solve(t**2+t+1,t)[0])"),
  Z(r"x^2-{2*a}x+{a*a+b*b}=0,\qquad |x_1|", "sqrt({a}^2+{b}^2)", "x = a +- bi.", "Abs(solve(t**2-2*a*t+a*a+b*b,t)[0])", a=(1, 9), b=(1, 9)),
  Z(r"x^2+{a}=0,\qquad x_1\cdot x_2", "{a}", "Vieta: x_1 x_2 = a.", re_("Mul(*solve(t**2+a,t))"), a=(1, 20)),
)

F("algebra_propertiescomplex-f3", REQ,
  Z(r"i^2+{a}", "{a}-1", "i^2 = -1.", re_("I**2+a"), a=(1, 20)),
  Z(r"(2i)^2", "-4", "4 i^2.", re_("(2*I)**2")),
  Z(r"({a}i)^2", "-{a}^2", "a^2 i^2.", re_("(a*I)**2"), a=(1, 20)),
  Z(r"(1+i)^2+(1-i)^2", "0", "2i + (-2i).", re_("(1+I)**2+(1-I)**2")),
  Z(r"z=({a}+i)^2,\qquad " + RE + "z", "{a}^2-1", "a^2 + 2ai + i^2.", re_("(a+I)**2"), a=(1, 20)),
  Z(r"(1+{a}i)(1-{a}i)", "1+{a}^2", "1 - a^2 i^2.", re_("(1+a*I)*(1-a*I)"), a=(1, 20)),
  Z(r"z=({a}+{b}i)^2,\qquad " + IM + "z", "2*{a}*{b}", "(a + bi)^2 = a^2 - b^2 + 2abi.", im_("(a+b*I)**2"), a=(1, 9), b=(1, 9)),
  Z(r"z=\frac{1+i}{\sqrt{2}},\qquad " + IM + r"\,z^2", "1", "z^2 = 2i/2 = i.", im_("((1+I)/sqrt(2))**2")),
  Z(r"z=(\sqrt{3}+i)^2,\qquad " + RE + "z", "2", "3 + 2 sqrt 3 i + i^2.", re_("(sqrt(3)+I)**2")),
)

F("algebra_propertiescomplex-f4", REQ,
  Z(IM + r"\,i^3", "-1", "i^3 = -i.", im_("I**3")),
  Z(r"i^3+i", "0", "-i + i.", re_("I**3+I")),
  Z(IM + r"\left({a}i^3\right)", "-{a}", "a i^3 = -ai.", im_("a*I**3"), a=(1, 20)),
  Z(IM + r"\,i^{{4*k+3}}", "-1", "i^{4k+3} = i^3 = -i.", im_("I**(4*k+3)"), k=(1, 20)),
  Z(r"z=(1+i)^3,\qquad " + RE + "z", "-2", "(1 + i)^2 = 2i, then 2i(1 + i).", re_("(1+I)**3")),
  Z(r"i+i^2+i^3", "-1", "i - 1 - i.", re_("I+I**2+I**3")),
  Z(r"z=(1-i)^3,\qquad " + IM + "z", "-2", "(1 - i)^2 = -2i, then -2i(1 - i).", im_("(1-I)**3")),
  Z(r"i^{{4*k+3}}+i^{{4*m+1}}", "0", "-i + i.", re_("I**(4*k+3)+I**(4*m+1)"), k=(1, 20), m=(1, 20)),
  Z(r"z=\left(\frac{1+i}{\sqrt{2}}\right)^3,\qquad " + RE + "z", "-sqrt(2)/2", "(1 + i)/sqrt 2 = cos(pi/4) + i sin(pi/4).", re_("((1+I)/sqrt(2))**3")),
)

F("algebra_propertiescomplex-f5", REQ,
  Z(r"i^{{4*k}}", "1", "i^4 = 1.", re_("I**(4*k)"), k=(1, 30)),
  Z(r"i^{{4*k+2}}", "-1", "i^{4k+2} = i^2.", re_("I**(4*k+2)"), k=(1, 30)),
  Z(r"i^4+i^8", "2", "1 + 1.", re_("I**4+I**8")),
  Z(r"i+i^2+i^3+i^4", "0", "i - 1 - i + 1.", re_("I+I**2+I**3+I**4")),
  Z(r"i^{{4*k+1}}\cdot i^{{4*m+3}}", "1", "The exponent 4(k + m + 1) is a multiple of 4.", re_("I**(4*k+1)*I**(4*m+3)"), k=(1, 20), m=(1, 20)),
  Z(r"(1+i)^4", "-4", "(2i)^2.", re_("(1+I)**4")),
  Z(r"i+i^2+\dots+i^{{4*k}}", "0", "Every block of four consecutive powers adds up to 0.", re_("sum(I**j for j in range(1,4*k+1))"), k=(1, 20)),
  Z(r"i\cdot i^2\cdot i^3\cdots i^{{4*k}}", "(-1)^{k}", "The exponent is 2k(4k + 1).", re_("I**(2*k*(4*k+1))"), k=(1, 12)),
  Z(r"(1+i)^{{4*k}}", "(-4)^{k}", "(1 + i)^4 = -4.", re_("(1+I)**(4*k)"), k=(1, 8)),
)

F("algebra_propertiescomplex-f6", REQ,
  Z(r"|{3*k}+{4*k}i|", "5*{k}", "sqrt(9k^2 + 16k^2).", "Abs(3*k+4*k*I)", k=(1, 20)),
  Z(r"|{a}+{b}i|", "sqrt({a}^2+{b}^2)", "|z| = sqrt(a^2 + b^2).", "Abs(a+b*I)", a=(1, 20), b=(1, 20)),
  Z(r"|{a}i|", "{a}", "sqrt(0 + a^2).", "Abs(a*I)", a=(1, 20)),
  Z(r"|(1+i)^2|", "2", "(1 + i)^2 = 2i.", "Abs((1+I)**2)"),
  Z(r"\left|\frac{1}{{a}+{a}i}\right|", "1/({a}*sqrt(2))", "|1/z| = 1/|z|.", "Abs(1/(a+a*I))", a=(1, 20)),
  Z(r"z=m+{a}i,\ m>0,\ |z|={a+1},\qquad m", "sqrt(2*{a}+1)", "m^2 + a^2 = (a + 1)^2.", "max(solve(t**2+a*a-(a+1)**2,t))", a=(1, 20)),
  Z(r"|z|=|z-2|,\qquad " + RE + "z", "1", "z is equally far from 0 and 2.", "Rational(1)"),
  Z(r"z={a}+{b}i,\qquad |z^2|", "{a}^2+{b}^2", "|z^2| = |z|^2.", "Abs((a+b*I)**2)", a=(1, 20), b=(1, 20)),
  Z(r"z+|z|={2*a}+{2*b}i,\qquad " + RE + "z", "({a}^2-{b}^2)/{a}", "Im z = 2b; then x + sqrt(x^2 + 4b^2) = 2a.", "solve(t+sqrt(t**2+4*b*b)-2*a,t)[0]", a=(3, 9), b=(1, 2)),
)

F("algebra_propertiescomplex-f7", REQ,
  Z(IM + r"\,\overline{{a}+{b}i}", "-{b}", "The conjugate changes the sign of the imaginary part.", im_("conjugate(a+b*I)"), a=(1, 20), b=(1, 20)),
  Z(r"z={a}+{b}i,\qquad z+\overline{z}", "2*{a}", "z + conj(z) = 2 Re z.", re_("(a+b*I)+conjugate(a+b*I)"), a=(1, 20), b=(1, 20)),
  Z(r"z={a}+{b}i,\qquad " + IM + r"(z-\overline{z})", "2*{b}", "z - conj(z) = 2i Im z.", im_("(a+b*I)-conjugate(a+b*I)"), a=(1, 20), b=(1, 20)),
  Z(r"z={a}+{b}i,\qquad z\cdot\overline{z}", "{a}^2+{b}^2", "z conj(z) = |z|^2.", re_("(a+b*I)*conjugate(a+b*I)"), a=(1, 20), b=(1, 20)),
  Z(IM + r"\,\overline{(1+i)^2}", "-2", "(1 + i)^2 = 2i.", im_("conjugate((1+I)**2)")),
  Z(r"z+2\overline{z}={3*a}-{b}i,\qquad " + IM + "z", "{b}", "With z = x + iy: 3x - iy = 3a - bi.", "b", a=(1, 20), b=(1, 20)),
  Z(r"z=\frac{{a}+i}{1-{a}i},\qquad " + IM + r"\,\overline{z}", "-1", "a + i = i(1 - ai), so z = i.", im_("conjugate((a+I)/(1-a*I))"), a=(1, 20)),
  Z(r"z^2=\overline{z},\qquad \text{number of solutions}", "4", "|z|^2 = |z|: z = 0 or |z| = 1, then z^3 = 1.", "len(solve([u**2-v**2-u, 2*u*v+v],[u,v]))"),
  Z(r"2z-\overline{z}={a}+{3*b}i,\qquad |z|", "sqrt({a}^2+{b}^2)", "With z = x + iy: x + 3iy = a + 3bi.", "sqrt(a*a+b*b)", a=(1, 20), b=(1, 20)),
)

F("algebra_propertiescomplex-f8", REQ,
  Z(r"\left|\overline{{3*k}-{4*k}i}\right|", "5*{k}", "|conj(z)| = |z|.", "Abs(conjugate(3*k-4*k*I))", k=(1, 20)),
  Z(r"z={a}+{b}i,\qquad |\overline{z}|", "sqrt({a}^2+{b}^2)", "|conj(z)| = |z|.", "Abs(conjugate(a+b*I))", a=(1, 20), b=(1, 20)),
  Z(r"z={a}+{b}i,\qquad |z|-|\overline{z}|", "0", "The two moduli are equal.", "Abs(a+b*I)-Abs(conjugate(a+b*I))", a=(1, 20), b=(1, 20)),
  Z(r"\left|\overline{1+i}\right|^2", "2", "|1 + i|^2 = 2.", "Abs(conjugate(1+I))**2"),
  Z(r"|\overline{z}|={a},\qquad z\cdot\overline{z}", "{a}^2", "z conj(z) = |z|^2 = |conj(z)|^2.", "a*a", a=(1, 20)),
  Z(r"z={a}i,\qquad |\overline{z}^2|", "{a}^2", "|conj(z)|^2 = a^2.", "Abs(conjugate(a*I)**2)", a=(1, 20)),
  Z(r"|z|=1,\qquad \left|\frac{1}{z}-\overline{z}\right|", "0", "|z| = 1 gives 1/z = conj(z).", "Abs(1/((3+4*I)/5)-conjugate((3+4*I)/5))"),
  Z(r"z={a}+{b}i,\qquad |z+\overline{z}|", "2*{a}", "z + conj(z) = 2a.", "Abs(a+b*I+conjugate(a+b*I))", a=(1, 20), b=(1, 20)),
  Z(r"z={a}+{b}i,\qquad \frac{|\overline{z}|^2}{|z|}", "sqrt({a}^2+{b}^2)", "|conj(z)| = |z|.", "Abs(conjugate(a+b*I))**2/Abs(a+b*I)", a=(1, 20), b=(1, 20)),
)

F("algebra_propertiescomplex-f9", REQ,
  Z(r"z={a}+{b}i,\qquad |z|\cdot|\overline{z}|", "{a}^2+{b}^2", "|z| |conj(z)| = |z|^2.", "Abs(a+b*I)*Abs(conjugate(a+b*I))", a=(1, 20), b=(1, 20)),
  Z(r"|z|=\sqrt{{a}},\qquad z\cdot\overline{z}", "{a}", "z conj(z) = |z|^2.", "a", a=(1, 20)),
  Z(r"z={3*k}+{4*k}i,\qquad z\cdot\overline{z}", "25*{k}^2", "|z|^2 = 25k^2.", re_("(3*k+4*k*I)*conjugate(3*k+4*k*I)"), k=(1, 20)),
  Z(r"z\cdot\overline{z}={a*a},\qquad |z|", "{a}", "|z|^2 = a^2.", "a", a=(1, 20)),
  Z(r"|z|=2,\qquad \left|\frac{4}{z}-\overline{z}\right|", "0", "4/z = z conj(z)/z = conj(z).", "Abs(4/(2*I)-conjugate(2*I))"),
  Z(r"z={a}+i,\qquad " + RE + r"\frac{1}{z}", "{a}/({a}^2+1)", "1/z = conj(z)/|z|^2.", re_("1/(a+I)"), a=(1, 20)),
  Z(r"z=\frac{3+4i}{5},\qquad " + IM + r"\left(z+\frac{1}{z}\right)", "0", "|z| = 1, so 1/z = conj(z) and z + conj(z) is real.", im_("(3+4*I)/5+5/(3+4*I)")),
  Z(r"z={a}+{b}i,\qquad " + RE + r"\frac{1}{z}", "{a}/({a}^2+{b}^2)", "1/z = conj(z)/|z|^2.", re_("1/(a+b*I)"), a=(1, 20), b=(1, 20)),
  Z(r"z\cdot\overline{z}-{2*a}\," + RE + r"z+{a*a}=0,\qquad " + RE + "z", "{a}", "The relation is |z - a|^2 = 0.", "a", a=(1, 20)),
)

F("algebra_propertiescomplex-f10", REQ,
  Z(r"|z|={a},\ |w|={b},\qquad \max|z+w|", "{a}+{b}", "|z + w| <= |z| + |w|, with equality for w a positive multiple of z.", "a+b", a=(1, 20), b=(1, 20)),
  Z(r"|z|={a},\ |w|={b},\qquad \min|z+w|", "{a}-{b}", "|z + w| >= |z| - |w|.", "a-b", a=(10, 20), b=(1, 9)),
  Z(r"|3+4i|+|-{a}|", "5+{a}", "|3 + 4i| = 5.", "Abs(3+4*I)+Abs(-a)", a=(1, 20)),
  Z(r"|z|=1,\qquad \max|z-({3*k}+{4*k}i)|", "5*{k}+1", "The farthest point of the unit circle from 3k + 4ki.", "max(Abs(cos(x)+I*sin(x)-(3*k+4*k*I)).subs(x,Float(j)*0.004363323129985824) for j in range(1440))", k=(1, 9)),
  Z(r"|z|=1,\qquad \min|z-({3*k}+{4*k}i)|", "5*{k}-1", "The nearest point of the unit circle to 3k + 4ki.", "min(Abs(cos(x)+I*sin(x)-(3*k+4*k*I)).subs(x,Float(j)*0.004363323129985824) for j in range(1440))", k=(1, 9)),
  Z(r"|z|\le {a},\qquad \max|z+{b}i|", "{a}+{b}", "|z + bi| <= |z| + b.", "a+b", a=(1, 20), b=(1, 20)),
  Z(r"\min_{z\in\mathbb{C}}\left(|z-{a}|+|z+{a}|\right)", "2*{a}", "|z - a| + |z + a| >= |(z + a) - (z - a)|.", "2*a", a=(1, 20)),
  Z(r"|z|={a},\qquad \max|z^2+1|", "{a}^2+1", "|z^2 + 1| <= |z|^2 + 1, equality for z real.", "a*a+1", a=(1, 20)),
  Z(r"|z|=1,\qquad \max|z+{a}|", "{a}+1", "|z + a| <= |z| + a, equality at z = 1.", "max(Abs(cos(x)+I*sin(x)+a).subs(x,Float(j)*0.004363323129985824) for j in range(1440))", a=(1, 20)),
)

F("algebra_propertiescomplex-f11", REQ,
  Z(r"|(1+i)(1-i)|", "2", "|1 + i| |1 - i| = sqrt 2 sqrt 2.", "Abs((1+I)*(1-I))"),
  Z(r"|({a}+i)(1+{a}i)|", "{a}^2+1", "Each factor has modulus sqrt(a^2 + 1).", "Abs((a+I)*(1+a*I))", a=(1, 20)),
  Z(r"|(3+4i)\cdot{a}i|", "5*{a}", "5 * a.", "Abs((3+4*I)*a*I)", a=(1, 20)),
  Z(r"|(1+i)^{{a}}|", "2^({a}/2)", "|1 + i| = sqrt 2.", "Abs((1+I)**a)", a=(1, 12)),
  Z(r"|(3+4i)(5+12i)|", "65", "5 * 13.", "Abs((3+4*I)*(5+12*I))"),
  Z(r"|z_1|={a},\ |z_2|={b},\qquad |z_1 z_2^2|", "{a}*{b}^2", "|z_1| |z_2|^2.", "a*b*b", a=(1, 9), b=(1, 9)),
  Z(r"|z|=2,\qquad |z^3\cdot i|", "8", "|z|^3 |i|.", "2**3"),
  Z(r"|(1+i\sqrt{3})^{{a}}|", "2^{a}", "|1 + i sqrt 3| = 2.", "Abs((1+I*sqrt(3))**a)", a=(1, 10)),
  Z(r"|(1+i)(2+i)(3+i)|", "10", "sqrt 2 * sqrt 5 * sqrt 10.", "Abs((1+I)*(2+I)*(3+I))"),
)

F("algebra_propertiescomplex-f12", REQ,
  Z(r"\left|\frac{3+4i}{1+i}\right|", "5/sqrt(2)", "|3 + 4i| / |1 + i|.", "Abs((3+4*I)/(1+I))"),
  Z(r"\left|\frac{{a}}{{a}i}\right|", "1", "a / a.", "Abs(a/(a*I))", a=(1, 20)),
  Z(r"\left|\frac{1+i}{1-i}\right|", "1", "Equal moduli.", "Abs((1+I)/(1-I))"),
  Z(r"\left|\frac{{3*k}+{4*k}i}{{5*k}i}\right|", "1", "5k / 5k.", "Abs((3*k+4*k*I)/(5*k*I))", k=(1, 20)),
  Z(r"\left|\frac{5+12i}{3-4i}\right|", "13/5", "13 / 5.", "Abs((5+12*I)/(3-4*I))"),
  Z(r"\left|\frac{1}{{a}+{b}i}\right|", "1/sqrt({a}^2+{b}^2)", "1/|z|.", "Abs(1/(a+b*I))", a=(1, 20), b=(1, 20)),
  Z(r"\left|\frac{(1+i)^{{a}}}{(1-i)^{{a}}}\right|", "1", "|1 + i| = |1 - i|.", "Abs((1+I)**a/(1-I)**a)", a=(1, 12)),
  Z(r"z={a}i,\qquad \left|\frac{z-1}{z+1}\right|", "1", "|ai - 1| = |ai + 1|.", "Abs((a*I-1)/(a*I+1))", a=(1, 20)),
  Z(r"z={a}+{b}i,\qquad \left|\frac{z}{\overline{z}}\right|", "1", "|z| = |conj(z)|.", "Abs((a+b*I)/conjugate(a+b*I))", a=(1, 20), b=(1, 20)),
)

F("algebra_propertiescomplex-f13", REQ,
  Z(r"|(1+i)^4|", "4", "(sqrt 2)^4.", "Abs((1+I)**4)"),
  Z(r"|({a}i)^3|", "{a}^3", "|ai|^3.", "Abs((a*I)**3)", a=(1, 9)),
  Z(r"|(\sqrt{3}+i)^3|", "8", "|sqrt 3 + i| = 2.", "Abs((sqrt(3)+I)**3)"),
  Z(r"|(3+4i)^2|", "25", "5^2.", "Abs((3+4*I)**2)"),
  Z(r"|z|={a},\qquad |z^4|", "{a}^4", "|z|^4.", "a**4", a=(1, 9)),
  Z(r"|(1-i)^{{2*a}}|", "2^{a}", "(sqrt 2)^{2a}.", "Abs((1-I)**(2*a))", a=(1, 10)),
  Z(r"|z^3|=27,\qquad |z|", "3", "|z|^3 = 27.", "real_root(27,3)"),
  Z(r"\left|\left(\frac{1+i}{\sqrt{2}}\right)^{{a}}\right|", "1", "The base has modulus 1.", "Abs(((1+I)/sqrt(2))**a)", a=(1, 20)),
  Z(r"|z|^2+|z^2|={2*a*a},\qquad |z|", "{a}", "|z^2| = |z|^2, so 2|z|^2 = 2a^2.", "a", a=(1, 20)),
)

F("algebra_propertiescomplex-f14", REQ,
  Z(IM + r"\,\overline{(1+2i)+(3-i)}", "-1", "conj(4 + i) = 4 - i.", im_("conjugate((1+2*I)+(3-I))")),
  Z(r"z_1={a}+i,\ z_2={b}-2i,\qquad " + RE + r"\,\overline{z_1+z_2}", "{a}+{b}", "The conjugate keeps the real part.", re_("conjugate(a+I+b-2*I)"), a=(1, 20), b=(1, 20)),
  Z(r"z_1={a}i,\ z_2={b}i,\qquad " + IM + r"\,\overline{z_1+z_2}", "-({a}+{b})", "conj((a + b) i) = -(a + b) i.", im_("conjugate(a*I+b*I)"), a=(1, 20), b=(1, 20)),
  Z(r"z_1=1+{a}i,\ z_2=2-{b}i,\qquad " + IM + r"\left(\overline{z_1}+\overline{z_2}\right)", "{b}-{a}", "conj(z_1) + conj(z_2) = 3 + (b - a) i.", im_("conjugate(1+a*I)+conjugate(2-b*I)"), a=(1, 20), b=(1, 20)),
  Z(RE + r"\,\overline{(2+i)+(1+2i)}", "3", "The real part of 3 + 3i.", re_("conjugate((2+I)+(1+2*I))")),
  Z(r"z+\overline{z}={2*a},\ z-\overline{z}={2*b}i,\qquad " + IM + "z", "{b}", "z - conj(z) = 2i Im z.", "b", a=(1, 20), b=(1, 20)),
  Z(r"z+2\overline{z}={3*a}+{b}i,\qquad " + IM + "z", "-{b}", "With z = x + iy: 3x - iy = 3a + bi.", "-b", a=(1, 20), b=(1, 20)),
  Z(r"z+\overline{z}=4,\ z\cdot\overline{z}=8,\ " + IM + r"z>0,\qquad " + IM + "z", "2", "Re z = 2 and |z|^2 = 8.", "sqrt(8-4)"),
  Z(r"z+\overline{z}=0,\ |z|={a},\ " + IM + r"z>0,\qquad " + IM + "z", "{a}", "z is purely imaginary.", "a", a=(1, 20)),
)

F("algebra_propertiescomplex-f15", REQ,
  Z(IM + r"\,\overline{(1+i)(2-i)}", "-1", "(1 + i)(2 - i) = 3 + i.", im_("conjugate((1+I)*(2-I))")),
  Z(r"z_1={a}i,\ z_2={b}i,\qquad " + RE + r"\,\overline{z_1 z_2}", "-{a}*{b}", "z_1 z_2 = -ab.", re_("conjugate(a*I*b*I)"), a=(1, 20), b=(1, 20)),
  Z(r"\overline{(2+i)}\cdot\overline{(2-i)}", "5", "conj((2 + i)(2 - i)) = conj(5).", re_("conjugate(2+I)*conjugate(2-I)")),
  Z(IM + r"\,\overline{({a}+i)^2}", "-2*{a}", "(a + i)^2 = a^2 - 1 + 2ai.", im_("conjugate((a+I)**2)"), a=(1, 20)),
  Z(RE + r"\left(\overline{1+i}\cdot\overline{1+2i}\right)", "-1", "conj((1 + i)(1 + 2i)) = conj(-1 + 3i).", re_("conjugate(1+I)*conjugate(1+2*I)")),
  Z(r"z={a}+{b}i,\qquad " + IM + r"\,\overline{iz}", "-{a}", "iz = -b + ai.", im_("conjugate(I*(a+b*I))"), a=(1, 20), b=(1, 20)),
  Z(r"z={a}+{b}i,\qquad " + IM + r"\,\overline{z}^2", "-2*{a}*{b}", "conj(z)^2 = conj(z^2).", im_("conjugate(a+b*I)**2"), a=(1, 9), b=(1, 9)),
  Z(r"z=1+2i,\ w=3-i,\qquad z\overline{w}+\overline{z}w", "2", "The sum equals 2 Re(z conj(w)).", re_("(1+2*I)*conjugate(3-I)+conjugate(1+2*I)*(3-I)")),
  Z(IM + r"\,\overline{(1+i)^3}", "-2", "(1 + i)^3 = -2 + 2i.", im_("conjugate((1+I)**3)")),
)

F("algebra_propertiescomplex-f16", REQ,
  Z(IM + r"\,\overline{\left(\frac{1}{i}\right)}", "1", "1/i = -i.", im_("conjugate(1/I)")),
  Z(IM + r"\,\overline{\left(\frac{{a}}{i}\right)}", "{a}", "a/i = -ai.", im_("conjugate(a/I)"), a=(1, 20)),
  Z(IM + r"\,\overline{\left(\frac{1+i}{1-i}\right)}", "-1", "(1 + i)/(1 - i) = i.", im_("conjugate((1+I)/(1-I))")),
  Z(IM + r"\,\overline{\left(\frac{2+i}{1+i}\right)}", "1/2", "(2 + i)/(1 + i) = (3 - i)/2.", im_("conjugate((2+I)/(1+I))")),
  Z(r"z={a}i,\ w={b},\qquad " + IM + r"\,\overline{\left(\frac{z}{w}\right)}", "-{a}/{b}", "conj(z)/conj(w) = -ai/b.", im_("conjugate(a*I/b)"), a=(1, 20), b=(1, 20)),
  Z(RE + r"\,\overline{\left(\frac{1}{{a}+i}\right)}", "{a}/({a}^2+1)", "1/(a + i) = (a - i)/(a^2 + 1).", re_("conjugate(1/(a+I))"), a=(1, 20)),
  Z(IM + r"\,\overline{\left(\frac{{a}+{b}i}{{b}-{a}i}\right)}", "-1", "a + bi = i(b - ai), so the fraction is i.", im_("conjugate((a+b*I)/(b-a*I))"), a=(1, 20), b=(1, 20)),
  Z(r"z={a}+{b}i,\qquad " + IM + r"\,\overline{\left(\frac{1}{z}\right)}", "{b}/({a}^2+{b}^2)", "conj(1/z) = 1/conj(z) = z/|z|^2.", im_("conjugate(1/(a+b*I))"), a=(1, 20), b=(1, 20)),
  Z(r"z=1+i,\qquad " + IM + r"\frac{z}{\overline{z}}", "1", "(1 + i)/(1 - i) = i.", im_("(1+I)/conjugate(1+I)")),
)

F("algebra_propertiescomplex-f17", REQ,
  Z(IM + r"\,\overline{i^3}", "1", "i^3 = -i.", im_("conjugate(I**3)")),
  Z(r"\overline{({a}i)^2}", "-{a}^2", "(ai)^2 = -a^2 is real.", re_("conjugate((a*I)**2)"), a=(1, 20)),
  Z(IM + r"\left(\overline{1+i}\right)^2", "-2", "(1 - i)^2 = -2i.", im_("conjugate(1+I)**2")),
  Z(r"\overline{(1+i)^4}", "-4", "(1 + i)^4 = -4.", re_("conjugate((1+I)**4)")),
  Z(RE + r"\,\overline{({a}+i)^2}", "{a}^2-1", "(a + i)^2 = a^2 - 1 + 2ai.", re_("conjugate((a+I)**2)"), a=(1, 20)),
  Z(r"z=i,\qquad " + IM + r"\left(\overline{z}\right)^3", "1", "(-i)^3 = i.", im_("conjugate(I)**3")),
  Z(r"\overline{z}^2=z,\ z\neq 0,\qquad \text{number of solutions}", "3", "|z| = 1 and z^3 = 1.", "len([s for s in solve([u**2-v**2-u, -2*u*v-v],[u,v]) if s!=(0,0)])"),
  Z(r"\left(\overline{1+i\sqrt{3}}\right)^3", "-8", "(1 + i sqrt 3)^3 = -8.", re_("conjugate(1+I*sqrt(3))**3")),
  Z(IM + r"\,\overline{(2+i)^3}", "-11", "(2 + i)^3 = 2 + 11i.", im_("conjugate((2+I)**3)")),
)

F("algebra_propertiescomplex-f18", REQ,
  Z(IM + r"\frac{1}{i}", "-1", "Multiply by conj(i) = -i.", im_("1/I")),
  Z(RE + r"\frac{1}{1+i}", "1/2", "(1 - i)/2.", re_("1/(1+I)")),
  Z(IM + r"\frac{{a}}{1-i}", "{a}/2", "a(1 + i)/2.", im_("a/(1-I)"), a=(1, 20)),
  Z(RE + r"\frac{3+4i}{1+2i}", "11/5", "(3 + 4i)(1 - 2i)/5.", re_("(3+4*I)/(1+2*I)")),
  Z(RE + r"\frac{{a}+{b}i}{i}", "{b}", "(a + bi)(-i) = b - ai.", re_("(a+b*I)/I"), a=(1, 20), b=(1, 20)),
  Z(IM + r"\frac{2+i}{2-i}", "4/5", "(2 + i)^2/5 = (3 + 4i)/5.", im_("(2+I)/(2-I)")),
  Z(IM + r"\frac{{a}+i}{{a}-i}", "2*{a}/({a}^2+1)", "(a + i)^2/(a^2 + 1).", im_("(a+I)/(a-I)"), a=(1, 20)),
  Z(RE + r"\frac{(1+i)^2}{1-i}", "-1", "2i(1 + i)/2 = -1 + i.", re_("(1+I)**2/(1-I)")),
  Z(r"z={a}+{b}i,\qquad \frac{1}{z}+\frac{1}{\overline{z}}", "2*{a}/({a}^2+{b}^2)", "(conj(z) + z)/|z|^2.", re_("1/(a+b*I)+1/(a-b*I)"), a=(1, 20), b=(1, 20)),
)

# ---------------------------------------------------------------- geometric interpretation
F("algebra_geometricinterpretationcomplex-f1", REQ,
  Z(r"z={a}-{b}i,\qquad \text{the ordinate of the image }M", "-{b}", "M(x, y) with y = Im z.", "-b", a=(1, 20), b=(1, 20)),
  Z(r"z=(1+i)^2,\qquad \text{the abscissa of the image }M", "0", "(1 + i)^2 = 2i lies on Oy.", re_("(1+I)**2")),
  Z(r"z={3*k}+{4*k}i,\qquad OM", "5*{k}", "OM = |z|.", "Abs(3*k+4*k*I)", k=(1, 20)),
  Z(r"z=(m-2)+(m+1)i\text{ has its image on }Oy,\qquad m", "2", "Re z = 0.", "solve(t-2,t)[0]"),
  Z(r"z=(m+1)+(2m-{a})i\text{ has its image on the line }y=x,\qquad m", "{a}+1", "m + 1 = 2m - a.", "solve(t+1-(2*t-a),t)[0]", a=(1, 20)),
  Z(r"z={a}i(1+i),\qquad \text{the quadrant of the image }M", "2", "z = -a + ai.", "2", a=(1, 20)),
  Z(r"|z|=1,\ " + RE + r"z=\frac{1}{2},\ " + IM + r"z>0,\qquad " + IM + "z", "sqrt(3)/2", "y^2 = 1 - 1/4.", "sqrt(1-Rational(1,4))"),
  Z(r"\text{the area of the triangle with vertices }0,\ {a},\ {b}i", "{a}*{b}/2", "A right triangle with legs a and b.", "Rational(a*b,2)", a=(1, 20), b=(1, 20)),
  Z(r"z\text{ has its image on the circle }|z|={5*k}\text{ and }" + RE + r"z={3*k},\ " + IM + r"z<0;\qquad " + IM + "z", "-4*{k}", "y^2 = 25k^2 - 9k^2.", "-sqrt(25*k*k-9*k*k)", k=(1, 20)),
)

F("algebra_geometricinterpretationcomplex-f2", REQ,
  Z(r"z_M={a}+{b}i,\ z_N=0,\qquad MN", "sqrt({a}^2+{b}^2)", "MN = |z_M - z_N|.", "Abs(a+b*I)", a=(1, 20), b=(1, 20)),
  Z(r"z_M=1+i,\ z_N=4+5i,\qquad MN", "5", "|3 + 4i|.", "Abs(4+5*I-1-I)"),
  Z(r"z_M={a}i,\ z_N=-{b}i,\qquad MN", "{a}+{b}", "|(a + b) i|.", "Abs(a*I+b*I)", a=(1, 20), b=(1, 20)),
  Z(r"z_M=1+{a}i,\ z_N=1-{a}i,\qquad MN", "2*{a}", "|2ai|.", "Abs(2*a*I)", a=(1, 20)),
  Z(r"\text{the perimeter of the triangle with vertices }0,\ {3*k},\ {4*k}i", "12*{k}", "3k + 4k + 5k.", "3*k+4*k+Abs(3*k-4*k*I)", k=(1, 20)),
  Z(r"|z-1|=|z-i|,\ " + RE + r"z={a},\qquad " + IM + "z", "{a}", "The points equally far from 1 and i form the line y = x.", "solve((a-1)**2+t**2-(a**2+(t-1)**2),t)[0]", a=(1, 20)),
  Z(r"|z-{2*a}|=|z-{2*b}|=|z-{2*a}i|,\qquad " + IM + "z", "{a}+{b}", "x = a + b from the first equality, then x = y.", "solve(((a+b)-2*a)**2+t**2-((a+b)**2+(t-2*a)**2),t)[0]", a=(1, 9), b=(10, 20)),
  Z(r"\text{the circumradius of the triangle with vertices }{a},\ -{a},\ {a}i", "{a}", "All three vertices are at distance a from 0.", "Abs(a*I)", a=(1, 20)),
  Z(r"z_A=0,\ z_B={a},\ z_C={a}+{b}i,\qquad AC", "sqrt({a}^2+{b}^2)", "|z_C - z_A|.", "Abs(a+b*I)", a=(1, 20), b=(1, 20)),
)

F("algebra_geometricinterpretationcomplex-f3", REQ,
  Z(r"z_A=0,\ z_B=1+i,\ z_C=2,\ z_D=3+i,\qquad \frac{z_B-z_A}{z_D-z_C}", "1", "The ratio is real, so AB and CD are parallel.", re_("(1+I)/(1+I)")),
  Z(r"z_A=0,\ z_B={a}+{a}i,\ z_C=0,\ z_D=1+i,\qquad \frac{z_B-z_A}{z_D-z_C}", "{a}", "(a + ai)/(1 + i) = a.", re_("(a+a*I)/(1+I)"), a=(1, 20)),
  Z(r"z_A=1,\ z_B={2*a+1}+{2*b}i,\ z_C=i,\ z_D={a}+{b+1}i,\qquad \frac{z_B-z_A}{z_D-z_C}", "2", "z_B - z_A = 2(z_D - z_C).", re_("(2*a+2*b*I)/(a+b*I)"), a=(1, 20), b=(1, 20)),
  Z(r"z_A=0,\ z_B=1+{a}i,\ z_C=1,\ z_D=2+mi,\ AB\parallel CD,\qquad m", "{a}", "(1 + ai)/(1 + mi) must be real.", "solve(im(expand((1+a*I)*(1-r*I))),r)[0]", a=(1, 20)),
  Z(r"z_A=0,\ z_B={a}+i,\ z_C=0,\ z_D={b}+mi,\ AB\parallel CD,\qquad m", "{b}/{a}", "(a + i)/(b + mi) real: am = b.", "solve(im(expand((a+I)*(b-r*I))),r)[0]", a=(1, 20), b=(1, 20)),
  Z(r"z_A=i,\ z_B=2+3i,\ z_C=0,\ z_D=m+{a}i,\ AB\parallel CD,\qquad m", "{a}", "AB has direction 2 + 2i, so CD must have equal coordinates.", "solve(im(expand((2+2*I)*(r-a*I))),r)[0]", a=(1, 20)),
  Z(r"z_A=1,\ z_B={a+1}+{a}i,\ z_C=i,\ z_D=m+{b+1}i,\ AB\parallel CD,\qquad m", "{b}", "(a + ai)/(m + bi) real gives m = b.", "solve(im(expand((a+a*I)*(r-b*I))),r)[0]", a=(1, 20), b=(1, 20)),
  Z(r"z_A=0,\ z_B={a}+{b}i,\ z_C=1,\ z_D=1+m+{2*b}i,\ AB\parallel CD,\qquad m", "2*{a}", "CD must be a real multiple of a + bi.", "solve(im(expand((a+b*I)*(r-2*b*I))),r)[0]", a=(1, 20), b=(1, 20)),
  Z(r"\text{trapezoid }ABCD\text{ with }AB\parallel CD:\ z_A=0,\ z_B={2*a},\ z_C={a}+{b}i,\ z_D=m+{b}i,\ m<{a};\ CD={a},\qquad m", "0", "CD is horizontal of length a.", "a-a", a=(1, 20), b=(1, 20)),
)

F("algebra_geometricinterpretationcomplex-f4", REQ,
  Z(r"z_A=0,\ z_B=1,\ z_C=1+{a}i,\qquad " + RE + r"\frac{z_B-z_A}{z_C-z_B}", "0", "The ratio 1/(ai) is purely imaginary: AB is perpendicular to BC.", re_("1/(a*I)"), a=(1, 20)),
  Z(r"z_A=0,\ z_B=1,\ z_C=1+{a}i,\qquad " + IM + r"\frac{z_B-z_A}{z_C-z_B}", "-1/{a}", "1/(ai) = -i/a.", im_("1/(a*I)"), a=(1, 20)),
  Z(r"z_A=0,\ z_B={a},\ z_C={a}+{b}i,\qquad \angle ABC", "pi/2", "AB is horizontal and BC is vertical.", "pi/2", a=(1, 20), b=(1, 20)),
  Z(r"z_A=0,\ z_B={a}+{a}i,\ z_C=m,\ AB\perp BC,\qquad m", "2*{a}", "(z_B - z_A)/(z_C - z_B) must be purely imaginary.", "solve(re(expand((a+a*I)*conjugate(r-a-a*I))),r)[0]", a=(1, 20)),
  Z(r"z_A=-1,\ z_B=0,\ z_C=m+{a}i,\ AB\perp BC,\qquad m", "0", "AB is on the real axis, so BC must be vertical.", "solve(re(expand(1*conjugate(r+a*I))),r)[0]", a=(1, 20)),
  Z(r"z_A=0,\ z_B={a},\ z_C=m+{b}i,\ AB\perp BC,\qquad m", "{a}", "BC must be vertical.", "solve(re(expand(a*conjugate(r+b*I-a))),r)[0]", a=(1, 20), b=(1, 20)),
  Z(r"z_A=1+i,\ z_B={a+1}+2i,\ z_C=m+4i,\ AB\perp BC,\qquad m", "{a}+1-2/{a}", "(a + i) . ((m - a - 1) + 2i) = 0 as vectors.", "solve(re(expand((a+I)*conjugate(r+4*I-(a+1)-2*I))),r)[0]", a=(1, 20)),
  Z(r"z_A=0,\ z_B={a},\ z_C={a}+{b}i,\qquad S_{ABC}", "{a}*{b}/2", "The triangle is right-angled at B.", "Rational(a*b,2)", a=(1, 20), b=(1, 20)),
  Z(r"z_A={a}i,\ z_B=0,\ z_C=m,\ m>0,\ \angle ABC=\frac{\pi}{2},\ AC={a+1},\qquad m", "sqrt(2*{a}+1)", "Pythagoras: m^2 + a^2 = (a + 1)^2.", "max(solve(t**2+a*a-(a+1)**2,t))", a=(1, 20)),
)

F("algebra_geometricinterpretationcomplex-f5", REQ,
  Z(r"z_A=0,\ z_B=1+i,\ z_C={a}+{a}i,\qquad \frac{z_B-z_A}{z_C-z_A}", "1/{a}", "The ratio is real: the points are collinear.", re_("(1+I)/(a+a*I)"), a=(1, 20)),
  Z(r"z_A=1,\ z_B=2+i,\ z_C=m+2i\text{ collinear},\qquad m", "3", "The direction 1 + i repeats.", "solve(im(expand((1+I)*conjugate(r+2*I-1))),r)[0]"),
  Z(r"z_A=0,\ z_B={a},\ z_C={b},\qquad \frac{z_B-z_A}{z_C-z_A}", "{a}/{b}", "All three points are on the real axis.", "Rational(a,b)", a=(1, 20), b=(1, 20)),
  Z(r"z_A=i,\ z_B=1+2i,\ z_C=m+{a+1}i\text{ collinear},\qquad m", "{a}", "The line is y = x + 1.", "solve(im(expand((1+I)*conjugate(r+(a+1)*I-I))),r)[0]", a=(1, 20)),
  Z(r"z_A=0,\ z_B={a}+{b}i,\ z_C=m+{2*b}i\text{ collinear},\qquad m", "2*{a}", "z_C = 2 z_B.", "solve(im(expand((a+b*I)*conjugate(r+2*b*I))),r)[0]", a=(1, 20), b=(1, 20)),
  Z(r"z_A=0,\ z_B=1+3i,\ z_C=m+(2m+1)i\text{ collinear},\qquad m", "1", "(2m + 1)/m = 3.", "solve(im(expand((1+3*I)*conjugate(r+(2*r+1)*I))),r)[0]"),
  Z(r"z_A=1,\ z_B=i,\ z_C=m+mi\text{ collinear},\qquad m", "1/2", "The line through 1 and i is x + y = 1.", "solve(im(expand((I-1)*conjugate(r+r*I-1))),r)[0]"),
  Z(r"z_A=2,\ z_B={a}i,\ z_C=m+mi\text{ collinear},\qquad m", "2*{a}/({a}+2)", "The line is x/2 + y/a = 1.", "solve(im(expand((a*I-2)*conjugate(r+r*I-2))),r)[0]", a=(1, 20)),
  Z(r"z_A=-1,\ z_B=1+{a}i,\ z_C=3+mi\text{ collinear},\qquad m", "2*{a}", "z_B is the midpoint of AC.", "solve(im(expand((2+a*I)*conjugate(4+r*I))),r)[0]", a=(1, 20)),
)

F("algebra_geometricinterpretationcomplex-f6", REQ,
  Z(r"ABCD\text{ parallelogram: }z_A=0,\ z_B={a},\ z_C={a}+{b}i,\qquad " + IM + "z_D", "{b}", "z_D = z_A + z_C - z_B.", im_("0+a+b*I-a"), a=(1, 20), b=(1, 20)),
  Z(r"ABCD\text{ parallelogram: }z_A=1+i,\ z_B={a}+i,\ z_D=1+{b}i,\qquad " + RE + "z_C", "{a}", "z_C = z_B + z_D - z_A.", re_("a+I+1+b*I-1-I"), a=(1, 20), b=(1, 20)),
  Z(r"ABCD\text{ parallelogram: }z_A=1+i,\ z_B={a}+i,\ z_D=1+{b}i,\qquad " + IM + "z_C", "{b}", "z_C = z_B + z_D - z_A.", im_("a+I+1+b*I-1-I"), a=(1, 20), b=(1, 20)),
  Z(r"ABCD\text{ parallelogram: }z_A=1,\ z_B=3+i,\ z_C=4+3i,\qquad |z_D|", "2*sqrt(2)", "z_D = z_A + z_C - z_B = 2 + 2i.", "Abs(1+4+3*I-3-I)"),
  Z(r"ABCD\text{ parallelogram: }z_A=0,\ z_C={2*a}+{2*b}i,\qquad \text{the real part of its centre}", "{a}", "The centre is the midpoint of AC.", re_("(2*a+2*b*I)/2"), a=(1, 20), b=(1, 20)),
  Z(r"ABCD\text{ parallelogram: }z_A=-{a},\ z_B=0,\ z_C={b}i,\qquad |z_D|", "sqrt({a}^2+{b}^2)", "z_D = -a + bi.", "Abs(-a+b*I)", a=(1, 20), b=(1, 20)),
  Z(r"ABCD\text{ parallelogram: }z_A=0,\ z_B=2,\ z_D=1+i,\qquad AC", "sqrt(10)", "z_C = 3 + i.", "Abs(2+1+I)"),
  Z(r"ABCD\text{ parallelogram: }z_A=m,\ z_B=1+i,\ z_C=3+2i,\ z_D={a}+i,\qquad m", "{a}-2", "z_A = z_B + z_D - z_C.", re_("1+I+a+I-3-2*I"), a=(1, 20)),
  Z(r"ABCD\text{ parallelogram: }z_A=0,\ z_B={a},\ z_D={b}+{c}i,\qquad S_{ABCD}", "{a}*{c}", "Base a and height c.", "a*c", a=(1, 20), b=(1, 20), c=(1, 20)),
)

F("algebra_geometricinterpretationcomplex-f7", REQ,
  Z(r"z_M={2*a},\ z_N={2*b}i,\qquad " + RE + "z_P", "{a}", "z_P = (z_M + z_N)/2.", re_("(2*a+2*b*I)/2"), a=(1, 20), b=(1, 20)),
  Z(r"z_M={2*a},\ z_N={2*b}i,\qquad " + IM + "z_P", "{b}", "z_P = (z_M + z_N)/2.", im_("(2*a+2*b*I)/2"), a=(1, 20), b=(1, 20)),
  Z(r"z_M=1+i,\ z_N={a}+{b}i,\qquad " + RE + "z_P", "(1+{a})/2", "The average of the real parts.", re_("(1+I+a+b*I)/2"), a=(1, 20), b=(1, 20)),
  Z(r"z_P={a}+{b}i\text{ midpoint of }MN,\ z_M=0,\qquad |z_N|", "2*sqrt({a}^2+{b}^2)", "z_N = 2 z_P - z_M.", "Abs(2*(a+b*I))", a=(1, 20), b=(1, 20)),
  Z(r"z_M=1+i,\ z_N=1-i,\qquad |z_P|", "1", "z_P = 1.", "Abs((1+I+1-I)/2)"),
  Z(r"z_M={a}+{b}i,\ z_N=\overline{z_M},\qquad z_P", "{a}", "z_P = (z + conj(z))/2 = Re z.", re_("(a+b*I+a-b*I)/2"), a=(1, 20), b=(1, 20)),
  Z(r"\text{triangle }0,\ {2*a},\ {2*b}i:\ \text{the median from }0", "sqrt({a}^2+{b}^2)", "The midpoint of the opposite side is a + bi.", "Abs(a+b*I)", a=(1, 20), b=(1, 20)),
  Z(r"z={a},\ P\text{ midpoint of }z\text{ and }iz,\qquad |z_P|", "{a}/sqrt(2)", "z_P = a(1 + i)/2.", "Abs((a+a*I)/2)", a=(1, 20)),
  Z(r"z_M=1,\ z_P=i\text{ midpoint of }MN,\qquad " + RE + "z_N", "-1", "z_N = 2i - 1.", re_("2*I-1")),
)

F("algebra_geometricinterpretationcomplex-f8", REQ,
  Z(r"z_A=0,\ z_B={3*a},\ z_C={3*b}i,\qquad " + RE + "z_G", "{a}", "z_G = (z_A + z_B + z_C)/3.", re_("(3*a+3*b*I)/3"), a=(1, 20), b=(1, 20)),
  Z(r"z_A=0,\ z_B={3*a},\ z_C={3*b}i,\qquad " + IM + "z_G", "{b}", "z_G = (z_A + z_B + z_C)/3.", im_("(3*a+3*b*I)/3"), a=(1, 20), b=(1, 20)),
  Z(r"z_A={a}+i,\ z_B={b}-i,\ z_C={c},\qquad " + RE + "z_G", "({a}+{b}+{c})/3", "Average of the real parts.", re_("(a+I+b-I+c)/3"), a=(1, 20), b=(1, 20), c=(1, 20)),
  Z(r"z_G=0,\ z_A=1+i,\ z_B=2-3i,\qquad |z_C|", "sqrt(13)", "z_C = -z_A - z_B = -3 + 2i.", "Abs(-(1+I)-(2-3*I))"),
  Z(r"z_A=1,\ z_B=\omega,\ z_C=\omega^2,\ \omega^2+\omega+1=0,\qquad |z_G|", "0", "1 + omega + omega^2 = 0.", "Abs(expand(1+" + OMEGA + "+(" + OMEGA + ")**2))"),
  Z(r"z_A=0,\ z_B=2,\ z_C=1+i\sqrt{3},\qquad " + IM + "z_G", "sqrt(3)/3", "z_G = (3 + i sqrt 3)/3.", im_("(2+1+I*sqrt(3))/3")),
  Z(r"z_A=0,\ z_B={3*a},\ z_C={3*b}i,\qquad |z_G|", "sqrt({a}^2+{b}^2)", "z_G = a + bi.", "Abs(a+b*I)", a=(1, 20), b=(1, 20)),
  Z(r"z_A={a},\ z_B={a}i,\ z_G=1+i,\qquad " + RE + "z_C", "3-{a}", "z_C = 3 z_G - z_A - z_B.", re_("3*(1+I)-a-a*I"), a=(1, 20)),
  Z(r"z={a},\ \text{the centroid of }z,\ iz,\ -z;\qquad " + IM + "z_G", "{a}/3", "z_G = iz/3.", im_("(a+a*I-a)/3"), a=(1, 20)),
)

# ---------------------------------------------------------------- trigonometric form
F("algebra_trigonometricinterpretationcomplex-f1", REQ,
  Z(r"z={3*k}+{4*k}i,\qquad r", "5*{k}", "r = sqrt(x^2 + y^2).", "Abs(3*k+4*k*I)", k=(1, 20)),
  Z(r"z=-{a},\qquad r", "{a}", "r = |z|.", "Abs(-a)", a=(1, 20)),
  Z(r"z={a}+{a}i,\qquad r", "{a}*sqrt(2)", "sqrt(2a^2).", "Abs(a+a*I)", a=(1, 20)),
  Z(r"z=1+i\sqrt{3},\qquad r", "2", "sqrt(1 + 3).", "Abs(1+I*sqrt(3))"),
  Z(r"z=(1+i)^2,\qquad r", "2", "(1 + i)^2 = 2i.", "Abs((1+I)**2)"),
  Z(r"z=\frac{{a}}{i},\qquad r", "{a}", "a/i = -ai.", "Abs(a/I)", a=(1, 20)),
  Z(r"z=\sin\frac{\pi}{{a}}+i\cos\frac{\pi}{{a}},\qquad r", "1", "sin^2 + cos^2 = 1.", "Abs(sin(pi/a)+I*cos(pi/a))", a=(2, 9)),
  Z(r"z=1+\cos\frac{\pi}{3}+i\sin\frac{\pi}{3},\qquad r", "sqrt(3)", "r = 2 cos(pi/6).", "Abs(1+cos(pi/3)+I*sin(pi/3))"),
  Z(r"z={a}(\cos 1+i\sin 1),\qquad r", "{a}", "The trigonometric form shows r directly.", "Abs(a*(cos(1)+I*sin(1)))", a=(1, 20)),
)

F("algebra_trigonometricinterpretationcomplex-f2", REQ_ARG,
  A(r"\arg(1+i)", "pi/4", "x = y > 0.", arg_("1+I")),
  A(r"\arg(i)", "pi/2", "i lies on the positive Oy semi-axis.", arg_("I")),
  A(r"\arg(-{a})", "pi", "A negative real number.", arg_("-a"), a=(1, 20)),
  A(r"\arg(-1+i)", "3*pi/4", "Second quadrant, tan = -1.", arg_("-1+I")),
  A(r"\arg(1-i\sqrt{3})", "5*pi/3", "Fourth quadrant, tan = -sqrt 3.", arg_("1-I*sqrt(3)")),
  A(r"z={a}\left(\cos\frac{\pi}{3}+i\sin\frac{\pi}{3}\right),\qquad " + RE + "z", "{a}/2", "Re z = r cos(arg z).", re_("a*(cos(pi/3)+I*sin(pi/3))"), a=(1, 20)),
  A(r"\arg(-\sqrt{3}-i)", "7*pi/6", "Third quadrant, tan = 1/sqrt 3.", arg_("-sqrt(3)-I")),
  A(r"z=2\left(\cos\frac{2\pi}{3}+i\sin\frac{2\pi}{3}\right),\qquad " + IM + "z", "sqrt(3)", "Im z = r sin(arg z).", im_("2*(cos(2*pi/3)+I*sin(2*pi/3))")),
  A(r"\arg\left(\sin\frac{\pi}{6}+i\cos\frac{\pi}{6}\right)", "pi/3", "sin(pi/6) = cos(pi/3) and cos(pi/6) = sin(pi/3).", arg_("sin(pi/6)+I*cos(pi/6)")),
)

F("algebra_trigonometricinterpretationcomplex-f3", REQ_ARG,
  A(r"z=2\left(\cos\frac{\pi}{3}+i\sin\frac{\pi}{3}\right),\qquad \left|\frac{1}{z}\right|", "1/2", "1/z has modulus 1/r.", "Abs(1/(2*(cos(pi/3)+I*sin(pi/3))))"),
  A(r"\arg z=\frac{\pi}{4},\qquad \arg\frac{1}{z}", "7*pi/4", "arg(1/z) = -arg z, taken in [0, 2pi).", arg_("1/(cos(pi/4)+I*sin(pi/4))")),
  A(r"z={a}(\cos 0+i\sin 0),\qquad " + RE + r"\frac{1}{z}", "1/{a}", "1/z = (1/a)(cos 0 + i sin 0).", re_("1/Integer(a)"), a=(1, 20)),
  A(r"z=1+i,\qquad \arg\frac{1}{z}", "7*pi/4", "arg z = pi/4.", arg_("1/(1+I)")),
  A(r"z={a}\left(\cos\frac{\pi}{6}+i\sin\frac{\pi}{6}\right),\qquad " + IM + r"\frac{1}{z}", "-1/(2*{a})", "1/z = (1/a)(cos(-pi/6) + i sin(-pi/6)).", im_("1/(a*(cos(pi/6)+I*sin(pi/6)))"), a=(1, 20)),
  A(r"z=3+4i,\qquad \left|\frac{1}{z}\right|", "1/5", "1/|z|.", "Abs(1/(3+4*I))"),
  A(r"z=\cos\frac{\pi}{{a}}+i\sin\frac{\pi}{{a}},\qquad z+\frac{1}{z}", "2*cos(pi/{a})", "1/z = cos(pi/a) - i sin(pi/a).", re_("cos(pi/a)+I*sin(pi/a)+1/(cos(pi/a)+I*sin(pi/a))"), a=(2, 9)),
  A(r"z=\cos\frac{\pi}{{a}}+i\sin\frac{\pi}{{a}},\qquad " + IM + r"\left(z-\frac{1}{z}\right)", "2*sin(pi/{a})", "z - 1/z = 2i sin(pi/a).", im_("cos(pi/a)+I*sin(pi/a)-1/(cos(pi/a)+I*sin(pi/a))"), a=(2, 9)),
  A(r"z=\sqrt{3}+i,\qquad " + RE + r"\frac{1}{z}", "sqrt(3)/4", "1/z = (1/2)(cos(-pi/6) + i sin(-pi/6)).", re_("1/(sqrt(3)+I)")),
)

F("algebra_trigonometricinterpretationcomplex-f4", REQ_ARG,
  A(r"z=1+i,\qquad \arg\overline{z}", "7*pi/4", "arg conj(z) = -arg z.", arg_("conjugate(1+I)")),
  A(r"z=2\left(\cos\frac{\pi}{6}+i\sin\frac{\pi}{6}\right),\qquad " + IM + r"\,\overline{z}", "-1", "conj(z) = 2(cos(-pi/6) + i sin(-pi/6)).", im_("conjugate(2*(cos(pi/6)+I*sin(pi/6)))")),
  A(r"\arg\overline{i}", "3*pi/2", "conj(i) = -i.", arg_("conjugate(I)")),
  A(r"\arg\overline{(-1+i)}", "5*pi/4", "conj(-1 + i) = -1 - i.", arg_("conjugate(-1+I)")),
  A(r"z={a}\left(\cos\frac{\pi}{5}+i\sin\frac{\pi}{5}\right),\qquad z\cdot\overline{z}", "{a}^2", "z conj(z) = r^2.", re_("a*(cos(pi/5)+I*sin(pi/5))*conjugate(a*(cos(pi/5)+I*sin(pi/5)))"), a=(1, 20)),
  A(r"z=\cos\frac{\pi}{6}+i\sin\frac{\pi}{6},\qquad " + IM + r"\frac{z}{\overline{z}}", "sqrt(3)/2", "z/conj(z) = cos(pi/3) + i sin(pi/3).", im_("(cos(pi/6)+I*sin(pi/6))/conjugate(cos(pi/6)+I*sin(pi/6))")),
  A(r"z=1+i,\qquad \arg\frac{z}{\overline{z}}", "pi/2", "2 arg z.", arg_("(1+I)/conjugate(1+I)")),
  A(r"z={a}\left(\cos\frac{\pi}{3}+i\sin\frac{\pi}{3}\right),\qquad z+\overline{z}", "{a}", "z + conj(z) = 2r cos(pi/3).", re_("2*a*cos(pi/3)"), a=(1, 20)),
  A(r"z=1+i\sqrt{3},\qquad \arg\overline{z}^2", "4*pi/3", "arg conj(z) = 5pi/3; doubling gives 10pi/3 = 4pi/3 (mod 2pi).", arg_("conjugate(1+I*sqrt(3))**2")),
)

F("algebra_trigonometricinterpretationcomplex-f5", REQ,
  Z(r"z=3+4i,\qquad \cos(\arg z)", "3/5", "cos = x/r.", "Rational(3,5)"),
  Z(r"z=3+4i,\qquad \sin(\arg z)", "4/5", "sin = y/r.", "sin(arg(3+4*I))"),
  Z(r"z={a}+{b}i,\qquad \tan(\arg z)", "{b}/{a}", "tan = y/x.", "tan(arg(a+b*I))", a=(1, 20), b=(1, 20)),
  Z(r"z={a}-{a}i,\qquad \cos(\arg z)", "sqrt(2)/2", "x/r = a/(a sqrt 2).", "cos(arg(a-a*I))", a=(1, 20)),
  Z(r"z=-3+4i,\qquad \sin(\arg z)", "4/5", "y/r = 4/5.", "sin(arg(-3+4*I))"),
  Z(r"z={5*k}-{12*k}i,\qquad \tan(\arg z)", "-12/5", "y/x.", "tan(arg(5*k-12*k*I))", k=(1, 20)),
  Z(r"z=-1-i\sqrt{3},\qquad \cos(\arg z)", "-1/2", "x/r = -1/2.", "cos(arg(-1-I*sqrt(3)))"),
  Z(r"z={a}+{b}i,\qquad \sin(2\arg z)", "2*{a}*{b}/({a}^2+{b}^2)", "sin 2t = 2 sin t cos t = 2xy/r^2.", "sin(2*arg(a+b*I))", a=(1, 9), b=(1, 9)),
  Z(r"z=3+4i,\qquad \cos(2\arg z)", "-7/25", "cos 2t = (x^2 - y^2)/r^2.", "cos(2*arg(3+4*I))"),
)

F("algebra_trigonometricinterpretationcomplex-f6", REQ,
  Z(r"z_1=2(\cos 0+i\sin 0),\ z_2=3\left(\cos\frac{\pi}{2}+i\sin\frac{\pi}{2}\right),\qquad " + RE + "(z_1+z_2)", "2", "z_1 = 2 and z_2 = 3i.", re_("2*(cos(0)+I*sin(0))+3*(cos(pi/2)+I*sin(pi/2))")),
  Z(r"z_1=2(\cos 0+i\sin 0),\ z_2=3\left(\cos\frac{\pi}{2}+i\sin\frac{\pi}{2}\right),\qquad " + IM + "(z_1+z_2)", "3", "z_1 = 2 and z_2 = 3i.", im_("2*(cos(0)+I*sin(0))+3*(cos(pi/2)+I*sin(pi/2))")),
  Z(r"z_1={a}(\cos\pi+i\sin\pi),\ z_2={b}(\cos 0+i\sin 0),\qquad z_1+z_2", "{b}-{a}", "z_1 = -a and z_2 = b.", re_("a*(cos(pi)+I*sin(pi))+b"), a=(1, 20), b=(1, 20)),
  Z(r"z_1=\cos\frac{\pi}{3}+i\sin\frac{\pi}{3},\ z_2=\cos\frac{\pi}{3}-i\sin\frac{\pi}{3},\qquad |z_1+z_2|", "1", "The sum is 2 cos(pi/3).", "Abs(2*cos(pi/3))"),
  Z(r"z_1=2\left(\cos\frac{\pi}{4}+i\sin\frac{\pi}{4}\right),\ z_2=2\left(\cos\frac{3\pi}{4}+i\sin\frac{3\pi}{4}\right),\qquad " + IM + "(z_1+z_2)", "2*sqrt(2)", "Add the imaginary parts: 2 sin(pi/4) + 2 sin(3pi/4).", im_("2*(cos(pi/4)+I*sin(pi/4))+2*(cos(3*pi/4)+I*sin(3*pi/4))")),
  Z(r"z_1=2\left(\cos\frac{\pi}{4}+i\sin\frac{\pi}{4}\right),\ z_2=2\left(\cos\frac{3\pi}{4}+i\sin\frac{3\pi}{4}\right),\qquad " + RE + "(z_1+z_2)", "0", "The real parts cancel.", re_("2*(cos(pi/4)+I*sin(pi/4))+2*(cos(3*pi/4)+I*sin(3*pi/4))")),
  Z(r"z_1=\cos\frac{\pi}{6}+i\sin\frac{\pi}{6},\ z_2=\cos\frac{\pi}{2}+i\sin\frac{\pi}{2},\qquad |z_1+z_2|", "sqrt(3)", "Two unit vectors at angle pi/3: |sum| = 2 cos(pi/6).", "Abs(cos(pi/6)+I*sin(pi/6)+I)"),
  X(r"z=1+\cos\frac{2\pi}{3}+i\sin\frac{2\pi}{3},\qquad \arg z", "pi/3", "1 + cos t + i sin t = 2 cos(t/2)(cos(t/2) + i sin(t/2)).", chk=arg_("1+cos(2*pi/3)+I*sin(2*pi/3)"), req=REQ_ARG),
  Z(r"z=1+\cos\frac{\pi}{2}+i\sin\frac{\pi}{2},\qquad |z|", "sqrt(2)", "1 + i.", "Abs(1+cos(pi/2)+I*sin(pi/2))"),
)

F("algebra_trigonometricinterpretationcomplex-f7", REQ_ARG,
  A(r"z_1=2\left(\cos\frac{\pi}{6}+i\sin\frac{\pi}{6}\right),\ z_2=3\left(\cos\frac{\pi}{3}+i\sin\frac{\pi}{3}\right),\qquad |z_1z_2|", "6", "The moduli multiply.", "Abs(2*3)"),
  A(r"z_1=2\left(\cos\frac{\pi}{6}+i\sin\frac{\pi}{6}\right),\ z_2=3\left(\cos\frac{\pi}{3}+i\sin\frac{\pi}{3}\right),\qquad \arg(z_1z_2)", "pi/2", "The arguments add.", arg_("(cos(pi/6)+I*sin(pi/6))*(cos(pi/3)+I*sin(pi/3))")),
  A(r"z_1=2\left(\cos\frac{\pi}{6}+i\sin\frac{\pi}{6}\right),\ z_2=3\left(\cos\frac{\pi}{3}+i\sin\frac{\pi}{3}\right),\qquad " + IM + "(z_1z_2)", "6", "z_1 z_2 = 6(cos(pi/2) + i sin(pi/2)).", im_("2*(cos(pi/6)+I*sin(pi/6))*3*(cos(pi/3)+I*sin(pi/3))")),
  A(r"z_1={a}\left(\cos\frac{\pi}{4}+i\sin\frac{\pi}{4}\right),\ z_2={b}\left(\cos\frac{\pi}{4}+i\sin\frac{\pi}{4}\right),\qquad " + IM + "(z_1z_2)", "{a}*{b}", "z_1 z_2 = ab(cos(pi/2) + i sin(pi/2)).", im_("a*b*(cos(pi/4)+I*sin(pi/4))**2"), a=(1, 9), b=(1, 9)),
  A(r"\arg\left((1+i)(\sqrt{3}+i)\right)", "5*pi/12", "pi/4 + pi/6.", arg_("(1+I)*(sqrt(3)+I)")),
  A(r"|(1+i)(1+i\sqrt{3})|", "2*sqrt(2)", "sqrt 2 * 2.", "Abs((1+I)*(1+I*sqrt(3)))"),
  A(RE + r"\left[\left(\cos\frac{\pi}{12}+i\sin\frac{\pi}{12}\right)\left(\cos\frac{\pi}{4}+i\sin\frac{\pi}{4}\right)\right]", "1/2", "The argument of the product is pi/3.", re_("(cos(pi/12)+I*sin(pi/12))*(cos(pi/4)+I*sin(pi/4))")),
  A(r"z_1=\cos\frac{\pi}{{a}}+i\sin\frac{\pi}{{a}},\ z_2=\cos\frac{{a-1}\pi}{{a}}+i\sin\frac{{a-1}\pi}{{a}},\qquad z_1z_2", "-1", "The arguments add up to pi.", re_("(cos(pi/a)+I*sin(pi/a))*(cos((a-1)*pi/a)+I*sin((a-1)*pi/a))"), a=(2, 9)),
  A(r"\arg\left(i(1+i)\right)", "3*pi/4", "pi/2 + pi/4.", arg_("I*(1+I)")),
)

F("algebra_trigonometricinterpretationcomplex-f8", REQ_ARG,
  A(r"z_1=6\left(\cos\frac{\pi}{2}+i\sin\frac{\pi}{2}\right),\ z_2=3\left(\cos\frac{\pi}{6}+i\sin\frac{\pi}{6}\right),\qquad \left|\frac{z_1}{z_2}\right|", "2", "The moduli divide.", "Rational(6,3)"),
  A(r"z_1=6\left(\cos\frac{\pi}{2}+i\sin\frac{\pi}{2}\right),\ z_2=3\left(\cos\frac{\pi}{6}+i\sin\frac{\pi}{6}\right),\qquad \arg\frac{z_1}{z_2}", "pi/3", "The arguments subtract.", arg_("(cos(pi/2)+I*sin(pi/2))/(cos(pi/6)+I*sin(pi/6))")),
  A(r"z_1=6\left(\cos\frac{\pi}{2}+i\sin\frac{\pi}{2}\right),\ z_2=3\left(\cos\frac{\pi}{6}+i\sin\frac{\pi}{6}\right),\qquad " + RE + r"\frac{z_1}{z_2}", "1", "z_1/z_2 = 2(cos(pi/3) + i sin(pi/3)).", re_("6*(cos(pi/2)+I*sin(pi/2))/(3*(cos(pi/6)+I*sin(pi/6)))")),
  A(r"\arg\frac{1+i}{1-i}", "pi/2", "pi/4 - (-pi/4).", arg_("(1+I)/(1-I)")),
  A(IM + r"\frac{{a}\left(\cos\frac{\pi}{2}+i\sin\frac{\pi}{2}\right)}{\cos\frac{\pi}{4}+i\sin\frac{\pi}{4}}", "{a}*sqrt(2)/2", "The quotient is a(cos(pi/4) + i sin(pi/4)).", im_("a*(cos(pi/2)+I*sin(pi/2))/(cos(pi/4)+I*sin(pi/4))"), a=(1, 20)),
  A(r"\arg\frac{\sqrt{3}+i}{1+i}", "23*pi/12", "pi/6 - pi/4 = -pi/12.", arg_("(sqrt(3)+I)/(1+I)")),
  A(RE + r"\frac{\cos\frac{\pi}{3}+i\sin\frac{\pi}{3}}{\cos\frac{\pi}{6}+i\sin\frac{\pi}{6}}", "sqrt(3)/2", "The quotient is cos(pi/6) + i sin(pi/6).", re_("(cos(pi/3)+I*sin(pi/3))/(cos(pi/6)+I*sin(pi/6))")),
  A(IM + r"\frac{2\left(\cos\frac{5\pi}{6}+i\sin\frac{5\pi}{6}\right)}{\cos\frac{\pi}{3}+i\sin\frac{\pi}{3}}", "2", "The quotient is 2(cos(pi/2) + i sin(pi/2)).", im_("2*(cos(5*pi/6)+I*sin(5*pi/6))/(cos(pi/3)+I*sin(pi/3))")),
  A(RE + r"\frac{1+i\sqrt{3}}{1-i\sqrt{3}}", "-1/2", "The argument of the quotient is 2pi/3.", re_("(1+I*sqrt(3))/(1-I*sqrt(3))")),
)

F("algebra_trigonometricinterpretationcomplex-f9", REQ,
  Z(r"\left(\cos\frac{\pi}{6}+i\sin\frac{\pi}{6}\right)^{6}", "-1", "De Moivre: cos(pi) + i sin(pi).", re_("(cos(pi/6)+I*sin(pi/6))**6")),
  Z(r"(1+i)^4", "-4", "(sqrt 2)^4 (cos(pi) + i sin(pi)).", re_("(1+I)**4")),
  Z(r"\left(\cos\frac{\pi}{{a}}+i\sin\frac{\pi}{{a}}\right)^{{a}}", "-1", "cos(pi) + i sin(pi).", re_("(cos(pi/a)+I*sin(pi/a))**a"), a=(2, 9)),
  Z(r"(1+i\sqrt{3})^3", "-8", "2^3 (cos(pi) + i sin(pi)).", re_("(1+I*sqrt(3))**3")),
  Z(r"(1+i)^8", "16", "(sqrt 2)^8 (cos 2pi + i sin 2pi).", re_("(1+I)**8")),
  Z(r"(\sqrt{3}+i)^6", "-64", "2^6 (cos(pi) + i sin(pi)).", re_("(sqrt(3)+I)**6")),
  Z(r"(1+i)^{{4*k}}", "(-4)^{k}", "(1 + i)^4 = -4.", re_("(1+I)**(4*k)"), k=(1, 8)),
  Z(r"\left(\frac{1+i\sqrt{3}}{2}\right)^{{3*k}}", "(-1)^{k}", "The base is cos(pi/3) + i sin(pi/3).", re_("((1+I*sqrt(3))/2)**(3*k)"), k=(1, 20)),
  Z(IM + r"\,(1-i)^{10}", "-32", "(1 - i)^2 = -2i, then (-2i)^5.", im_("(1-I)**10")),
)

F("algebra_cuberootscomplex-f1", REQ,
  Z(W + r"\omega^3", "1", "Multiply omega^2 + omega + 1 = 0 by omega - 1.", re_("(" + OMEGA + ")**3")),
  Z(W + r"\omega^{{3*k}}", "1", "omega^3 = 1.", re_("(" + OMEGA + ")**(3*k)"), k=(1, 20)),
  Z(W + r"1+\omega+\omega^2", "0", "This is the given equation.", re_("1+" + OMEGA + "+(" + OMEGA + ")**2")),
  Z(W + r"\omega^{{3*k+1}}+\omega^{{3*m+2}}+1", "0", "Reduce the exponents modulo 3.", re_("(" + OMEGA + ")**(3*k+1)+(" + OMEGA + ")**(3*m+2)+1"), k=(1, 10), m=(1, 10)),
  Z(W + r"(1+\omega)^3", "-1", "1 + omega = -omega^2.", re_("(1+" + OMEGA + ")**3")),
  Z(r"z^2-z+1=0,\qquad z^{{3*k}}", "(-1)^{k}", "z^3 = -1.", re_("((1+I*sqrt(3))/2)**(3*k)"), k=(1, 20)),
  Z(W + r"(1+\omega^2)^{{3*k}}", "(-1)^{k}", "1 + omega^2 = -omega.", re_("(1+(" + OMEGA + ")**2)**(3*k)"), k=(1, 12)),
  Z(r"z^2-z+1=0,\qquad z^{{6*k+3}}", "-1", "z^3 = -1, so z^6 = 1.", re_("((1+I*sqrt(3))/2)**(6*k+3)"), k=(1, 10)),
  Z(W + r"(1-\omega)(1-\omega^2)", "3", "Expand: 1 - (omega + omega^2) + omega^3.", re_("(1-" + OMEGA + ")*(1-(" + OMEGA + ")**2)")),
)

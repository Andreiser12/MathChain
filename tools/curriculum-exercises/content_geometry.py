from exlib import F, X
from helpers import NUM

REQ = "Calculate the requested value." + NUM
REQ_LINE = "Write the line in the form y = mx + n and enter the right-hand side (an expression in x)."
REQ_PARAM = "Find the real parameter m." + NUM

D3 = "Matrix([[{0},{1},1],[{2},{3},1],[{4},{5},1]]).det()"


def det3(xa, ya, xb, yb, xc, yc):
    return D3.format(xa, ya, xb, yb, xc, yc)


def G(latex, answer, hint, chk, req=REQ, **v):
    return X(latex, answer, hint, chk=chk, req=req, **v)


def LINE(latex, answer, hint, chk, **v):
    return X(latex, "simplify " + answer, hint, chk=chk, req=REQ_LINE, **v)


# ---------------------------------------------------------------- centroid / midpoint / distance
F("geometry_centroid-f1", REQ,
  G(r"A(0,0),\ B({3*a},0),\ C(0,{3*b}),\qquad x_G=\,?", "{a}", "x_G = (x_A + x_B + x_C)/3.", "(0+3*a+0)/Integer(3)", a=(1, 9), b=(1, 9)),
  G(r"A({a},{b}),\ B({c},{d}),\ C({k},{m}),\qquad y_G=\,?", "({b}+{d}+{m})/3", "y_G = (y_A + y_B + y_C)/3.", "(b+d+m)/Integer(3)", a=(1, 9), b=(1, 9), c=(1, 9), d=(1, 9), k=(1, 9), m=(1, 9)),
  G(r"A({a},{b}),\ B({c},{d}),\ C({k},{m}),\qquad x_G+y_G=\,?", "({a}+{c}+{k}+{b}+{d}+{m})/3", "Add the two coordinates of G.", "(a+c+k+b+d+m)/Integer(3)", a=(1, 9), b=(1, 9), c=(1, 9), d=(1, 9), k=(1, 9), m=(1, 9)),
  G(r"A({a},{b}),\ B({c},{d}),\ G(0,0)\text{ centroid of }ABC,\qquad x_C=\,?", "-{a}-{c}", "x_A + x_B + x_C = 3 x_G = 0.", "-(a+c)", a=(1, 9), b=(1, 9), c=(1, 9), d=(1, 9)),
  G(r"A({a},{b}),\ B({c},{d}),\ G({k},{m})\text{ centroid of }ABC,\qquad y_C=\,?", "3*{m}-{b}-{d}", "y_C = 3 y_G - y_A - y_B.", "3*m-b-d", a=(1, 9), b=(1, 9), c=(1, 9), d=(1, 9), k=(1, 9), m=(1, 9)),
  G(r"A(0,0),\ B({6*a},0),\ C(0,{6*b}),\qquad OG=\,?", "2*sqrt({a}^2+{b}^2)", "G = (2a, 2b).", "sqrt((6*a/Integer(3))**2+(6*b/Integer(3))**2)", a=(1, 9), b=(1, 9)),
  G(r"A(m,1),\ B(2,m),\ C(1,2),\ G\left(\frac{{a+3}}{3},\frac{{a+3}}{3}\right),\qquad m=\,?", "{a}", "x_G = (m + 3)/3 and y_G = (m + 3)/3.", "solve((t+2+1)/3-Rational(a+3,3),t)[0]", req=REQ_PARAM, a=(1, 9)),
  G(r"A(0,0),\ B({6*a},0),\ C({6*b},{6*c}),\qquad S_{GAB}=\,?", "6*{a}*{c}", "G is at height 2c, one third of the height of C; S_GAB = S_ABC/3.", "Abs(" + det3(0, 0, "6*a", 0, "2*a+2*b", "2*c") + ")/2", a=(1, 9), b=(1, 9), c=(1, 9)),
  G(r"A(1,{a}),\ B({b},1),\ C({c},{d}),\ G\text{ on the line }y=x,\qquad \text{the sum }x_G+y_G=\,?", "2*(1+{b}+{c})/3", "On y = x the coordinates of G are equal, so the sum is 2 x_G.", "2*(1+b+c)/Integer(3)", a=(1, 9), b=(1, 9), c=(1, 9), d=(1, 9)),
)

F("geometry_middlepoint-f1", REQ,
  G(r"A({2*a},0),\ B(0,{2*b}),\qquad x_M=\,?", "{a}", "x_M = (x_A + x_B)/2.", "(2*a+0)/Integer(2)", a=(1, 9), b=(1, 9)),
  G(r"A({a},{b}),\ B({c},{d}),\qquad y_M=\,?", "({b}+{d})/2", "y_M = (y_A + y_B)/2.", "(b+d)/Integer(2)", a=(1, 9), b=(1, 9), c=(1, 9), d=(1, 9)),
  G(r"A(-{a},{b}),\ B({c},-{d}),\qquad x_M+y_M=\,?", "({c}-{a}+{b}-{d})/2", "Add the two coordinates of M.", "(-a+c+b-d)/Integer(2)", a=(1, 9), b=(1, 9), c=(1, 9), d=(1, 9)),
  G(r"A({a},{b}),\ M({c},{d})\text{ midpoint of }AB,\qquad x_B=\,?", "2*{c}-{a}", "x_B = 2 x_M - x_A.", "2*c-a", a=(1, 9), b=(1, 9), c=(1, 9), d=(1, 9)),
  G(r"A({a},{b}),\ M({c},{d})\text{ midpoint of }AB,\qquad y_B=\,?", "2*{d}-{b}", "y_B = 2 y_M - y_A.", "2*d-b", a=(1, 9), b=(1, 9), c=(1, 9), d=(1, 9)),
  G(r"A(0,0),\ B({2*a},0),\ C({2*b},{2*c}),\ M\text{ midpoint of }BC,\qquad AM=\,?", "sqrt(({a}+{b})^2+{c}^2)", "M = (a + b, c); AM is the median from A.", "sqrt(((2*a+2*b)/Integer(2))**2+(2*c/Integer(2))**2)", a=(1, 9), b=(1, 9), c=(1, 9)),
  G(r"\text{parallelogram }ABCD:\ A({a},{b}),\ B({c},{d}),\ C({k},{m}),\qquad x_D=\,?", "{a}+{k}-{c}", "The diagonals share their midpoint: x_A + x_C = x_B + x_D.", "a+k-c", a=(1, 9), b=(1, 9), c=(1, 9), d=(1, 9), k=(1, 9), m=(1, 9)),
  G(r"\text{parallelogram }ABCD:\ A({a},{b}),\ B({c},{d}),\ C({k},{m}),\qquad y_D=\,?", "{b}+{m}-{d}", "y_A + y_C = y_B + y_D.", "b+m-d", a=(1, 9), b=(1, 9), c=(1, 9), d=(1, 9), k=(1, 9), m=(1, 9)),
  G(r"A(m,3),\ B(5,m),\ M\left(\frac{{a+5}}{2},\frac{{a+3}}{2}\right)\text{ midpoint of }AB,\qquad m=\,?", "{a}", "(m + 5)/2 = x_M.", "solve((t+5)/2-Rational(a+5,2),t)[0]", req=REQ_PARAM, a=(1, 9)),
)

F("geometry_distancepoints-f1", REQ,
  G(r"A(0,0),\ B({3*k},{4*k}),\qquad AB=\,?", "5*{k}", "AB = sqrt(9k^2 + 16k^2).", "sqrt((3*k)**2+(4*k)**2)", k=(1, 9)),
  G(r"A({a},{b}),\ B({a+5},{b+12}),\qquad AB=\,?", "13", "The differences are 5 and 12.", "sqrt(5**2+12**2)", a=(1, 9), b=(1, 9)),
  G(r"A({a},{b}),\ B({c},{d}),\qquad AB=\,?", "sqrt(({c}-{a})^2+({d}-{b})^2)", "AB = sqrt((x_B - x_A)^2 + (y_B - y_A)^2).", "sqrt((c-a)**2+(d-b)**2)", a=(1, 9), b=(1, 9), c=(1, 9), d=(1, 9)),
  G(r"A(0,0),\ B({2*a},0),\ C({a},{a}),\qquad AC+BC=\,?", "2*{a}*sqrt(2)", "AC = BC = a sqrt(2).", "sqrt(a**2+a**2)+sqrt((2*a-a)**2+a**2)", a=(1, 9)),
  G(r"A(1,2),\ B(m,{a+2}),\ m>0,\qquad AB=\sqrt{{a*a+1}},\qquad m=\,?", "2", "(m - 1)^2 + a^2 = a^2 + 1, so m - 1 = 1.", "max(solve((t-1)**2+a**2-(a**2+1),t))", req=REQ_PARAM, a=(1, 9)),
  G(r"A(0,0),\ B({6*a},0),\ C({3*a},{4*a}),\qquad \text{the perimeter of }ABC", "16*{a}", "AC = BC = 5a and AB = 6a.", "6*a+2*sqrt((3*a)**2+(4*a)**2)", a=(1, 9)),
  G(r"P(x,0)\text{ with }PA=PB,\ A(0,{a}),\ B({b},{c}),\qquad x=\,?", "({b}^2+{c}^2-{a}^2)/(2*{b})", "x^2 + a^2 = (x - b)^2 + c^2.", "solve(t**2+a**2-((t-b)**2+c**2),t)[0]", a=(1, 9), b=(1, 9), c=(1, 9)),
  G(r"A({a},0),\ B(0,{b}),\ O(0,0),\qquad \text{circumradius of }OAB", "sqrt({a}^2+{b}^2)/2", "The triangle is right-angled at O, so R = AB/2.", "sqrt(a**2+b**2)/2", a=(1, 9), b=(1, 9)),
  G(r"A(0,0),\ B({2*a},0),\ C(0,{2*b}),\ G\text{ centroid},\qquad AG=\,?", "2*sqrt({a}^2+{b}^2)/3", "G = (2a/3, 2b/3).", "sqrt((2*a/Integer(3))**2+(2*b/Integer(3))**2)", a=(1, 9), b=(1, 9)),
)

# ---------------------------------------------------------------- determinants
F("geometry_determinantsgeometry-f1", "Find the line through A and B (use the determinant) and calculate the requested value." + NUM,
  G(r"A(0,{b}),\ B({a},0),\qquad \text{slope of }AB", "-{b}/{a}", "Expand the determinant: bx + ay - ab = 0.", "Rational(-b,a)", a=(1, 9), b=(1, 9)),
  G(r"A(0,0),\ B({a},{b}),\qquad \text{slope of }AB", "{b}/{a}", "The determinant gives b x - a y = 0.", "Rational(b,a)", a=(1, 9), b=(1, 9)),
  G(r"A(1,{a}),\ B(2,{a+b}),\qquad \text{the value of }y\text{ on }AB\text{ at }x=3", "{a}+2*{b}", "The slope is b.", "solve(" + det3("3", "t", 1, "a", 2, "a+b") + ",t)[0]", a=(1, 9), b=(1, 9)),
  G(r"A({a},0),\ B(0,{b}),\qquad \text{the value of }y\text{ on }AB\text{ at }x=-{a}", "2*{b}", "AB: x/a + y/b = 1.", "solve(" + det3("-a", "t", "a", 0, 0, "b") + ",t)[0]", a=(1, 9), b=(1, 9)),
  G(r"A(1,2),\ B(3,{2*a+2}),\qquad \text{the }y\text{-intercept of }AB", "2-{a}", "The slope is a; put x = 0.", "solve(" + det3(0, "t", 1, 2, 3, "2*a+2") + ",t)[0]", a=(1, 9)),
  G(r"A(1,1),\ B({a+1},{b+1}),\qquad \text{the }x\text{-intercept of }AB", "1-{a}/{b}", "Put y = 0 in the determinant equation.", "solve(" + det3("t", 0, 1, 1, "a+1", "b+1") + ",t)[0]", a=(1, 9), b=(1, 9)),
  G(r"A(m,1),\ B(2,3)\text{ and }C({a+2},{2*a+3})\text{ on the same line},\qquad m=\,?", "1", "The slope BC is 2, so the slope AB must be 2.", "solve(" + det3("t", 1, 2, 3, "a+2", "2*a+3") + ",t)[0]", req=REQ_PARAM, a=(1, 9)),
  G(r"A(-{a},0),\ B(0,{b}),\qquad \text{the area between }AB\text{ and the axes}", "{a}*{b}/2", "The line cuts the axes at (-a, 0) and (0, b).", "Abs(" + det3(0, 0, "-a", 0, 0, "b") + ")/2", a=(1, 9), b=(1, 9)),
  G(r"A(1,{a}),\ B({b+1},{a+b}),\qquad d(O,AB)=\,?", "Abs({a}-1)/sqrt(2)", "AB: x - y + (a - 1) = 0.", "Abs(a-1)/sqrt(2)", a=(1, 9), b=(1, 9)),
)

F("geometry_determinantsgeometry-f2", "Calculate the area of triangle ABC." + NUM,
  X(r"A(0,0),\ B({a},0),\ C(0,{b})", "{a}*{b}/2", "Delta = ab.", chk="Abs(" + det3(0, 0, "a", 0, 0, "b") + ")/2", a=(1, 9), b=(1, 9)),
  X(r"A(1,1),\ B({a+1},1),\ C(1,{b+1})", "{a}*{b}/2", "A right triangle with legs a and b.", chk="Abs(" + det3(1, 1, "a+1", 1, 1, "b+1") + ")/2", a=(1, 9), b=(1, 9)),
  X(r"A(0,0),\ B({a},{b}),\ C({c},{d})", "Abs({a}*{d}-{b}*{c})/2", "Delta = ad - bc.", chk="Abs(" + det3(0, 0, "a", "b", "c", "d") + ")/2", a=(1, 9), b=(1, 9), c=(1, 9), d=(1, 9)),
  X(r"A({a},{b}),\ B({a+c},{b}),\ C({a},{b+d})", "{c}*{d}/2", "Translate A to the origin: the area does not change.", chk="Abs(" + det3("a", "b", "a+c", "b", "a", "b+d") + ")/2", a=(1, 9), b=(1, 9), c=(1, 9), d=(1, 9)),
  X(r"A(1,2),\ B({a+1},{b+2}),\ C({c+1},{d+2})", "Abs({a}*{d}-{b}*{c})/2", "Subtract the coordinates of A from B and C.", chk="Abs(" + det3(1, 2, "a+1", "b+2", "c+1", "d+2") + ")/2", a=(1, 9), b=(1, 9), c=(1, 9), d=(1, 9)),
  X(r"A(-{a},0),\ B({a},0),\ C(0,{b})", "{a}*{b}", "The base is 2a and the height is b.", chk="Abs(" + det3("-a", 0, "a", 0, 0, "b") + ")/2", a=(1, 9), b=(1, 9)),
  X(r"A(m,0),\ B(0,2),\ C(0,0),\ m>0,\ S_{ABC}={a},\qquad m=\,?", "{a}", "S = 2m/2 = m.", chk="max(solve((" + det3("t", 0, 0, 2, 0, 0) + ")**2-4*a**2,t))", req=REQ_PARAM, a=(1, 9)),
  X(r"\text{quadrilateral }A(0,0),\ B({a},0),\ C({a},{b}),\ D(0,{2*b})", "3*{a}*{b}/2", "Split along the diagonal AC into two triangles.", chk="Abs(" + det3(0, 0, "a", 0, "a", "b") + ")/2+Abs(" + det3(0, 0, "a", "b", 0, "2*b") + ")/2", a=(1, 9), b=(1, 9)),
  X(r"A(1,1),\ B({a+1},{a+1}),\ C(m,0),\ S_{ABC}={a},\ m>0,\qquad m=\,?", "2", "S = |det(AB, AC)|/2 = a|m|/2 with AB = (a, a), AC = (m - 1, -1).", chk="max(solve((" + det3(1, 1, "a+1", "a+1", "t", 0) + ")**2-4*a**2,t))", req=REQ_PARAM, a=(1, 9)),
)

F("geometry_determinantsgeometry-f3", "Find the parameter m so that A, B, C are collinear." + NUM,
  X(r"A(0,0),\ B(1,{a}),\ C(2,m)", "2*{a}", "The slope OB is a.", chk="solve(" + det3(0, 0, 1, "a", 2, "t") + ",t)[0]", a=(1, 9)),
  X(r"A(1,1),\ B(2,{a+1}),\ C(m,{2*a+1})", "3", "The slope AB is a.", chk="solve(" + det3(1, 1, 2, "a+1", "t", "2*a+1") + ",t)[0]", a=(1, 9)),
  X(r"A({a},0),\ B(0,{b}),\ C(m,{2*b})", "-{a}", "C lies on x/a + y/b = 1.", chk="solve(" + det3("a", 0, 0, "b", "t", "2*b") + ",t)[0]", a=(1, 9), b=(1, 9)),
  X(r"A(1,2),\ B(3,{2+2*a}),\ C(m,{2+5*a})", "6", "Slope AB = a, so y - 2 = a(x - 1).", chk="solve(" + det3(1, 2, 3, "2+2*a", "t", "2+5*a") + ",t)[0]", a=(1, 9)),
  X(r"A(m,1),\ B(1,m),\ C({a},{a}),\ m\neq 1", "2*{a}-1", "A and B are symmetric about y = x; the line is x + y = m + 1.", chk="[r for r in solve(" + det3("t", 1, 1, "t", "a", "a") + ",t) if r!=1][0]", a=(2, 9)),
  X(r"A(0,{a}),\ B({b},0),\ C(m,m)", "{a}*{b}/({a}+{b})", "C lies on x/b + y/a = 1.", chk="solve(" + det3(0, "a", "b", 0, "t", "t") + ",t)[0]", a=(1, 9), b=(1, 9)),
  X(r"A(1,m),\ B(2,{a}),\ C(3,{b})", "2*{a}-{b}", "B is the midpoint in x, so it must be the midpoint in y too.", chk="solve(" + det3(1, "t", 2, "a", 3, "b") + ",t)[0]", a=(1, 9), b=(1, 9)),
  X(r"A(m,m+{b}),\ B(0,{a}),\ C(1,{a+2})", "{b}-{a}", "BC: y = 2x + a; substitute A: m + b = 2m + a.", chk="solve(" + det3("t", "t+b", 0, "a", 1, "a+2") + ",t)[0]", a=(1, 9), b=(1, 9)),
  X(r"A(m,0),\ B(0,m),\ C({a},{b})", "{a}+{b}", "The line AB is x + y = m.", chk="[r for r in solve(" + det3("t", 0, 0, "t", "a", "b") + ",t) if r!=0][0]", a=(1, 9), b=(1, 9)),
)

# ---------------------------------------------------------------- lines
F("geometry_lineinplane-f1", REQ,
  G(r"d:\ {a}x+{b}y-{c}=0,\qquad \text{the }y\text{-intercept}", "{c}/{b}", "Put x = 0.", "Rational(c,b)", a=(1, 9), b=(1, 9), c=(1, 20)),
  G(r"d:\ {a}x+{b}y-{c}=0,\qquad \text{the }x\text{-intercept}", "{c}/{a}", "Put y = 0.", "Rational(c,a)", a=(1, 9), b=(1, 9), c=(1, 20)),
  G(r"P(1,m)\in d:\ {a}x+{b}y-{c}=0,\qquad m=\,?", "({c}-{a})/{b}", "Substitute x = 1, y = m.", "Rational(c-a,b)", req=REQ_PARAM, a=(1, 9), b=(1, 9), c=(1, 20)),
  G(r"d:\ {a}x+{b}y-{a*b}=0,\qquad \text{the area between }d\text{ and the axes}", "{a}*{b}/2", "The intercepts are b and a.", "Rational(b*a,2)", a=(1, 9), b=(1, 9)),
  G(r"P(m,m)\in d:\ {a}x+{b}y-{c}=0,\qquad m=\,?", "{c}/({a}+{b})", "(a + b) m = c.", "Rational(c,a+b)", req=REQ_PARAM, a=(1, 9), b=(1, 9), c=(1, 20)),
  G(r"d_1:\ x+y-{a}=0,\ d_2:\ x-y-{b}=0,\qquad x\text{ of }d_1\cap d_2", "({a}+{b})/2", "Add the two equations.", "solve([t+u-a,t-u-b],[t,u])[t]", a=(1, 20), b=(1, 20)),
  G(r"d_1:\ {a}x+y-{c}=0,\ d_2:\ x-y=0,\qquad y\text{ of }d_1\cap d_2", "{c}/({a}+1)", "On d_2: y = x.", "Rational(c,a+1)", a=(1, 9), c=(1, 20)),
  G(r"d:\ (m-1)x+(m+1)y-{2*a}=0\ \text{passes through}\ P(1,1),\qquad m=\,?", "{a}", "(m - 1) + (m + 1) = 2a.", "solve((t-1)+(t+1)-2*a,t)[0]", req=REQ_PARAM, a=(1, 9)),
  G(r"d_m:\ (m+1)x+(m-1)y-2m=0,\qquad \text{every line passes through }P(p,q);\ p+q=\,?", "2", "m(x + y - 2) + (x - y) = 0 for every m: x + y = 2 and x = y.", "2"),
)

F("geometry_lineinplane-f2", REQ_LINE,
  LINE(r"A(0,{b}),\ m={a}", "{a}*x+{b}", "y - b = a(x - 0).", "a*x+b", a=(1, 9), b=(1, 9)),
  LINE(r"A(1,{b}),\ m={a}", "{a}*x+{b}-{a}", "y - b = a(x - 1).", "a*(x-1)+b", a=(1, 9), b=(1, 9)),
  LINE(r"A({c},{b}),\ m=-{a}", "-{a}*x+{a}*{c}+{b}", "y - b = -a(x - c).", "-a*(x-c)+b", a=(1, 9), b=(1, 9), c=(1, 9)),
  LINE(r"A({c},{b}),\ m=\frac{1}{{a}}", "x/{a}-{c}/{a}+{b}", "y - b = (x - c)/a.", "(x-c)/a+b", a=(1, 9), b=(1, 9), c=(1, 9)),
  LINE(r"A({c},{d}),\ \text{parallel to }y={a}x-1", "{a}*x-{a}*{c}+{d}", "Parallel lines have the same slope a.", "a*(x-c)+d", a=(1, 9), c=(1, 9), d=(1, 9)),
  LINE(r"A({c},{d}),\ \text{perpendicular to }y={a}x", "-x/{a}+{c}/{a}+{d}", "m = -1/a.", "-(x-c)/a+d", a=(1, 9), c=(1, 9), d=(1, 9)),
  LINE(r"A(0,0),\ \text{slope angle }45^\circ\text{ with }Ox", "x", "m = tan 45 = 1.", "tan(pi/4)*x"),
  LINE(r"A({c},0),\ \text{slope angle }60^\circ\text{ with }Ox", "sqrt(3)*(x-{c})", "m = tan 60 = sqrt 3.", "tan(pi/3)*(x-c)", c=(1, 9)),
  LINE(r"A({c},{d}),\ \text{parallel to }{a}x+{b}y+1=0", "-{a}*(x-{c})/{b}+{d}", "The slope of ax + by + c = 0 is -a/b.", "-Rational(a,b)*(x-c)+d", a=(1, 9), b=(1, 9), c=(1, 9), d=(1, 9)),
)

F("geometry_lineinplane-f3", REQ_LINE,
  LINE(r"A(0,0),\ B(1,{a})", "{a}*x", "The line through the origin with slope a.", "a*x", a=(1, 9)),
  LINE(r"A(0,{b}),\ B(1,{a+b})", "{a}*x+{b}", "(x - 0)/1 = (y - b)/a.", "a*x+b", a=(1, 9), b=(1, 9)),
  LINE(r"A({a},0),\ B(0,{b})", "{b}-{b}*x/{a}", "Intercept form: x/a + y/b = 1.", "b*(1-x/a)", a=(1, 9), b=(1, 9)),
  LINE(r"A(1,{a}),\ B(3,{a+2*b})", "{b}*(x-1)+{a}", "(x - 1)/2 = (y - a)/(2b).", "b*(x-1)+a", a=(1, 9), b=(1, 9)),
  LINE(r"A({c},{d}),\ B({c+1},{d-a})", "-{a}*(x-{c})+{d}", "The slope is -a.", "-a*(x-c)+d", a=(1, 9), c=(1, 9), d=(1, 9)),
  LINE(r"A(-{a},0),\ B(0,{b})", "{b}*x/{a}+{b}", "Intercept form: x/(-a) + y/b = 1.", "b*(1+x/a)", a=(1, 9), b=(1, 9)),
  LINE(r"A({a},{b}),\ B({c},{d})", "({d}-{b})/({c}-{a})*(x-{a})+{b}", "(x - x_A)/(x_B - x_A) = (y - y_A)/(y_B - y_A).", "(d-b)*(x-a)/(c-a)+b", a=(1, 4), b=(1, 9), c=(5, 9), d=(1, 9)),
  LINE(r"\text{the median from }A\text{ in }A(0,0),\ B({2*a},0),\ C(0,{2*b})", "{b}*x/{a}", "The midpoint of BC is (a, b).", "b*x/a", a=(1, 9), b=(1, 9)),
  LINE(r"\text{through }O\text{ and the midpoint of }A({a},{b}),\ B({c},{d})", "({b}+{d})*x/({a}+{c})", "The midpoint is ((a+c)/2, (b+d)/2).", "(b+d)*x/(a+c)", a=(1, 9), b=(1, 9), c=(1, 9), d=(1, 9)),
)

F("geometry_lineinplane-f4", "Calculate the slope of line AB." + NUM,
  X(r"A(0,0),\ B({a},{b})", "{b}/{a}", "m = (y_B - y_A)/(x_B - x_A).", chk="Rational(b,a)", a=(1, 9), b=(1, 9)),
  X(r"A(1,{b}),\ B(2,{b+a})", "{a}", "The differences are 1 and a.", chk="Rational(a,1)", a=(1, 9), b=(1, 9)),
  X(r"A({a},{b}),\ B({c},{d})", "({d}-{b})/({c}-{a})", "m = (y_B - y_A)/(x_B - x_A).", chk="Rational(d-b,c-a)", a=(1, 4), b=(1, 9), c=(5, 9), d=(1, 9)),
  X(r"A(-{a},{b}),\ B({c},-{d})", "-({b}+{d})/({a}+{c})", "Watch the signs.", chk="Rational(-d-b,c+a)", a=(1, 9), b=(1, 9), c=(1, 9), d=(1, 9)),
  X(r"A(1,2),\ B(m,{a+2}),\ m_{AB}=1,\qquad m=\,?", "{a}+1", "a/(m - 1) = 1.", chk="solve(a/(t-1)-1,t)[0]", req=REQ_PARAM, a=(1, 9)),
  X(r"A({a},0),\ B(0,{b}),\ \text{the slope of the perpendicular to }AB", "{a}/{b}", "m_AB = -b/a; the perpendicular slope is -1/m_AB.", chk="-1/Rational(-b,a)", a=(1, 9), b=(1, 9)),
  X(r"A(1,1),\ B(m,m^2),\ m_{AB}={a},\qquad m=\,?", "{a}-1", "(m^2 - 1)/(m - 1) = m + 1.", chk="solve(t+1-a,t)[0]", req=REQ_PARAM, a=(2, 9)),
  X(r"\text{the angle of }AB\text{ with }Ox:\ A(0,0),\ B({a},{a})", "pi/4", "m = 1 = tan(angle).", chk="atan(Rational(a,a))", a=(1, 9)),
  X(r"\text{the angle of }AB\text{ with }Ox:\ A({a},0),\ B({a+1},\sqrt{3})", "pi/3", "m = sqrt 3.", chk="atan(sqrt(3))", a=(1, 9)),
)

F("geometry_lineinplane-f5", REQ,
  G(r"A(0,0),\ B({a},{b}),\ C({2*a},m)\text{ with }m_{AB}=m_{BC},\qquad m=\,?", "2*{b}", "Equal slopes through B mean collinear points.", "solve((t-b)/(2*a-a)-Rational(b,a),t)[0]", req=REQ_PARAM, a=(1, 9), b=(1, 9)),
  G(r"A(1,1),\ B(3,5),\qquad m_{AB}+1", "3", "m = 4/2 = 2.", "Rational(4,2)+1"),
  G(r"A({a},{b}),\ B({a+2},{b+2*c}),\qquad m_{AB}=\,?", "{c}", "The differences are 2 and 2c.", "Rational(2*c,2)", a=(1, 9), b=(1, 9), c=(1, 9)),
  G(r"A(0,0),\ B({a},{b}),\ C(c,0),\ m_{AB}\cdot m_{BC}=-1,\qquad c=\,?", "({a}^2+{b}^2)/{a}", "The angle at B is right.", "solve(Rational(b,a)*(0-b)/(t-a)+1,t)[0]", a=(1, 9), b=(1, 9)),
  G(r"\text{trapezoid }ABCD,\ AB\parallel CD:\ A(0,0),\ B({a},{b}),\ C({c},{d}),\ D(0,m),\qquad m=\,?", "{d}-{b}*{c}/{a}", "m_CD = m_AB = b/a.", "solve((d-t)/(c-0)-Rational(b,a),t)[0]", req=REQ_PARAM, a=(1, 9), b=(1, 9), c=(1, 9), d=(1, 9)),
  G(r"A(1,0),\ B(0,{a}),\ \text{the slope of the bisector of }AB", "1/{a}", "The bisector is perpendicular to AB, whose slope is -a.", "-1/Rational(-a,1)", a=(1, 9)),
  G(r"A(m,1),\ B(2,m),\ m_{AB}=-{a},\ m\neq 2,\qquad m=\,?", "(2*{a}-1)/({a}-1)", "(m - 1)/(2 - m) = -a.", "solve((t-1)/(2-t)+a,t)[0]", req=REQ_PARAM, a=(2, 9)),
  G(r"A(0,0),\ B({a},{b}),\ C(-{b},{a}),\qquad m_{AB}\cdot m_{AC}", "-1", "AB and AC are perpendicular.", "Rational(b,a)*Rational(a,-b)", a=(1, 9), b=(1, 9)),
  G(r"\text{tangent of the angle between }AB\text{ and }AC:\ A(0,0),\ B(1,1),\ C(1,{a+1})", "{a}/({a}+2)", "tan(phi) = |(m_2 - m_1)/(1 + m_1 m_2)| with m_1 = 1, m_2 = a + 1.", "Abs((a+1-1)/(1+(a+1)))", a=(1, 9)),
)

F("geometry_lineinplane-f6", REQ,
  G(r"d:\ y={a}x+{b},\qquad m=\,?", "{a}", "The coefficient of x is the slope.", "a", a=(1, 9), b=(1, 9)),
  G(r"d:\ y=-{a}x+{b},\qquad \text{the }y\text{-intercept}", "{b}", "Put x = 0.", "b", a=(1, 9), b=(1, 9)),
  G(r"d:\ y={a}x-{b},\qquad \text{the }x\text{-intercept}", "{b}/{a}", "Put y = 0.", "Rational(b,a)", a=(1, 9), b=(1, 9)),
  G(r"d:\ y=mx+{b}\text{ passes through }P({a},{c}),\qquad m=\,?", "({c}-{b})/{a}", "c = m a + b.", "Rational(c-b,a)", req=REQ_PARAM, a=(1, 9), b=(1, 9), c=(1, 20)),
  G(r"d_1:\ y={a}x+1,\ d_2:\ y=-{b}x+{a+b+1},\qquad x\text{ of }d_1\cap d_2", "1", "a x + 1 = -b x + a + b + 1.", "solve(a*t+1-(-b*t+a+b+1),t)[0]", a=(1, 9), b=(1, 9)),
  G(r"d:\ y=mx+{b}\text{ and the axes bound an area }{a*b},\ m>0,\qquad m=\,?", "{b}/(2*{a})", "The area is b * (b/m)/2.", "solve(b*(b/t)/2-a*b,t)[0]", req=REQ_PARAM, a=(1, 9), b=(1, 9)),
  G(r"d:\ y={a}x+{b},\qquad \tan\text{ of the angle with }Ox", "{a}", "m = tan(alpha).", "a", a=(1, 9), b=(1, 9)),
  G(r"d:\ y=mx+1\text{ is tangent to }y=x^2+{a*a+1}\text{, the tangency point having positive }x", "2*{a}", "x^2 - m x + a^2 = 0 must have a double root: m^2 = 4a^2.", "[r for r in solve(t**2-4*a**2,t) if r>0][0]", req=REQ_PARAM, a=(1, 9)),
  G(r"d:\ y=mx\text{ divides the triangle }O(0,0),\,A({2*a},0),\,B(0,{2*a})\text{ into equal areas},\qquad m=\,?", "1", "The line must pass through the midpoint of AB.", "Rational(a,a)", req=REQ_PARAM, a=(1, 9)),
)

F("geometry_lineinplane-f7", "Calculate the slope of the line." + NUM,
  X(r"d:\ {a}x+{b}y+{c}=0", "-{a}/{b}", "m = -a/b.", chk="Rational(-a,b)", a=(1, 9), b=(1, 9), c=(1, 9)),
  X(r"d:\ {a}x-{b}y+{c}=0", "{a}/{b}", "m = -a/(-b).", chk="Rational(a,b)", a=(1, 9), b=(1, 9), c=(1, 9)),
  X(r"d:\ x+{b}y=0", "-1/{b}", "m = -1/b.", chk="Rational(-1,b)", b=(1, 9)),
  X(r"d:\ \frac{x}{{a}}+\frac{y}{{b}}=1", "-{b}/{a}", "Multiply by ab: bx + ay - ab = 0.", chk="Rational(-b,a)", a=(1, 9), b=(1, 9)),
  X(r"d:\ {a}(x-1)+{b}(y+2)=0", "-{a}/{b}", "Expand; the slope is -a/b.", chk="Rational(-a,b)", a=(1, 9), b=(1, 9)),
  X(r"\text{the perpendicular to }d:\ {a}x+{b}y+1=0", "{b}/{a}", "m_d = -a/b and m_perp = -1/m_d.", chk="-1/Rational(-a,b)", a=(1, 9), b=(1, 9)),
  X(r"d:\ mx+{b}y+1=0\text{ is parallel to }y={a}x,\qquad m=\,?", "-{a}*{b}", "-m/b = a.", chk="solve(-t/b-a,t)[0]", req=REQ_PARAM, a=(1, 9), b=(1, 9)),
  X(r"d:\ (m+1)x+(m-1)y+3=0\text{ has slope }{a},\qquad m=\,?", "({a}-1)/({a}+1)", "-(m + 1)/(m - 1) = a.", chk="solve(-(t+1)/(t-1)-a,t)[0]", req=REQ_PARAM, a=(2, 9)),
  X(r"d:\ {a}x+{b}y+1=0,\qquad \text{the angle with }Ox\text{ in }(0,\pi)", "pi-arctan({a}/{b})", "tan(alpha) = -a/b < 0, so alpha is obtuse.", chk="pi+atan(Rational(-a,b))", a=(1, 9), b=(1, 9)),
)

F("geometry_lineinplane-f8", REQ_PARAM,
  X(r"d_1:\ y=mx+1\parallel d_2:\ y={a}x-{b}", "{a}", "Parallel lines have equal slopes.", chk="a", a=(1, 9), b=(1, 9)),
  X(r"d_1:\ y=(m-{b})x+1\parallel d_2:\ y={a}x", "{a}+{b}", "m - b = a.", chk="a+b", a=(1, 9), b=(1, 9)),
  X(r"d_1:\ mx+{b}y+1=0\parallel d_2:\ {a}x+y-1=0", "{a}*{b}", "-m/b = -a.", chk="solve(-t/b+a,t)[0]", a=(1, 9), b=(1, 9)),
  X(r"d_1:\ {a}x+my+1=0\parallel d_2:\ x+{b}y+2=0", "{a}*{b}", "-a/m = -1/b.", chk="solve(-Integer(a)/t+Rational(1,b),t)[0]", a=(1, 9), b=(1, 9)),
  X(r"d_1:\ y=m^2x+1\parallel d_2:\ y={a*a}x+{a},\ m>0", "{a}", "m^2 = a^2.", chk="[r for r in solve(t**2-a**2,t) if r>0][0]", a=(1, 9)),
  X(r"d\parallel AB,\ A(0,0),\ B({a},{b}),\ d:\ y=mx+5", "{b}/{a}", "m = m_AB.", chk="Rational(b,a)", a=(1, 9), b=(1, 9)),
  X(r"d_1:\ (m+1)x+2y=0\parallel d_2:\ {a}x+y+1=0", "2*{a}-1", "-(m + 1)/2 = -a.", chk="solve(-(t+1)/2+a,t)[0]", a=(1, 9)),
  X(r"d_1:\ mx+y+1=0\parallel d_2:\ x+my+{a+2}=0,\ d_1\neq d_2,\ m<0", "-1", "-m = -1/m gives m^2 = 1; m = 1 makes the lines different too, but m < 0.", chk="[r for r in solve(t**2-1,t) if r<0][0]", a=(1, 9)),
  X(r"d\parallel BC,\ A(1,1)\in d,\ B(0,{a}),\ C({b},0),\ d\text{ meets }Oy\text{ at }(0,m)", "1+{a}/{b}", "The slope is -a/b, so d: y - 1 = -(a/b)(x - 1).", chk="1+Rational(a,b)", a=(1, 9), b=(1, 9)),
)

F("geometry_lineinplane-f9", REQ_PARAM,
  X(r"d_1:\ y=mx+1\perp d_2:\ y={a}x", "-1/{a}", "m * a = -1.", chk="Rational(-1,a)", a=(1, 9)),
  X(r"d_1:\ y=mx\perp d_2:\ y=-\frac{x}{{a}}+2", "{a}", "m * (-1/a) = -1.", chk="solve(t*Rational(-1,a)+1,t)[0]", a=(1, 9)),
  X(r"d_1:\ mx+y=0\perp d_2:\ {a}x-y+1=0", "1/{a}", "Slopes -m and a: -m a = -1.", chk="solve(-t*a+1,t)[0]", a=(1, 9)),
  X(r"d_1:\ y=(m+1)x\perp d_2:\ y={a}x+3", "-1/{a}-1", "(m + 1) a = -1.", chk="solve((t+1)*a+1,t)[0]", a=(1, 9)),
  X(r"d\perp AB,\ A(0,0),\ B({a},{b}),\ d:\ y=mx+1", "-{a}/{b}", "m * (b/a) = -1.", chk="-1/Rational(b,a)", a=(1, 9), b=(1, 9)),
  X(r"\text{triangle }A(0,0),\ B({a},0),\ C(m,{b})\text{ with }\angle C=90^\circ,\ m>\frac{{a}}{2}", "({a}+sqrt({a}^2-4*{b}^2))/2", "CA . CB = 0: m(m - a) + b^2 = 0.", chk="max(solve(t*(t-a)+b**2,t))", a=(5, 9), b=(1, 2)),
  X(r"\text{height from }C\text{ in }A(0,0),\ B({a},{b}),\ C({c},0):\ y=m(x-{c})", "-{a}/{b}", "The height is perpendicular to AB.", chk="-1/Rational(b,a)", a=(1, 9), b=(1, 9), c=(1, 9)),
  X(r"d_1:\ y=mx+1\perp d_2:\ y=(m+{a})x;\ \text{the larger value of }m", "(-{a}+sqrt({a}^2-4))/2", "m (m + a) = -1, so m^2 + am + 1 = 0.", chk="max(solve(t*(t+a)+1,t))", a=(3, 9)),
  X(r"d_1:\ y=m^2x\perp d_2:\ y=-\frac{x}{{a*a}},\ m>0", "{a}", "m^2 * (-1/a^2) = -1.", chk="[r for r in solve(t**2/Integer(a*a)-1,t) if r>0][0]", a=(1, 9)),
)

F("geometry_lineinplane-f10", "Calculate the distance from the point A to the line d." + NUM,
  X(r"A(0,0),\ d:\ {3*k}x+{4*k}y-{5*c}=0", "{c}/{k}", "d = |0 + 0 - 5c|/sqrt(9k^2 + 16k^2).", chk="Abs(-5*c)/sqrt((3*k)**2+(4*k)**2)", k=(1, 9), c=(1, 9)),
  X(r"A({a},{b}),\ d:\ x-{c}=0", "Abs({a}-{c})", "A vertical line: the distance is |x_A - c|.", chk="Abs(a-c)/sqrt(1)", a=(1, 9), b=(1, 9), c=(1, 9)),
  X(r"A({a},{b}),\ d:\ 3x+4y+{c}=0", "(3*{a}+4*{b}+{c})/5", "d = |3a + 4b + c|/5.", chk="Abs(3*a+4*b+c)/5", a=(1, 9), b=(1, 9), c=(1, 9)),
  X(r"A({a},{b}),\ d:\ x+y-{c}=0", "Abs({a}+{b}-{c})/sqrt(2)", "d = |a + b - c|/sqrt 2.", chk="Abs(a+b-c)/sqrt(2)", a=(1, 9), b=(1, 9), c=(1, 9)),
  X(r"A(1,2),\ d:\ y={a}x+{b}", "Abs({a}+{b}-2)/sqrt({a}^2+1)", "Write d as ax - y + b = 0.", chk="Abs(a*1-2+b)/sqrt(a**2+1)", a=(1, 9), b=(1, 9)),
  X(r"d_1:\ 3x+4y+{a}=0,\ d_2:\ 3x+4y-{b}=0,\qquad d(d_1,d_2)", "({a}+{b})/5", "Take a point of d_1 and measure to d_2: |c_1 - c_2|/5.", chk="Abs(a+b)/5", req="Calculate the distance between the parallel lines." + NUM, a=(1, 9), b=(1, 9)),
  X(r"A(m,0),\ d:\ 3x-4y=0,\ d(A,d)={3*a},\ m>0,\qquad m=\,?", "5*{a}", "|3m|/5 = 3a.", chk="solve(3*t/5-3*a,t)[0]", req=REQ_PARAM, a=(1, 9)),
  X(r"\text{height from }C\text{ in }A(0,0),\ B({3*k},{4*k}),\ C({a},0)", "4*{a}/5", "AB: 4x - 3y = 0; distance from C.", chk="Abs(4*k*a)/sqrt((4*k)**2+(3*k)**2)", k=(1, 9), a=(1, 9)),
  X(r"\text{radius of the circle centred at }O\text{ tangent to }d:\ {a}x+{b}y-{c}=0", "{c}/sqrt({a}^2+{b}^2)", "The radius is the distance from O to the tangent line.", chk="Abs(-c)/sqrt(a**2+b**2)", a=(1, 9), b=(1, 9), c=(1, 9)),
)

F("geometry_lineinplane-f11", REQ_PARAM,
  X(r"d_1:\ x+y+1=0\text{ and }d_2:\ {a}x+{a}y+m=0\text{ coincide}", "{a}", "a/1 = a/1 = m/1.", chk="a", a=(1, 9)),
  X(r"d_1:\ {a}x+{b}y+{c}=0\text{ and }d_2:\ {2*a}x+{2*b}y+m=0\text{ coincide}", "2*{c}", "The ratio is 2.", chk="2*c", a=(1, 9), b=(1, 9), c=(1, 9)),
  X(r"d_1:\ mx+2y+{2*a}=0\text{ and }d_2:\ x+y+{a}=0\text{ coincide}", "2", "m/1 = 2/1 = 2a/a.", chk="2"),
  X(r"d_1:\ {a}x-y+m=0\text{ and }d_2:\ {k*a}x-{k}y+{k*b}=0\text{ coincide}", "{b}", "Divide d_2 by k.", chk="Rational(k*b,k)", a=(1, 9), b=(1, 9), k=(2, 5)),
  X(r"d_1:\ mx+y+m=0\text{ and }d_2:\ {a}x+y+{a}=0\text{ coincide}", "{a}", "m/a = 1/1 = m/a.", chk="a", a=(1, 9)),
  X(r"d_1:\ (m-1)x+y+2=0\text{ and }d_2:\ {2*a}x+2y+4=0\text{ coincide}", "{a}+1", "(m - 1)/(2a) = 1/2.", chk="a+1", a=(1, 9)),
  X(r"d_1:\ m^2x+y+1=0\text{ and }d_2:\ {a*a}x+y+1=0\text{ coincide},\ m<0", "-{a}", "m^2 = a^2 with m < 0.", chk="-a", a=(1, 9)),
  X(r"d_1:\ x+my+{a}=0\text{ and }d_2:\ mx+y+{a}=0\text{ coincide}", "1", "1/m = m/1 = a/a, so m = 1.", chk="1", a=(1, 9)),
  X(r"d_1:\ x+(m+1)y+m=0\text{ and }d_2:\ x+{a+1}y+{a}=0\text{ coincide}", "{a}", "m + 1 = a + 1 and m = a.", chk="a", a=(1, 9)),
)

F("geometry_lineinplane-f12", REQ_PARAM,
  X(r"d_1:\ x+y+1=0\parallel d_2:\ {a}x+my+{a+1}=0\ (d_1\neq d_2)", "{a}", "a/1 = m/1 but (a+1)/1 differs from a.", chk="a", a=(1, 9)),
  X(r"d_1:\ {a}x+{b}y+1=0\parallel d_2:\ mx+{2*b}y+5=0", "2*{a}", "m/a = 2b/b = 2.", chk="2*a", a=(1, 9), b=(1, 9)),
  X(r"d_1:\ mx+y+1=0\parallel d_2:\ x+my+1=0\ (d_1\neq d_2)", "-1", "m^2 = 1; m = 1 makes them coincide.", chk="-1"),
  X(r"d_1:\ mx+2y+1=0\parallel d_2:\ {a}x+y+3=0", "2*{a}", "m/a = 2/1.", chk="2*a", a=(1, 9)),
  X(r"d_1:\ (m+{b})x+y=0\parallel d_2:\ {a}x+y+1=0", "{a}-{b}", "m + b = a.", chk="a-b", a=(1, 9), b=(1, 9)),
  X(r"d_1:\ x+y+m=0\parallel d_2:\ x+y-{a}=0,\ d(d_1,d_2)=\sqrt{2},\ m>-{a}", "2-{a}", "|m + a|/sqrt 2 = sqrt 2.", chk="2-a", a=(1, 9)),
  X(r"d_1:\ mx+(m+2)y+1=0\parallel d_2:\ x+{a+1}y=0", "2/{a}", "m/1 = (m + 2)/(a + 1).", chk="solve(t*(a+1)-(t+2),t)[0]", a=(1, 9)),
  X(r"d_1:\ 3x+4y+m=0\parallel d_2:\ 3x+4y+{a}=0,\ d(d_1,d_2)={b},\ m>{a}", "{a}+5*{b}", "|m - a|/5 = b.", chk="a+5*b", a=(1, 9), b=(1, 9)),
  X(r"d_1:\ m^2x+y+1=0\parallel d_2:\ {a*a}x+y+2=0,\ m>0", "{a}", "m^2 = a^2.", chk="a", a=(1, 9)),
)

F("geometry_lineinplane-f13", REQ_PARAM,
  X(r"d_1:\ x+y+1=0\perp d_2:\ mx-y+2=0", "1", "a_1 a_2 + b_1 b_2 = m - 1 = 0.", chk="solve(t-1,t)[0]"),
  X(r"d_1:\ {a}x+{b}y+1=0\perp d_2:\ mx+y=0", "-{b}/{a}", "a m + b = 0.", chk="solve(a*t+b,t)[0]", a=(1, 9), b=(1, 9)),
  X(r"d_1:\ {a}x+y=0\perp d_2:\ x+my+1=0", "-{a}", "a + m = 0.", chk="solve(a+t,t)[0]", a=(1, 9)),
  X(r"d_1:\ mx+{b}y=0\perp d_2:\ {a}x-y+3=0", "{b}/{a}", "a m - b = 0.", chk="solve(a*t-b,t)[0]", a=(1, 9), b=(1, 9)),
  X(r"d_1:\ (m+1)x+y=0\perp d_2:\ {a}x+{b}y=0", "-{b}/{a}-1", "(m + 1) a + b = 0.", chk="solve((t+1)*a+b,t)[0]", a=(1, 9), b=(1, 9)),
  X(r"d_1:\ mx+y+1=0\perp d_2:\ mx-{a*a}y+1=0,\ m>0", "{a}", "m^2 - a^2 = 0.", chk="[r for r in solve(t**2-a**2,t) if r>0][0]", a=(1, 9)),
  X(r"d_1:\ mx+(m-1)y=0\perp d_2:\ x+y=0", "1/2", "m + m - 1 = 0.", chk="solve(t+t-1,t)[0]"),
  X(r"d_1:\ (m-{a})x+y=0\perp d_2:\ (m+{a})x+y=0,\ m>0", "sqrt({a}^2-1)", "(m - a)(m + a) + 1 = 0.", chk="[r for r in solve((t-a)*(t+a)+1,t) if r>0][0]", a=(2, 9)),
  X(r"d_1:\ mx+2y+1=0\perp d_2:\ mx-{2*a}y=0,\ m<0", "-2*sqrt({a})", "m^2 - 4a = 0.", chk="[r for r in solve(t**2-4*a,t) if r<0][0]", a=(1, 9)),
)

# ---------------------------------------------------------------- vectors in the xOy plane
F("geometry_planexoy-f1", REQ,
  G(r"\overrightarrow{u}={a}\overrightarrow{i}+{b}\overrightarrow{j},\qquad x_u+y_u", "{a}+{b}", "The coordinates are (a, b).", "a+b", a=(1, 9), b=(1, 9)),
  G(r"\overrightarrow{u}={a}\overrightarrow{i}-{b}\overrightarrow{j},\qquad y_u", "-{b}", "The coordinate on j.", "-b", a=(1, 9), b=(1, 9)),
  G(r"\overrightarrow{u}=-{a}\overrightarrow{j},\qquad x_u", "0", "There is no i component.", "0", a=(1, 9)),
  G(r"\overrightarrow{u}={a}\overrightarrow{i}+{b}\overrightarrow{j},\ \overrightarrow{v}={c}\overrightarrow{i}-{d}\overrightarrow{j},\qquad x\text{ of }\overrightarrow{u}+\overrightarrow{v}", "{a}+{c}", "Add the coordinates.", "a+c", a=(1, 9), b=(1, 9), c=(1, 9), d=(1, 9)),
  G(r"\overrightarrow{u}={a}\overrightarrow{i}+{b}\overrightarrow{j},\qquad y\text{ of }{k}\overrightarrow{u}", "{k}*{b}", "Multiply each coordinate by k.", "k*b", a=(1, 9), b=(1, 9), k=(2, 9)),
  G(r"\overrightarrow{u}={a}\overrightarrow{i}+{b}\overrightarrow{j},\ \overrightarrow{v}={c}\overrightarrow{i}+{d}\overrightarrow{j},\qquad y\text{ of }2\overrightarrow{u}-3\overrightarrow{v}", "2*{b}-3*{d}", "2b - 3d.", "2*b-3*d", a=(1, 9), b=(1, 9), c=(1, 9), d=(1, 9)),
  G(r"\overrightarrow{w}=(m+1)\overrightarrow{i}+{a}\overrightarrow{j}=\overrightarrow{u}+\overrightarrow{v},\ \overrightarrow{u}=2\overrightarrow{i},\ \overrightarrow{v}={b}\overrightarrow{i}+{a}\overrightarrow{j},\qquad m=\,?", "{b}+1", "m + 1 = 2 + b.", "b+1", req=REQ_PARAM, a=(1, 9), b=(1, 9)),
  G(r"\overrightarrow{u}=x\overrightarrow{i}+y\overrightarrow{j},\ \overrightarrow{u}+{a}\overrightarrow{i}={b}\overrightarrow{j}-\overrightarrow{u},\qquad x+y", "({b}-{a})/2", "2u = -a i + b j.", "Rational(b-a,2)", a=(1, 9), b=(1, 9)),
  G(r"x\overrightarrow{i}+y\overrightarrow{j}={a}(\overrightarrow{i}+\overrightarrow{j})+{b}(\overrightarrow{i}-\overrightarrow{j}),\qquad x\cdot y", "({a}+{b})*({a}-{b})", "x = a + b and y = a - b.", "(a+b)*(a-b)", a=(1, 9), b=(1, 9)),
)

F("geometry_planexoy-f2", "Calculate the length of the vector." + NUM,
  X(r"\overrightarrow{u}={3*k}\overrightarrow{i}+{4*k}\overrightarrow{j}", "5*{k}", "|u| = sqrt(9k^2 + 16k^2).", chk="sqrt((3*k)**2+(4*k)**2)", k=(1, 9)),
  X(r"\overrightarrow{u}={a}\overrightarrow{i}-{b}\overrightarrow{j}", "sqrt({a}^2+{b}^2)", "|u| = sqrt(x^2 + y^2).", chk="sqrt(a**2+b**2)", a=(1, 9), b=(1, 9)),
  X(r"\overrightarrow{u}={a}\overrightarrow{i}+{a}\overrightarrow{j}", "{a}*sqrt(2)", "sqrt(2a^2).", chk="sqrt(2*a**2)", a=(1, 9)),
  X(r"\overrightarrow{u}+\overrightarrow{v},\ \overrightarrow{u}={a}\overrightarrow{i}+\overrightarrow{j},\ \overrightarrow{v}=\overrightarrow{i}+{b}\overrightarrow{j}", "sqrt(({a}+1)^2+({b}+1)^2)", "Add the vectors first.", chk="sqrt((a+1)**2+(b+1)**2)", a=(1, 9), b=(1, 9)),
  X(r"{k}\overrightarrow{u},\ \overrightarrow{u}=3\overrightarrow{i}-4\overrightarrow{j}", "5*{k}", "|k u| = |k| |u|.", chk="k*sqrt(9+16)", k=(1, 9)),
  X(r"\overrightarrow{u}=m\overrightarrow{i}+{a}\overrightarrow{j},\ |\overrightarrow{u}|={a+1},\ m>0,\qquad m=\,?", "sqrt(2*{a}+1)", "m^2 + a^2 = (a + 1)^2.", chk="sqrt((a+1)**2-a**2)", req=REQ_PARAM, a=(1, 9)),
  X(r"\overrightarrow{u}-\overrightarrow{v},\ \overrightarrow{u}={a}\overrightarrow{i}+{b}\overrightarrow{j},\ \overrightarrow{v}={b}\overrightarrow{i}+{a}\overrightarrow{j}", "sqrt(2)*Abs({a}-{b})", "u - v = (a - b)(i - j).", chk="sqrt(2*(a-b)**2)", a=(1, 9), b=(1, 9)),
  X(r"\text{the unit vector along }{3*k}\overrightarrow{i}+{4*k}\overrightarrow{j};\ \text{its }x\text{-coordinate}", "3/5", "Divide by the length 5k.", chk="Rational(3*k,5*k)", k=(1, 9)),
  X(r"\min_{t\in\mathbb{R}}|\overrightarrow{u}+t\overrightarrow{v}|,\ \overrightarrow{u}={a}\overrightarrow{j},\ \overrightarrow{v}=\overrightarrow{i}+\overrightarrow{j}", "{a}/sqrt(2)", "The minimum is the distance from (0, a) to the line y = x.", chk="minimum(sqrt(x**2+(a+x)**2),x,Interval(-20,20))", req="Calculate the minimum value." + NUM, a=(1, 9)),
)

F("geometry_planexoy-f3", REQ_PARAM,
  X(r"m\overrightarrow{i}+{a}\overrightarrow{j}={b}\overrightarrow{i}+{a}\overrightarrow{j}", "{b}", "Equal vectors have equal coordinates.", chk="b", a=(1, 9), b=(1, 9)),
  X(r"(m+{a})\overrightarrow{i}+\overrightarrow{j}={b}\overrightarrow{i}+\overrightarrow{j}", "{b}-{a}", "m + a = b.", chk="b-a", a=(1, 9), b=(1, 9)),
  X(r"2m\overrightarrow{i}+{a}\overrightarrow{j}=(m+{b})\overrightarrow{i}+{a}\overrightarrow{j}", "{b}", "2m = m + b.", chk="b", a=(1, 9), b=(1, 9)),
  X(r"m^2\overrightarrow{i}+m\overrightarrow{j}={a*a}\overrightarrow{i}-{a}\overrightarrow{j}", "-{a}", "Both coordinates must match: m = -a.", chk="-a", a=(1, 9)),
  X(r"\overrightarrow{AB}=\overrightarrow{DC},\ A(0,0),\ B({a},{b}),\ C({c},{d}),\ D(m,\cdot)", "{c}-{a}", "ABCD is a parallelogram: x_D = x_C - (x_B - x_A).", chk="c-a", a=(1, 9), b=(1, 9), c=(1, 9), d=(1, 9)),
  X(r"(m+1)\overrightarrow{i}+(n-1)\overrightarrow{j}={a}\overrightarrow{i}+{b}\overrightarrow{j};\ \text{find }m+n", "{a}+{b}", "m = a - 1 and n = b + 1.", chk="a+b", a=(1, 9), b=(1, 9)),
  X(r"\overrightarrow{AB}=\overrightarrow{CD},\ A(1,1),\ B({a},{b}),\ C(0,0),\ D(m,\cdot)", "{a}-1", "x_D - x_C = x_B - x_A.", chk="a-1", a=(1, 9), b=(1, 9)),
  X(r"(m^2-{a+1}m)\overrightarrow{i}+(m-1)\overrightarrow{j}=-{a}\overrightarrow{i}+{a-1}\overrightarrow{j}", "{a}", "m - 1 = a - 1 and then check m^2 - (a+1)m = -a.", chk="a", a=(2, 9)),
  X(r"\overrightarrow{OA}+\overrightarrow{OB}=\overrightarrow{OC},\ A({a},1),\ B(m,2),\ C({b},3)", "{b}-{a}", "a + m = b.", chk="b-a", a=(1, 9), b=(1, 9)),
)

F("geometry_planexoy-f4", REQ,
  G(r"\overrightarrow{u}=({a},{b}),\ \overrightarrow{v}=({c},{d}),\qquad \overrightarrow{u}\cdot\overrightarrow{v}", "{a}*{c}+{b}*{d}", "u . v = xz + yt.", "a*c+b*d", a=(1, 9), b=(1, 9), c=(1, 9), d=(1, 9)),
  G(r"\overrightarrow{u}=({a},-{b}),\ \overrightarrow{v}=({b},{a}),\qquad \overrightarrow{u}\cdot\overrightarrow{v}", "0", "ab - ba = 0.", "a*b-b*a", a=(1, 9), b=(1, 9)),
  G(r"|\overrightarrow{u}|={a},\ |\overrightarrow{v}|={b},\ (\overrightarrow{u},\overrightarrow{v})=\frac{\pi}{3},\qquad \overrightarrow{u}\cdot\overrightarrow{v}", "{a}*{b}/2", "|u||v| cos(pi/3).", "a*b*cos(pi/3)", a=(1, 9), b=(1, 9)),
  G(r"\overrightarrow{u}=(1,1),\ \overrightarrow{v}=(1,{a}),\qquad \cos(\overrightarrow{u},\overrightarrow{v})", "(1+{a})/(sqrt(2)*sqrt(1+{a}^2))", "cos = u . v/(|u||v|).", "(1+a)/(sqrt(2)*sqrt(1+a**2))", a=(1, 9)),
  G(r"\overrightarrow{u}=({a},0),\ \overrightarrow{v}=({b},{b}),\qquad (\overrightarrow{u},\overrightarrow{v})", "pi/4", "cos = ab/(a * b sqrt 2).", "acos(a*b/(a*b*sqrt(2)))", a=(1, 9), b=(1, 9)),
  G(r"|\overrightarrow{u}|={a},\ |\overrightarrow{v}|={b},\ \overrightarrow{u}\cdot\overrightarrow{v}={a*b}/2,\qquad |\overrightarrow{u}+\overrightarrow{v}|^2", "{a}^2+{b}^2+{a}*{b}", "|u + v|^2 = |u|^2 + 2 u . v + |v|^2.", "a**2+b**2+2*Rational(a*b,2)", a=(1, 9), b=(1, 9)),
  G(r"\overrightarrow{u}=(m,1),\ \overrightarrow{v}=({a},{b}),\ \overrightarrow{u}\cdot\overrightarrow{v}={a+b},\qquad m=\,?", "1", "am + b = a + b.", "solve(a*t+b-(a+b),t)[0]", req=REQ_PARAM, a=(1, 9), b=(1, 9)),
  G(r"\overrightarrow{u}=(1,0),\ \overrightarrow{v}=(-1,\sqrt{3}),\qquad (\overrightarrow{u},\overrightarrow{v})", "2*pi/3", "cos = -1/2; the angle is obtuse.", "acos(Rational(-1,2))"),
  G(r"\text{the largest integer }m\text{ such that }(\overrightarrow{u},\overrightarrow{v})\text{ is obtuse},\ \overrightarrow{u}=(m,1),\ \overrightarrow{v}=(1,{a})", "-{a}-1", "Obtuse means u . v = m + a < 0.", "-a-1", req=REQ_PARAM, a=(1, 9)),
)

F("geometry_planexoy-f5", REQ_PARAM,
  X(r"\overrightarrow{u}=(m,1)\perp\overrightarrow{v}=({a},{b})", "-{b}/{a}", "am + b = 0.", chk="Rational(-b,a)", a=(1, 9), b=(1, 9)),
  X(r"\overrightarrow{u}=(m,{a})\perp\overrightarrow{v}=(1,1)", "-{a}", "m + a = 0.", chk="-a", a=(1, 9)),
  X(r"\overrightarrow{u}=({a},m)\perp\overrightarrow{v}=({b},-{c})", "{a}*{b}/{c}", "ab - cm = 0.", chk="Rational(a*b,c)", a=(1, 9), b=(1, 9), c=(1, 9)),
  X(r"\overrightarrow{u}=(m,m+1)\perp\overrightarrow{v}=({a},1)", "-1/({a}+1)", "am + m + 1 = 0.", chk="solve(a*t+t+1,t)[0]", a=(1, 9)),
  X(r"\overrightarrow{AB}\perp\overrightarrow{AC},\ A(0,0),\ B({a},{b}),\ C(m,{a})", "-{b}", "am + ab = 0.", chk="solve(a*t+b*a,t)[0]", a=(1, 9), b=(1, 9)),
  X(r"\overrightarrow{u}=(m,1)\perp\overrightarrow{v}=(m,-{a*a}),\ m>0", "{a}", "m^2 - a^2 = 0.", chk="a", a=(1, 9)),
  X(r"(\overrightarrow{u}+m\overrightarrow{v})\perp\overrightarrow{v},\ \overrightarrow{u}=({a},0),\ \overrightarrow{v}=(1,1)", "-{a}/2", "u . v + m |v|^2 = a + 2m = 0.", chk="Rational(-a,2)", a=(1, 9)),
  X(r"\text{triangle }A(1,1),\ B({a+1},1),\ C(m,{b+1})\text{ right-angled at }C,\ m>\frac{{a+2}}{2}", "1+({a}+sqrt({a}^2-4*{b}^2))/2", "CA . CB = 0: (m - 1)(m - 1 - a) + b^2 = 0.", chk="max(solve((t-1)*(t-1-a)+b**2,t))", a=(5, 9), b=(1, 2)),
  X(r"(\overrightarrow{u}+\overrightarrow{v})\perp(\overrightarrow{u}-\overrightarrow{v}),\ \overrightarrow{u}=({a},{b}),\ \overrightarrow{v}=(m,{a}),\ m>0", "{b}", "|u|^2 = |v|^2: a^2 + b^2 = m^2 + a^2.", chk="b", a=(1, 9), b=(1, 9)),
)

F("geometry_planexoy-f6", REQ_PARAM,
  X(r"\overrightarrow{u}=(m,{a})\parallel\overrightarrow{v}=(2,1)", "2*{a}", "m/2 = a/1.", chk="2*a", a=(1, 9)),
  X(r"\overrightarrow{u}=({a},{b})\parallel\overrightarrow{v}=(m,{2*b})", "2*{a}", "a/m = b/(2b).", chk="2*a", a=(1, 9), b=(1, 9)),
  X(r"\overrightarrow{u}=(m,1)\parallel\overrightarrow{v}=({a},{b})", "{a}/{b}", "m/a = 1/b.", chk="Rational(a,b)", a=(1, 9), b=(1, 9)),
  X(r"\overrightarrow{u}=(m,m+1)\parallel\overrightarrow{v}=(1,{a})", "1/({a}-1)", "m a = m + 1.", chk="solve(t*a-(t+1),t)[0]", a=(2, 9)),
  X(r"\overrightarrow{u}=(m,4)\parallel\overrightarrow{v}=(1,m),\ m>0", "2", "m^2 = 4.", chk="2"),
  X(r"A(0,0),\ B({a},{b}),\ C(m,{2*b})\text{ collinear (}\overrightarrow{AB}\parallel\overrightarrow{AC})", "2*{a}", "a/m = b/(2b).", chk="2*a", a=(1, 9), b=(1, 9)),
  X(r"\overrightarrow{u}=(m,{a*a})\parallel\overrightarrow{v}=(1,m),\ m<0", "-{a}", "m^2 = a^2.", chk="-a", a=(1, 9)),
  X(r"\overrightarrow{u}+m\overrightarrow{v}\parallel\overrightarrow{w},\ \overrightarrow{u}=(1,0),\ \overrightarrow{v}=(0,1),\ \overrightarrow{w}=(1,{a})", "{a}", "u + m v = (1, m), parallel to (1, a).", chk="a", a=(1, 9)),
  X(r"\overrightarrow{u}=(m-1,2)\parallel\overrightarrow{v}=({a},m),\ m>0", "(1+sqrt(1+8*{a}))/2", "(m - 1) m = 2a.", chk="max(solve((t-1)*t-2*a,t))", a=(1, 9)),
)

F("geometry_planexoy-f7", REQ,
  G(r"A({a},{b}),\qquad \overrightarrow{r_A}=x\overrightarrow{i}+y\overrightarrow{j};\ x+y", "{a}+{b}", "The position vector has the point's coordinates.", "a+b", a=(1, 9), b=(1, 9)),
  G(r"A({a},-{b}),\qquad |\overrightarrow{r_A}|", "sqrt({a}^2+{b}^2)", "|r_A| = OA.", "sqrt(a**2+b**2)", a=(1, 9), b=(1, 9)),
  G(r"\overrightarrow{r_A}={a}\overrightarrow{i}+{b}\overrightarrow{j},\ \overrightarrow{r_B}={c}\overrightarrow{i}+{d}\overrightarrow{j},\qquad \text{the }x\text{-coordinate of }\overrightarrow{AB}", "{c}-{a}", "AB = r_B - r_A.", "c-a", a=(1, 9), b=(1, 9), c=(1, 9), d=(1, 9)),
  G(r"\overrightarrow{r_M}=\frac{1}{2}(\overrightarrow{r_A}+\overrightarrow{r_B}),\ A({a},{b}),\ B({c},{d}),\qquad y_M", "({b}+{d})/2", "M is the midpoint of AB.", "Rational(b+d,2)", a=(1, 9), b=(1, 9), c=(1, 9), d=(1, 9)),
  G(r"\overrightarrow{r_G}=\frac{1}{3}(\overrightarrow{r_A}+\overrightarrow{r_B}+\overrightarrow{r_C}),\ A({a},0),\ B(0,{b}),\ C(0,0),\qquad x_G+y_G", "({a}+{b})/3", "G is the centroid.", "Rational(a+b,3)", a=(1, 9), b=(1, 9)),
  G(r"\overrightarrow{r_A}\cdot\overrightarrow{r_B},\ A({a},{b}),\ B({c},{d})", "{a}*{c}+{b}*{d}", "The dot product of the position vectors.", "a*c+b*d", a=(1, 9), b=(1, 9), c=(1, 9), d=(1, 9)),
  G(r"\cos\angle AOB,\ A({a},0),\ B({b},{b})", "sqrt(2)/2", "The angle between r_A and r_B is pi/4.", "a*b/(a*sqrt(2)*b)", a=(1, 9), b=(1, 9)),
  G(r"\overrightarrow{r_P}={k}\overrightarrow{r_A},\ A({a},{b}),\qquad OP", "{k}*sqrt({a}^2+{b}^2)", "OP = k OA.", "k*sqrt(a**2+b**2)", a=(1, 9), b=(1, 9), k=(2, 9)),
  G(r"S_{AOB},\ A({a},{b}),\ B({c},{d})", "Abs({a}*{d}-{b}*{c})/2", "S = |x_A y_B - x_B y_A|/2.", "Abs(" + det3(0, 0, "a", "b", "c", "d") + ")/2", a=(1, 9), b=(1, 9), c=(1, 9), d=(1, 9)),
)

F("geometry_planexoy-f8", REQ,
  G(r"A({a},{b}),\ B({c},{d}),\qquad x\text{ of }\overrightarrow{AB}", "{c}-{a}", "x_B - x_A.", "c-a", a=(1, 9), b=(1, 9), c=(1, 9), d=(1, 9)),
  G(r"A({a},{b}),\ B({c},{d}),\qquad y\text{ of }\overrightarrow{BA}", "{b}-{d}", "BA = A - B.", "b-d", a=(1, 9), b=(1, 9), c=(1, 9), d=(1, 9)),
  G(r"A(-{a},{b}),\ B({c},-{d}),\qquad |\overrightarrow{AB}|", "sqrt(({a}+{c})^2+({b}+{d})^2)", "AB = (c + a, -d - b).", "sqrt((c+a)**2+(d+b)**2)", a=(1, 9), b=(1, 9), c=(1, 9), d=(1, 9)),
  G(r"A(1,2),\ \overrightarrow{AB}={a}\overrightarrow{i}+{b}\overrightarrow{j},\qquad x_B+y_B", "{a}+{b}+3", "B = A + AB.", "1+a+2+b", a=(1, 9), b=(1, 9)),
  G(r"A({a},{b}),\ B({c},{d}),\ C(0,0),\qquad \overrightarrow{AB}\cdot\overrightarrow{AC}", "({c}-{a})*(-{a})+({d}-{b})*(-{b})", "AC = (-a, -b).", "(c-a)*(-a)+(d-b)*(-b)", a=(1, 9), b=(1, 9), c=(1, 9), d=(1, 9)),
  G(r"\overrightarrow{AB}+\overrightarrow{BC},\ A({a},{b}),\ C({c},{d});\ \text{its }x\text{-coordinate}", "{c}-{a}", "AB + BC = AC.", "c-a", a=(1, 9), b=(1, 9), c=(1, 9), d=(1, 9)),
  G(r"\overrightarrow{AB}=2\overrightarrow{AC},\ A(0,0),\ B({2*a},{2*b}),\qquad x_C+y_C", "{a}+{b}", "C is the midpoint of AB.", "a+b", a=(1, 9), b=(1, 9)),
  G(r"\overrightarrow{AB}=\overrightarrow{CD},\ A(1,1),\ B({a},{b}),\ C({c},{d}),\qquad x_D+y_D", "{a}+{b}+{c}+{d}-2", "D = C + AB.", "c+a-1+d+b-1", a=(1, 9), b=(1, 9), c=(1, 9), d=(1, 9)),
  G(r"A(0,0),\ B({a},0),\ C(0,{b}),\ \overrightarrow{AM}=\overrightarrow{AB}+\overrightarrow{AC},\qquad BM+CM", "{a}+{b}", "ABMC is a rectangle with sides a and b.", "b+a", a=(1, 9), b=(1, 9)),
)

# ---------------------------------------------------------------- vectors (synthetic)
F("geometry_vectorsinplane-f1", REQ,
  G(r"\text{parallelogram }ABCD:\ A(0,0),\ B({a},0),\ D(0,{b}),\qquad AC", "sqrt({a}^2+{b}^2)", "AC = AB + AD = (a, b).", "sqrt(a**2+b**2)", a=(1, 9), b=(1, 9)),
  G(r"\text{parallelogram }ABCD:\ A(0,0),\ B({a},{b}),\ D({c},{d}),\qquad x_C+y_C", "{a}+{c}+{b}+{d}", "AC = AB + AD.", "a+c+b+d", a=(1, 9), b=(1, 9), c=(1, 9), d=(1, 9)),
  G(r"\text{square }ABCD\text{ with side }{a},\qquad |\overrightarrow{AB}+\overrightarrow{AD}|", "{a}*sqrt(2)", "The sum is the diagonal AC.", "a*sqrt(2)", a=(1, 9)),
  G(r"\text{rhombus with }|\overrightarrow{AB}|={a},\ \angle BAD=\frac{\pi}{3},\qquad |\overrightarrow{AB}+\overrightarrow{AD}|", "{a}*sqrt(3)", "|AB + AD|^2 = a^2 + a^2 + 2a^2 cos(pi/3).", "sqrt(2*a**2+2*a**2*cos(pi/3))", a=(1, 9)),
  G(r"|\overrightarrow{AB}|={a},\ |\overrightarrow{AD}|={b},\ \angle BAD=\frac{\pi}{2},\qquad |\overrightarrow{AB}-\overrightarrow{AD}|", "sqrt({a}^2+{b}^2)", "AB - AD = DB, the other diagonal.", "sqrt(a**2+b**2)", a=(1, 9), b=(1, 9)),
  G(r"|\overrightarrow{AB}|={a},\ |\overrightarrow{AD}|={b},\ \angle BAD=\frac{2\pi}{3},\qquad AC^2", "{a}^2+{b}^2-{a}*{b}", "AC^2 = a^2 + b^2 + 2ab cos(2pi/3).", "a**2+b**2+2*a*b*cos(2*pi/3)", a=(1, 9), b=(1, 9)),
  G(r"AB={a},\ AD={b},\ AC={c},\qquad BD^2", "2*({a}^2+{b}^2)-{c}^2", "Parallelogram law: AC^2 + BD^2 = 2(AB^2 + AD^2).", "2*(a**2+b**2)-c**2", a=(4, 6), b=(4, 6), c=(3, 7)),
  G(r"|\overrightarrow{AB}|={a},\ |\overrightarrow{AD}|={b},\ \overrightarrow{AB}\cdot\overrightarrow{AD}={c},\qquad AC^2-BD^2", "4*{c}", "AC^2 - BD^2 = 4 AB . AD.", "4*c", a=(3, 9), b=(3, 9), c=(1, 9)),
  G(r"\text{parallelogram }ABCD,\ \overrightarrow{AB}=({a},{b}),\ \overrightarrow{AD}=({c},{d}),\qquad S_{ABCD}", "Abs({a}*{d}-{b}*{c})", "The area is |det(AB, AD)|.", "Abs(Matrix([[a,b],[c,d]]).det())", a=(1, 9), b=(1, 9), c=(1, 9), d=(1, 9)),
)

F("geometry_vectorsinplane-f2", REQ,
  G(r"\overrightarrow{AB}=({a},{b}),\ \overrightarrow{BC}=({c},{d}),\qquad x\text{ of }\overrightarrow{AC}", "{a}+{c}", "AC = AB + BC.", "a+c", a=(1, 9), b=(1, 9), c=(1, 9), d=(1, 9)),
  G(r"\overrightarrow{AB}=({a},0),\ \overrightarrow{BC}=(0,{b}),\qquad AC", "sqrt({a}^2+{b}^2)", "AC = (a, b).", "sqrt(a**2+b**2)", a=(1, 9), b=(1, 9)),
  G(r"\overrightarrow{AB}+\overrightarrow{BC}+\overrightarrow{CA},\ \text{its length}", "0", "The sum closes the triangle.", "0"),
  G(r"\overrightarrow{AB}=({a},{b}),\ \overrightarrow{AC}=({c},{d}),\qquad y\text{ of }\overrightarrow{BC}", "{d}-{b}", "BC = AC - AB.", "d-b", a=(1, 9), b=(1, 9), c=(1, 9), d=(1, 9)),
  G(r"\text{equilateral triangle with side }{a},\qquad |\overrightarrow{AB}+\overrightarrow{AC}|", "{a}*sqrt(3)", "It is twice the median from A.", "sqrt(2*a**2+2*a**2*cos(pi/3))", a=(1, 9)),
  G(r"\text{equilateral triangle with side }{a},\qquad \overrightarrow{AB}\cdot\overrightarrow{BC}", "-{a}^2/2", "The angle between AB and BC is 120 degrees.", "a**2*cos(2*pi/3)", a=(1, 9)),
  G(r"|\overrightarrow{AB}|={a},\ |\overrightarrow{BC}|={b},\ \overrightarrow{AB}\perp\overrightarrow{BC},\qquad |\overrightarrow{AC}|", "sqrt({a}^2+{b}^2)", "Pythagoras.", "sqrt(a**2+b**2)", a=(1, 9), b=(1, 9)),
  G(r"AB={a},\ BC={b},\ AC={c},\qquad \overrightarrow{AB}\cdot\overrightarrow{BC}", "({c}^2-{a}^2-{b}^2)/2", "Square AC = AB + BC.", "Rational(c**2-a**2-b**2,2)", a=(5, 7), b=(5, 7), c=(3, 9)),
  G(r"\text{right triangle at }A,\ AB={a},\ AC={b},\qquad \overrightarrow{BA}\cdot\overrightarrow{BC}", "{a}^2", "BC = BA + AC and BA is perpendicular to AC.", "a**2", a=(1, 9), b=(1, 9)),
)

F("geometry_vectorsinplane-f3", REQ,
  G(r"\overrightarrow{AB}=({a},0),\ \overrightarrow{BC}=(0,{b}),\ \overrightarrow{CD}=(-{a},0),\ \overrightarrow{DE}=(0,{c}),\qquad AE", "{b}+{c}", "AE is the sum of all four vectors.", "b+c", a=(1, 9), b=(1, 9), c=(1, 9)),
  G(r"\overrightarrow{AB}+\overrightarrow{BC}+\overrightarrow{CD}+\overrightarrow{DE}+\overrightarrow{EA},\ \text{its length}", "0", "The polygon closes.", "0"),
  G(r"\overrightarrow{AB}=({a},{b}),\ \overrightarrow{BC}=({c},{d}),\ \overrightarrow{CD}=(1,1),\qquad x\text{ of }\overrightarrow{AD}", "{a}+{c}+1", "AD = AB + BC + CD.", "a+c+1", a=(1, 9), b=(1, 9), c=(1, 9), d=(1, 9)),
  G(r"\text{square }ABCD\text{ with side }{a},\qquad |\overrightarrow{AB}+\overrightarrow{BC}+\overrightarrow{CD}|", "{a}", "The sum is AD.", "a", a=(1, 9)),
  G(r"\text{regular hexagon }ABCDEF\text{ with side }{a},\qquad |\overrightarrow{AB}+\overrightarrow{BC}+\overrightarrow{CD}|", "2*{a}", "The sum is AD, a long diagonal.", "2*a", a=(1, 9)),
  G(r"\text{regular hexagon }ABCDEF\text{ with side }{a},\qquad |\overrightarrow{AB}+\overrightarrow{BC}|", "{a}*sqrt(3)", "AC = 2a sin(60 degrees).", "2*a*sin(pi/3)", a=(1, 9)),
  G(r"\overrightarrow{AB}=({a},{b}),\ \overrightarrow{BC}=({c},{d}),\ \overrightarrow{CD}=(-{a},-{b}),\qquad |\overrightarrow{AD}|", "sqrt({c}^2+{d}^2)", "AD = BC: ABCD is a parallelogram.", "sqrt(c**2+d**2)", a=(1, 9), b=(1, 9), c=(1, 9), d=(1, 9)),
  G(r"\text{regular hexagon }ABCDEF\text{ with side }{a},\qquad \overrightarrow{AB}\cdot\overrightarrow{AD}", "{a}^2", "AD = 2a and the angle BAD is 60 degrees.", "a*2*a*cos(pi/3)", a=(1, 9)),
  G(r"\text{regular hexagon with side }{a},\ |\overrightarrow{AB}+\overrightarrow{AC}+\overrightarrow{AD}+\overrightarrow{AE}+\overrightarrow{AF}|", "6*{a}", "The sum equals 3 AD.", "3*2*a", a=(1, 9)),
)

F("geometry_vectorsinplane-f4", REQ,
  G(r"A({a},{b}),\ B({c},{d}),\ \overrightarrow{OM}=\frac{1}{2}(\overrightarrow{OA}+\overrightarrow{OB}),\qquad x_M", "({a}+{c})/2", "M is the midpoint of AB.", "Rational(a+c,2)", a=(1, 9), b=(1, 9), c=(1, 9), d=(1, 9)),
  G(r"A(0,0),\ B({2*a},{2*b}),\ M\text{ midpoint},\qquad OM", "sqrt({a}^2+{b}^2)", "M = (a, b).", "sqrt(a**2+b**2)", a=(1, 9), b=(1, 9)),
  G(r"\overrightarrow{OA}=({a},{b}),\ \overrightarrow{OM}=({c},{d}),\ M\text{ midpoint of }AB,\qquad x\text{ of }\overrightarrow{OB}", "2*{c}-{a}", "OB = 2 OM - OA.", "2*c-a", a=(1, 9), b=(1, 9), c=(1, 9), d=(1, 9)),
  G(r"M\text{ midpoint of }BC,\ |\overrightarrow{AB}|={a},\ |\overrightarrow{AC}|={a},\ \angle BAC=\frac{\pi}{3},\qquad AM", "{a}*sqrt(3)/2", "AM = (AB + AC)/2.", "sqrt(2*a**2+2*a**2*cos(pi/3))/2", a=(1, 9)),
  G(r"M\text{ midpoint of }BC,\ AB={a},\ AC={b},\ \angle A=\frac{\pi}{2},\qquad AM", "sqrt({a}^2+{b}^2)/2", "AM = BC/2 in a right triangle.", "sqrt(a**2+b**2)/2", a=(1, 9), b=(1, 9)),
  G(r"M\text{ midpoint of }BC,\ AB={a},\ AC={b},\ BC={c},\qquad AM^2", "(2*{a}^2+2*{b}^2-{c}^2)/4", "4 AM^2 = |AB + AC|^2 = 2AB^2 + 2AC^2 - BC^2.", "Rational(2*a**2+2*b**2-c**2,4)", a=(4, 6), b=(4, 6), c=(3, 7)),
  G(r"M\text{ midpoint of }AB,\ N\text{ midpoint of }CD,\ \overrightarrow{AC}=({a},{b}),\ \overrightarrow{BD}=({c},{d}),\qquad x\text{ of }\overrightarrow{MN}", "({a}+{c})/2", "MN = (AC + BD)/2.", "Rational(a+c,2)", a=(1, 9), b=(1, 9), c=(1, 9), d=(1, 9)),
  G(r"M\text{ midpoint of }BC,\ \overrightarrow{AB}\cdot\overrightarrow{AC}={c},\ AB={a},\ AC={b},\qquad AM^2", "({a}^2+{b}^2+2*{c})/4", "AM^2 = |AB + AC|^2/4.", "Rational(a**2+b**2+2*c,4)", a=(3, 9), b=(3, 9), c=(1, 9)),
  G(r"G\text{ centroid},\ A({a},0),\ B(0,{b}),\ C(0,0),\qquad |\overrightarrow{GA}+\overrightarrow{GB}+\overrightarrow{GC}|", "0", "The sum of the vectors from the centroid is the zero vector.", "0", a=(1, 9), b=(1, 9)),
)

F("geometry_vectorsinplane-f5", REQ,
  G(r"\overrightarrow{MA}=-\overrightarrow{MB},\ A({a},0),\ B({b},0),\qquad x_M", "({a}+{b})/2", "k = -1: M is the midpoint.", "Rational(a,2)+Rational(b,2)", a=(1, 9), b=(1, 9)),
  G(r"\overrightarrow{MA}=-2\overrightarrow{MB},\ A(0,0),\ B({3*a},{3*b}),\qquad x_M", "2*{a}", "OM = (OA + 2 OB)/3.", "(0+2*3*a)/Integer(3)", a=(1, 9), b=(1, 9)),
  G(r"\overrightarrow{MA}=-2\overrightarrow{MB},\ A(0,0),\ B({3*a},{3*b}),\qquad y_M", "2*{b}", "OM = (OA + 2 OB)/3.", "(0+2*3*b)/Integer(3)", a=(1, 9), b=(1, 9)),
  G(r"\overrightarrow{MA}=k\overrightarrow{MB},\ k=-{c},\ A({a},0),\ B({b},0),\qquad x_M", "({a}+{c}*{b})/(1+{c})", "OM = (OA - k OB)/(1 - k).", "(a-(-c)*b)/(1-(-c))", a=(1, 9), b=(1, 9), c=(1, 9)),
  G(r"\overrightarrow{MA}=2\overrightarrow{MB},\ A(0,0),\ B({a},{b}),\qquad x_M", "2*{a}", "OM = (OA - 2 OB)/(1 - 2) = 2 OB.", "(0-2*a)/(1-2)", a=(1, 9), b=(1, 9)),
  G(r"M\in AB,\ \frac{MA}{MB}=\frac{1}{{c}},\ A(0,0),\ B({a},{b}),\qquad x_M", "{a}/({c}+1)", "M divides AB internally: OM = (c OA + OB)/(c + 1).", "a/Integer(c+1)", a=(1, 9), b=(1, 9), c=(1, 9)),
  G(r"\text{the bisector from }A\text{ meets }BC\text{ at }D,\ AB={a},\ AC={b},\ B(0,0),\ C({a+b},0),\qquad x_D", "{a}", "BD/DC = AB/AC = a/b, and BC = a + b.", "Rational(a*(a+b),a+b)", a=(1, 9), b=(1, 9)),
  G(r"\overrightarrow{MA}=-3\overrightarrow{MB},\ A({a},{b}),\ B({c},{d}),\qquad x_M+y_M", "({a}+3*{c}+{b}+3*{d})/4", "OM = (OA + 3 OB)/4.", "Rational(a+3*c+b+3*d,4)", a=(1, 9), b=(1, 9), c=(1, 9), d=(1, 9)),
  G(r"\overrightarrow{MA}=k\overrightarrow{MB},\ A(0,0),\ B({a},0),\ M({2*a},0),\qquad k=\,?", "2", "MA = (-2a, 0) and MB = (-a, 0).", "Rational(-2*a,-a)", req="Find k." + NUM, a=(1, 9)),
)

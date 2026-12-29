from exlib import F, X
from helpers import NUM

REQ = "Calculate the requested value." + NUM


def _mat(env, rows):
    body = " \\\\ ".join(" & ".join(str(cell) for cell in row) for row in rows)
    return "\\begin{" + env + "}" + body + "\\end{" + env + "}"


def pm(*rows):
    return _mat("pmatrix", rows)


def vm(*rows):
    return _mat("vmatrix", rows)


def M(*rows):
    """sympy Matrix literal for a chk; cells are strings or numbers."""
    return "Matrix([" + ",".join("[" + ",".join(str(c) for c in row) + "]" for row in rows) + "])"


def Q(latex, answer, hint, chk, req=REQ, **v):
    return X(latex, answer, hint, chk=chk, req=req, **v)


ABCD = pm(("{a}", "{b}"), ("{c}", "{d}"))
ABCD_M = M(("a", "b"), ("c", "d"))
V4 = dict(a=(1, 9), b=(1, 9), c=(1, 9), d=(1, 9))

# ---------------------------------------------------------------- matrices
F("algebra_basicsmatrices-f1", REQ,
  Q(r"A=(a_{ij})\in M_2(\mathbb{R}),\ a_{ij}=i+j,\qquad a_{21}", "3", "Substitute i = 2 and j = 1.", "2+1"),
  Q(r"A=" + ABCD + r",\qquad a_{12}", "{b}", "a_{12} is on row 1, column 2.", ABCD_M + "[0,1]", **V4),
  Q(r"A=" + ABCD + r",\qquad a_{11}+a_{22}", "{a}+{d}", "The sum of the main-diagonal entries (the trace).", ABCD_M + ".trace()", **V4),
  Q(r"A=(a_{ij})\in M_3(\mathbb{R}),\ a_{ij}=i\cdot j,\qquad \text{the sum of all entries}", "36", "(1 + 2 + 3)^2.", "sum(i*j for i in range(1,4) for j in range(1,4))"),
  Q(r"A=(a_{ij})\in M_3(\mathbb{R}),\ a_{ij}={a}i-j,\qquad a_{23}", "2*{a}-3", "Substitute i = 2 and j = 3.", "a*2-3", a=(1, 20)),
  Q(r"A\in M_{3,{a}}(\mathbb{R}),\qquad \text{the number of entries}", "3*{a}", "3 rows and a columns.", "3*a", a=(2, 20)),
  Q(r"A=(a_{ij})\in M_3(\mathbb{R}),\ a_{ij}=\max(i,j),\qquad \text{the sum of all entries}", "22", "Write the matrix: rows (1,2,3), (2,2,3), (3,3,3).", "sum(max(i,j) for i in range(1,4) for j in range(1,4))"),
  Q(r"A=(a_{ij})\in M_4(\mathbb{R}),\ a_{ij}=(-1)^{i+j},\qquad \text{the sum of all entries}", "0", "Each row has two entries 1 and two entries -1.", "sum((-1)**(i+j) for i in range(1,5) for j in range(1,5))"),
  Q(r"A=(a_{ij})\in M_3(\mathbb{R}),\ a_{ij}=i^2-j,\qquad \mathrm{tr}\,A", "8", "a_11 + a_22 + a_33 = 0 + 2 + 6.", "sum(i*i-i for i in range(1,4))"),
)

F("algebra_basicsmatrices-f2", REQ,
  Q(r"\mathrm{tr}\,I_3", "3", "Three ones on the diagonal.", "eye(3).trace()"),
  Q(r"\det I_3", "1", "The product of the diagonal entries.", "eye(3).det()"),
  Q(r"{a}I_3,\qquad \text{the sum of all entries}", "3*{a}", "Three entries equal to a.", "sum(a*eye(3))", a=(1, 20)),
  Q(r"A=" + pm(("{a}", 1), (0, "{b}")) + r",\qquad \text{the entry }(1,2)\text{ of }A\cdot I_2", "1", "A I_2 = A.", "(" + M(("a", 1), (0, "b")) + "*eye(2))[0,1]", a=(1, 20), b=(1, 20)),
  Q(r"\mathrm{tr}\,I_3^{{k}}", "3", "I_3^k = I_3.", "(eye(3)**k).trace()", k=(2, 20)),
  Q(r"(I_2+I_2)^2,\qquad \text{the sum of all entries}", "8", "(2I_2)^2 = 4I_2.", "sum((eye(2)+eye(2))**2)"),
  Q(r"A=" + pm((0, "{a}"), ("m", 0)) + r",\ A^2=I_2,\qquad m", "1/{a}", "A^2 = (am) I_2.", "solve(a*t-1,t)[0]", a=(1, 20)),
  Q(r"\det({a}I_3)", "{a}^3", "The diagonal entries are all a.", "(a*eye(3)).det()", a=(1, 9)),
  Q(r"X+I_2=" + ABCD + r",\qquad \mathrm{tr}\,X", "{a}+{d}-2", "X = A - I_2.", "(" + ABCD_M + "-eye(2)).trace()", **V4),
)

F("algebra_basicsmatrices-f3", REQ,
  Q(r"\mathrm{tr}\left({a}I_3+O_3\right)", "3*{a}", "Adding O_3 changes nothing.", "(a*eye(3)+zeros(3)).trace()", a=(1, 20)),
  Q(r"\det O_3", "0", "Every entry is 0.", "zeros(3).det()"),
  Q(r"A=" + ABCD + r",\qquad A\cdot O_2:\ \text{the sum of all entries}", "0", "Any matrix times O_2 is O_2.", "sum(" + ABCD_M + "*zeros(2))", **V4),
  Q(r"A=" + pm((0, "{a}"), (0, 0)) + r",\qquad A^2:\ \text{the sum of all entries}", "0", "A^2 = O_2.", "sum(" + M((0, "a"), (0, 0)) + "**2)", a=(1, 20)),
  Q(r"X+" + ABCD + r"=O_2,\qquad x_{11}", "-{a}", "X = -A.", "-a", **V4),
  Q(r"A=" + pm(("{a}", 1), ("m", "-{a}")) + r",\ A^2=O_2,\qquad m", "-{a}^2", "A^2 = (a^2 + m) I_2.", "solve(a*a+t,t)[0]", a=(1, 20)),
  Q(r"A=" + pm(("{a}", "{a}"), ("-{a}", "-{a}")) + r",\qquad A^2:\ \text{the sum of all entries}", "0", "A^2 = O_2.", "sum(" + M(("a", "a"), ("-a", "-a")) + "**2)", a=(1, 20)),
  Q(r"A=" + pm(("{a}", 0), (0, "{b}")) + r",\qquad (A-{a}I_2)(A-{b}I_2):\ \text{the sum of all entries}", "0", "Each diagonal entry is killed by one of the factors.", "sum((" + M(("a", 0), (0, "b")) + "-a*eye(2))*(" + M(("a", 0), (0, "b")) + "-b*eye(2)))", a=(1, 20), b=(1, 20)),
  Q(r"X=" + pm(("m", 4), (-1, -2)) + r",\ X^2=O_2,\qquad m", "2", "The entry (1,2) of X^2 is 4m - 8.", "solve(4*t-8,t)[0]"),
)

F("algebra_basicsmatrices-f4", REQ,
  Q(pm((1, 2), (3, 4)) + "+" + ABCD + r",\qquad \text{the entry }(2,1)", "3+{c}", "Add the entries in the same position.", "(" + M((1, 2), (3, 4)) + "+" + ABCD_M + ")[1,0]", **V4),
  Q(r"A=" + pm(("{a}", 0), (0, "{a}")) + r",\ B=" + pm(("{b}", "{b}"), ("{b}", "{b}")) + r",\qquad A+B:\ \text{the sum of all entries}", "2*{a}+4*{b}", "Add entry by entry.", "sum(" + M(("a", 0), (0, "a")) + "+" + M(("b", "b"), ("b", "b")) + ")", a=(1, 20), b=(1, 20)),
  Q(r"A=" + pm(("{a}", 0), (0, "{b}")) + r",\ A+B=I_2,\qquad b_{11}", "1-{a}", "B = I_2 - A.", "(eye(2)-" + M(("a", 0), (0, "b")) + ")[0,0]", a=(1, 20), b=(1, 20)),
  Q(r"2X+" + ABCD + "=" + pm(("{3*a}", "{b}"), ("{c}", "{3*d}")) + r",\qquad x_{11}", "{a}", "2X = (2a, 0; 0, 2d).", "((" + M(("3*a", "b"), ("c", "3*d")) + "-" + ABCD_M + ")/2)[0,0]", **V4),
  Q(r"A=" + pm((1, "{a}"), ("{b}", 2)) + r",\qquad \text{the entry }(1,2)\text{ of }A+A^t", "{a}+{b}", "(A^t)_{12} = a_{21}.", "(" + M((1, "a"), ("b", 2)) + "+" + M((1, "a"), ("b", 2)) + ".T)[0,1]", a=(1, 20), b=(1, 20)),
  Q(r"X-" + pm(("{a}", 1), (1, "{b}")) + r"=I_2,\qquad \mathrm{tr}\,X", "{a}+{b}+2", "X = I_2 + A.", "(eye(2)+" + M(("a", 1), (1, "b")) + ").trace()", a=(1, 20), b=(1, 20)),
  Q(r"X+Y=" + pm(("{2*a}", 0), (0, "{2*b}")) + r",\ X-Y=" + pm((0, "{2*c}"), ("{2*c}", 0)) + r",\qquad \det X", "{a}*{b}-{c}^2", "Add the equations: 2X = (2a, 2c; 2c, 2b).", "((" + M(("2*a", 0), (0, "2*b")) + "+" + M((0, "2*c"), ("2*c", 0)) + ")/2).det()", a=(1, 9), b=(1, 9), c=(1, 9)),
  Q(r"A=" + pm(("{a}", 0), (0, "{b}")) + r",\ \det(A+xI_2)=0,\qquad \text{the sum of the values of }x", "-({a}+{b})", "(a + x)(b + x) = 0.", "sum(solve((a+t)*(b+t),t))", a=(1, 20), b=(21, 30)),
  Q(r"A=" + pm(("{a}", 1), (2, "{b}")) + r",\ B=" + pm(("{c}", 3), (4, "{d}")) + r",\qquad \mathrm{tr}(A+B)", "{a}+{b}+{c}+{d}", "The trace of a sum is the sum of the traces.", "(" + M(("a", 1), (2, "b")) + "+" + M(("c", 3), (4, "d")) + ").trace()", **V4),
)

F("algebra_basicsmatrices-f5", REQ,
  Q(r"3\cdot" + ABCD + r",\qquad \text{the entry }(2,2)", "3*{d}", "Multiply every entry by 3.", "(3*" + ABCD_M + ")[1,1]", **V4),
  Q(r"{k}\cdot" + pm((1, 2), (3, 4)) + r",\qquad \text{the sum of all entries}", "10*{k}", "k(1 + 2 + 3 + 4).", "sum(k*" + M((1, 2), (3, 4)) + ")", k=(1, 20)),
  Q(r"(2+3)\cdot" + ABCD + r",\qquad \text{the entry }(1,1)", "5*{a}", "(x + y)A = xA + yA.", "(5*" + ABCD_M + ")[0,0]", **V4),
  Q(r"{k}\left(" + pm(("{a}", 0), (0, 0)) + "+" + pm(("{b}", 0), (0, 0)) + r"\right),\qquad \text{the entry }(1,1)", "{k}*({a}+{b})", "k(A + B) = kA + kB.", "k*(a+b)", a=(1, 20), b=(1, 20), k=(2, 9)),
  Q(r"xA=" + pm(("{2*a}", "{2*b}"), ("{2*c}", "{2*d}")) + r",\ A=" + ABCD + r",\qquad x", "2", "Compare any nonzero entry.", "Rational(2*a,a)", **V4),
  Q(r"A=" + ABCD + r",\qquad \det(2A)", "4*({a}*{d}-{b}*{c})", "det(kA) = k^n det A with n = 2.", "(2*" + ABCD_M + ").det()", **V4),
  Q(r"A\in M_3(\mathbb{R}),\ \det A={a},\qquad \det({k}A)", "{k}^3*{a}", "det(kA) = k^3 det A for 3 x 3 matrices.", "k**3*a", a=(1, 9), k=(2, 5)),
  Q(r"xI_2+y" + pm((0, 1), (1, 0)) + "=" + pm(("{a}", "{b}"), ("{b}", "{a}")) + r",\qquad x+y", "{a}+{b}", "x = a and y = b.", "a+b", a=(1, 20), b=(1, 20)),
  Q(r"\mathrm{tr}\,A={a},\qquad \mathrm{tr}({k}A-A)", "({k}-1)*{a}", "tr(kA - A) = (k - 1) tr A.", "(k-1)*a", a=(1, 20), k=(2, 9)),
)

F("algebra_basicsmatrices-f6", REQ,
  Q(pm((1, 2), (3, 4)) + r"\cdot" + ABCD + r",\qquad \text{the entry }(1,1)", "{a}+2*{c}", "Row 1 times column 1.", "(" + M((1, 2), (3, 4)) + "*" + ABCD_M + ")[0,0]", **V4),
  Q(pm((1, 2), (3, 4)) + r"\cdot" + ABCD + r",\qquad \text{the entry }(2,2)", "3*{b}+4*{d}", "Row 2 times column 2.", "(" + M((1, 2), (3, 4)) + "*" + ABCD_M + ")[1,1]", **V4),
  Q(pm(("{a}", 0), (0, "{b}")) + r"\cdot" + pm(("{c}", 0), (0, "{d}")) + r",\qquad \text{the trace}", "{a}*{c}+{b}*{d}", "Diagonal matrices multiply entry by entry.", "(" + M(("a", 0), (0, "b")) + "*" + M(("c", 0), (0, "d")) + ").trace()", **V4),
  Q(pm((1, 1), (0, 1)) + r"\cdot" + ABCD + r",\qquad \text{the entry }(1,2)", "{b}+{d}", "Row (1, 1) times column (b, d).", "(" + M((1, 1), (0, 1)) + "*" + ABCD_M + ")[0,1]", **V4),
  Q(r"A=" + pm((1, 2), (3, 4)) + r",\ B=" + ABCD + r",\qquad \mathrm{tr}(AB-BA)", "0", "tr(AB) = tr(BA).", "(" + M((1, 2), (3, 4)) + "*" + ABCD_M + "-" + ABCD_M + "*" + M((1, 2), (3, 4)) + ").trace()", **V4),
  Q(pm(("{a}", "{b}")) + r"\cdot" + pm(("{c}",), ("{d}",)), "{a}*{c}+{b}*{d}", "A 1 x 2 matrix times a 2 x 1 matrix is a number.", "(" + M(("a", "b")) + "*" + M(("c",), ("d",)) + ")[0,0]", **V4),
  Q(r"A=" + pm((1, 1), (0, 1)) + r",\ B=" + pm(("x", "y"), (0, "{a}")) + r",\ AB=BA,\qquad x", "{a}", "Compare the entries (1,2): y + a = x + y.", "a", a=(1, 20)),
  Q(r"A=" + ABCD + r",\qquad \mathrm{tr}\,A^2", "{a}^2+2*{b}*{c}+{d}^2", "Compute the diagonal entries of A^2.", "(" + ABCD_M + "**2).trace()", **V4),
  Q(r"A=" + pm(("{a}", 1), (1, "{a}")) + r",\qquad \text{the entry }(1,2)\text{ of }A^2", "2*{a}", "Row (a, 1) times column (1, a).", "(" + M(("a", 1), (1, "a")) + "**2)[0,1]", a=(1, 20)),
)

F("algebra_basicsmatrices-f7", REQ,
  Q(r"A=" + pm(("{a}", 0), (0, "{b}")) + r",\qquad \text{the entry }(1,1)\text{ of }A^2", "{a}^2", "Powers of diagonal matrices act on the diagonal.", "(" + M(("a", 0), (0, "b")) + "**2)[0,0]", a=(1, 20), b=(1, 20)),
  Q(r"A=" + pm((1, 1), (0, 1)) + r",\qquad \text{the entry }(1,2)\text{ of }A^2", "2", "A^2 = (1, 2; 0, 1).", "(" + M((1, 1), (0, 1)) + "**2)[0,1]"),
  Q(r"A=" + pm((0, 1), (1, 0)) + r",\qquad \mathrm{tr}\,A^2", "2", "A^2 = I_2.", "(" + M((0, 1), (1, 0)) + "**2).trace()"),
  Q(r"A=" + pm((1, "{a}"), (0, 1)) + r",\qquad \text{the entry }(1,2)\text{ of }A^3", "3*{a}", "A^n = (1, na; 0, 1).", "(" + M((1, "a"), (0, 1)) + "**3)[0,1]", a=(1, 20)),
  Q(r"A=" + pm(("{a}", 0), (0, "{b}")) + r",\qquad \mathrm{tr}\,A^3", "{a}^3+{b}^3", "Cube the diagonal entries.", "(" + M(("a", 0), (0, "b")) + "**3).trace()", a=(1, 9), b=(1, 9)),
  Q(r"A=" + pm((0, 1), (0, 0)) + r",\qquad A^2:\ \text{the sum of all entries}", "0", "A^2 = O_2.", "sum(" + M((0, 1), (0, 0)) + "**2)"),
  Q(r"A=" + pm((1, 1), (1, 1)) + r",\qquad \text{the entry }(1,1)\text{ of }A^{{k}}", "2^({k}-1)", "A^2 = 2A, so A^k = 2^{k-1} A.", "(" + M((1, 1), (1, 1)) + "**k)[0,0]", k=(1, 12)),
  Q(r"A=" + pm((0, -1), (1, 0)) + r",\qquad \mathrm{tr}\,A^{{4*k}}", "2", "A^4 = I_2.", "(" + M((0, -1), (1, 0)) + "**(4*k)).trace()", k=(1, 10)),
  Q(r"A=" + pm((1, 0), ("{a}", 1)) + r",\qquad \text{the entry }(2,1)\text{ of }A^{{k}}", "{k}*{a}", "A^n = (1, 0; na, 1).", "(" + M((1, 0), ("a", 1)) + "**k)[1,0]", a=(1, 9), k=(2, 20)),
)

F("algebra_basicsmatrices-f8", "Find the formula for A^n by induction, then calculate the requested value." + NUM,
  Q(r"A=" + pm((1, "{a}"), (0, 1)) + r",\qquad \text{the entry }(1,2)\text{ of }A^{{k}}", "{k}*{a}", "A^n = (1, na; 0, 1).", "(" + M((1, "a"), (0, 1)) + "**k)[0,1]", req=None, a=(1, 9), k=(2, 20)),
  Q(r"A=" + pm(("{a}", 0), (0, 1)) + r",\qquad \text{the entry }(1,1)\text{ of }A^{{k}}", "{a}^{k}", "A^n = (a^n, 0; 0, 1).", "(" + M(("a", 0), (0, 1)) + "**k)[0,0]", req=None, a=(2, 5), k=(2, 6)),
  Q(r"A=" + pm((1, 1), (0, 1)) + r",\qquad A^{{k}}:\ \text{the sum of all entries}", "{k}+2", "A^n = (1, n; 0, 1).", "sum(" + M((1, 1), (0, 1)) + "**k)", req=None, k=(2, 30)),
  Q(r"A=" + pm((2, 1), (0, 2)) + r",\qquad \text{the entry }(1,2)\text{ of }A^{{k}}", "{k}*2^({k}-1)", "A^n = (2^n, n 2^{n-1}; 0, 2^n).", "(" + M((2, 1), (0, 2)) + "**k)[0,1]", req=None, k=(2, 10)),
  Q(r"A=" + pm((1, 1), (1, 1)) + r",\qquad \text{the entry }(2,2)\text{ of }A^{{k}}", "2^({k}-1)", "A^n = 2^{n-1} A.", "(" + M((1, 1), (1, 1)) + "**k)[1,1]", req=None, k=(2, 12)),
  Q(r"A=" + pm((1, 0), (1, 1)) + r",\qquad A^{{k}}:\ \text{the sum of all entries}", "{k}+2", "A^n = (1, 0; n, 1).", "sum(" + M((1, 0), (1, 1)) + "**k)", req=None, k=(2, 30)),
  Q(r"A=" + pm(("{a}", "{a}"), ("{a}", "{a}")) + r",\qquad \text{the entry }(1,1)\text{ of }A^{{k}}", "(2*{a})^({k}-1)*{a}", "A^2 = 2aA, so A^n = (2a)^{n-1} A.", "(" + M(("a", "a"), ("a", "a")) + "**k)[0,0]", req=None, a=(1, 3), k=(2, 6)),
  Q(r"A=" + pm((1, 1, 1), (0, 1, 1), (0, 0, 1)) + r",\qquad \text{the entry }(1,3)\text{ of }A^{{k}}", "{k}*({k}+1)/2", "Compute A^2, A^3 and spot the pattern n(n + 1)/2.", "(" + M((1, 1, 1), (0, 1, 1), (0, 0, 1)) + "**k)[0,2]", req=None, k=(2, 20)),
  Q(r"A=" + pm((2, 0), (0, 3)) + r",\qquad \mathrm{tr}\,A^{{k}}", "2^{k}+3^{k}", "A^n = (2^n, 0; 0, 3^n).", "(" + M((2, 0), (0, 3)) + "**k).trace()", req=None, k=(2, 8)),
)

F("algebra_basicsmatrices-f9", "Write A = I + B (or A = bI + B) with B nilpotent and use Newton's binomial." + NUM,
  Q(r"B=" + pm((0, "{a}"), (0, 0)) + r",\qquad B^2:\ \text{the sum of all entries}", "0", "B^2 = O_2.", "sum(" + M((0, "a"), (0, 0)) + "**2)", req=None, a=(1, 20)),
  Q(r"B=" + pm((0, "{a}"), (0, 0)) + r",\qquad \text{the entry }(1,2)\text{ of }(I_2+B)^2", "2*{a}", "(I + B)^2 = I + 2B because B^2 = O.", "((eye(2)+" + M((0, "a"), (0, 0)) + ")**2)[0,1]", req=None, a=(1, 20)),
  Q(r"B=" + pm((0, 1), (0, 0)) + r",\qquad \text{the entry }(1,2)\text{ of }(I_2+B)^{{k}}", "{k}", "(I + B)^n = I + nB.", "((eye(2)+" + M((0, 1), (0, 0)) + ")**k)[0,1]", req=None, k=(2, 30)),
  Q(r"A=" + pm(("{b}", "{a}"), (0, "{b}")) + r",\qquad \text{the entry }(1,2)\text{ of }A^{{k}}", "{k}*{b}^({k}-1)*{a}", "A = bI + B with B^2 = O: A^n = b^n I + n b^{n-1} B.", "(" + M(("b", "a"), (0, "b")) + "**k)[0,1]", req=None, a=(1, 5), b=(1, 3), k=(2, 5)),
  Q(r"A=" + pm((1, "{a}", 0), (0, 1, "{a}"), (0, 0, 1)) + r",\qquad \text{the entry }(1,3)\text{ of }A^2", "{a}^2", "A = I + B, A^2 = I + 2B + B^2.", "(" + M((1, "a", 0), (0, 1, "a"), (0, 0, 1)) + "**2)[0,2]", req=None, a=(1, 20)),
  Q(r"A=" + pm((1, 1, 0), (0, 1, 1), (0, 0, 1)) + r",\qquad \text{the entry }(1,3)\text{ of }A^{{k}}", "{k}*({k}-1)/2", "A^n = I + nB + C(n,2) B^2.", "(" + M((1, 1, 0), (0, 1, 1), (0, 0, 1)) + "**k)[0,2]", req=None, k=(2, 20)),
  Q(r"A=" + pm((2, 1), (0, 2)) + r",\qquad \mathrm{tr}\,A^{{k}}", "2^({k}+1)", "A^n = 2^n I + n 2^{n-1} B, and tr B = 0.", "(" + M((2, 1), (0, 2)) + "**k).trace()", req=None, k=(2, 10)),
  Q(r"A=" + pm((1, 1, 1), (0, 1, 1), (0, 0, 1)) + r",\qquad \text{the entry }(1,2)\text{ of }A^{{k}}", "{k}", "A = I + B; only the term nB contributes to the entry (1,2).", "(" + M((1, 1, 1), (0, 1, 1), (0, 0, 1)) + "**k)[0,1]", req=None, k=(2, 20)),
  Q(r"A=" + pm((1, "{a}"), (0, 1)) + r",\qquad \text{the entry }(1,2)\text{ of }A+A^2+\dots+A^{{k}}", "{a}*{k}*({k}+1)/2", "A^j = I + jB.", "sum((" + M((1, "a"), (0, 1)) + "**j for j in range(1,k+1)), zeros(2))[0,1]", req=None, a=(1, 9), k=(2, 15)),
)

F("algebra_basicsmatrices-f10", REQ,
  Q(r"A=" + ABCD + r",\qquad (A^t)_{12}", "{c}", "(A^t)_{ij} = a_{ji}.", ABCD_M + ".T[0,1]", **V4),
  Q(r"A=" + ABCD + r",\qquad \mathrm{tr}(A+A^t)", "2*({a}+{d})", "A and A^t have the same diagonal.", "(" + ABCD_M + "+" + ABCD_M + ".T).trace()", **V4),
  Q(r"A=" + pm((1, 2), (3, 4), (5, 6)) + r",\qquad (A^t)_{23}", "6", "(A^t)_{23} = a_{32}.", M((1, 2), (3, 4), (5, 6)) + ".T[1,2]"),
  Q(r"A=" + pm((1, "{a}"), (0, 1)) + r",\ B=" + pm((1, 0), ("{b}", 1)) + r",\qquad \text{the entry }(1,2)\text{ of }(AB)^t", "{b}", "(AB)^t = B^t A^t; or transpose AB = (1 + ab, a; b, 1).", "(" + M((1, "a"), (0, 1)) + "*" + M((1, 0), ("b", 1)) + ").T[0,1]", a=(1, 20), b=(1, 20)),
  Q(r"A=" + pm((1, "{a}"), ("{b}", 2)) + r",\qquad \text{the entry }(1,2)\text{ of }A-A^t", "{a}-{b}", "a_{12} - a_{21}.", "(" + M((1, "a"), ("b", 2)) + "-" + M((1, "a"), ("b", 2)) + ".T)[0,1]", a=(1, 20), b=(1, 20)),
  Q(r"A=" + ABCD + r",\qquad \det(A^t)", "{a}*{d}-{b}*{c}", "det(A^t) = det A.", ABCD_M + ".T.det()", **V4),
  Q(r"A=" + pm((1, "m"), ("{a}", 2)) + r",\ A^t=A,\qquad m", "{a}", "A symmetric means a_{12} = a_{21}.", "a", a=(1, 20)),
  Q(r"A=" + ABCD + r",\qquad \mathrm{tr}(A\cdot A^t)", "{a}^2+{b}^2+{c}^2+{d}^2", "tr(A A^t) is the sum of the squares of all entries.", "(" + ABCD_M + "*" + ABCD_M + ".T).trace()", **V4),
  Q(r"A=" + pm((0, "m"), ("{a}", 0)) + r",\ A^t=-A,\qquad m", "-{a}", "Antisymmetric: a_{12} = -a_{21}.", "-a", a=(1, 20)),
)

# ---------------------------------------------------------------- determinants
F("algebra_determinants-f1", "Calculate the determinant (Sarrus's rule)." + NUM,
  Q(vm((1, 0, 0), (0, "{a}", 0), (0, 0, "{b}")), "{a}*{b}", "Only the main diagonal product is nonzero.", M((1, 0, 0), (0, "a", 0), (0, 0, "b")) + ".det()", req=None, a=(1, 20), b=(1, 20)),
  Q(vm((1, 2, 3), (0, 1, 4), (0, 0, "{a}")), "{a}", "Triangular: the product of the diagonal.", M((1, 2, 3), (0, 1, 4), (0, 0, "a")) + ".det()", req=None, a=(1, 20)),
  Q(vm(("{a}", 0, 0), (1, "{b}", 0), (2, 3, "{c}")), "{a}*{b}*{c}", "Lower triangular matrix.", M(("a", 0, 0), (1, "b", 0), (2, 3, "c")) + ".det()", req=None, a=(1, 9), b=(1, 9), c=(1, 9)),
  Q(vm((1, 1, 1), (1, 2, 3), (1, 3, "{a}")), "{a}-5", "Apply Sarrus: 2a + 3 + 3 - 2 - 9 - a.", M((1, 1, 1), (1, 2, 3), (1, 3, "a")) + ".det()", req=None, a=(1, 20)),
  Q(vm((2, 1, 0), (1, 2, 1), (0, 1, 2)), "4", "8 - 2 - 2.", M((2, 1, 0), (1, 2, 1), (0, 1, 2)) + ".det()", req=None),
  Q(vm(("{a}", 1, 1), (1, "{a}", 1), (1, 1, "{a}")), "({a}-1)^2*({a}+2)", "a^3 + 2 - 3a.", M(("a", 1, 1), (1, "a", 1), (1, 1, "a")) + ".det()", req=None, a=(1, 9)),
  Q(vm(("m", 1, 1), (1, "m", 1), (1, 1, "m")) + r"=0,\ m\neq 1,\qquad m", "-2", "The determinant is (m - 1)^2 (m + 2).", "[r for r in solve(" + M(("t", 1, 1), (1, "t", 1), (1, 1, "t")) + ".det(),t) if r!=1][0]", req="Find the requested value." + NUM),
  Q(vm((1, 2, 3), (4, 5, 6), (7, 8, "{a}")), "27-3*{a}", "Sarrus: 5a + 84 + 96 - 105 - 48 - 8a.", M((1, 2, 3), (4, 5, 6), (7, 8, "a")) + ".det()", req=None, a=(1, 20)),
  Q(vm((0, 1, 2), (1, 0, 1), (2, 1, 0)), "4", "0 + 2 + 2 - 0 - 0 - 0.", M((0, 1, 2), (1, 0, 1), (2, 1, 0)) + ".det()", req=None),
)

F("algebra_determinants-f2", "Calculate the requested value (expand along a row or a column)." + NUM,
  Q(vm(("{a}", "{b}"), ("{c}", "{d}")), "{a}*{d}-{b}*{c}", "ad - bc.", ABCD_M + ".det()", req=None, **V4),
  Q(vm(("{a}", 0, 0), ("{b}", 2, 1), ("{c}", 1, 1)), "{a}", "Expand along the first row: a(2 - 1).", M(("a", 0, 0), ("b", 2, 1), ("c", 1, 1)) + ".det()", req=None, a=(1, 20), b=(1, 20), c=(1, 20)),
  Q(r"A=" + pm((1, 2, 3), (4, 5, 6), (7, 8, 9)) + r",\qquad \text{the cofactor }A_{11}", "-3", "(+1) * (5*9 - 6*8).", M((1, 2, 3), (4, 5, 6), (7, 8, 9)) + ".cofactor(0,0)", req=None),
  Q(vm((1, 0, 2), (0, "{a}", 0), (3, 0, 4)), "-2*{a}", "Expand along row 2: a(4 - 6).", M((1, 0, 2), (0, "a", 0), (3, 0, 4)) + ".det()", req=None, a=(1, 20)),
  Q(r"A=" + pm((1, 2, 3), (4, 5, 6), (7, 8, "{a}")) + r",\qquad \text{the cofactor }A_{12}", "42-4*{a}", "(-1)^{1+2} (4a - 42).", M((1, 2, 3), (4, 5, 6), (7, 8, "a")) + ".cofactor(0,1)", req=None, a=(1, 20)),
  Q(vm((0, "{a}", 0), ("{b}", 0, 0), (0, 0, "{c}")), "-{a}*{b}*{c}", "Expand along column 3, then a 2 x 2 determinant.", M((0, "a", 0), ("b", 0, 0), (0, 0, "c")) + ".det()", req=None, a=(1, 9), b=(1, 9), c=(1, 9)),
  Q(vm((1, 0, 0, 0), ("{a}", 2, 0, 0), ("{b}", "{c}", 3, 0), (1, 1, 1, "{d}")), "6*{d}", "Triangular 4 x 4 determinant.", M((1, 0, 0, 0), ("a", 2, 0, 0), ("b", "c", 3, 0), (1, 1, 1, "d")) + ".det()", req=None, **V4),
  Q(vm(("{a}", 1, 0), (1, "{a}", 1), (0, 1, "{a}")), "{a}^3-2*{a}", "Expand along the first row.", M(("a", 1, 0), (1, "a", 1), (0, 1, "a")) + ".det()", req=None, a=(1, 9)),
  Q(vm((1, 1, 1, 1), (1, 2, 1, 1), (1, 1, 3, 1), (1, 1, 1, "{a+1}")), "2*{a}", "Subtract row 1 from the others: a triangular matrix with diagonal 1, 1, 2, a.", M((1, 1, 1, 1), (1, 2, 1, 1), (1, 1, 3, 1), (1, 1, 1, "a+1")) + ".det()", req=None, a=(1, 20)),
)

F("algebra_determinants-f3", REQ,
  Q(vm(("{a}", "{a}", "{a}"), (1, 2, 3), ("{a}", "{a}", "{a}")), "0", "Two equal rows.", M(("a", "a", "a"), (1, 2, 3), ("a", "a", "a")) + ".det()", a=(1, 20)),
  Q(vm(("{a}", "{b}"), ("{a}", "{b}")), "0", "Two equal rows.", M(("a", "b"), ("a", "b")) + ".det()", a=(1, 20), b=(1, 20)),
  Q(vm((1, 2, 3), ("{a}", "{b}", "{c}"), (1, 2, 3)), "0", "Rows 1 and 3 are equal.", M((1, 2, 3), ("a", "b", "c"), (1, 2, 3)) + ".det()", a=(1, 9), b=(1, 9), c=(1, 9)),
  Q(vm((1, 2, 3), (2, 4, 6), ("{a}", "{b}", "{c}")), "0", "Row 2 = 2 * row 1.", M((1, 2, 3), (2, 4, 6), ("a", "b", "c")) + ".det()", a=(1, 9), b=(1, 9), c=(1, 9)),
  Q(vm((1, "m", 3), (1, "{a}", 3), (4, 5, 6)) + r"=0,\qquad m", "{a}", "The determinant equals 6(m - a).", "solve(" + M((1, "t", 3), (1, "a", 3), (4, 5, 6)) + ".det(),t)[0]", a=(1, 20)),
  Q(vm(("{a}", "{a+1}", "{a+2}"), ("{b}", "{b+1}", "{b+2}"), (1, 1, 1)), "0", "Row 1 - row 2 is a multiple of row 3.", M(("a", "a+1", "a+2"), ("b", "b+1", "b+2"), (1, 1, 1)) + ".det()", a=(1, 20), b=(1, 20)),
  Q(vm((1, "m", "m^2"), (1, 1, 1), (1, "{a}", "{a*a}")) + r"=0,\qquad \text{the sum of the values of }m", "{a}+1", "The determinant vanishes when row 1 equals row 2 or row 3: m = 1 or m = a.", "sum(solve(" + M((1, "t", "t**2"), (1, 1, 1), (1, "a", "a*a")) + ".det(),t))", a=(2, 20)),
  Q(vm((r"\sin^2 x", r"\cos^2 x", 1), (r"\sin^2 y", r"\cos^2 y", 1), (1, 1, 2)), "0", "Column 1 + column 2 = column 3.", M(("sin(x)**2", "cos(x)**2", 1), ("sin(t)**2", "cos(t)**2", 1), (1, 1, 2)) + ".det().simplify()"),
  Q(vm(("{a}", "{b}", "{a+b}"), ("{c}", "{d}", "{c+d}"), (1, 2, 3)), "0", "Column 3 = column 1 + column 2.", M(("a", "b", "a+b"), ("c", "d", "c+d"), (1, 2, 3)) + ".det()", **V4),
)

F("algebra_determinants-f4", REQ,
  Q(vm((0, 0, 0), ("{a}", "{b}", "{c}"), (1, 2, 3)), "0", "A zero row.", M((0, 0, 0), ("a", "b", "c"), (1, 2, 3)) + ".det()", a=(1, 9), b=(1, 9), c=(1, 9)),
  Q(vm(("{a}", 0), ("{b}", 0)), "0", "A zero column.", M(("a", 0), ("b", 0)) + ".det()", a=(1, 20), b=(1, 20)),
  Q(vm((0, 0, 0, 0), (1, 2, 3, 4), ("{a}", 1, 1, 1), (2, "{b}", 5, 7)), "0", "A zero row gives determinant 0 in any size.", M((0, 0, 0, 0), (1, 2, 3, 4), ("a", 1, 1, 1), (2, "b", 5, 7)) + ".det()", a=(1, 20), b=(1, 20)),
  Q(vm((1, 2, 3), (4, 5, 6), (r"m-{a}", 0, 0)) + r"=0,\qquad m", "{a}", "Expanding along row 3 gives -3(m - a).", "solve(" + M((1, 2, 3), (4, 5, 6), ("t-a", 0, 0)) + ".det(),t)[0]", a=(1, 20)),
  Q(vm((1, 2, 3), (2, 4, 6), (1, 1, "{a}")), "0", "R_2 - 2R_1 is a zero row.", M((1, 2, 3), (2, 4, 6), (1, 1, "a")) + ".det()", a=(1, 20)),
  Q(vm(("{a}", "{b}"), ("{2*a}", "{2*b}")), "0", "R_2 - 2R_1 is a zero row.", M(("a", "b"), ("2*a", "2*b")) + ".det()", a=(1, 20), b=(1, 20)),
  Q(vm(("m-1", "m-1", "m-1"), (1, 2, 3), (0, 1, "{a}")) + r"=0,\qquad m", "1", "The determinant is (m - 1)(a - 2).", "solve(" + M(("t-1", "t-1", "t-1"), (1, 2, 3), (0, 1, "a")) + ".det(),t)[0]", a=(3, 20)),
  Q(vm((1, 1, 1), (1, 2, 3), (2, 3, 4)), "0", "R_3 - R_1 - R_2 is a zero row.", M((1, 1, 1), (1, 2, 3), (2, 3, 4)) + ".det()"),
  Q(vm(("{a}", "{b}", "{c}"), ("{b}", "{c}", "{a}"), ("{a+b}", "{b+c}", "{c+a}")), "0", "R_3 - R_1 - R_2 is a zero row.", M(("a", "b", "c"), ("b", "c", "a"), ("a+b", "b+c", "c+a")) + ".det()", a=(1, 9), b=(1, 9), c=(1, 9)),
)

F("algebra_determinants-f5", REQ,
  Q(vm(("{k*a}", "{k*b}"), ("{c}", "{d}")), "{k}*({a}*{d}-{b}*{c})", "Factor k out of row 1.", M(("k*a", "k*b"), ("c", "d")) + ".det()", a=(1, 9), b=(1, 9), c=(1, 9), d=(1, 9), k=(2, 5)),
  Q(vm((2, 4), (6, "{2*a}")), "4*({a}-6)", "Factor 2 out of each row.", M((2, 4), (6, "2*a")) + ".det()", a=(1, 20)),
  Q(vm(("{k}", "{k}"), ("{k}", "{2*k}")), "{k}^2", "Factor k out of each row: k^2 (2 - 1).", M(("k", "k"), ("k", "2*k")) + ".det()", k=(1, 20)),
  Q(r"A\in M_2(\mathbb{R}),\ \det A={a},\qquad \det({k}A)", "{k}^2*{a}", "det(kA) = k^2 det A.", "k**2*a", a=(1, 20), k=(2, 9)),
  Q(vm(("{2*a}", 2), ("{3*b}", 3)), "6*{a}-6*{b}", "Factor 2 from column 2... or compute 6a - 6b directly.", M(("2*a", 2), ("3*b", 3)) + ".det()", a=(1, 20), b=(1, 20)),
  Q(r"A\in M_3(\mathbb{R}),\ \det A={a},\qquad \det(-A)", "-{a}", "det(-A) = (-1)^3 det A.", "(-1)**3*a", a=(1, 20)),
  Q(vm(("{a}", "{a}", "{a}"), ("{b}", "{2*b}", "{3*b}"), (1, 4, 9)), "2*{a}*{b}", "Factor a from row 1 and b from row 2.", M(("a", "a", "a"), ("b", "2*b", "3*b"), (1, 4, 9)) + ".det()", a=(1, 9), b=(1, 9)),
  Q(r"A\in M_3(\mathbb{R}),\ \det A={a},\qquad \det(2A)", "8*{a}", "2^3 det A.", "8*a", a=(1, 20)),
  Q(r"A\in M_2(\mathbb{R}),\ \det A={a},\qquad \det(3A^t)", "9*{a}", "3^2 det A^t = 9 det A.", "9*a", a=(1, 20)),
)

F("algebra_determinants-f6", REQ,
  Q(vm(("{a}+1", "{b}+1"), (1, 1)), "{a}-{b}", "Split row 1: det(a, b; 1, 1) + det(1, 1; 1, 1).", M(("a+1", "b+1"), (1, 1)) + ".det()", a=(1, 20), b=(1, 20)),
  Q(vm((1, 2), (3, 4)) + "+" + vm((1, 2), ("{a}", "{b}")), "{b}-2*{a}-2", "Same first row: add the second rows.", M((1, 2), ("3+a", "4+b")) + ".det()", a=(1, 20), b=(1, 20)),
  Q(vm(("{a}", 1), ("{c}", 1)) + "+" + vm(("{b}", 1), ("{d}", 1)), "{a}+{b}-{c}-{d}", "Same second column: add the first columns.", M(("a+b", 1), ("c+d", 1)) + ".det()", **V4),
  Q(vm(("{a}+{b}", "{c}+{d}"), (1, 2)), "2*({a}+{b})-({c}+{d})", "Compute directly or split row 1.", M(("a+b", "c+d"), (1, 2)) + ".det()", **V4),
  Q(vm(("1+{a}", 1, 1), ("1+{b}", 2, 1), ("1+{c}", 3, 1)), "-{a}+2*{b}-{c}", "Split column 1; the first part has two equal columns.", M(("1+a", 1, 1), ("1+b", 2, 1), ("1+c", 3, 1)) + ".det()", a=(1, 9), b=(1, 9), c=(1, 9)),
  Q(vm(("x+{a}", "{b}"), ("x+{c}", "{d}")) + r",\qquad \text{the coefficient of }x", "{d}-{b}", "Split column 1: x(d - b) + (ad - bc).", "expand(" + M(("x+a", "b"), ("x+c", "d")) + ".det()).coeff(x)", **V4),
  Q(r"A=" + pm(("{a}", 0), (0, "{a}")) + r",\ B=" + pm(("{b}", 0), (0, "{b}")) + r",\qquad \det(A+B)-\det A-\det B", "2*{a}*{b}", "The determinant is not additive: (a + b)^2 - a^2 - b^2.", "(" + M(("a", 0), (0, "a")) + "+" + M(("b", 0), (0, "b")) + ").det()-a*a-b*b", a=(1, 20), b=(1, 20)),
  Q(vm((r"\sin^2 x", 1), (r"\cos^2 x", 1)) + "+" + vm((r"\cos^2 x", 1), (r"\sin^2 x", 1)), "0", "Add the first columns: (1, 1) and (1, 1).", "simplify(" + M(("sin(x)**2+cos(x)**2", 1), ("cos(x)**2+sin(x)**2", 1)) + ".det())"),
  Q(vm(("{a}", "{b}", 1), ("{c}", "{d}", 1), (1, 1, 1)) + "+" + vm(("{a}", "{b}", 1), ("{c}", "{d}", 1), (2, 3, 4)), "5*({a}*{d}-{b}*{c})-4*({a}-{c})+3*({b}-{d})", "Add the third rows: (3, 4, 5), then expand along row 3.", M(("a", "b", 1), ("c", "d", 1), (3, 4, 5)) + ".det()", **V4),
)

F("algebra_determinants-f7", REQ,
  Q(r"A=" + ABCD + r",\qquad \det(A^t)", "{a}*{d}-{b}*{c}", "det(A^t) = det A.", ABCD_M + ".T.det()", **V4),
  Q(r"\det A={a},\qquad \det(A^t)", "{a}", "Transposing does not change the determinant.", "a", a=(1, 20)),
  Q(r"A=" + pm((1, 2, 3), (0, 1, 4), (0, 0, "{a}")) + r",\qquad \det(A^t)", "{a}", "A^t is lower triangular with the same diagonal.", M((1, 2, 3), (0, 1, 4), (0, 0, "a")) + ".T.det()", a=(1, 20)),
  Q(r"\det A={a},\qquad \det(A\cdot A^t)", "{a}^2", "det A * det A^t.", "a*a", a=(1, 20)),
  Q(r"A=" + ABCD + r",\qquad \det(A^tA)", "({a}*{d}-{b}*{c})^2", "det(A^t) det A = (det A)^2.", "(" + ABCD_M + ".T*" + ABCD_M + ").det()", **V4),
  Q(r"A=" + pm((1, "{a}"), ("{b}", 1)) + r",\qquad \det(A+A^t)", "4-({a}+{b})^2", "A + A^t = (2, a + b; a + b, 2).", "(" + M((1, "a"), ("b", 1)) + "+" + M((1, "a"), ("b", 1)) + ".T).det()", a=(1, 9), b=(1, 9)),
  Q(r"A=" + pm((1, "{a}", "{b}"), ("{c}", 2, "{d}"), (3, "{a}", 4)) + r",\qquad \det(A-A^t)", "0", "A - A^t is antisymmetric of odd order: det = -det.", "(" + M((1, "a", "b"), ("c", 2, "d"), (3, "a", 4)) + "-" + M((1, "a", "b"), ("c", 2, "d"), (3, "a", 4)) + ".T).det()", **V4),
  Q(r"\det A={a},\qquad \det(A^t)\cdot\det(A^{-1})", "1", "det A^t = det A and det A^{-1} = 1/det A.", "a*Rational(1,a)", a=(1, 20)),
  Q(r"A=" + pm((1, 2, 3), (4, 5, 6)) + r",\qquad \det(A\cdot A^t)", "54", "A A^t = (14, 32; 32, 77).", "(" + M((1, 2, 3), (4, 5, 6)) + "*" + M((1, 2, 3), (4, 5, 6)) + ".T).det()"),
)

F("algebra_determinants-f8", REQ,
  Q(r"\det A={a},\ \det B={b},\qquad \det(AB)", "{a}*{b}", "det(AB) = det A det B.", "a*b", a=(1, 20), b=(1, 20)),
  Q(r"\det A={a},\qquad \det(A^2)", "{a}^2", "det(A A).", "a*a", a=(1, 20)),
  Q(r"A=" + pm(("{a}", 0), (0, 1)) + r",\ B=" + pm((1, 0), (0, "{b}")) + r",\qquad \det(AB)", "{a}*{b}", "a * b.", "(" + M(("a", 0), (0, 1)) + "*" + M((1, 0), (0, "b")) + ").det()", a=(1, 20), b=(1, 20)),
  Q(r"A=" + pm((1, 2), (3, 4)) + r",\ B=" + pm(("{a}", 1), (1, 1)) + r",\qquad \det(AB)", "-2*({a}-1)", "det A = -2 and det B = a - 1.", "(" + M((1, 2), (3, 4)) + "*" + M(("a", 1), (1, 1)) + ").det()", a=(1, 20)),
  Q(r"\det B={b},\ A\text{ invertible},\qquad \det(ABA^{-1})", "{b}", "det A det B / det A.", "b", b=(1, 20)),
  Q(r"A,B\in M_2(\mathbb{R}),\ \det A={a},\ \det B={b},\qquad \det(2AB)", "4*{a}*{b}", "2^2 det A det B.", "4*a*b", a=(1, 20), b=(1, 20)),
  Q(r"AB=I_2,\ \det A={a},\qquad \det B", "1/{a}", "det A det B = det I_2 = 1.", "Rational(1,a)", a=(1, 20)),
  Q(r"\det A={a},\ \det B={b},\qquad \det(A^2B^3)", "{a}^2*{b}^3", "(det A)^2 (det B)^3.", "a**2*b**3", a=(1, 9), b=(1, 9)),
  Q(r"\det A={a},\ \det B={b},\qquad \det(A^{-1}B)", "{b}/{a}", "det B / det A.", "Rational(b,a)", a=(1, 20), b=(1, 20)),
)

F("algebra_determinants-f9", REQ,
  Q(r"\det A={a},\qquad \det(A^3)", "{a}^3", "(det A)^3.", "a**3", a=(1, 9)),
  Q(r"A=" + pm((1, 1), (0, "{a}")) + r",\qquad \det(A^{{k}})", "{a}^{k}", "det A = a.", "(" + M((1, 1), (0, "a")) + "**k).det()", a=(1, 5), k=(2, 6)),
  Q(r"\det A=-1,\qquad \det(A^{{2*k}})", "1", "(-1)^{2k} = 1.", "(-1)**(2*k)", k=(1, 20)),
  Q(r"A=" + pm((2, 1), (1, 1)) + r",\qquad \det(A^{{k}})", "1", "det A = 1.", "(" + M((2, 1), (1, 1)) + "**k).det()", k=(2, 20)),
  Q(r"A=" + pm(("{a}", 1), (1, 1)) + r",\qquad \det(A^2)", "({a}-1)^2", "det A = a - 1.", "(" + M(("a", 1), (1, 1)) + "**2).det()", a=(1, 20)),
  Q(r"A^2=A,\ A\text{ invertible},\qquad \det A", "1", "(det A)^2 = det A and det A is not 0.", "1"),
  Q(r"A\in M_3(\mathbb{R}),\ A^3=2I_3,\qquad \det A", "2", "(det A)^3 = det(2I_3) = 8.", "real_root(8,3)"),
  Q(r"A\in M_2(\mathbb{R}),\ A^2=-I_2,\qquad \det A", "1", "(det A)^2 = det(-I_2) = 1, and the real matrix A has no real eigenvalues, so det A > 0.", "1"),
  Q(r"\det(A^2)={a*a},\ \det A>0,\qquad \det A", "{a}", "(det A)^2 = a^2.", "a", a=(1, 20)),
)

F("algebra_determinants-f10", "Calculate the determinant (Vandermonde)." + NUM,
  Q(vm((1, 1, 1), (1, 2, 3), (1, 4, 9)), "2", "(3 - 2)(3 - 1)(2 - 1).", M((1, 1, 1), (1, 2, 3), (1, 4, 9)) + ".det()", req=None),
  Q(vm((1, 1, 1), ("{a}", "{b}", "{c}"), ("{a*a}", "{b*b}", "{c*c}")), "({c}-{b})*({c}-{a})*({b}-{a})", "Vandermonde: (c - b)(c - a)(b - a).", M((1, 1, 1), ("a", "b", "c"), ("a*a", "b*b", "c*c")) + ".det()", req=None, a=(1, 9), b=(1, 9), c=(1, 9)),
  Q(vm((1, 1), ("{a}", "{b}")), "{b}-{a}", "The 2 x 2 Vandermonde determinant.", M((1, 1), ("a", "b")) + ".det()", req=None, a=(1, 20), b=(1, 20)),
  Q(vm((1, 1, 1), (1, 2, "{a}"), (1, 4, "{a*a}")), "({a}-2)*({a}-1)", "(a - 2)(a - 1)(2 - 1).", M((1, 1, 1), (1, 2, "a"), (1, 4, "a*a")) + ".det()", req=None, a=(1, 20)),
  Q(vm((1, 1, 1), (1, 2, "m"), (1, 4, "m^2")) + r"=0,\qquad \text{the number of real values of }m", "2", "(m - 2)(m - 1) = 0.", "len(solve(" + M((1, 1, 1), (1, 2, "t"), (1, 4, "t**2")) + ".det(),t))", req="Find the requested value." + NUM),
  Q(vm((1, 1, 1), (2, 3, 5), (4, 9, 25)), "6", "(5 - 3)(5 - 2)(3 - 2).", M((1, 1, 1), (2, 3, 5), (4, 9, 25)) + ".det()", req=None),
  Q(vm((1, 1, 1), ("{a}", "{a+1}", "{a+2}"), ("{a*a}", "{(a+1)*(a+1)}", "{(a+2)*(a+2)}")), "2", "1 * 2 * 1.", M((1, 1, 1), ("a", "a+1", "a+2"), ("a*a", "(a+1)**2", "(a+2)**2")) + ".det()", req=None, a=(1, 20)),
  Q(vm((1, 1, 1, 1), (1, 2, 3, 4), (1, 4, 9, 16), (1, 8, 27, 64)), "12", "The product of all differences x_j - x_i with i < j.", M((1, 1, 1, 1), (1, 2, 3, 4), (1, 4, 9, 16), (1, 8, 27, 64)) + ".det()", req=None),
  Q(vm((1, 1, 1), (1, "{b}", "x"), (1, "{b*b}", "x^2")) + r"=0,\qquad \text{the sum of the solutions}", "{b}+1", "(x - b)(x - 1)(b - 1) = 0.", "sum(solve(" + M((1, 1, 1), (1, "b", "t"), (1, "b*b", "t**2")) + ".det(),t))", req="Solve the equation and enter the requested value." + NUM, b=(2, 20)),
)

F("algebra_determinants-f11", REQ,
  Q(vm((1, 2, 3), (1, 4, 9), (1, 8, 27)), "12", "abc(c - b)(c - a)(b - a) with a = 1, b = 2, c = 3.", M((1, 2, 3), (1, 4, 9), (1, 8, 27)) + ".det()"),
  Q(vm(("{a}", "{b}", "{c}"), ("{a*a}", "{b*b}", "{c*c}"), ("{a*a*a}", "{b*b*b}", "{c*c*c}")), "{a}*{b}*{c}*({c}-{b})*({c}-{a})*({b}-{a})", "Factor a, b, c out of the columns.", M(("a", "b", "c"), ("a*a", "b*b", "c*c"), ("a**3", "b**3", "c**3")) + ".det()", a=(1, 5), b=(1, 5), c=(1, 5)),
  Q(vm((1, 2, "{c}"), (1, 4, "{c*c}"), (1, 8, "{c*c*c}")), "2*{c}*({c}-2)*({c}-1)", "a = 1, b = 2.", M((1, 2, "c"), (1, 4, "c*c"), (1, 8, "c**3")) + ".det()", c=(1, 9)),
  Q(vm((2, 3, 4), (4, 9, 16), (8, 27, 64)), "48", "24 * (4 - 3)(4 - 2)(3 - 2).", M((2, 3, 4), (4, 9, 16), (8, 27, 64)) + ".det()"),
  Q(vm((1, "m", 2), (1, "m^2", 4), (1, "m^3", 8)) + r"=0,\qquad \text{the number of real values of }m", "3", "2m(2 - m)(m - 1) = 0.", "len(solve(" + M((1, "t", 2), (1, "t**2", 4), (1, "t**3", 8)) + ".det(),t))"),
  Q(vm(("{a}", "{2*a}"), ("{a*a}", "{4*a*a}")), "2*{a}^3", "ab(b - a) with b = 2a.", M(("a", "2*a"), ("a*a", "4*a*a")) + ".det()", a=(1, 9)),
  Q(vm((1, "m", 2), (1, "m^2", 4), (1, "m^3", 8)) + r"=0,\qquad \text{the sum of the values of }m", "3", "m = 0, 1 or 2.", "sum(solve(" + M((1, "t", 2), (1, "t**2", 4), (1, "t**3", 8)) + ".det(),t))"),
  Q(r"\frac{" + vm((1, 2, 3), (1, 4, 9), (1, 8, 27)) + "}{" + vm((1, 1, 1), (1, 2, 3), (1, 4, 9)) + "}", "6", "The ratio is abc = 1 * 2 * 3.", M((1, 2, 3), (1, 4, 9), (1, 8, 27)) + ".det()/" + M((1, 1, 1), (1, 2, 3), (1, 4, 9)) + ".det()"),
  Q(vm((1, -1, 2), (1, 1, 4), (1, -1, 8)), "12", "x = 1, y = -1, z = 2: xyz(z - y)(z - x)(y - x).", M((1, -1, 2), (1, 1, 4), (1, -1, 8)) + ".det()"),
)

F("algebra_determinants-f12", REQ,
  Q(vm((1, 1, 1), (1, 4, 9), (1, 2, 3)), "-2", "Swapping rows 2 and 3 changes the sign of the Vandermonde determinant 2.", M((1, 1, 1), (1, 4, 9), (1, 2, 3)) + ".det()"),
  Q(r"\det A={a},\ B\text{ is }A\text{ with two rows swapped},\qquad \det B", "-{a}", "A row swap changes the sign.", "-a", a=(1, 20)),
  Q(vm((1, 1, 1), ("{a*a}", "{b*b}", "{c*c}"), ("{a}", "{b}", "{c}")), "-({c}-{b})*({c}-{a})*({b}-{a})", "Swap rows 2 and 3 to get the Vandermonde determinant.", M((1, 1, 1), ("a*a", "b*b", "c*c"), ("a", "b", "c")) + ".det()", a=(1, 9), b=(1, 9), c=(1, 9)),
  Q(vm(("{a}", "{b}"), (1, 1)), "{a}-{b}", "It is the opposite of det(1, 1; a, b) = b - a.", M(("a", "b"), (1, 1)) + ".det()", a=(1, 20), b=(1, 20)),
  Q(vm((1, 1, 1), (1, 9, 25), (1, 3, 5)), "-16", "-(5 - 3)(5 - 1)(3 - 1).", M((1, 1, 1), (1, 9, 25), (1, 3, 5)) + ".det()"),
  Q(r"\det A={a},\ B\text{ has the rows of }A\text{ in the order }2,3,1,\qquad \det B", "{a}", "A cyclic permutation of three rows is two swaps.", "a", a=(1, 20)),
  Q(vm((1, 1, 1), ("x^2", 4, 9), ("x", 2, 3)) + r"=0,\qquad \text{the sum of the solutions}", "5", "The determinant is -(3 - 2)(3 - x)(2 - x).", "sum(solve(" + M((1, 1, 1), ("t**2", 4, 9), ("t", 2, 3)) + ".det(),t))"),
  Q(vm(("{a*a}", "{b*b}", "{c*c}"), ("{a}", "{b}", "{c}"), (1, 1, 1)), "-({c}-{b})*({c}-{a})*({b}-{a})", "Swap rows 1 and 3.", M(("a*a", "b*b", "c*c"), ("a", "b", "c"), (1, 1, 1)) + ".det()", a=(1, 9), b=(1, 9), c=(1, 9)),
  Q(vm(("{a}", "{b}", "{c}"), (1, 1, 1), ("{a*a}", "{b*b}", "{c*c}")), "-({c}-{b})*({c}-{a})*({b}-{a})", "Swap rows 1 and 2.", M(("a", "b", "c"), (1, 1, 1), ("a*a", "b*b", "c*c")) + ".det()", a=(1, 9), b=(1, 9), c=(1, 9)),
)

# ---------------------------------------------------------------- systems and rank
def sysx(*eqs):
    return r"\begin{cases} " + r" \\ ".join(eqs) + r" \end{cases}"


F("algebra_ecuationsmatrices-f1", "Solve the system and enter the requested value." + NUM,
  Q(sysx("x+y={a+b}", "x-y={a-b}") + r",\qquad x", "{a}", "Add the equations.", "solve([u+v-(a+b),u-v-(a-b)],[u,v])[u]", req=None, a=(1, 20), b=(1, 20)),
  Q(sysx("x+2y=1", "3x+4y=2") + r",\qquad \det A", "-2", "A is the matrix of the coefficients.", M((1, 2), (3, 4)) + ".det()", req=None),
  Q(sysx("2x+y={2*a+b}", "y={b}") + r",\qquad x", "{a}", "Substitute y.", "solve([2*u+v-(2*a+b),v-b],[u,v])[u]", req=None, a=(1, 20), b=(1, 20)),
  Q(sysx("x+y+z={a+b+c}", "y+z={b+c}", "z={c}") + r",\qquad x", "{a}", "Back substitution.", "solve([u+v+t-(a+b+c),v+t-(b+c),t-c],[u,v,t])[u]", req=None, a=(1, 9), b=(1, 9), c=(1, 9)),
  Q(sysx("x+y+z=1", "x+2y+3z=2", "x+4y+9z=3") + r",\qquad \det A", "2", "A Vandermonde determinant.", M((1, 1, 1), (1, 2, 3), (1, 4, 9)) + ".det()", req=None),
  Q(sysx("x+y={a+b}", "x+2y={a+2*b}") + r",\qquad y", "{b}", "Subtract the equations.", "solve([u+v-(a+b),u+2*v-(a+2*b)],[u,v])[v]", req=None, a=(1, 20), b=(1, 20)),
  Q(sysx("x+y+z={3*a}", "x-y=0", "y-z=0") + r",\qquad x", "{a}", "x = y = z.", "solve([u+v+t-3*a,u-v,v-t],[u,v,t])[u]", req=None, a=(1, 20)),
  Q(sysx("x+y+z={a+b+c}", "x+2y+3z={a+2*b+3*c}", "x+4y+9z={a+4*b+9*c}") + r",\qquad z", "{c}", "x = a, y = b, z = c clearly works and det A = 2 is not 0.", "solve([u+v+t-(a+b+c),u+2*v+3*t-(a+2*b+3*c),u+4*v+9*t-(a+4*b+9*c)],[u,v,t])[t]", req=None, a=(1, 9), b=(1, 9), c=(1, 9)),
  Q(sysx("x+y={2*a}", "y+z={2*b}", "z+x={2*c}") + r",\qquad x+y+z", "{a}+{b}+{c}", "Add all three equations.", "sum(solve([u+v-2*a,v+t-2*b,t+u-2*c],[u,v,t]).values())", req=None, a=(1, 9), b=(1, 9), c=(1, 9)),
)

F("algebra_ecuationsmatrices-f2", "The system has a unique solution (Cramer's rule). Calculate the requested value." + NUM,
  Q(sysx("x+y={a}", "x-y={b}") + r",\qquad x", "({a}+{b})/2", "x = Delta_x / Delta with Delta = -2.", "solve([u+v-a,u-v-b],[u,v])[u]", req=None, a=(1, 20), b=(1, 20)),
  Q(sysx("2x+3y=1", "x+2y=0") + r",\qquad \Delta", "1", "Delta = 2 * 2 - 3 * 1.", M((2, 3), (1, 2)) + ".det()", req=None),
  Q(sysx("x+y={a}", "x-y={b}") + r",\qquad \Delta_x", "-{a}-{b}", "Replace column 1 with the free terms.", M(("a", 1), ("b", -1)) + ".det()", req=None, a=(1, 20), b=(1, 20)),
  Q(sysx("mx+y=1", "x+y=2") + r",\ \text{the value of }m\text{ for which }\Delta=0", "1", "Delta = m - 1.", "solve(" + M(("t", 1), (1, 1)) + ".det(),t)[0]", req=None),
  Q(sysx("x+2y={a}", "3x+4y={b}") + r",\qquad x", "{b}-2*{a}", "Delta = -2 and Delta_x = 4a - 2b.", "solve([u+2*v-a,3*u+4*v-b],[u,v])[u]", req=None, a=(1, 20), b=(1, 20)),
  Q(sysx("x+y+z=6", "x+2y+3z=14", "x+4y+9z=36") + r",\qquad z", "3", "Cramer: Delta = 2, Delta_z = 6.", "solve([u+v+t-6,u+2*v+3*t-14,u+4*v+9*t-36],[u,v,t])[t]", req=None),
  Q(sysx("mx+y+z=1", "x+my+z=1", "x+y+mz=1") + r",\ m={a},\qquad x", "1/({a}+2)", "By symmetry x = y = z and (m + 2)x = 1.", "solve([a*u+v+t-1,u+a*v+t-1,u+v+a*t-1],[u,v,t])[u]", req=None, a=(2, 20)),
  Q(sysx("mx+y+z=1", "x+my+z=1", "x+y+mz=1") + r",\ \Delta=0:\ \text{the sum of the distinct values of }m", "-1", "Delta = (m - 1)^2 (m + 2).", "sum(set(solve(" + M(("t", 1, 1), (1, "t", 1), (1, 1, "t")) + ".det(),t)))", req=None),
  Q(sysx("x+y={2*a}", "y+z={2*b}", "z+x={2*c}") + r",\qquad x", "{a}-{b}+{c}", "Add the equations, then subtract y + z.", "solve([u+v-2*a,v+t-2*b,t+u-2*c],[u,v,t])[u]", req=None, a=(1, 9), b=(1, 9), c=(1, 9)),
)

F("algebra_ecuationsmatrices-f3", "Here det A = 0. Find the requested value." + NUM,
  Q(sysx("x+y=1", "2x+2y=2") + r",\qquad \Delta", "0", "The second equation is twice the first.", M((1, 1), (2, 2)) + ".det()", req=None),
  Q(sysx("mx+2y=1", "2x+y=3") + r",\ \Delta=0,\qquad m", "4", "Delta = m - 4.", "solve(" + M(("t", 2), (2, 1)) + ".det(),t)[0]", req=None),
  Q(sysx("x+my=1", "2x+{2*a}y=3") + r",\ \Delta=0,\qquad m", "{a}", "Delta = 2a - 2m.", "solve(" + M((1, "t"), (2, "2*a")) + ".det(),t)[0]", req=None, a=(1, 20)),
  Q(sysx("x+y=2", "2x+my=4") + r"\text{ has infinitely many solutions},\qquad m", "2", "The second equation must be twice the first.", "solve(" + M((1, 1), (2, "t")) + ".det(),t)[0]", req=None),
  Q(sysx("x+2y=3", "2x+4y=m") + r"\text{ is compatible},\qquad m", "6", "Delta = 0, so the free terms must be proportional too.", "solve(" + M((1, 3), (2, "t")) + ".det(),t)[0]", req=None),
  Q(sysx("x+y+z=1", "x+2y+3z=2", "2x+3y+4z=5") + r",\qquad \Delta", "0", "Row 3 = row 1 + row 2.", M((1, 1, 1), (1, 2, 3), (2, 3, 4)) + ".det()", req=None),
  Q(sysx("x+y+z=1", "x+2y+3z=2", "2x+3y+4z=m") + r"\text{ is compatible},\qquad m", "3", "Row 3 = row 1 + row 2 forces m = 1 + 2.", "solve(" + M((1, 1, 1), (1, 2, 2), (2, 3, "t")) + ".det(),t)[0]", req=None),
  Q(sysx("mx+y+z=0", "x+my+z=0", "x+y+mz=0") + r"\text{ has nonzero solutions},\ m<0,\qquad m", "-2", "Delta = (m - 1)^2 (m + 2) = 0.", "[r for r in solve(" + M(("t", 1, 1), (1, "t", 1), (1, 1, "t")) + ".det(),t) if r<0][0]", req=None),
  Q(sysx("x+y+z={a}", "x-y+z={b}", "2x+2z=m") + r"\text{ is compatible},\qquad m", "{a}+{b}", "Equation 3 is the sum of the first two.", "solve(" + M((1, 1, "a"), (1, -1, "b"), (2, 0, "t")) + ".det(),t)[0]", req=None, a=(1, 20), b=(1, 20)),
)

F("algebra_rankmatrices-f1", "Calculate the requested value." + NUM,
  Q(r"A\in M_{2,{a+2}}(\mathbb{R}),\qquad \text{the largest possible rank}", "2", "rank A <= min(2, a + 2).", "min(2,a+2)", req=None, a=(1, 20)),
  Q(r"\mathrm{rank}" + pm((1, 2, 3), (2, 4, 6)), "1", "The rows are proportional.", M((1, 2, 3), (2, 4, 6)) + ".rank()", req=None),
  Q(r"\mathrm{rank}" + pm((1, 0, 0), (0, 1, 0)), "2", "A 2 x 2 nonzero minor exists.", M((1, 0, 0), (0, 1, 0)) + ".rank()", req=None),
  Q(r"\mathrm{rank}" + pm((1, 2), (3, 4), (5, 6)), "2", "The minor from rows 1, 2 is -2.", M((1, 2), (3, 4), (5, 6)) + ".rank()", req=None),
  Q(r"\mathrm{rank}\,O_3", "0", "Every minor is 0.", "zeros(3).rank()", req=None),
  Q(r"\mathrm{rank}" + pm((1, 1, 1), (1, 1, 1), (1, 1, 1)), "1", "All rows are equal and nonzero.", M((1, 1, 1), (1, 1, 1), (1, 1, 1)) + ".rank()", req=None),
  Q(r"\mathrm{rank}" + pm((1, 2, 3), (4, 5, 6), (7, 8, 9)), "2", "det = 0, but a 2 x 2 minor is nonzero.", M((1, 2, 3), (4, 5, 6), (7, 8, 9)) + ".rank()", req=None),
  Q(r"\mathrm{rank}" + pm((1, "m"), ("m", 1)) + r"=1,\ m>0,\qquad m", "1", "det = 1 - m^2 = 0.", "max(solve(1-t**2,t))", req=None),
  Q(r"\mathrm{rank}" + pm((1, 1, 1), (1, 2, 3), (1, 3, "{a}")), "3", "det = a - 5, which is not 0 here.", M((1, 1, 1), (1, 2, 3), (1, 3, "a")) + ".rank()", req=None, a=(6, 20)),
)

F("algebra_rankmatrices-f2", "Calculate the requested value (square matrices)." + NUM,
  Q(r"\mathrm{rank}\,I_3", "3", "det I_3 = 1.", "eye(3).rank()", req=None),
  Q(r"\mathrm{rank}" + pm(("{a}", "{b}"), ("{k*a}", "{k*b}")), "1", "Proportional rows; the matrix is not zero.", M(("a", "b"), ("k*a", "k*b")) + ".rank()", req=None, a=(1, 9), b=(1, 9), k=(2, 5)),
  Q(r"\mathrm{rank}" + pm((1, 2), (3, 4)), "2", "det = -2.", M((1, 2), (3, 4)) + ".rank()", req=None),
  Q(r"\mathrm{rank}" + pm(("m", 1), (1, "m")) + r"<2,\ m>0,\qquad m", "1", "det = m^2 - 1 = 0.", "max(solve(t**2-1,t))", req=None),
  Q(r"\mathrm{rank}" + pm((1, 2, 3), (2, 4, 6), (3, 6, 9)), "1", "Every row is a multiple of the first.", M((1, 2, 3), (2, 4, 6), (3, 6, 9)) + ".rank()", req=None),
  Q(r"\mathrm{rank}" + pm(("{a}", 0, 0), (0, "{b}", 0), (0, 0, 0)), "2", "Two nonzero diagonal entries.", M(("a", 0, 0), (0, "b", 0), (0, 0, 0)) + ".rank()", req=None, a=(1, 20), b=(1, 20)),
  Q(r"\mathrm{rank}" + pm((1, 1, 1), (1, "m", 1), (1, 1, "m")) + r"=1,\qquad m", "1", "All 2 x 2 minors must vanish.", "1", req=None),
  Q(r"\mathrm{rank}" + pm(("m", 1, 1), (1, "m", 1), (1, 1, "m")) + r"=2,\qquad m", "-2", "det = (m - 1)^2 (m + 2); for m = 1 the rank is 1.", "[r for r in solve(" + M(("t", 1, 1), (1, "t", 1), (1, 1, "t")) + ".det(),t) if r!=1][0]", req=None),
  Q(r"\mathrm{rank}" + pm((1, 2, 3), (4, 5, 6), (7, 8, "{a}")), "3", "det = 27 - 3a, not 0 here.", M((1, 2, 3), (4, 5, 6), (7, 8, "a")) + ".rank()", req=None, a=(10, 20)),
)

F("algebra_rankmatrices-f3", "Calculate the requested value (non-square matrices)." + NUM,
  Q(r"\mathrm{rank}" + pm((1, 2, 3), (0, 1, 2)), "2", "The minor from columns 1, 2 is 1.", M((1, 2, 3), (0, 1, 2)) + ".rank()", req=None),
  Q(r"\mathrm{rank}" + pm((1,), (2,), (3,)), "1", "A nonzero column.", M((1,), (2,), (3,)) + ".rank()", req=None),
  Q(r"\mathrm{rank}" + pm(("{a}", "{b}", "{c}")), "1", "A nonzero row.", M(("a", "b", "c")) + ".rank()", req=None, a=(1, 9), b=(1, 9), c=(1, 9)),
  Q(r"\mathrm{rank}" + pm((1, 2, 3), (2, 4, "m")) + r"=1,\qquad m", "6", "The rows must be proportional.", "solve(" + M((1, 3), (2, "t")) + ".det(),t)[0]", req=None),
  Q(r"\mathrm{rank}" + pm((1, 1), (1, 2), (2, 3)), "2", "Row 3 = row 1 + row 2, and a 2 x 2 minor is nonzero.", M((1, 1), (1, 2), (2, 3)) + ".rank()", req=None),
  Q(r"\mathrm{rank}" + pm((1, 2, 3, 4), (2, 4, 6, 8), (1, 1, 1, 1)), "2", "Row 2 = 2 * row 1; rows 1 and 3 are independent.", M((1, 2, 3, 4), (2, 4, 6, 8), (1, 1, 1, 1)) + ".rank()", req=None),
  Q(r"\mathrm{rank}" + pm((1, "m", 1), (2, 4, 2)) + r"=1,\qquad m", "2", "The rows must be proportional.", "solve(" + M((1, "t"), (2, 4)) + ".det(),t)[0]", req=None),
  Q(r"\mathrm{rank}" + pm((1, 2, 1, 0), (2, 4, 2, 0), (0, 0, 0, "{a}")), "2", "Rows 1 and 2 are proportional; row 3 is independent.", M((1, 2, 1, 0), (2, 4, 2, 0), (0, 0, 0, "a")) + ".rank()", req=None, a=(1, 20)),
  Q(r"\mathrm{rank}" + pm((1, 1, 1, 1), (1, 2, 3, 4), (1, 4, 9, 16)), "3", "The 3 x 3 minor from the first three columns is a Vandermonde determinant, 2.", M((1, 1, 1, 1), (1, 2, 3, 4), (1, 4, 9, 16)) + ".rank()", req=None),
)

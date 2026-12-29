from exlib import F, X
from helpers import NUM

REQ = "Calculate the requested value." + NUM
REQ_COUNT = "Count the requested objects." + NUM
REQ_N = "Find the natural number n." + NUM
REQ_LAW = "The law of composition is defined on the given set. Find the requested value." + NUM
REQ_FN = "Find the requested value." + NUM


def Q(latex, answer, hint, chk, req=None, **v):
    return X(latex, answer, hint, chk=chk, req=req, **v)


def LAW(rule):
    return r"x\circ y=" + rule + r",\qquad "


# ---------------------------------------------------------------- permutations
F("algebra_permutations-f1", REQ,
  Q(r"0!+1!", "2", "0! = 1 and 1! = 1.", "factorial(0)+factorial(1)"),
  Q(r"{a}\cdot 0!", "{a}", "0! = 1.", "a*factorial(0)", a=(2, 20)),
  Q(r"\frac{{a}!}{{a}!}+0!", "2", "The fraction equals 1.", "1+factorial(0)", a=(1, 20)),
  Q(r"\frac{n!}{(n-1)!},\ n={a}", "{a}", "n! = n (n-1)!.", "factorial(a)/factorial(a-1)", a=(1, 20)),
  Q(r"\frac{(n+1)!-n!}{n!},\ n={a}", "{a}", "(n + 1)! - n! = n * n!.", "(factorial(a+1)-factorial(a))/factorial(a)", a=(0, 20)),
  Q(r"\frac{{a}!}{0!\cdot{a}!}", "1", "0! = 1.", "factorial(a)/(factorial(0)*factorial(a))", a=(1, 20)),
  Q(r"(n-{a})!=1,\ n\ge {a},\qquad \text{the sum of all such }n", "2*{a}+1", "k! = 1 for k = 0 and k = 1.", "sum(j for j in range(a,a+10) if factorial(j-a)==1)", req=REQ_N, a=(1, 20)),
  Q(r"\frac{(n+1)!}{n!}+\frac{n!}{(n-1)!}={2*a+1},\qquad n", "{a}", "(n + 1) + n = 2n + 1.", "solve(2*t+1-(2*a+1),t)[0]", req=REQ_N, a=(1, 30)),
  Q(r"\frac{(n+1)!}{(n-1)!}={a*(a+1)},\qquad n", "{a}", "(n + 1)! / (n - 1)! = n (n + 1).", "[s for s in solve(t*(t+1)-a*(a+1),t) if s>0][0]", req=REQ_N, a=(1, 20)),
)

F("algebra_permutations-f2", REQ,
  Q(r"4!", "24", "1 * 2 * 3 * 4.", "factorial(4)"),
  Q(r"\frac{6!}{4!}", "30", "6 * 5.", "factorial(6)/factorial(4)"),
  Q(r"3!+2!+1!", "9", "6 + 2 + 1.", "factorial(3)+factorial(2)+factorial(1)"),
  Q(r"\frac{({a}+2)!}{{a}!}", "({a}+1)*({a}+2)", "Simplify by a!.", "factorial(a+2)/factorial(a)", a=(1, 20)),
  Q(r"\frac{{a}!}{({a}-2)!}", "{a}*({a}-1)", "Simplify by (a - 2)!.", "factorial(a)/factorial(a-2)", a=(2, 20)),
  Q(r"1\cdot 1!+2\cdot 2!+3\cdot 3!+4\cdot 4!", "119", "k * k! = (k + 1)! - k!, so the sum telescopes to 5! - 1.", "sum(j*factorial(j) for j in range(1,5))"),
  Q(r"n!={a}\cdot (n-1)!,\qquad n", "{a}", "n! = n (n - 1)!.", "a", req=REQ_N, a=(2, 20)),
  Q(r"\frac{(n+1)!}{(n-1)!}={a*(a+1)},\ n\in\mathbb{N},\qquad n", "{a}", "n (n + 1) = a (a + 1).", "[s for s in solve(t*(t+1)-a*(a+1),t) if s>0][0]", req=REQ_N, a=(1, 20)),
  Q(r"1\cdot 1!+2\cdot 2!+\dots+{a}\cdot {a}!+1", "{a}+1", "The sum telescopes to (a + 1)! - 1; enter the number m with m! equal to the expression.", "a+1", req="The expression equals m! for a natural number m. Enter m." + NUM, a=(2, 12)),
)

F("algebra_permutations-f3", REQ_COUNT,
  Q(r"A=\{1,2,3\},\qquad \text{the number of bijective functions }f:A\to A", "6", "3! bijections.", "factorial(3)"),
  Q(r"\text{The number of ways to arrange the letters of the word MATH}", "24", "4 distinct letters: 4!.", "factorial(4)"),
  Q(r"\text{The number of ways to seat 5 people in 5 chairs}", "120", "5!.", "factorial(5)"),
  Q(r"\text{The number of permutations of }\{1,2,3,4,5\}\text{ with }1\text{ in first position}", "24", "Arrange the other 4 numbers.", "factorial(4)"),
  Q(r"\text{The number of permutations of }\{1,\dots,5\}\text{ in which }1,2\text{ are next to each other}", "48", "Glue 1 and 2 into one block: 4! * 2.", "2*factorial(4)"),
  Q(r"A=\{1,2,3,4\},\qquad \text{bijections }f:A\to A\text{ with }f(1)=1", "6", "f permutes the remaining 3 elements.", "factorial(3)"),
  Q(r"\text{The number of 5-digit numbers with distinct digits from }\{0,1,2,3,4\}", "96", "All permutations minus those starting with 0: 5! - 4!.", "factorial(5)-factorial(4)"),
  Q(r"A=\{1,2,3,4\},\qquad \text{bijections }f:A\to A\text{ with }f(x)\neq x\text{ for every }x", "9", "Derangements of 4 elements: 24 - 4*6 + 6*2 - 4*1 + 1.", "sum((-1)**j*factorial(4)/factorial(j) for j in range(5))"),
  Q(r"\text{The number of permutations of }\{1,\dots,6\}\text{ in which }1\text{ is before }2", "360", "By symmetry, half of 6!.", "factorial(6)/2"),
)

# ---------------------------------------------------------------- partial permutations
F("algebra_partialpermutations-f1", REQ,
  Q(r"P(5,2)", "20", "5 * 4.", "ff(5,2)"),
  Q(r"P(6,3)", "120", "6 * 5 * 4.", "ff(6,3)"),
  Q(r"P({a},1)", "{a}", "P(n, 1) = n.", "ff(a,1)", a=(1, 20)),
  Q(r"P({a},2)", "{a}*({a}-1)", "n (n - 1).", "ff(a,2)", a=(2, 30)),
  Q(r"\frac{P(7,3)}{P(7,2)}", "5", "P(7,3) = P(7,2) * 5.", "ff(7,3)/ff(7,2)"),
  Q(r"P(n,2)={a*(a-1)},\qquad n", "{a}", "n (n - 1) = a (a - 1).", "[s for s in solve(t*(t-1)-a*(a-1),t) if s>1][0]", req=REQ_N, a=(3, 30)),
  Q(r"\text{The number of ways to award gold, silver and bronze among }{a}\text{ athletes}", "{a}*({a}-1)*({a}-2)", "Ordered choice of 3 out of a: P(a, 3).", "ff(a,3)", req=REQ_COUNT, a=(3, 20)),
  Q(r"P(n,3)={a-2}\cdot P(n,2),\qquad n", "{a}", "P(n,3) = (n - 2) P(n,2).", "max(solve(expand(t*(t-1)*(t-2)-(a-2)*t*(t-1)),t))", req=REQ_N, a=(4, 20)),
  Q(r"\text{The number of 3-digit numbers with distinct digits}", "648", "9 choices for the first digit, then P(9, 2).", "9*ff(9,2)", req=REQ_COUNT),
)

F("algebra_partialpermutations-f2", REQ_COUNT,
  Q(r"|A|=2,\ |B|=3,\qquad \text{the number of injective functions }f:A\to B", "6", "P(3, 2).", "ff(3,2)"),
  Q(r"|A|=3,\ |B|=5,\qquad \text{the number of injective functions }f:A\to B", "60", "P(5, 3).", "ff(5,3)"),
  Q(r"|A|=1,\ |B|={a},\qquad \text{the number of injective functions }f:A\to B", "{a}", "Any function from a one-element set is injective.", "ff(a,1)", a=(1, 20)),
  Q(r"|A|=2,\ |B|={a},\qquad \text{the number of injective functions }f:A\to B", "{a}*({a}-1)", "P(n, 2).", "ff(a,2)", a=(2, 30)),
  Q(r"|A|=4,\ |B|=3,\qquad \text{the number of injective functions }f:A\to B", "0", "An injection needs |A| <= |B|.", "ff(3,4)"),
  Q(r"|A|=3,\ |B|={a},\qquad \text{functions }f:A\to B\text{ that are not injective}", "{a}^3-{a}*({a}-1)*({a}-2)", "All functions minus the injective ones.", "a**3-ff(a,3)", a=(3, 15)),
  Q(r"A=\{1,2,3\},\ B=\{1,2,3,4,5\},\qquad \text{injective }f:A\to B\text{ with }f(1)=1", "12", "f(2), f(3) are chosen injectively from the remaining 4 values.", "ff(4,2)"),
  Q(r"|A|=2,\ |B|=n,\ \text{there are }{a*(a-1)}\text{ injective functions }f:A\to B,\qquad n", "{a}", "n (n - 1) = a (a - 1).", "[s for s in solve(t*(t-1)-a*(a-1),t) if s>1][0]", req=REQ_N, a=(3, 30)),
  Q(r"A=\{1,2,3\},\ B=\{1,2,3,4\},\qquad \text{injective }f:A\to B\text{ with }f(1)<f(2)<f(3)", "4", "Choose the 3-element image; the order is forced.", "binomial(4,3)"),
)

# ---------------------------------------------------------------- combinations
F("algebra_combinations-f1", REQ_COUNT,
  Q(r"\text{The number of 2-element subsets of }\{1,2,3,4\}", "6", "C(4, 2).", "binomial(4,2)"),
  Q(r"\text{The number of 3-element subsets of }\{1,2,3,4,5\}", "10", "C(5, 3).", "binomial(5,3)"),
  Q(r"\text{The number of 2-element subsets of }\{1,\dots,{a}\}", "{a}*({a}-1)/2", "C(n, 2) = n(n - 1)/2.", "binomial(a,2)", a=(3, 30)),
  Q(r"\text{The number of ways to choose 3 students from }{a}", "{a}*({a}-1)*({a}-2)/6", "C(n, 3).", "binomial(a,3)", a=(3, 25)),
  Q(r"\text{The number of segments determined by }{a}\text{ points, no three collinear}", "{a}*({a}-1)/2", "Every pair of points gives one segment.", "binomial(a,2)", a=(3, 30)),
  Q(r"\text{The number of diagonals of the convex polygon with }{a}\text{ sides}", "{a}*({a}-3)/2", "C(n, 2) minus the n sides.", "binomial(a,2)-a", a=(4, 30)),
  Q(r"\text{The number of 3-element subsets of }\{1,\dots,{a}\}\text{ that contain }1", "({a}-1)*({a}-2)/2", "Choose the other 2 elements from a - 1.", "binomial(a-1,2)", a=(3, 25)),
  Q(r"\text{The number of triangles with vertices among }{a}\text{ points, no three collinear}", "{a}*({a}-1)*({a}-2)/6", "C(n, 3).", "binomial(a,3)", a=(3, 25)),
  Q(r"\text{Committees of 3 from 5 men and 4 women with at least one woman}", "74", "C(9, 3) - C(5, 3) = 84 - 10.", "binomial(9,3)-binomial(5,3)"),
)

F("algebra_combinations-f2", REQ,
  Q(r"\binom{5}{2}", "10", "5! / (2! 3!).", "binomial(5,2)"),
  Q(r"\binom{6}{3}", "20", "6! / (3! 3!).", "binomial(6,3)"),
  Q(r"\binom{{a}}{1}+\binom{{a}}{0}", "{a}+1", "C(n, 1) = n and C(n, 0) = 1.", "binomial(a,1)+binomial(a,0)", a=(1, 30)),
  Q(r"\binom{{a}}{2}", "{a}*({a}-1)/2", "n! / (2! (n - 2)!).", "binomial(a,2)", a=(2, 30)),
  Q(r"\binom{{a}}{3}", "{a}*({a}-1)*({a}-2)/6", "n (n - 1)(n - 2)/6.", "binomial(a,3)", a=(3, 20)),
  Q(r"\binom{n}{2}={a*(a-1)/2},\qquad n", "{a}", "n (n - 1) = a (a - 1).", "[s for s in solve(t*(t-1)-a*(a-1),t) if s>1][0]", req=REQ_N, a=(3, 30)),
  Q(r"\binom{n}{2}=\binom{n}{1}+{a*(a-3)/2},\ n\ge 2,\qquad n", "{a}", "n (n - 1)/2 - n = n (n - 3)/2.", "[s for s in solve(t*(t-1)/2-t-a*(a-3)/2,t) if s>=2][0]", req=REQ_N, a=(4, 30)),
  Q(r"\binom{n+1}{2}-\binom{n}{2},\ n={a}", "{a}", "The difference is n.", "binomial(a+1,2)-binomial(a,2)", a=(2, 30)),
  Q(r"\binom{n}{3}={a-2}\binom{n}{2}\cdot\frac{1}{3},\qquad n", "{a}", "C(n,3) = C(n,2) (n - 2)/3.", "max(solve(expand(t*(t-1)*(t-2)/6-(a-2)*t*(t-1)/6),t))", req=REQ_N, a=(4, 20)),
)

F("algebra_combinations-f3", REQ,
  Q(r"\frac{P(5,2)}{2!}", "10", "C(5, 2).", "ff(5,2)/factorial(2)"),
  Q(r"\frac{P(6,3)}{3!}", "20", "120 / 6.", "ff(6,3)/factorial(3)"),
  Q(r"\frac{P({a},2)}{2!}", "{a}*({a}-1)/2", "C(n, 2).", "ff(a,2)/2", a=(2, 30)),
  Q(r"P(n,2)=\binom{n}{2}\cdot x,\qquad x", "2", "P(n,k) = C(n,k) k!.", "2"),
  Q(r"\frac{P({a},3)}{\binom{{a}}{3}}", "6", "The ratio is 3!.", "ff(a,3)/binomial(a,3)", a=(3, 20)),
  Q(r"P({a},2)+\binom{{a}}{2}", "3*{a}*({a}-1)/2", "P = 2C.", "ff(a,2)+binomial(a,2)", a=(2, 30)),
  Q(r"P(n,2)={a*(a-1)},\qquad \binom{n}{2}", "{a}*({a}-1)/2", "Divide by 2!.", "a*(a-1)/2", a=(2, 30)),
  Q(r"\binom{n}{3}={a*(a-1)*(a-2)/6},\qquad P(n,3)", "{a}*({a}-1)*({a}-2)", "Multiply by 3!.", "ff(a,3)", a=(3, 20)),
  Q(r"\frac{P(n,4)}{\binom{n}{4}}+\frac{P(n,2)}{\binom{n}{2}}", "26", "4! + 2!.", "factorial(4)+factorial(2)"),
)

F("algebra_combinations-f4", REQ,
  Q(r"\binom{10}{8}", "45", "C(10, 8) = C(10, 2).", "binomial(10,8)"),
  Q(r"\binom{{a}}{{a-1}}", "{a}", "C(n, n - 1) = C(n, 1).", "binomial(a,a-1)", a=(1, 30)),
  Q(r"\binom{{a}}{{a}}", "1", "C(n, n) = C(n, 0).", "binomial(a,a)", a=(1, 30)),
  Q(r"\binom{{a}}{{a-2}}", "{a}*({a}-1)/2", "C(n, n - 2) = C(n, 2).", "binomial(a,a-2)", a=(2, 30)),
  Q(r"\binom{{a}}{{a-2}}-\binom{{a}}{2}", "0", "Complementary combinations are equal.", "binomial(a,a-2)-binomial(a,2)", a=(2, 30)),
  Q(r"\binom{{a}}{x}=\binom{{a}}{3},\ x\neq 3,\qquad x", "{a}-3", "C(n, k) = C(n, n - k).", "a-3", req=REQ_FN, a=(7, 30)),
  Q(r"\binom{n}{{a}}=\binom{n}{{b}},\ {a}\neq {b},\qquad n", "{a}+{b}", "k = n - j.", "a+b", req=REQ_N, a=(1, 9), b=(10, 20)),
  Q(r"\binom{20}{x}=\binom{20}{2x+2},\ x\neq -2,\qquad x", "6", "Either x = 2x + 2 (rejected) or x + (2x + 2) = 20.", "Rational(18,3)", req=REQ_FN),
  Q(r"\binom{{a}}{{a-3}}", "{a}*({a}-1)*({a}-2)/6", "C(n, n - 3) = C(n, 3).", "binomial(a,a-3)", a=(3, 20)),
)

F("algebra_combinations-f5", REQ,
  Q(r"\binom{5}{2}+\binom{5}{3}", "20", "Pascal: C(5,2) + C(5,3) = C(6,3).", "binomial(5,2)+binomial(5,3)"),
  Q(r"\binom{{a}}{0}+\binom{{a}}{1}", "{a}+1", "C(n + 1, 1).", "binomial(a,0)+binomial(a,1)", a=(1, 30)),
  Q(r"\binom{7}{3}-\binom{6}{2}", "20", "C(7,3) - C(6,2) = C(6,3).", "binomial(7,3)-binomial(6,2)"),
  Q(r"\binom{{a}}{1}+\binom{{a}}{2}", "{a}*({a}+1)/2", "C(n + 1, 2).", "binomial(a,1)+binomial(a,2)", a=(1, 30)),
  Q(r"\binom{{a+1}}{2}-\binom{{a}}{1}", "{a}*({a}-1)/2", "C(n+1, 2) - C(n, 1) = C(n, 2).", "binomial(a+1,2)-binomial(a,1)", a=(2, 30)),
  Q(r"\binom{{a}}{2}+\binom{{a}}{3}", "({a}+1)*{a}*({a}-1)/6", "C(n + 1, 3).", "binomial(a,2)+binomial(a,3)", a=(2, 20)),
  Q(r"\binom{2}{2}+\binom{3}{2}+\binom{4}{2}+\dots+\binom{{a}}{2}", "({a}+1)*{a}*({a}-1)/6", "Repeated Pascal: the sum is C(n + 1, 3).", "sum(binomial(j,2) for j in range(2,a+1))", a=(2, 20)),
  Q(r"\binom{{a}}{3}+2\binom{{a}}{2}+\binom{{a}}{1}", "({a}+2)*({a}+1)*{a}/6", "Apply Pascal twice: C(n + 2, 3).", "binomial(a,3)+2*binomial(a,2)+binomial(a,1)", a=(1, 20)),
  Q(r"\binom{n}{2}+\binom{n}{3}=\binom{{a+1}}{3},\qquad n", "{a}", "The left side is C(n + 1, 3).", "a", req=REQ_N, a=(2, 20)),
)

F("algebra_combinations-f6", REQ,
  Q(r"\binom{4}{0}+\binom{4}{2}+\binom{4}{4}", "8", "2^{4-1}.", "binomial(4,0)+binomial(4,2)+binomial(4,4)"),
  Q(r"\binom{6}{0}+\binom{6}{2}+\binom{6}{4}+\binom{6}{6}", "32", "2^5.", "sum(binomial(6,j) for j in range(0,7,2))"),
  Q(r"\binom{{2*a}}{0}+\binom{{2*a}}{2}+\dots+\binom{{2*a}}{{2*a}}", "2^(2*{a}-1)", "The even-index sum is 2^{n-1}.", "sum(binomial(2*a,j) for j in range(0,2*a+1,2))", a=(1, 10)),
  Q(r"\binom{{a}}{0}+\binom{{a}}{2}+\binom{{a}}{4}+\dots", "2^({a}-1)", "Even-index binomial coefficients sum to 2^{n-1}.", "sum(binomial(a,j) for j in range(0,a+1,2))", a=(1, 20)),
  Q(r"\binom{8}{2}+\binom{8}{4}+\binom{8}{6}", "126", "2^7 minus the terms C(8,0) and C(8,8).", "binomial(8,2)+binomial(8,4)+binomial(8,6)"),
  Q(r"\text{The number of subsets with an even number of elements of }\{1,\dots,{a}\}", "2^({a}-1)", "Sum of C(n, k) over even k.", "sum(binomial(a,j) for j in range(0,a+1,2))", req=REQ_COUNT, a=(3, 20)),
  Q(r"\binom{n}{0}+\binom{n}{2}+\binom{n}{4}+\dots={2**(a-1)},\qquad n", "{a}", "The sum is 2^{n-1}.", "a", req=REQ_N, a=(2, 20)),
  Q(r"\text{Nonempty subsets of }\{1,\dots,{a}\}\text{ with an even number of elements}", "2^({a}-1)-1", "Remove the empty set from 2^{n-1}.", "sum(binomial(a,j) for j in range(2,a+1,2))", req=REQ_COUNT, a=(3, 20)),
  Q(r"\binom{{a}}{0}+\binom{{a}}{2}+\dots-\left(\binom{{a}}{1}+\binom{{a}}{3}+\dots\right)", "0", "(1 - 1)^n = 0.", "sum((-1)**j*binomial(a,j) for j in range(a+1))", a=(1, 20)),
)

F("algebra_combinations-f7", REQ,
  Q(r"\binom{4}{1}+\binom{4}{3}", "8", "2^{4-1}.", "binomial(4,1)+binomial(4,3)"),
  Q(r"\binom{5}{1}+\binom{5}{3}+\binom{5}{5}", "16", "2^4.", "binomial(5,1)+binomial(5,3)+binomial(5,5)"),
  Q(r"\binom{{a}}{1}+\binom{{a}}{3}+\binom{{a}}{5}+\dots", "2^({a}-1)", "Odd-index coefficients sum to 2^{n-1}.", "sum(binomial(a,j) for j in range(1,a+1,2))", a=(1, 20)),
  Q(r"\binom{{2*a+1}}{1}+\binom{{2*a+1}}{3}+\dots+\binom{{2*a+1}}{{2*a+1}}", "2^(2*{a})", "2^{n-1} with n = 2a + 1.", "sum(binomial(2*a+1,j) for j in range(1,2*a+2,2))", a=(1, 10)),
  Q(r"\binom{7}{3}+\binom{7}{5}+\binom{7}{7}", "57", "2^6 minus C(7,1).", "binomial(7,3)+binomial(7,5)+binomial(7,7)"),
  Q(r"\text{The number of subsets with an odd number of elements of }\{1,\dots,{a}\}", "2^({a}-1)", "Sum of C(n, k) over odd k.", "sum(binomial(a,j) for j in range(1,a+1,2))", req=REQ_COUNT, a=(3, 20)),
  Q(r"\binom{n}{1}+\binom{n}{3}+\binom{n}{5}+\dots={2**(a-1)},\qquad n", "{a}", "The sum is 2^{n-1}.", "a", req=REQ_N, a=(2, 20)),
  Q(r"\frac{\binom{{a}}{1}+\binom{{a}}{3}+\dots}{\binom{{a}}{0}+\binom{{a}}{2}+\dots}", "1", "Both sums equal 2^{n-1}.", "sum(binomial(a,j) for j in range(1,a+1,2))/sum(binomial(a,j) for j in range(0,a+1,2))", a=(1, 20)),
  Q(r"\text{Subsets of }\{1,\dots,{a}\}\text{ with an odd number of elements that contain }1", "2^({a}-2)", "Add 1 to any subset of the other a - 1 elements with an even size.", "sum(binomial(a-1,j) for j in range(0,a,2))", req=REQ_COUNT, a=(3, 20)),
)

F("algebra_combinations-f8", REQ,
  Q(r"\binom{3}{0}+\binom{3}{1}+\binom{3}{2}+\binom{3}{3}", "8", "2^3.", "sum(binomial(3,j) for j in range(4))"),
  Q(r"\binom{{a}}{0}+\binom{{a}}{1}+\dots+\binom{{a}}{{a}}", "2^{a}", "(1 + 1)^n.", "sum(binomial(a,j) for j in range(a+1))", a=(1, 20)),
  Q(r"\binom{5}{1}+\binom{5}{2}+\binom{5}{3}+\binom{5}{4}", "30", "2^5 - 2.", "sum(binomial(5,j) for j in range(1,5))"),
  Q(r"\text{The number of nonempty subsets of }\{1,\dots,{a}\}", "2^{a}-1", "All subsets except the empty set.", "2**a-1", req=REQ_COUNT, a=(3, 20)),
  Q(r"\binom{n}{0}+\binom{n}{1}+\dots+\binom{n}{n}={2**a},\qquad n", "{a}", "The sum is 2^n.", "a", req=REQ_N, a=(1, 20)),
  Q(r"\binom{{a}}{1}+\binom{{a}}{2}+\dots+\binom{{a}}{{a-1}}", "2^{a}-2", "Remove C(n,0) and C(n,n) from 2^n.", "sum(binomial(a,j) for j in range(1,a))", a=(2, 20)),
  Q(r"\binom{{a}}{0}+2\binom{{a}}{1}+4\binom{{a}}{2}+\dots+2^{{a}}\binom{{a}}{{a}}", "3^{a}", "(1 + 2)^n.", "sum(2**j*binomial(a,j) for j in range(a+1))", a=(1, 12)),
  Q(r"\binom{{a}}{1}+2\binom{{a}}{2}+3\binom{{a}}{3}+\dots+{a}\binom{{a}}{{a}}", "{a}*2^({a}-1)", "k C(n,k) = n C(n-1,k-1).", "sum(j*binomial(a,j) for j in range(a+1))", a=(1, 15)),
  Q(r"\text{Subsets of }\{1,\dots,{a}\}\text{ with at least 2 elements}", "2^{a}-{a}-1", "Subtract the empty set and the a singletons.", "2**a-a-1", req=REQ_COUNT, a=(3, 20)),
)

F("algebra_combinations-f9", REQ_COUNT,
  Q(r"|A|=2,\ |B|=3,\qquad \text{strictly monotone functions }f:A\to B", "6", "2 C(3, 2).", "2*binomial(3,2)"),
  Q(r"|A|=3,\ |B|=5,\qquad \text{strictly monotone functions }f:A\to B", "20", "2 C(5, 3).", "2*binomial(5,3)"),
  Q(r"|A|=2,\ |B|={a},\qquad \text{strictly monotone functions }f:A\to B", "{a}*({a}-1)", "2 C(n, 2).", "2*binomial(a,2)", a=(2, 30)),
  Q(r"A=\{1,2,3\},\ |B|={a},\qquad \text{strictly monotone functions }f:A\to B", "{a}*({a}-1)*({a}-2)/3", "2 C(n, 3).", "2*binomial(a,3)", a=(3, 20)),
  Q(r"|A|=4,\ |B|=4,\qquad \text{strictly monotone functions }f:A\to B", "2", "Only the increasing and the decreasing bijection.", "2*binomial(4,4)"),
  Q(r"|A|=5,\ |B|=3,\qquad \text{strictly monotone functions }f:A\to B", "0", "A strictly monotone function is injective.", "2*binomial(3,5)"),
  Q(r"|A|=2,\ |B|=n,\ \text{there are }{a*(a-1)}\text{ strictly monotone }f:A\to B,\qquad n", "{a}", "2 C(n, 2) = n (n - 1).", "[s for s in solve(t*(t-1)-a*(a-1),t) if s>1][0]", req=REQ_N, a=(3, 30)),
  Q(r"A=\{1,2,3\},\ B=\{1,\dots,6\},\qquad \text{strictly monotone }f:A\to B\text{ with }f(2)=3", "12", "Increasing: 2 choices for f(1) and 3 for f(3); decreasing: the same, mirrored.", "sum(1 for i in range(1,7) for j in range(1,7) if (i<3<j) or (i>3>j))"),
  Q(r"|A|=3,\ |B|={a},\qquad \text{injective functions that are not strictly monotone}", "{a}*({a}-1)*({a}-2)*2/3", "P(n, 3) - 2 C(n, 3) = 4 C(n, 3).", "ff(a,3)-2*binomial(a,3)", a=(3, 20)),
)

F("algebra_combinations-f10", REQ_COUNT,
  Q(r"|A|=2,\ |B|=4,\qquad \text{strictly increasing functions }f:A\to B", "6", "C(4, 2).", "binomial(4,2)"),
  Q(r"|A|=3,\ |B|=6,\qquad \text{strictly decreasing functions }f:A\to B", "20", "C(6, 3).", "binomial(6,3)"),
  Q(r"|A|=1,\ |B|={a},\qquad \text{strictly increasing functions }f:A\to B", "{a}", "Every function on one point counts.", "binomial(a,1)", a=(1, 30)),
  Q(r"|A|=2,\ |B|={a},\qquad \text{strictly increasing functions }f:A\to B", "{a}*({a}-1)/2", "C(n, 2): choose the image, the order is forced.", "binomial(a,2)", a=(2, 30)),
  Q(r"|A|={a},\ |B|={a},\qquad \text{strictly increasing functions }f:A\to B", "1", "C(n, n) = 1.", "binomial(a,a)", a=(1, 20)),
  Q(r"|A|=3,\ |B|={a},\qquad \text{strictly decreasing functions }f:A\to B", "{a}*({a}-1)*({a}-2)/6", "C(n, 3).", "binomial(a,3)", a=(3, 20)),
  Q(r"A=\{1,2,3\},\ B=\{1,\dots,{a}\},\qquad \text{strictly increasing }f\text{ with }f(1)=1", "({a}-1)*({a}-2)/2", "Choose f(2) < f(3) from the remaining a - 1 values.", "binomial(a-1,2)", a=(3, 20)),
  Q(r"\text{The number of 3-digit numbers whose digits are strictly increasing}", "84", "Choose 3 distinct nonzero digits: C(9, 3).", "binomial(9,3)"),
  Q(r"A=\{1,2,3\},\ B=\{1,\dots,{a}\},\qquad \text{strictly increasing }f\text{ with }f(3)={a}", "({a}-1)*({a}-2)/2", "Choose f(1) < f(2) below a.", "binomial(a-1,2)", a=(3, 20)),
)

# ---------------------------------------------------------------- sets and subsets
F("algebra_setssubsets-f1", REQ,
  Q(r"A=\{1,2,3,{a+3}\},\qquad |A|", "4", "Count the distinct elements.", "4", a=(1, 20)),
  Q(r"A=\{x\in\mathbb{N}\mid x\le {a}\},\qquad |A|", "{a}+1", "0, 1, ..., a.", "len(range(0,a+1))", a=(1, 30)),
  Q(r"A=\{x\in\mathbb{Z}\mid |x|\le {a}\},\qquad |A|", "2*{a}+1", "-a, ..., a.", "len(range(-a,a+1))", a=(1, 30)),
  Q(r"A=\{x\in\mathbb{N}^*\mid x\mid 12\},\qquad |A|", "6", "The divisors are 1, 2, 3, 4, 6, 12.", "len(divisors(12))"),
  Q(r"A=\{x\in\mathbb{Z}\mid x^2<{a*a}\},\qquad |A|", "2*{a}-1", "-(a - 1), ..., a - 1.", "len([j for j in range(-a,a+1) if j*j<a*a])", a=(1, 30)),
  Q(r"A=\{x\in\mathbb{N}\mid x\le {2*a},\ x\text{ even}\},\qquad \text{the sum of the elements}", "{a}*({a}+1)", "0 + 2 + ... + 2a = 2(1 + ... + a).", "sum(range(0,2*a+1,2))", a=(1, 30)),
  Q(r"A=\left\{x\in\mathbb{Z}\ \middle|\ \frac{7}{x}\in\mathbb{Z}\right\},\qquad |A|", "4", "x is one of -7, -1, 1, 7.", "2*len(divisors(7))"),
  Q(r"A=\left\{x\in\mathbb{Z}\ \middle|\ \frac{7}{x-1}\in\mathbb{Z}\right\},\qquad \text{the sum of the elements}", "4", "x - 1 divides 7: x - 1 is one of -7, -1, 1, 7.", "sum(j+1 for j in (-7,-1,1,7))"),
  Q(r"A=\{x\in\mathbb{Z}\mid x^2-{a+b}x+{a*b}\le 0\},\qquad |A|", "{b}-{a}+1", "(x - a)(x - b) <= 0 means a <= x <= b.", "len([j for j in range(a,b+1)])", a=(1, 9), b=(10, 20)),
)

F("algebra_setssubsets-f2", REQ_COUNT,
  Q(r"A=\{1,2,3\},\qquad \text{the number of subsets of }A", "8", "2^3.", "2**3"),
  Q(r"|A|={a},\qquad \text{the number of subsets of }A", "2^{a}", "Each element is either in or out.", "2**a", a=(1, 20)),
  Q(r"|A|={a},\qquad \text{the number of proper subsets of }A", "2^{a}-1", "Exclude A itself.", "2**a-1", a=(1, 20)),
  Q(r"A=\{1,\dots,{a}\},\qquad \text{subsets of }A\text{ that contain }1", "2^({a}-1)", "Choose freely among the other a - 1 elements.", "2**(a-1)", a=(3, 20)),
  Q(r"A=\{1,\dots,{a}\},\qquad \text{subsets of }A\text{ that contain neither }1\text{ nor }2", "2^({a}-2)", "Subsets of the other a - 2 elements.", "2**(a-2)", a=(3, 20)),
  Q(r"|A|=n,\ A\text{ has }{2**a}\text{ subsets},\qquad n", "{a}", "2^n subsets.", "a", req=REQ_N, a=(1, 20)),
  Q(r"A=\{1,\dots,{a}\},\qquad \text{subsets }X\text{ with }\{1,2\}\subseteq X\subseteq A", "2^({a}-2)", "1 and 2 are forced; the rest are free.", "2**(a-2)", a=(3, 20)),
  Q(r"A=\{1,\dots,{a}\},\qquad \text{subsets containing }1\text{ or }2", "2^{a}-2^({a}-2)", "Complement: subsets with neither.", "2**a-2**(a-2)", a=(3, 20)),
  Q(r"|A|=n,\ \text{the number of subsets exceeds }{2**a-1}\text{ by exactly one},\qquad n", "{a}", "2^n = 2^a.", "a", req=REQ_N, a=(1, 20)),
)

F("algebra_setssubsets-f3", REQ_COUNT,
  Q(r"|A|=2,\ |B|=3,\qquad \text{the number of functions }f:A\to B", "9", "|B|^{|A|} = 3^2.", "3**2"),
  Q(r"|A|=3,\ |B|=2,\qquad \text{the number of functions }f:A\to B", "8", "|B|^{|A|} = 2^3.", "2**3"),
  Q(r"|A|={a},\ |B|={b},\qquad \text{the number of functions }f:A\to B", "{b}^{a}", "Each of the a elements has b possible images.", "b**a", a=(1, 6), b=(1, 6)),
  Q(r"A=\{1,2,3\},\ B=\{0,1\},\qquad \text{functions }f:A\to B\text{ with }f(1)=0", "4", "f(2) and f(3) are free.", "2**2"),
  Q(r"|A|={a},\ |B|={b},\qquad \text{functions }f:A\to B\text{ with one prescribed value at one given point}", "{b}^({a}-1)", "The other a - 1 points are free.", "b**(a-1)", a=(1, 6), b=(1, 6)),
  Q(r"A=\{1,2,3\},\ B=\{1,2\},\qquad \text{surjective functions }f:A\to B", "6", "All 8 functions minus the 2 constant ones.", "2**3-2"),
  Q(r"A=\{1,\dots,{a}\},\ B=\{0,1\},\qquad \text{non-constant functions }f:A\to B", "2^{a}-2", "Remove the 2 constant functions.", "2**a-2", a=(3, 20)),
  Q(r"A=\{1,2,3\},\ B=\{1,2,3,4\},\qquad f:A\to B\text{ with }f(1)\neq f(2)", "48", "4 * 3 choices for f(1), f(2), times 4 for f(3).", "4*3*4"),
  Q(r"A=\{1,2,3\},\ |B|={b},\qquad \text{functions }f:A\to B\text{ that are not injective}", "{b}^3-{b}*({b}-1)*({b}-2)", "All functions minus the injective ones.", "b**3-ff(b,3)", b=(3, 15)),
)

F("algebra_setssubsets-f4", REQ_COUNT,
  Q(r"\text{A menu offers 3 soups and 4 salads; one dish is chosen}", "7", "Rule of sum: 3 + 4.", "3+4"),
  Q(r"\text{Choose one book from }{a}\text{ novels or }{b}\text{ poems}", "{a}+{b}", "Disjoint choices: add.", "a+b", a=(1, 30), b=(1, 30)),
  Q(r"\text{Numbers in }\{1,\dots,20\}\text{ divisible by }7\text{ or by }9", "4", "7, 14 and 9, 18; no number is a multiple of both.", "len([j for j in range(1,21) if j%7==0 or j%9==0])"),
  Q(r"\text{Numbers in }\{1,\dots,{6*a}\}\text{ divisible by }2\text{ or by }3", "4*{a}", "3a + 2a - a (inclusion-exclusion).", "len([j for j in range(1,6*a+1) if j%2==0 or j%3==0])", a=(1, 30)),
  Q(r"\text{One-digit or two-digit natural numbers (}0\text{ excluded)}", "99", "9 + 90.", "9+90"),
  Q(r"\text{Subsets of }\{1,\dots,{a}\}\text{ with at most one element}", "{a}+1", "The empty set or one of the a singletons.", "1+a", a=(3, 30)),
  Q(r"\text{Numbers in }\{1,\dots,{30*a}\}\text{ divisible by }2,3\text{ or }5", "22*{a}", "Inclusion-exclusion: 15a + 10a + 6a - 5a - 3a - 2a + a.", "len([j for j in range(1,30*a+1) if j%2==0 or j%3==0 or j%5==0])", a=(1, 10)),
  Q(r"\text{Passwords of length 1 or 2 made of the digits }0\text{ to }9", "110", "10 + 10^2.", "10+100"),
  Q(r"\text{Subsets of }\{1,\dots,{a}\}\text{ with exactly 1 or exactly 2 elements}", "{a}*({a}+1)/2", "a + C(a, 2).", "a+binomial(a,2)", a=(3, 30)),
)

F("algebra_setssubsets-f5", REQ_COUNT,
  Q(r"\text{3 shirts and 4 trousers; the number of outfits}", "12", "Rule of product: 3 * 4.", "3*4"),
  Q(r"\text{Choose one of }{a}\text{ starters and one of }{b}\text{ desserts}", "{a}*{b}", "Every pair is one choice.", "a*b", a=(1, 20), b=(1, 20)),
  Q(r"\text{Two-digit numbers}", "90", "9 choices for the tens digit, 10 for the units digit.", "9*10"),
  Q(r"\text{Three-digit numbers with all digits odd}", "125", "5 * 5 * 5.", "5**3"),
  Q(r"\text{Licence codes: 2 letters (26 options) followed by }{a}\text{ digits}", "676*10^{a}", "26^2 * 10^a.", "26**2*10**a", a=(1, 4)),
  Q(r"\text{Divisors of }2^{{a}}\cdot 3^{{b}}", "({a}+1)*({b}+1)", "A divisor is 2^i 3^j with 0 <= i <= a and 0 <= j <= b.", "len(divisors(2**a*3**b))", a=(1, 9), b=(1, 9)),
  Q(r"\text{Three-digit numbers with distinct digits}", "648", "9 * 9 * 8.", "9*9*8"),
  Q(r"\text{Even three-digit numbers}", "450", "9 * 10 * 5.", "len([j for j in range(100,1000) if j%2==0])"),
  Q(r"\text{Ordered pairs }(X,Y)\text{ of subsets of }\{1,\dots,{a}\}\text{ with }X\subseteq Y", "3^{a}", "Each element is in X, in Y only, or outside Y.", "3**a", a=(3, 10)),
)

# ---------------------------------------------------------------- Newton's binomial
F("algebra_newtonbenome-f1", REQ,
  Q(r"(x+1)^{{a}}:\ \text{the number of terms}", "{a}+1", "(a + b)^n has n + 1 terms.", "a+1", a=(1, 30)),
  Q(r"(x+2)^3:\ \text{the coefficient of }x^2", "6", "C(3, 1) * 2.", "expand((x+2)**3).coeff(x,2)"),
  Q(r"(1+x)^{{a}}:\ \text{the sum of the coefficients}", "2^{a}", "Substitute x = 1.", "expand((1+x)**a).subs(x,1)", a=(1, 20)),
  Q(r"(1+{a}x)^4:\ \text{the coefficient of }x^2", "6*{a}^2", "C(4, 2) a^2.", "expand((1+a*x)**4).coeff(x,2)", a=(2, 9)),
  Q(r"(2x-1)^{{a}}:\ \text{the sum of the coefficients}", "1", "Substitute x = 1: (2 - 1)^n.", "expand((2*x-1)**a).subs(x,1)", a=(1, 20)),
  Q(r"(x+{a})^5:\ \text{the coefficient of }x^3", "10*{a}^2", "C(5, 2) a^2.", "expand((x+a)**5).coeff(x,3)", a=(1, 9)),
  Q(r"\left(x+\frac{1}{x}\right)^6:\ \text{the term free of }x", "20", "C(6, 3).", "expand((x+1/x)**6).coeff(x,0)"),
  Q(r"\left(x^2+\frac{{a}}{x}\right)^6:\ \text{the term free of }x", "15*{a}^4", "The exponent of x in T_(k+1) is 12 - 3k, so k = 4.", "expand((x**2+a/x)**6).coeff(x,0)", a=(1, 5)),
  Q(r"(1+x)^n:\ \text{the sum of the binomial coefficients is }{2**a},\qquad \text{the coefficient of }x^2", "{a}*({a}-1)/2", "2^n = 2^a, so n = a and the coefficient is C(a, 2).", "binomial(a,2)", a=(2, 20)),
)

F("algebra_newtonbenome-f2", REQ,
  Q(r"(x+1)^5:\ T_3", "10", "T_3 = C(5, 2) x^3; enter its coefficient.", "binomial(5,2)", req="Enter the coefficient of the requested term." + NUM),
  Q(r"(x+2)^4:\ T_2", "8", "T_2 = C(4, 1) x^3 2.", "binomial(4,1)*2", req="Enter the coefficient of the requested term." + NUM),
  Q(r"(1+x)^{{a}}:\ T_2", "{a}", "T_2 = C(n, 1) x.", "binomial(a,1)", req="Enter the coefficient of the requested term." + NUM, a=(1, 30)),
  Q(r"(x+{a})^6:\ T_3", "15*{a}^2", "T_3 = C(6, 2) x^4 a^2.", "binomial(6,2)*a**2", req="Enter the coefficient of the requested term." + NUM, a=(1, 9)),
  Q(r"(x-{a})^5:\ T_4", "-10*{a}^3", "T_4 = C(5, 3) x^2 (-a)^3.", "binomial(5,3)*(-a)**3", req="Enter the coefficient of the requested term." + NUM, a=(1, 9)),
  Q(r"(2x+1)^{6}:\ \text{the middle term } T_4", "160", "T_4 = C(6, 3) (2x)^3.", "binomial(6,3)*2**3", req="Enter the coefficient of the requested term." + NUM),
  Q(r"\left(\sqrt{x}+\frac{1}{\sqrt{x}}\right)^{8}:\ \text{the rank }k+1\text{ of the term free of }x", "5", "The exponent of x in T_(k+1) is 4 - k, so k = 4.", "4+1", req=REQ_FN),
  Q(r"(1+x)^{{a}}:\ \frac{T_3}{T_2}\text{ at }x=1", "({a}-1)/2", "C(n, 2) / C(n, 1).", "Rational(binomial(a,2),binomial(a,1))", a=(2, 30)),
  Q(r"\left(x+\frac{{a}}{x^2}\right)^{9}:\ \text{the term free of }x", "84*{a}^3", "The exponent of x in T_(k+1) is 9 - 3k, so k = 3 and T_4 = C(9, 3) a^3.", "expand((x+a/x**2)**9).coeff(x,0)", a=(1, 4)),
)

# ---------------------------------------------------------------- functions
F("algebra_bijectionfunctions-f1", REQ_FN,
  Q(r"f:\mathbb{R}\to\mathbb{R},\ f(x)={a}x+{b},\qquad f(1)", "{a}+{b}", "Substitute x = 1.", "a+b", a=(2, 20), b=(1, 20)),
  Q(r"f:\mathbb{R}\to\mathbb{R},\ f(x)=x^2-{a},\qquad f(-{b})", "{b}^2-{a}", "Substitute x = -b.", "b*b-a", a=(1, 20), b=(1, 20)),
  Q(r"f:\{0,1,2\}\to\mathbb{R},\ f(x)=x^2+{a},\qquad f(0)+f(1)+f(2)", "5+3*{a}", "0 + 1 + 4 + 3a.", "sum(j*j+a for j in range(3))", a=(1, 20)),
  Q(r"f:\mathbb{R}\to\mathbb{R},\ f(x)={a}x+{b},\ f(x_0)={a+b},\qquad x_0", "1", "Solve a x + b = a + b.", "solve(a*t+b-(a+b),t)[0]", a=(2, 20), b=(1, 20)),
  Q(r"f(x)=\sqrt{x-{a}},\qquad \text{the smallest element of the maximal domain}", "{a}", "x - a >= 0.", "a", a=(1, 20)),
  Q(r"f(x)=\frac{1}{x^2-{a*a}},\qquad \text{the number of real points excluded from the domain}", "2", "x = a or x = -a.", "len(solve(t**2-a*a,t))", a=(1, 20)),
  Q(r"f:\mathbb{R}\to\mathbb{R},\ f(x+1)={a}x+{b},\qquad f({c})", "{a}*({c}-1)+{b}", "Put x = c - 1.", "a*(c-1)+b", a=(2, 9), b=(1, 9), c=(1, 9)),
  Q(r"f:\mathbb{R}\to\mathbb{R},\ f(x)+2f(-x)={3*a}x,\qquad f(1)", "-3*{a}", "Write the relation for x and for -x, then solve the system.", "solve([u+2*v-3*a,v+2*u+3*a],[u,v])[u]", a=(1, 20)),
  Q(r"f(x)=\sqrt{{a*a}-x^2},\qquad \text{the length of the maximal domain}", "2*{a}", "The domain is [-a, a].", "2*a", a=(1, 20)),
)

F("algebra_bijectionfunctions-f2", REQ_FN,
  Q(r"f(x)={a}x+{b},\ f(x_1)=f(x_2)\Rightarrow x_1-x_2=\,?", "0", "a x_1 + b = a x_2 + b gives x_1 = x_2 (f is injective).", "0", a=(2, 20), b=(1, 20)),
  Q(r"f:\mathbb{R}\to\mathbb{R},\ f(x)=x^2,\ f(x_1)=f(x_2),\ x_1={a},\ x_2\neq x_1,\qquad x_2", "-{a}", "f is not injective: f(a) = f(-a).", "-a", a=(1, 20)),
  Q(r"f(x)=mx+{a}\text{ is injective on }\mathbb{R}\text{ for every }m\text{ except }m=\,?", "0", "A constant function is not injective.", "0", a=(1, 20)),
  Q(r"f(x)=(x-{a})^2,\ f({a}+{b})=f(x_2),\ x_2\neq {a}+{b},\qquad x_2", "{a}-{b}", "Symmetric points around a have equal values.", "a-b", a=(1, 20), b=(1, 20)),
  Q(r"f(x)=x^2-{2*a}x\text{ is injective on }[m,\infty),\qquad \text{the smallest }m", "{a}", "The vertex is at x = a.", "a", a=(1, 20)),
  Q(r"f(x)=|x-{a}|,\ f(x_1)=f(x_2)={b},\ x_1\neq x_2,\qquad x_1+x_2", "2*{a}", "x = a + b and x = a - b.", "2*a", a=(1, 20), b=(1, 20)),
  Q(r"f(x)=x^2+mx+{a}\text{ is injective on }[1,\infty),\qquad \text{the smallest }m", "-2", "The vertex -m/2 must satisfy -m/2 <= 1.", "-2", a=(1, 20)),
  Q(r"f:\{1,2,3\}\to\{1,2,3,4\},\qquad \text{the number of injective functions}", "24", "4 * 3 * 2.", "ff(4,3)"),
  Q(r"f(x)=\frac{{a}x+1}{x+p}\ (x\neq -p)\text{ is constant},\qquad p", "1/{a}", "The function is constant when a p - 1 = 0.", "Rational(1,a)", a=(2, 20)),
)

F("algebra_bijectionfunctions-f3", REQ_FN,
  Q(r"f:\mathbb{R}\to\mathbb{R},\ f(x)={a}x+{b},\ f(x)={c},\qquad x", "({c}-{b})/{a}", "f is surjective: solve a x + b = c.", "Rational(c-b,a)", a=(2, 9), b=(1, 9), c=(1, 20)),
  Q(r"f:\mathbb{R}\to[m,\infty),\ f(x)=x^2+{a}\text{ is surjective},\qquad m", "{a}", "The minimum value is a.", "a", a=(1, 20)),
  Q(r"f:\mathbb{R}\to B,\ f(x)=x^2-{2*a}x\text{ is surjective},\ B=[m,\infty),\qquad m", "-{a}^2", "The vertex value is -a^2.", "-a*a", a=(1, 20)),
  Q(r"f:\mathbb{R}\to\mathbb{R},\ f(x)=x^3+{a},\ f(x)={a+8},\qquad x", "2", "x^3 = 8.", "real_root(8,3)", a=(1, 20)),
  Q(r"f:\mathbb{R}\to[{a},m],\ f(x)={a}+\frac{{b}}{x^2+1}\text{ is surjective},\qquad m", "{a}+{b}", "The maximum is at x = 0.", "a+b", a=(1, 20), b=(1, 20)),
  Q(r"f:[0,{a}]\to B,\ f(x)=2x+{b}\text{ is surjective},\ B=[p,q],\qquad p+q", "2*{a}+2*{b}", "f is increasing: B = [b, 2a + b].", "2*a+2*b", a=(1, 20), b=(1, 20)),
  Q(r"f:\mathbb{R}\to\mathbb{R},\ f(x)=mx+{a}\text{ is surjective for every }m\text{ except }m=\,?", "0", "A linear function is surjective iff its slope is not 0.", "0", a=(1, 20)),
  Q(r"f:\mathbb{R}\to(0,\infty),\ f(x)={a}^x,\ f(x)={a**3},\qquad x", "3", "a^x = a^3.", "3", a=(2, 9)),
  Q(r"f:\mathbb{R}\to[m,M],\ f(x)={a}\sin x+{b}\text{ is surjective},\qquad M-m", "2*{a}", "f takes all values between b - a and b + a.", "2*a", a=(2, 20), b=(1, 20)),
)

F("algebra_bijectionfunctions-f4", REQ_FN,
  Q(r"f:\mathbb{R}\to\mathbb{R},\ f(x)=x^2+{a}:\ \text{the smallest value of }y\text{ for which }f(x)=y\text{ has solutions}", "{a}", "x^2 >= 0.", "a", a=(1, 20)),
  Q(r"f(x)=x^2-{2*a}x+{b},\ f(x)=y\text{ has solutions iff }y\ge m,\qquad m", "{b}-{a}^2", "Complete the square.", "b-a*a", a=(1, 9), b=(1, 99)),
  Q(r"f(x)=\frac{{a}}{x^2+1}:\ \text{the largest }y\text{ for which }f(x)=y\text{ has solutions}", "{a}", "The maximum is at x = 0.", "a", a=(1, 20)),
  Q(r"f(x)=x^2+{a},\ f(x)={a+b*b},\qquad \text{the positive solution}", "{b}", "x^2 = b^2.", "b", a=(1, 20), b=(1, 20)),
  Q(r"f(x)=-x^2+{2*a}x,\ f(x)=y\text{ has solutions iff }y\le M,\qquad M", "{a}^2", "The vertex value.", "a*a", a=(1, 20)),
  Q(r"f(x)=|x|+{a},\ f(x)={a+b},\qquad \text{the number of solutions}", "2", "|x| = b > 0.", "len(solve(Abs(r)-b,r))", a=(1, 20), b=(1, 20)),
  Q(r"f:[0,\infty)\to\mathbb{R},\ f(x)=\sqrt{x}+{a},\ f(x)=y\text{ has solutions iff }y\ge m,\qquad m", "{a}", "sqrt(x) >= 0.", "a", a=(1, 20)),
  Q(r"f(x)=\frac{x}{x^2+1}:\ \text{the largest }y\text{ for which }f(x)=y\text{ has solutions}", "1/2", "y x^2 - x + y = 0 has real roots iff 1 - 4y^2 >= 0.", "Rational(1,2)"),
  Q(r"f(x)=\frac{{a}x}{x^2+1}:\ \text{the length of the image}", "{a}", "The image is [-a/2, a/2].", "a", a=(2, 20)),
)

F("algebra_bijectionfunctions-f5", REQ_FN,
  Q(r"f:\mathbb{R}\to\mathbb{R},\ f(x)={a}x+{b}\text{ is bijective},\ f(x)={a*c+b},\qquad x", "{c}", "The unique solution of a x + b = ac + b.", "c", a=(2, 9), b=(1, 9), c=(1, 9)),
  Q(r"f:\{1,2,3\}\to\{1,2,3\},\qquad \text{the number of bijective functions}", "6", "3!.", "factorial(3)"),
  Q(r"f:\mathbb{R}\to\mathbb{R},\ f(x)=x^3+{a}\text{ is bijective},\ f(x)={a-1},\qquad x", "-1", "x^3 = -1.", "-1", a=(1, 20)),
  Q(r"f:[0,\infty)\to[{a},\infty),\ f(x)=x^2+{a}\text{ is bijective},\ f(x)={a+b*b},\qquad x", "{b}", "The unique non-negative solution.", "b", a=(1, 20), b=(1, 20)),
  Q(r"f:\mathbb{R}\to\mathbb{R},\ f(x)=mx+{a}\text{ is bijective and }f(1)={a+3},\qquad m", "3", "m + a = a + 3.", "3", a=(1, 20)),
  Q(r"f:[m,\infty)\to[{-a*a},\infty),\ f(x)=x^2-{2*a}x\text{ is bijective},\qquad m", "{a}", "f is bijective from its vertex onward.", "a", a=(1, 20)),
  Q(r"f:\mathbb{R}\to\mathbb{R},\ f(x)=x+{a}x^3\text{ is bijective},\ f(x)={a+1},\qquad x", "1", "f is strictly increasing and f(1) = a + 1.", "1", a=(2, 20)),
  Q(r"f:\{1,2,3,4\}\to\{1,2,3,4\}\text{ bijective with }f(1)=2,\qquad \text{the number of such }f", "6", "Arrange the remaining 3 values.", "factorial(3)"),
  Q(r"f:\mathbb{R}\setminus\{-{a}\}\to\mathbb{R}\setminus\{1\},\ f(x)=\frac{x-{b}}{x+{a}}\text{ is bijective},\ f(x)=0,\qquad x", "{b}", "The numerator vanishes.", "b", a=(1, 20), b=(1, 20)),
)

F("algebra_bijectionfunctions-f6", REQ_FN,
  Q(r"f(x)={a}x+{b},\qquad f^{-1}({a}+{b})", "1", "f(1) = a + b.", "1", a=(2, 20), b=(1, 20)),
  Q(r"f(x)=2x+{a},\qquad f^{-1}({a})", "0", "f(0) = a.", "0", a=(1, 20)),
  Q(r"f(x)=x^3,\qquad f^{-1}({a**3})", "{a}", "f(a) = a^3.", "a", a=(1, 20)),
  Q(r"f(x)={a}x-{b},\qquad f^{-1}(x)=px+q,\qquad p+q", "(1+{b})/{a}", "f^{-1}(x) = (x + b)/a.", "Rational(1+b,a)", a=(2, 20), b=(1, 20)),
  Q(r"f:(0,\infty)\to\mathbb{R},\ f(x)=\ln x,\qquad f^{-1}({a})", "e^{a}", "f^{-1}(x) = e^x.", "exp(a)", a=(1, 5)),
  Q(r"f(x)=\frac{x+{a}}{2},\qquad (f\circ f^{-1})({b})", "{b}", "f(f^{-1}(y)) = y.", "b", a=(1, 20), b=(1, 20)),
  Q(r"f(x)=x^3+x,\qquad f^{-1}(2)+f^{-1}(10)", "3", "f(1) = 2 and f(2) = 10.", "1+2"),
  Q(r"f:[0,\infty)\to[{a},\infty),\ f(x)=x^2+{a},\qquad f^{-1}({a+b*b})", "{b}", "Solve x^2 + a = a + b^2 with x >= 0.", "b", a=(1, 20), b=(1, 20)),
  Q(r"f(x)=\frac{{a}x+1}{x-{a}},\ x\neq {a},\qquad f^{-1}({b})", "({a}*{b}+1)/({b}-{a})", "f is its own inverse: f^{-1}(y) = f(y).", "Rational(a*b+1,b-a)", a=(2, 9), b=(10, 20)),
)

F("algebra_monotonyfunctions-f1", REQ_FN,
  Q(r"f(x)=(m-{a})x+{b}\text{ is constant},\qquad m", "{a}", "The slope must be 0.", "a", a=(1, 20), b=(1, 20)),
  Q(r"f(x)={a}\qquad f({b})-f(-{b})", "0", "A constant function takes the same value everywhere.", "0", a=(1, 20), b=(1, 20)),
  Q(r"f(x)=\sin^2 x+\cos^2 x+{a},\qquad f(x)", "{a}+1", "sin^2 x + cos^2 x = 1.", "simplify(sin(x)**2+cos(x)**2+a)", a=(1, 20)),
  Q(r"f(x)=(m^2-{a*a})x+{b}\text{ is constant},\ m>0,\qquad m", "{a}", "m^2 = a^2.", "a", a=(1, 20), b=(1, 20)),
  Q(r"f(x)=\frac{{a}x+{a*b}}{x+{b}},\ x\neq-{b},\qquad f(x)", "{a}", "a(x + b)/(x + b).", "cancel((a*x+a*b)/(x+b))", a=(2, 20), b=(1, 20)),
  Q(r"f(x)=(m-1)x^2+(m-1)x+{a}\text{ is constant},\qquad m", "1", "Both coefficients must vanish.", "1", a=(1, 20)),
  Q(r"f(x)=\frac{mx+{a}}{x+1}\text{ is constant on }\mathbb{R}\setminus\{-1\},\qquad m", "{a}", "m x + a must be a multiple of x + 1.", "a", a=(1, 20)),
  Q(r"f(x)=\log_2(x^{{a}})-{a}\log_2 x,\ x>0,\qquad f(x)", "0", "log of a power.", "simplify(expand_log(log(x**a,2)-a*log(x,2),force=True))", a=(1, 20)),
  Q(r"f(x)=\arcsin x+\arccos x,\qquad f({a}/10)", "pi/2", "arcsin x + arccos x is constant on [-1, 1].", "asin(Rational(a,10))+acos(Rational(a,10))", a=(1, 9)),
)

F("algebra_monotonyfunctions-f2", REQ_FN,
  Q(r"f(x)=(m-{a})x+{b}\text{ is strictly increasing}:\ \text{the smallest integer }m", "{a}+1", "The slope m - a must be positive.", "a+1", a=(1, 20), b=(1, 20)),
  Q(r"f:[1,{a}]\to\mathbb{R},\ f(x)=2x+{b}\text{ (increasing)},\qquad \max f", "2*{a}+{b}", "An increasing function reaches its maximum at the right end.", "2*a+b", a=(2, 20), b=(1, 20)),
  Q(r"f(x)=x^2-{2*a}x\text{ is increasing on }[m,\infty),\qquad \text{the smallest }m", "{a}", "The vertex is at x = a.", "a", a=(1, 20)),
  Q(r"f:[0,{a}]\to\mathbb{R},\ f(x)=x^2+{b},\qquad \max f-\min f", "{a}^2", "f is increasing on [0, a].", "a*a", a=(1, 20), b=(1, 20)),
  Q(r"f(x)=-x^2+{2*a}x\text{ is increasing on }(-\infty,M],\qquad \text{the largest }M", "{a}", "The vertex of the downward parabola.", "a", a=(1, 20)),
  Q(r"f(x)={a}^x\ (\text{increasing}),\ f(2x-1)<f(x+{b}),\qquad \text{the largest integer }x", "{b}", "Increasing: 2x - 1 < x + b, so x < b + 1.", "b", a=(2, 9), b=(1, 20)),
  Q(r"f(x)=x^3+mx\text{ is increasing on }\mathbb{R}:\ \text{the smallest value of }m", "0", "f'(x) = 3x^2 + m >= 0 for all x.", "0"),
  Q(r"f(x)=\ln x\ (\text{increasing}),\ \ln(x-{a})<\ln {b},\qquad \text{the number of integers }x", "{b}-1", "a < x < a + b.", "len([j for j in range(a+1,a+b)])", a=(1, 20), b=(2, 20)),
  Q(r"f(x)=\frac{x-{a}}{x+{b}},\ x>-{b}\ (\text{increasing}),\qquad \lim_{x\to\infty}f(x)", "1", "f(x) = 1 - (a + b)/(x + b) increases to 1.", "limit((x-a)/(x+b),x,oo)", a=(1, 20), b=(1, 20)),
)

F("algebra_monotonyfunctions-f3", REQ_FN,
  Q(r"f(x)=(m-{a})x+{b}\text{ is strictly decreasing}:\ \text{the largest integer }m", "{a}-1", "The slope m - a must be negative.", "a-1", a=(1, 20), b=(1, 20)),
  Q(r"f:[1,{a}]\to\mathbb{R},\ f(x)=-3x+{b},\qquad \min f", "{b}-3*{a}", "A decreasing function reaches its minimum at the right end.", "b-3*a", a=(2, 20), b=(1, 20)),
  Q(r"f(x)=x^2-{2*a}x\text{ is decreasing on }(-\infty,M],\qquad \text{the largest }M", "{a}", "Left of the vertex.", "a", a=(1, 20)),
  Q(r"f(x)=\frac{{a}}{x},\ x>0,\qquad f(1)-f({b})", "{a}-{a}/{b}", "f is decreasing.", "a-Rational(a,b)", a=(1, 20), b=(2, 20)),
  Q(r"f(x)=\left(\frac{1}{2}\right)^x\ (\text{decreasing}),\ f(x)>f({a}),\qquad \text{the largest integer }x", "{a}-1", "Decreasing reverses the inequality: x < a.", "a-1", a=(1, 20)),
  Q(r"f:[0,{a}]\to\mathbb{R},\ f(x)={b}-x^2,\qquad \max f-\min f", "{a}^2", "f is decreasing on [0, a].", "a*a", a=(1, 20), b=(1, 20)),
  Q(r"f(x)=\log_{1/2}x\ (\text{decreasing}),\ \log_{1/2}(x-{a})>\log_{1/2}{b},\qquad \text{the number of integers }x", "{b}-1", "0 < x - a < b.", "len([j for j in range(a+1,a+b)])", a=(1, 20), b=(2, 20)),
  Q(r"f(x)=-x^3+mx\text{ is decreasing on }\mathbb{R}:\ \text{the largest value of }m", "0", "f'(x) = -3x^2 + m <= 0 for all x.", "0"),
  Q(r"f(x)=\frac{mx+{a}}{x+1}\text{ is strictly decreasing on }(-1,\infty):\ \text{the largest integer }m", "{a}-1", "f'(x) = (m - a)/(x + 1)^2 must be negative.", "a-1", a=(1, 20)),
)

F("algebra_paritiyfunctions-f1", REQ_FN,
  Q(r"f(x)=x^2+(m-{a})x\text{ is even},\qquad m", "{a}", "The odd-power coefficient must vanish.", "a", a=(1, 20)),
  Q(r"f\text{ even},\ f({a})={b},\qquad f(-{a})", "{b}", "f(-x) = f(x).", "b", a=(1, 20), b=(1, 20)),
  Q(r"f(x)=x^4+{a}x^2+{b},\qquad f(-1)-f(1)", "0", "Only even powers: f is even.", "(x**4+a*x**2+b).subs(x,-1)-(x**4+a*x**2+b).subs(x,1)", a=(2, 20), b=(1, 20)),
  Q(r"f(x)=x^2+mx+{a}\text{ is even},\qquad m", "0", "f(-x) = f(x) forces m = 0.", "0", a=(1, 20)),
  Q(r"f(x)=|x-{a}|+|x+m|\text{ is even},\qquad m", "{a}", "f(-x) = |x + a| + |x - m|.", "a", a=(1, 20)),
  Q(r"f(x)=\cos({a}x)+x^2,\qquad f(\pi)-f(-\pi)", "0", "f is even.", "0", a=(2, 20)),
  Q(r"f\text{ even},\ f(x)=x^2+{a}x\text{ for }x\ge 0,\qquad f(-{b})", "{b}^2+{a}*{b}", "f(-b) = f(b).", "b*b+a*b", a=(2, 20), b=(1, 20)),
  Q(r"f(x)=(m^2-{a*a})x^3+x^2,\ \text{even},\ m>0,\qquad m", "{a}", "The x^3 coefficient must vanish.", "a", a=(1, 20)),
  Q(r"f(x)=\left(\ln\frac{{a}+x}{{a}-x}\right)^2,\ |x|<{a},\qquad f\left(\frac{{a}}{2}\right)", "ln(3)^2", "f is even (the square of an odd function); (a + a/2)/(a - a/2) = 3.", "log((a+Rational(a,2))/(a-Rational(a,2)))**2", a=(1, 20)),
)

F("algebra_paritiyfunctions-f2", REQ_FN,
  Q(r"f\text{ odd},\ f({a})={b},\qquad f(-{a})", "-{b}", "f(-x) = -f(x).", "-b", a=(1, 20), b=(1, 20)),
  Q(r"f(x)=x^3+(m-{a})x^2\text{ is odd},\qquad m", "{a}", "The even-power coefficient must vanish.", "a", a=(1, 20)),
  Q(r"f\text{ odd on }\mathbb{R},\qquad f(0)", "0", "f(0) = -f(0).", "0"),
  Q(r"f(x)=x^5+{a}x^3+{b}x,\qquad f(2)+f(-2)", "0", "f is odd.", "(x**5+a*x**3+b*x).subs(x,2)+(x**5+a*x**3+b*x).subs(x,-2)", a=(2, 20), b=(2, 20)),
  Q(r"f(x)=x^3+mx+{a}-m\text{ is odd},\qquad m", "{a}", "f(0) = a - m must be 0.", "a", a=(1, 20)),
  Q(r"f(x)=\sin({a}x)+x^3,\qquad f(1)+f(-1)", "0", "A sum of odd functions is odd.", "simplify((sin(a*x)+x**3).subs(x,1)+(sin(a*x)+x**3).subs(x,-1))", a=(2, 20)),
  Q(r"f\text{ odd},\ f(x)=x^2+{a}x\text{ for }x>0,\qquad f(-{b})", "-{b}^2-{a}*{b}", "f(-b) = -f(b).", "-(b*b+a*b)", a=(2, 20), b=(1, 20)),
  Q(r"f(x)=\ln\frac{{a}-x}{{a}+x},\ |x|<{a},\qquad f\left(\frac{{a}}{2}\right)+f\left(-\frac{{a}}{2}\right)", "0", "f is odd.", "simplify(log(Rational(1,3))+log(3))", a=(1, 20)),
  Q(r"f(x)=\frac{{a}^x-1}{{a}^x+1},\qquad f(1)+f(-1)", "0", "f(-x) = -f(x).", "simplify(Rational(a-1,a+1)+(Rational(1,a)-1)/(Rational(1,a)+1))", a=(2, 20)),
)

F("algebra_paritiyfunctions-f3", REQ_FN,
  Q(r"f(x)=\sin({a}x):\ \text{the principal period}", "2*pi/{a}", "sin has period 2pi; divide by a.", "periodicity(sin(a*x),x)", a=(2, 20)),
  Q(r"f(x)=\tan({a}x):\ \text{the principal period}", "pi/{a}", "tan has period pi.", "periodicity(tan(a*x),x)", a=(2, 20)),
  Q(r"f\text{ periodic with period }{a},\ f(1)={b},\qquad f({1+2*a})", "{b}", "1 + 2a = 1 + 2T.", "b", a=(1, 20), b=(1, 20)),
  Q(r"f(x)=\cos^2 x:\ \text{the principal period}", "pi", "cos^2 x = (1 + cos 2x)/2.", "periodicity(cos(2*x),x)"),
  Q(r"f(x)=x-[x]:\ \text{the principal period}", "1", "The fractional part repeats with period 1.", "1"),
  Q(r"f(x)=\sin({a}x)+\cos({2*a}x):\ \text{the principal period}", "2*pi/{a}", "The least common multiple of 2pi/a and pi/a.", "periodicity(sin(a*x)+cos(2*a*x),x)", a=(2, 20)),
  Q(r"f\text{ periodic with period }{a},\ f(x)=x^2\text{ on }[0,{a}),\qquad f({a}+1)", "1", "f(a + 1) = f(1).", "1", a=(2, 20)),
  Q(r"f(x)=\sin\frac{x}{2}+\sin\frac{x}{3}:\ \text{the principal period}", "12*pi", "lcm(4pi, 6pi).", "periodicity(sin(x/2)+sin(x/3),x)"),
  Q(r"f(x+{a})=-f(x)\text{ for all }x:\ \text{one period of }f\text{ (the smallest one guaranteed)}", "2*{a}", "f(x + 2a) = -f(x + a) = f(x).", "2*a", a=(1, 20)),
)

F("algebra_symmetryfunctions-f1", REQ_FN,
  Q(r"f(x)=x^2-{2*a}x+{b}:\ \text{the axis of symmetry is }x=p,\qquad p", "{a}", "The vertex abscissa -b/(2a).", "a", a=(1, 20), b=(1, 20)),
  Q(r"f(x)=|x-{a}|:\ \text{the axis of symmetry is }x=p,\qquad p", "{a}", "f(a - x) = f(a + x).", "a", a=(1, 20)),
  Q(r"f(x)=(x+{a})^2:\ \text{the axis of symmetry is }x=p,\qquad p", "-{a}", "The vertex is at x = -a.", "-a", a=(1, 20)),
  Q(r"f(x)=x^2+mx+{b}\text{ has the axis of symmetry }x={a},\qquad m", "-2*{a}", "-m/2 = a.", "-2*a", a=(1, 20), b=(1, 20)),
  Q(r"f(x)=|x-{a}|+|x-{b}|:\ \text{the axis of symmetry is }x=p,\qquad p", "({a}+{b})/2", "The midpoint of a and b.", "Rational(a+b,2)", a=(1, 20), b=(1, 20)),
  Q(r"f(x)=(x-{a})(x-{b}):\ \text{the axis of symmetry is }x=p,\qquad p", "({a}+{b})/2", "The midpoint of the roots.", "Rational(a+b,2)", a=(1, 20), b=(1, 20)),
  Q(r"f(x)=x^4-{4*a}x^3+{6*a*a}x^2-{4*a**3}x:\ \text{the axis of symmetry is }x=p,\qquad p", "{a}", "f(x) = (x - a)^4 - a^4.", "a", a=(1, 9)),
  Q(r"f(x)=\cos\left(x-\frac{\pi}{{a}}\right):\ \text{the smallest positive }p\text{ with axis }x=p", "pi/{a}", "cos is symmetric about 0; shift by pi/a.", "pi/a", a=(2, 20)),
  Q(r"f\text{ has the axis }x={a},\ f({a}+{b})={c},\qquad f({a}-{b})", "{c}", "f(a - x) = f(a + x).", "c", a=(1, 20), b=(1, 20), c=(1, 20)),
)

F("algebra_symmetryfunctions-f2", REQ_FN,
  Q(r"f(x)=x^3:\ \text{the center of symmetry }M(p,q),\qquad p+q", "0", "f is odd: the center is the origin.", "0"),
  Q(r"f(x)=(x-{a})^3+{b}:\ \text{the center }M(p,q),\qquad p+q", "{a}+{b}", "Shift of x^3 by (a, b).", "a+b", a=(1, 20), b=(1, 20)),
  Q(r"f(x)=\frac{1}{x-{a}}+{b}:\ \text{the center }M(p,q),\qquad p\cdot q", "{a}*{b}", "Shift of 1/x by (a, b).", "a*b", a=(1, 20), b=(1, 20)),
  Q(r"f\text{ has the center }M({a},{b}),\ f({a}+1)={c},\qquad f({a}-1)", "2*{b}-{c}", "f(a - x) + f(a + x) = 2b.", "2*b-c", a=(1, 20), b=(1, 20), c=(1, 20)),
  Q(r"f(x)=\frac{{b}x+1}{x-{a}}:\ \text{the center }M(p,q),\qquad p+q", "{a}+{b}", "The asymptotes x = a and y = b meet at the center.", "a+b", a=(1, 20), b=(2, 20)),
  Q(r"f(x)=x^3-{3*a}x^2:\ \text{the center }M(p,q),\qquad p", "{a}", "The inflection point: f''(x) = 6x - 6a.", "solve(diff(x**3-3*a*x**2,x,2),x)[0]", a=(1, 20)),
  Q(r"f(x)=x^3-{3*a}x^2:\ \text{the center }M(p,q),\qquad q", "-2*{a}^3", "q = f(a).", "(x**3-3*a*x**2).subs(x,a)", a=(1, 9)),
  Q(r"f\text{ has the center }M({a},{b}),\qquad f({a}-{c})+f({a}+{c})", "2*{b}", "The defining relation.", "2*b", a=(1, 20), b=(1, 20), c=(1, 20)),
  Q(r"f(x)=\frac{x^2+{a}}{x}:\ \text{the center }M(p,q),\qquad p+q", "0", "f is odd: the center is the origin.", "0", a=(1, 20)),
)

# ---------------------------------------------------------------- composition laws
F("algebra_copositionlaws-f1", REQ_LAW,
  Q(LAW("x+y+{a}") + r"(1\circ 2)\circ 3", "6+2*{a}", "Compute 1 o 2 first.", "(1+2+a)+3+a", a=(1, 20)),
  Q(LAW("x+y-{a}") + r"1\circ(2\circ 3)-(1\circ 2)\circ 3", "0", "The law is associative.", "(1+(2+3-a)-a)-((1+2-a)+3-a)", a=(1, 20)),
  Q(LAW("xy") + r"({a}\circ {b})\circ 2", "2*{a}*{b}", "Ordinary multiplication.", "a*b*2", a=(1, 20), b=(1, 20)),
  Q(LAW("xy-{a}(x+y)+{a*a+a}") + r"(({a}+1)\circ({a}+2))\circ({a}+3)", "{a}+6", "x o y = (x - a)(y - a) + a, so the result is 1 * 2 * 3 + a.", "(lambda f: f(f(a+1,a+2),a+3))(lambda p,q: p*q-a*(p+q)+a*a+a)", a=(2, 9)),
  Q(LAW("x+y+xy") + r"(1\circ 1)\circ 1", "7", "x o y = (x + 1)(y + 1) - 1, so the result is 2^3 - 1.", "((1+1+1)+1+(1+1+1)*1)"),
  Q(LAW("x+y+{a}xy") + r"(x\circ y)\circ z-x\circ(y\circ z)\text{ at }x=1,y=2,z=3", "0", "The law is associative for every a.", "((1+2+a*2)+3+a*(1+2+a*2)*3)-(1+(2+3+a*6)+a*1*(2+3+a*6))", a=(2, 20)),
  Q(LAW("x+y-xy") + r"\underbrace{2\circ 2\circ\dots\circ 2}_{{a}\text{ terms}}", "1-(-1)^{a}", "1 - x o y = (1 - x)(1 - y), so the result is 1 - (1 - 2)^a.", "1-(-1)**a", a=(1, 20)),
  Q(LAW("xy-{a}x-{a}y+{a*a+a}") + r"({a}+2)\circ({a}+2)\circ({a}+2)", "{a}+8", "x o y = (x - a)(y - a) + a; the result is 2^3 + a.", "a+8", a=(2, 9)),
  Q(LAW(r"\sqrt[3]{x^3+y^3}") + r"1\circ 1\circ 1", "cbrt(3)", "x o y o z = cbrt(x^3 + y^3 + z^3).", "real_root(3,3)"),
)

F("algebra_copositionlaws-f2", REQ_LAW,
  Q(LAW("xy+{a}(x+y)") + r"2\circ 3-3\circ 2", "0", "The rule is symmetric in x and y.", "0", a=(2, 20)),
  Q(LAW("x+y+{a}") + r"{b}\circ{c}", "{b}+{c}+{a}", "Substitute.", "b+c+a", a=(1, 20), b=(1, 20), c=(1, 20)),
  Q(LAW("2x+my") + r"\text{commutative},\qquad m", "2", "x o y = y o x forces m = 2.", "2"),
  Q(LAW("xy+mx+{a}y") + r"\text{commutative},\qquad m", "{a}", "Compare the coefficients of x and y.", "a", a=(2, 20)),
  Q(LAW("x+y-xy") + r"{a}\circ{b}", "{a}+{b}-{a}*{b}", "Substitute.", "a+b-a*b", a=(1, 20), b=(1, 20)),
  Q(LAW("mx+{a}y+xy") + r"\text{commutative},\qquad m", "{a}", "m x + a y = a x + m y for all x, y.", "a", a=(2, 20)),
  Q(LAW(r"x^2+y^2-{a}xy") + r"1\circ {b}", "1+{b}^2-{a}*{b}", "Substitute.", "1+b*b-a*b", a=(2, 20), b=(1, 20)),
  Q(LAW("(m-1)x+(2m-{a+1})y") + r"\text{commutative},\qquad m", "{a}", "m - 1 = 2m - a - 1.", "a", a=(1, 20)),
  Q(LAW("xy+m^2x+{a*a}y") + r"\text{commutative},\ m<0,\qquad m", "-{a}", "m^2 = a^2.", "-a", a=(1, 20)),
)

F("algebra_copositionlaws-f3", REQ_LAW,
  Q(LAW("x+y-{a}") + r"\text{the identity element }e", "{a}", "x + e - a = x.", "solve(x+t-a-x,t)[0]", a=(1, 20)),
  Q(LAW("x+y+{a}") + r"\text{the identity element }e", "-{a}", "x + e + a = x.", "-a", a=(1, 20)),
  Q(LAW("xy") + r"\text{the identity element on }\mathbb{R}", "1", "x * 1 = x.", "1"),
  Q(LAW("xy-{a}x-{a}y+{a*a+a}") + r"\text{the identity element }e", "{a}+1", "x o y = (x - a)(y - a) + a: e - a = 1.", "solve(expand(x*t-a*x-a*t+a*a+a-x).coeff(x,1),t)[0]", a=(2, 20)),
  Q(LAW("x+y+xy") + r"\text{the identity element }e", "0", "x + e + xe = x for all x gives e = 0.", "0"),
  Q(LAW("xy+{a}x+{a}y+{a*a-a}") + r"\text{the identity element }e", "1-{a}", "x o y = (x + a)(y + a) - a, so e + a = 1.", "1-a", a=(2, 20)),
  Q(LAW(r"\frac{xy}{{a}}") + r"\text{on }(0,\infty):\ \text{the identity element }e", "{a}", "xe/a = x.", "a", a=(2, 20)),
  Q(LAW(r"\sqrt{x^2+y^2-{a*a}}") + r"\text{on }[{a},\infty):\ \text{the identity element}", "{a}", "x^2 + e^2 - a^2 = x^2.", "a", a=(1, 20)),
  Q(LAW("x+y-{a}") + r"\text{on }\mathbb{Z}:\ e\circ e\circ e", "{a}", "e o e = e.", "a", a=(1, 20)),
)

F("algebra_copositionlaws-f4", REQ_LAW,
  Q(LAW("xy-{a}x-{a}y+{a*a+a}") + r"\text{the absorbing element}", "{a}", "x o y = (x - a)(y - a) + a: x o a = a.", "a", a=(2, 20)),
  Q(LAW("xy") + r"\text{the absorbing element on }\mathbb{R}", "0", "x * 0 = 0.", "0"),
  Q(LAW("xy+{a}x+{a}y+{a*a-a}") + r"\text{the absorbing element}", "-{a}", "x o y = (x + a)(y + a) - a.", "-a", a=(2, 20)),
  Q(LAW("x+y+xy") + r"\text{the absorbing element}", "-1", "x o y = (x + 1)(y + 1) - 1.", "-1"),
  Q(LAW("x+y-xy") + r"\text{the absorbing element}", "1", "1 - x o y = (1 - x)(1 - y).", "1"),
  Q(LAW("xy-{a}x-{a}y+{a*a+a}") + r"{a}\circ {b}\circ {c}", "{a}", "a is absorbing.", "a", a=(2, 20), b=(1, 20), c=(1, 20)),
  Q(LAW("2xy-{2*a}x-{2*a}y+{2*a*a+a}") + r"\text{the absorbing element}", "{a}", "x o y = 2(x - a)(y - a) + a.", "a", a=(1, 20)),
  Q(LAW("xy-{a+b}x-{a+b}y+m") + r"\text{has the absorbing element }{a+b},\qquad m", "({a}+{b})^2+{a}+{b}", "x o y = (x - c)(y - c) + c requires m = c^2 + c.", "(a+b)**2+a+b", a=(1, 9), b=(1, 9)),
  Q(LAW("xy-{a}x-{a}y+{a*a+a}") + r"1\circ 2\circ 3\circ\dots\circ {2*a}", "{a}", "The factor a appears and absorbs everything.", "a", a=(2, 9)),
)

F("algebra_copositionlaws-f5", REQ_LAW,
  Q(LAW("x+y") + r"\text{the inverse of }{a}", "-{a}", "x + x' = 0.", "-a", a=(1, 20)),
  Q(LAW("x+y-{a}") + r"\text{the inverse of }{b}", "2*{a}-{b}", "e = a; b + x' - a = a.", "2*a-b", a=(1, 20), b=(1, 20)),
  Q(LAW("xy") + r"\text{on }\mathbb{R}^*:\ \text{the inverse of }{a}", "1/{a}", "x x' = 1.", "Rational(1,a)", a=(1, 20)),
  Q(LAW("x+y+{a}") + r"\text{the inverse of }{b}", "-2*{a}-{b}", "e = -a; b + x' + a = -a.", "-2*a-b", a=(1, 20), b=(1, 20)),
  Q(LAW("xy-{a}x-{a}y+{a*a+a}") + r"\text{on }({a},\infty):\ \text{the inverse of }{a+2}", "{a}+1/2", "(x - a)(x' - a) = 1 with e = a + 1.", "a+Rational(1,2)", a=(2, 20)),
  Q(LAW("x+y+xy") + r"\text{the inverse of }{a}", "-{a}/({a}+1)", "(x + 1)(x' + 1) = 1.", "Rational(-a,a+1)", a=(1, 20)),
  Q(LAW(r"\frac{xy}{{a}}") + r"\text{on }(0,\infty):\ \text{the inverse of }{b}", "{a}^2/{b}", "e = a; x x'/a = a.", "Rational(a*a,b)", a=(2, 20), b=(1, 20)),
  Q(LAW("x+y-{a}") + r"x\circ x'=e,\ x+x'=\,?", "2*{a}", "x' = 2a - x.", "2*a", a=(1, 20)),
  Q(LAW("xy+{a}x+{a}y+{a*a-a}") + r"\text{on }(-{a},\infty):\ \text{the inverse of }{1-a}+{b}", "1/(1+{b})-{a}", "x o y = (x + a)(y + a) - a, e = 1 - a; (x + a)(x' + a) = 1.", "Rational(1,1+b)-a", a=(2, 9), b=(1, 9)),
)

F("algebra_copositionlaws-f6", REQ_LAW,
  Q(LAW("x+y-{a}") + r"\text{on }\mathbb{Z}:\ {b}\circ{c}", "{b}+{c}-{a}", "The result is again an integer.", "b+c-a", a=(1, 20), b=(1, 20), c=(1, 20)),
  Q(LAW("xy-{a}x-{a}y+{a*a+a}") + r"H=({a},\infty)\text{ is closed}:\ ({a}+1)\circ({a}+2)", "{a}+2", "(x - a)(y - a) + a > a.", "1*2+a", a=(2, 20)),
  Q(LAW("xy") + r"H=[-1,1]\text{ is closed}:\ \max_{x,y\in H} x\circ y", "1", "|xy| <= 1.", "1"),
  Q(LAW("x+y-xy") + r"H=(-\infty,1)\text{ is closed}:\ \frac{1}{2}\circ\frac{1}{2}", "3/4", "1 - x o y = (1 - x)(1 - y) > 0.", "Rational(3,4)"),
  Q(LAW("xy+{a}x+{a}y+{a*a-a}") + r"H=(-{a},\infty)\text{ is closed}:\ (1-{a})\circ(1-{a})", "1-{a}", "x o y + a = (x + a)(y + a) > 0; 1 - a is the identity.", "1-a", a=(2, 20)),
  Q(LAW(r"\frac{x+y}{1+xy}") + r"H=(-1,1)\text{ is closed}:\ \frac{1}{2}\circ\frac{1}{2}", "4/5", "1/(1 + 1/4).", "Rational(4,5)"),
  Q(LAW("x+y+{a}") + r"H=[m,\infty)\text{ is closed}:\ \text{the smallest }m", "-{a}", "m + m + a >= m gives m >= -a.", "-a", a=(1, 20)),
  Q(LAW("xy-{a}x-{a}y+{a*a+a}") + r"H=[m,\infty)\text{ with }m\ge {a}\text{ is closed}:\ \text{the smallest }m", "{a}", "(x - a)(y - a) + a >= a for x, y >= a.", "a", a=(2, 20)),
  Q(LAW(r"\frac{x+y}{1+xy}") + r"H=(-1,1):\ \frac{1}{2}\circ\frac{1}{3}\circ\frac{1}{4}", "9/11", "First 1/2 o 1/3 = 5/7.", "(Rational(5,7)+Rational(1,4))/(1+Rational(5,28))"),
)

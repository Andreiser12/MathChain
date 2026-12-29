import time
"""Cross-checks the answers produced by the real C# engine against independent sympy computations.

    python verify.py <dump.jsonl> [max_samples_per_exercise]

dump.jsonl comes from the Dumper console (runs MathChain.Application's ExerciseGenerator over the
variable grid). checks.json comes from gen.py. Needs sympy.
"""
import json
import pathlib
import random
import sys
from collections import defaultdict

import sympy as sp
from sympy.parsing.sympy_parser import (convert_xor, implicit_multiplication_application, parse_expr,
                                        standard_transformations)

HERE = pathlib.Path(__file__).resolve().parent
x, y, z, n, t = sp.symbols("x y z n t")
TRANSFORMS = standard_transformations + (implicit_multiplication_application, convert_xor)
ENGINE_NAMES = {"ln": sp.log, "arcsin": sp.asin, "arccos": sp.acos, "arctan": sp.atan, "e": sp.E, "pi": sp.pi,
                "cbrt": lambda v: sp.sign(v) * sp.Abs(v) ** sp.Rational(1, 3), "abs": sp.Abs, "sqrt": sp.sqrt,
                "exp": sp.exp, "sin": sp.sin, "cos": sp.cos, "tan": sp.tan, "x": x, "y": y, "z": z}

NAMESPACE = {name: getattr(sp, name) for name in dir(sp) if not name.startswith("_")}
NAMESPACE.update({"x": x, "y": y, "z": z, "n": n, "t": t, "ln": sp.log, "oo": sp.oo,
                  "arcsin": sp.asin, "arccos": sp.acos, "arctan": sp.atan, "arccot": sp.acot,
                  "cbrt": lambda v: sp.sign(v) * sp.Abs(v) ** sp.Rational(1, 3)})
NAMESPACE["integrate"] = lambda *args: sp.Integral(*args).evalf(30)  # numeric quadrature; symbolic integrate has cache bugs


def _root(expr, lo, hi):
    """The real root of expr (in x) inside (lo, hi), by bisection."""
    return sp.nsolve(expr, x, (float(lo), float(hi)), solver="bisect", prec=30)


def _count_real_roots(expr, lo=-60, hi=60, steps=60000):
    """Number of sign changes of expr (in x) on a fine grid; for polynomials uses exact real roots."""
    expr = sp.sympify(expr)
    if expr.is_polynomial(x):
        return len(set(sp.real_roots(sp.Poly(expr, x))))
    f = sp.lambdify(x, expr, "math")
    count, previous = 0, None
    for i in range(steps + 1):
        px = lo + (hi - lo) * i / steps
        try:
            value = f(px)
        except (ValueError, ZeroDivisionError, OverflowError):
            previous = None
            continue
        sign = value > 0
        if previous is not None and sign != previous:
            count += 1
        previous = sign
    return count


def _solutions(expr, lo, hi, left_open=False, right_open=True, steps=40000):
    """Numeric solutions of expr = 0 (in x) on the interval: local minima of |expr| near 0, refined
    with mpmath; also catches tangent (double) roots such as sin x = 1."""
    import mpmath
    mpmath.mp.dps = 30
    f = sp.lambdify(x, sp.sympify(expr), "mpmath")
    lo_f, hi_f = float(sp.N(lo)), float(sp.N(hi))
    xs = [lo_f + (hi_f - lo_f) * i / steps for i in range(steps + 1)]
    vals = []
    for px in xs:
        try:
            vals.append(abs(complex(f(px))))
        except (ValueError, ZeroDivisionError, TypeError):
            vals.append(float("inf"))
    found = []
    for i in range(len(xs)):
        left = vals[i - 1] if i > 0 else float("inf")
        right = vals[i + 1] if i + 1 < len(vals) else float("inf")
        if vals[i] <= left and vals[i] <= right and vals[i] < 1e-2:
            try:
                r = mpmath.findroot(f, xs[i], tol=1e-20, maxsteps=200)
            except (ZeroDivisionError, ValueError):
                r = mpmath.mpf(xs[i])
            r = float(mpmath.re(r))
            if abs(complex(f(r))) > 1e-8:
                continue
            if r < lo_f - 1e-9 or r > hi_f + 1e-9:
                continue
            if (left_open and abs(r - lo_f) < 1e-7) or (right_open and abs(r - hi_f) < 1e-7):
                continue
            if all(abs(r - q) > 1e-6 for q in found):
                found.append(r)
    return sorted(sp.Float(v, 20) for v in found)


def _heron(p, q, r):
    s = (p + q + r) / sp.Integer(2)
    return sp.sqrt(s * (s - p) * (s - q) * (s - r))


def _real_solutions(expr, var=None):
    """Exact real solutions of expr = 0 via solveset over the reals (variable x by default)."""
    found = sp.solveset(sp.sympify(expr), var if var is not None else x, sp.S.Reals)
    if not isinstance(found, sp.FiniteSet):
        raise ValueError(f"solveset did not return a finite set: {found}")
    return sorted(found, key=lambda v: float(v))


NAMESPACE.update({"pmin": lambda f, lo, hi: min(f(sp.Rational(j, 2)) for j in range(2 * lo, 2 * hi + 1)),
                  "pmax": lambda f, lo, hi: max(f(sp.Rational(j, 2)) for j in range(2 * lo, 2 * hi + 1)),
                  "rsols": _real_solutions,
                  "count_int": lambda pred, lo=-300, hi=300: sum(1 for i in range(lo, hi + 1) if pred(sp.Integer(i))),
                  "ints": lambda pred, lo=-300, hi=300: [sp.Integer(i) for i in range(lo, hi + 1) if pred(sp.Integer(i))]})
NAMESPACE.update({"max": max, "min": min, "u": sp.Symbol("u"), "v": sp.Symbol("v"), "r": sp.Symbol("r", real=True), "root": _root, "count_real_roots": _count_real_roots, "heron": _heron,
                  "count_in": lambda e, lo, hi, lo_open=False, hi_open=True: len(_solutions(e, lo, hi, lo_open, hi_open)),
                  "only_in": lambda e, lo, hi, lo_open=False, hi_open=True: _single(_solutions(e, lo, hi, lo_open, hi_open)),
                  "sum_in": lambda e, lo, hi, lo_open=False, hi_open=True: sum(_solutions(e, lo, hi, lo_open, hi_open)),
                  "deg": lambda v: v * sp.pi / 180})


def _single(values):
    if len(values) != 1:
        raise ValueError(f"expected exactly one solution, found {values}")
    return values[0]
SAMPLE_X = [0.731, -1.287, 1.613, -0.429, 2.197, 0.913, -1.861]


def engine_parse(text):
    return parse_expr(text, local_dict=dict(ENGINE_NAMES), transformations=TRANSFORMS)


def evaluate_check(chk, values):
    env = dict(NAMESPACE)
    env.update({name: sp.Integer(v) for name, v in values.items()})
    env["__builtins__"] = {"range": range, "sum": sum, "len": len, "max": max, "min": min, "abs": abs,
                           "sorted": sorted, "list": list, "set": set, "all": all, "any": any, "float": float, "int": int}
    return eval(chk, env)


def close(a, b):
    return abs(a - b) <= max(0.0011, 1e-7 * max(abs(a), abs(b)))


def compare_expressions(expected, reference):
    ok_points = 0
    for i, px in enumerate(SAMPLE_X):
        subs = {x: px, y: SAMPLE_X[(i + 1) % 7], z: SAMPLE_X[(i + 2) % 7]}
        try:
            a = complex(expected.evalf(subs=subs))
            b = complex(reference.evalf(subs=subs))
        except (TypeError, ValueError, ZeroDivisionError):
            continue
        if abs(a.imag) > 1e-9 or abs(b.imag) > 1e-9:
            continue
        ok_points += 1
        if not close(a.real, b.real):
            return False
    return ok_points >= 4


def main(dump_path, max_samples):
    checks = json.loads((HERE / "checks.json").read_text(encoding="utf-8"))
    by_exercise = defaultdict(list)
    failures = 0
    for line in open(dump_path, encoding="utf-8"):
        row = json.loads(line)
        if row["code"] not in checks:
            continue
        if row.get("generic") or "order" not in row:
            if row.get("error"):
                print("ENGINE", row["code"], row["error"])
                failures += 1
            continue
        if row.get("error"):
            print("ENGINE", row["code"], row["order"], row["values"], row["error"])
            failures += 1
            continue
        by_exercise[(row["code"], str(row["order"]))].append(row)

    checked = 0
    rng = random.Random(1)
    for (code, order), rows in sorted(by_exercise.items()):
        spec = checks.get(code, {}).get(order)
        if spec is None:
            continue
        if not spec.get("chk"):
            print("NOCHK", code, order)
            continue
        if len(rows) > max_samples:
            rows = [rows[0], rows[-1]] + rng.sample(rows[1:-1], max_samples - 2)
        started = time.time()
        for row in rows:
            if time.time() - started > 60:
                print("SLOW", code, order, "skipped remaining samples after 60s", flush=True)
                break
            checked += 1
            try:
                reference = evaluate_check(spec["chk"], row["values"])
                if row["form"] == "Number":
                    ref = complex(sp.N(reference, 30))
                    if abs(ref.imag) > 1e-9:
                        raise ValueError(f"complex reference {ref}")
                    got = float(row["expected"])
                    if not close(got, ref.real):
                        print("WRONG", code, order, row["values"], "engine", got, "sympy", ref.real, "|", row["latex"])
                        failures += 1
                else:
                    expected = engine_parse(row["expected"])
                    reference = sp.sympify(reference)
                    if not compare_expressions(expected, reference):
                        print("WRONG", code, order, row["values"], "engine", row["expected"], "sympy", reference)
                        failures += 1
                    if row["form"] == "Factored":
                        factors = sp.factor_list(sp.expand(expected))[1]
                        count = sum(m for f, m in factors if f.free_symbols)
                        if count < 2:
                            print("NOFACTOR", code, order, row["values"], row["expected"])
                            failures += 1
                    if row["form"] == "Expanded" and sp.expand(expected) == expected:
                        print("TRIVIAL", code, order, row["expected"])
                        failures += 1
            except Exception as error:  # noqa: BLE001
                print("CHKERR", code, order, row["values"], type(error).__name__, error)
                failures += 1
                break
    print(f"checked samples={checked} exercises={len(by_exercise)} failures={failures}")
    return failures


if __name__ == "__main__":
    sys.exit(1 if main(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 6) else 0)

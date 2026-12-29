"""Small DSL for writing parametric practice exercises.

Each formula gets exactly 9 exercises: 3 Easy, 3 Medium, 3 Hard (by position).

    F("algebra_powers-f1", "Calculate:",
      X(r"{a}^0 + {b}^0", "2", "Any nonzero number to the power 0 is 1.", chk="2", a=(2, 9), b=(2, 9)),
      ...)

X(latex, answer, hint, chk=None, req=None, **variables)
  latex   - LaTeX shown to the student; {a}, {b}, {a+b} ... are substituted.
  answer  - the engine's answer definition (wolframQuery): a number expression, or
            "expand ...", "factor ...", "simplify ..." with an expression in x, y, z.
  hint    - short hint ({a} placeholders allowed).
  chk     - independent sympy expression in a, b, c, d, k, m (and x for expression forms),
            used only by verify.py to cross-check the answer. Not exported.
  req     - requirement text; defaults to the formula's requirement.
  variables - name=(min, max) integer ranges. Allowed names: a, b, c, d, k, m.
"""

ALLOWED_VARIABLES = set("abcdkm")
DIFFICULTIES = ["Easy"] * 3 + ["Medium"] * 3 + ["Hard"] * 3

FORMULAS = {}


import re as _re


def _plain_hint(hint):
    """Hints are plain text: a brace group that is not a {placeholder} becomes (...), so the
    engine does not try (and fail) to substitute it."""
    def fix(match):
        inner = match.group(1)
        if _re.fullmatch(r"[abcdkm0-9+\-*/() ]+", inner) and _re.search(r"[abcdkm]", inner):
            return match.group(0)
        return "(" + inner + ")"
    return _re.sub(r"\{([^{}]*)\}", fix, hint)


_COEFFICIENT = r"\{[0-9* ]*\b%s\b[%s0-9* ]*\}(?=[A-Za-z(]|\\(?:sin|cos|tan|ln|log|sqrt|pi|left\())"


def _no_unit_coefficients(latex, variables):
    """A variable written as a coefficient ({a}x, {a}\\sin x, ...) starts at 2, so the page never
    shows 1x or -1x."""
    fixed = {}
    for name, (lo, hi) in variables.items():
        if lo == 1 and hi >= 2 and _re.search(_COEFFICIENT % (name, name), latex):
            lo = 2
        fixed[name] = (lo, hi)
    return fixed


class X:
    def __init__(self, latex, answer, hint, chk=None, req=None, **variables):
        for name, rng in variables.items():
            if name not in ALLOWED_VARIABLES:
                raise ValueError(f"variable '{name}' is not allowed (use a, b, c, d, k, m)")
            if not (isinstance(rng, tuple) and len(rng) == 2 and rng[0] <= rng[1]):
                raise ValueError(f"variable '{name}' needs a (min, max) tuple")
        self.latex = latex
        self.answer = answer
        self.hint = _plain_hint(hint)
        self.chk = chk
        self.req = req
        self.variables = _no_unit_coefficients(latex, variables)


def F(code, requirement, *exercises):
    if len(exercises) != 9:
        raise ValueError(f"{code}: expected 9 exercises, got {len(exercises)}")
    if code in FORMULAS:
        raise ValueError(f"{code}: defined twice")
    if "evaluate at x = 1" in requirement.lower():
        raise ValueError(f"{code}: legacy requirement text is replaced by the engine")
    FORMULAS[code] = (requirement, list(exercises))


def export(code):
    requirement, exercises = FORMULAS[code]
    out = []
    for index, ex in enumerate(exercises):
        req = ex.req or requirement
        if "evaluate at x = 1" in req.lower():
            raise ValueError(f"{code}#{index + 1}: legacy requirement text is replaced by the engine")
        out.append({
            "difficulty": DIFFICULTIES[index],
            "order": index + 1,
            "requirement": req,
            "isRandom": True,
            "variables": {name: [lo, hi] for name, (lo, hi) in ex.variables.items()},
            "latexTemplate": ex.latex,
            "wolframQuery": ex.answer,
            "hint": ex.hint,
            "solutionIpfs": None,
        })
    return out


def checks(code):
    _, exercises = FORMULAS[code]
    return {str(i + 1): {"chk": ex.chk, "answer": ex.answer} for i, ex in enumerate(exercises)}

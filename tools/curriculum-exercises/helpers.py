"""Shorthands on top of exlib.X for the common exercise shapes."""
from exlib import X

NUM = " You can type e^2, ln(3), pi/4, sqrt(2), 3/4 or a decimal number."
REQ_INT = "Calculate the definite integral." + NUM
REQ_DER = "Calculate f'(x_0) for the given function and point." + NUM
REQ_LIM = "Calculate the limit." + NUM
REQ_NUM = "Calculate the value." + NUM


def I(integrand_tex, lo_tex, hi_tex, answer, hint, integrand, lo, hi, req=None, chk=None, **v):
    """Definite integral: integral from lo to hi of integrand dx."""
    latex = r"\int_{" + lo_tex + "}^{" + hi_tex + "} " + integrand_tex + r" \,dx"
    return X(latex, answer, hint, chk=chk or f"integrate({integrand},(x,{lo},{hi}))", req=req or REQ_INT, **v)


def D(f_tex, x0_tex, answer, hint, f, x0, req=None, **v):
    """Derivative at a point: f(x) = ..., find f'(x0)."""
    latex = r"f(x)=" + f_tex + r",\qquad f'\left(" + x0_tex + r"\right)=\,?"
    return X(latex, answer, hint, chk=f"diff({f},x).subs(x,{x0})", req=req or REQ_DER, **v)


def L(limit_tex, answer, hint, chk, req=None, **v):
    """Limit; chk is a full sympy expression, e.g. limit(sin(a*x)/x, x, 0)."""
    return X(limit_tex, answer, hint, chk=chk, req=req or REQ_LIM, **v)


def N(latex, answer, hint, chk, req=None, **v):
    """Plain numeric answer."""
    return X(latex, answer, hint, chk=chk, req=req or REQ_NUM, **v)

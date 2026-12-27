"""Checks for the determinant lemma in omega5-proof-en.md (Section 1) and the
exponent bookkeeping of Section 3.  Requires: sympy, mpmath.

These are supporting checks, not a proof and not a search for terms of A235334.
"""
import random

import sympy as sp
from mpmath import mp, mpf, matrix, det, binomial

mp.dps = 300  # entries are 1 + tiny, so the determinant needs very high working precision


def delta(v):
    r = mpf(1)
    for i in range(len(v)):
        for j in range(i + 1, len(v)):
            r *= v[j] - v[i]
    return r


def box_integral_identity(m):
    """Integral of the Vandermonde product over [u1,u2] x ... x [u_{m-1},u_m]
    equals Delta(u)/(m-1)!  (exact, symbolic)."""
    u = sp.symbols("u1:%d" % (m + 1))
    z = sp.symbols("z1:%d" % m)
    integrand = sp.Integer(1)
    for i in range(m - 1):
        for j in range(i + 1, m - 1):
            integrand *= z[j] - z[i]
    for i in range(m - 1):
        integrand = sp.integrate(integrand, (z[i], u[i], u[i + 1]))
    d = sp.Integer(1)
    for i in range(m):
        for j in range(i + 1, m):
            d *= u[j] - u[i]
    return sp.simplify(sp.expand(integrand) - sp.expand(d) / sp.factorial(m - 1)) == 0


def constant(m, alpha):
    return sp.prod([abs(sp.binomial(alpha, j)) for j in range(m)])


def lemma_random_test(m, alpha, trials=4000, seed=1):
    """Random test of (1): constant sign, non-vanishing, |D| <= C * Delta(x) * Delta(y)."""
    random.seed(seed)
    c = mpf(1)
    for j in range(m):
        c *= abs(binomial(alpha, j))
    signs, worst = set(), mpf(0)
    for _ in range(trials):
        sx = 10 ** random.uniform(-6, 6)
        sy = 10 ** random.uniform(-8, 4)
        x = sorted(mpf(random.random()) * sx for _ in range(m))
        y = sorted(mpf(random.random()) * sy for _ in range(m))
        d = det(matrix([[(1 + x[i] * y[j]) ** alpha for j in range(m)] for i in range(m)]))
        bound = c * delta(x) * delta(y)
        if bound == 0:
            continue
        signs.add(1 if d > 0 else (-1 if d < 0 else 0))
        worst = max(worst, abs(d) / bound)
    return signs, worst


if __name__ == "__main__":
    for m in (3, 4):
        assert box_integral_identity(m)
        print("box integral identity holds for m =", m)

    # the four constants C_m(alpha) used in the proof, as exact rationals
    exact = {
        (4, sp.Rational(1, 2)): sp.Rational(1, 256),
        (3, sp.Rational(-1, 2)): sp.Rational(3, 16),
        (2, sp.Rational(-3, 2)): sp.Rational(3, 2),
        (1, sp.Rational(-5, 2)): sp.Integer(1),
    }
    for (m, alpha), value in exact.items():
        assert constant(m, alpha) == value, (m, alpha, constant(m, alpha))
        print("C_%d(%s) = %s (exact)" % (m, alpha, value))

    for m, alpha in [(4, mpf(1) / 2), (3, -mpf(1) / 2), (2, -mpf(3) / 2)]:
        signs, worst = lemma_random_test(m, alpha)
        assert len(signs) == 1 and 0 not in signs, signs
        assert worst <= 1, worst
        print("m=%d alpha=%s: one sign %s, max |D|/(C*Dx*Dy) = %s" % (m, alpha, signs, mp.nstr(worst, 15)))

    # Section 3: X^5 * Y^6 / Q^44
    p = sp.symbols("p1:7", positive=True)
    h = sp.Rational(1, 2)
    X = (p[0] * p[1]) ** (3 * h) * (p[2] * p[3]) ** (7 * h) * (p[4] * p[5]) ** (11 * h)
    a = [1, p[0], p[1], p[0] * p[1]]
    b = [1, p[2], p[3], p[4]]
    Y = (a[1] * b[1]) ** (3 * h) * (a[2] * b[2]) ** (7 * h) * (a[3] * b[3]) ** (11 * h)
    Q = sp.prod(p)
    ratio = sp.simplify(X ** 5 * Y ** 6 / Q ** 44)
    expected = (p[0] / p[3]) ** (11 * h) * (p[1] / p[2]) ** (35 * h) * (p[4] / p[5]) ** (33 * h)
    assert sp.simplify(ratio / expected) == 1
    print("X^5 Y^6 / Q^44 =", ratio)
    print("all checks passed")

"""Random test of the analytic part of inequality (2) in omega5-proof-en.md:

    |det Z| <= Delta(a^2) * Delta(b^2) / (256 * n^4 * sqrt(prod a_i b_i)),
    Z_ij = sqrt(a_i b_j + n / (a_i b_j)),

for random increasing positive integers a, b and real n >= a_4 b_4, and that det Z != 0.

Scope: n is a random real number here, so Z is not an integer matrix.  The test covers the
upper bound and the non-vanishing only.  The lower bound 1 <= |det Z| is not tested: in the proof
it follows because P(n) makes every entry of Z an integer and the lemma gives det Z != 0.  Requires: mpmath.
"""
import random

from mpmath import mp, mpf, matrix, det, sqrt

mp.dps = 80


def delta(v):
    r = mpf(1)
    for i in range(len(v)):
        for j in range(i + 1, len(v)):
            r *= v[j] - v[i]
    return r


if __name__ == "__main__":
    random.seed(7)
    worst = mpf(0)
    trials = 6000
    for _ in range(trials):
        a = sorted(random.sample(range(1, 10 ** random.randint(1, 9) + 5), 4))
        b = sorted(random.sample(range(1, 10 ** random.randint(1, 9) + 5), 4))
        n = mpf(a[3] * b[3]) * mpf(10) ** random.uniform(0, 12)
        Z = matrix([[sqrt(mpf(a[i] * b[j]) + n / (a[i] * b[j])) for j in range(4)] for i in range(4)])
        d = abs(det(Z))
        prod = mpf(1)
        for i in range(4):
            prod *= mpf(a[i]) * b[i]
        bound = delta([mpf(x) ** 2 for x in a]) * delta([mpf(x) ** 2 for x in b]) / (256 * n ** 4 * sqrt(prod))
        assert d > 0
        worst = max(worst, d / bound)
    assert worst <= 1
    print("tests:", trials, " max |det Z| / bound =", mp.nstr(worst, 20), "(<= 1)")

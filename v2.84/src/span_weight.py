"""Direct interior-chord weights and fixed-span rational laws on odd unit-arm stars."""
from functools import cache, lru_cache
from fractions import Fraction
from math import comb, factorial, perm, prod


# Neighboring star sizes reuse the same falling factorials at a fixed span.
falling = lru_cache(maxsize=8192)(perm)


def weight(k, span, *, falling=falling):
    """Sum the three first-cut contributions in a single pass over the moves."""
    if k < 5 or k % 2 == 0 or not 1 <= span <= k - 4:
        raise ValueError("expected odd k >= 5 and 1 <= span <= k-4")
    m, d = k // 2, span
    n = 2*m
    placements = falling(n - 3, d)
    total = 0
    for s in range(2, m + 2):
        b = m + 1 - s
        q = s - 2
        later = 2*b
        total += q * 8*d*(n-d-2) * falling(later, d-1)
        if b == 0:
            continue
        early = 4*(placements - falling(later-1, d))
        early += 8*(later-1)*(placements - falling(later-2, d))
        internal = 16*d*falling(later, d)
        total += b * (early + q*internal)
        if d >= 2:
            total += b*q*(2*q-1)*8*d*(d-1)*falling(later-1, d-2)
    value, remainder = divmod(factorial(n-3-d)*total, 2**m)
    if remainder:
        raise ArithmeticError("nonintegral weight")
    return value


def denominator(m, span):
    return prod(2*m-2*j+1 for j in range(1, (span+3)//2+1))


def limit(span):
    if span < 1:
        raise ValueError("expected positive span")
    return Fraction(2, 3) - Fraction(4, (span+2)*(span+3))


@cache
def coefficients(span):
    """Newton coefficients of Q_d(m) W/C at m0 = ceil((d+3)/2)."""
    if span < 1:
        raise ValueError("expected positive span")
    order = (span+3)//2
    m0 = (span+4)//2
    row = []
    for m in range(m0, m0 + order + 1):
        c = factorial(2*m) // 2**m
        row.append(Fraction(denominator(m, span)*weight(2*m+1, span), c))
    result = []
    while row:
        result.append(row[0])
        row = [b-a for a, b in zip(row, row[1:])]
    return tuple(result)


def normalized_weight(m, span):
    """Evaluate the rational law for the number of moves parameter m."""
    m0 = (span+4)//2
    if span < 1 or m < m0:
        raise ValueError("interior chord does not exist at this size")
    numerator = sum(c*comb(m-m0, t) for t, c in enumerate(coefficients(span)))
    return numerator / denominator(m, span)

"""Exact first-order error for an interior backward chord. All arithmetic is rational."""
from fractions import Fraction
from math import comb, factorial, perm

SMALL = {
    1: ((2, -12), (3, -48)),
    2: ((3, 54),),
    3: ((3, 12), (4, 128)),
    4: ((4, 320), (5, 600)),
    5: ((4, 120), (5, 1800), (6, 2304)),
}


def newton_terms(d):
    """Nonzero (j, coefficient of binom(m,j)) for the cleared error F-R."""
    if d < 1:
        raise ValueError("the span must be positive")
    if d in SMALL:
        yield from SMALL[d]
        return
    for j in range((d + 4) // 2, d + 2):
        p, q = 2*j - d - 3, d + 1 - j
        def choose(index):
            return comb(j-4, index) if 0 <= index <= j-4 else 0
        value = ((p+5*q)*choose(q) + 8*q*choose(q-1) + (4*q-3)*choose(q-2))
        yield j, 2**p * j * (d+1) * value


def first_order(m, d):
    if d < 1 or 2*m < d+3:
        raise ValueError("the chord does not exist")
    return Fraction(2, 3) - Fraction(4, (d+2)*(d+3)) + Fraction(d+4, 4*m*(d+2))


def gap(m, d):
    """F_d(m) minus R_d(m)."""
    if d < 1 or 2*m < d+3:
        raise ValueError("the chord does not exist")
    total = sum(coeff * comb(m, j) for j, coeff in newton_terms(d) if j <= m)
    return Fraction(total * factorial(d), 2*m * perm(2*m, d+3))

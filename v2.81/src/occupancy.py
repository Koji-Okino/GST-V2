"""Exact error from the number of complete pairs in a sample of endpoint slots."""
from fractions import Fraction
from math import comb, perm

from gap import gap


def occupied_pairs(pairs, chosen):
    """Yield (complete pairs, number of subsets) for a uniform chosen-subset."""
    for h in range(max(0, chosen-pairs), chosen//2+1):
        singles = chosen-2*h
        yield h, comb(pairs,h)*comb(pairs-h,singles)*2**singles


def polynomial(s, j):
    return j*s*s - 5*s*s - 5*j*s - j*j + 37*s + 5*j - 66


def scaled_error(m, d):
    """Compute 2m E using two prescribed complete pairs for d >= 6."""
    s = d+3
    if not 1 <= d <= 2*m-3:
        raise ValueError("expected an admissible interior span")
    if d <= 5:
        return 2*m*gap(m,d)
    count = comb(2*m-4,s-4)
    total = Fraction(0)
    for h, ways in occupied_pairs(m-2,s-4):
        j = s-2-h
        total += Fraction(ways*polynomial(s,j), s*(s-1)*(j-1)*(j-2)*(j-3))
    ordered_pairs = Fraction(perm(m,2)*perm(s,4),perm(2*m,4))
    return ordered_pairs*total/count


def profile_value(m, d):
    """Leading profile for 2m E, with s=d+3."""
    if not 1 <= d <= 2*m-3:
        raise ValueError("expected an admissible interior span")
    s = d+3
    return Fraction(s*s,(4*m-s)**2)

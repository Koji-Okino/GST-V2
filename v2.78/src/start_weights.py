"""Exact weights and removal counts for the two families in GST v2.38."""
from fractions import Fraction
from math import factorial


def constants(k):
    if k < 3 or k % 2 == 0:
        raise ValueError("expected an odd arm count of at least three")
    m = (k - 1) // 2
    return m, factorial(2*m) // 2**m, factorial(2*m-2) // 2**(m-1)


def family(k, tail, head, start=0):
    constants(k)
    if any(i < 0 or i >= k for i in (tail, head, start)):
        raise ValueError("leaf outside the star")
    u, v = (tail-start) % k, (head-start) % k
    if v in (u, (u+1) % k):
        raise ValueError("expected a non-rim arc between distinct leaves")
    if u == 0:
        return "incident", v-2
    if v == 0:
        return "incident", ((-u) % k) - 2
    if (u, v) == (k-1, 1):
        return "across", None
    return "other", None


def removal_counts(k, tail, head, start=0):
    """Entry t counts use of the arc from move 1 until its removal on move t+2."""
    m, c, b = constants(k)
    kind, f = family(k, tail, head, start)
    if kind == "across":
        return [2*c//m] * m
    if kind != "incident":
        raise ValueError("arc outside the two closed-form families")
    terms = [b]
    for t in range(1, m):
        q = 2*t-2
        if q+2 <= f:
            terms.append(terms[-1] * (f-q) * (f-q-1) //
                         ((2*m-2-q) * (2*m-3-q)))
        else:
            terms.append(0)
    return terms


def incident_sum(k):
    m, _, b = constants(k)
    value = 2*b*(k-2)*sum(Fraction(1, 2*t+1) for t in range(m))
    assert value.denominator == 1
    return value.numerator

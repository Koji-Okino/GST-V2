"""Shortest-chain counts using one forward chord u->v after rotating the start to 0."""
from math import factorial


def profile(k, span):
    """Return {(introduction, removal): count}, including every zero bin."""
    if k < 5 or k % 2 != 1 or not 2 <= span <= k-2:
        raise ValueError("expected odd k >= 5 and 2 <= span <= k-2")
    m = (k-1)//2
    f = span-2
    bins = {}
    for j in range(2, m+2):
        early = 0
        for t in range(min(f//2, j-3)+1):
            falling = factorial(f)//factorial(f-2*t)
            early += falling*factorial(2*m-3-2*t)//2**(m-2)
        bins[1, j] = early
        for i in range(2, j):
            h = m+1-i
            bins[i, j] = 2*(8*h-2)*factorial(2*m-3)//2**m
    return bins


def weight(k, span):
    return sum(profile(k, span).values())

"""Shortest-chain counts for a backward chord with exactly one boundary contact."""
from math import factorial, perm


def profile(k, span):
    """Return H[i,j] for 1 <= i < j <= (k+1)/2 after rotating the start to 0."""
    if k < 5 or k % 2 == 0 or not 1 <= span <= k - 3:
        raise ValueError("expected odd k >= 5 and 1 <= span <= k-3")
    m = k // 2
    d = span
    scale = 2 * d * factorial(2*m - 2 - d)
    denominator = 2**m

    def scaled(n):
        quotient, remainder = divmod(scale * n, denominator)
        if remainder:
            raise ArithmeticError("nonintegral count")
        return quotient

    counts = {}
    earlier_breaks = 0
    for j in range(2, m + 2):
        later = 2 * (m + 1 - j)
        end = perm(later, d - 1)
        counts[1, j] = scaled((2*m - d - 1) * end + 2 * earlier_breaks)
        late_count = scaled(2 * end) if j >= 3 else 0
        for i in range(2, j):
            counts[i, j] = late_count
        if j < m + 1:
            earlier_breaks += perm(later, d)
            if d >= 2:
                earlier_breaks += 2 * (j - 2) * (d - 1) * perm(later - 1, d - 2)
    return counts


def adjacent_weight(k):
    """Total increment for either span-one chord with one boundary contact."""
    if k < 5 or k % 2 == 0:
        raise ValueError("expected odd k >= 5")
    m = k // 2
    return 4 * factorial(2*m - 3) * m * (m - 1) * (4*m + 7) // (6 * 2**m)

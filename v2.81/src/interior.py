"""Interior backward-chord timing from the first internal rim cut."""
from functools import cache
from math import factorial, perm


def profile(k, span):
    """Return all (introduction, removal) counts for an interior chord of the given span."""
    if k < 5 or k % 2 == 0 or not 1 <= span <= k - 4:
        raise ValueError("expected odd k >= 5 and 1 <= span <= k-4")
    # Each distinct falling factorial is needed at most once per span.
    falling = cache(perm)
    m = k // 2
    n = 2 * m
    d = span
    other_orders = factorial(n - 3 - d)
    denominator = 2**m
    any_internal = falling(n - 3, d)
    counts = {(1, j): 0 for j in range(2, m + 2)}
    for i in range(2, m + 1):
        later_i = 2 * (m + 1 - i)
        early = 4 * (any_internal - falling(later_i - 1, d))
        early += 8 * (later_i - 1) * (any_internal - falling(later_i - 2, d))
        intermediate = 0
        for j in range(i + 1, m + 2):
            later = 2 * (m + 1 - j)
            on_removal = 8 * d * (n - d - 2) * falling(later, d - 1)
            value, remainder = divmod(other_orders * (early + intermediate + on_removal), denominator)
            if remainder:
                raise ArithmeticError("nonintegral timing count")
            counts[i, j] = value
            if j <= m:
                intermediate += 16 * d * falling(later, d)
                if d >= 2:
                    intermediate += 8 * d * (d - 1) * (4 * (j - i) - 3) * falling(later - 1, d - 2)
    return counts

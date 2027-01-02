"""Exact timing profile of a backward chord, with start 0, by paired deletion slots."""
from collections import defaultdict
from functools import lru_cache
from math import comb, factorial, perm

def profile(k, u, v):
    """Count shortest state sequences using u->v in each interval [i,j)."""
    if k < 3 or k % 2 == 0 or not 1 <= v < u < k:
        raise ValueError("expected odd k >= 3 and 1 <= head < tail < k")
    # Translate the segment [v,u] to [0,d]. Only the two boundary flags matter.
    return _profile(k, u - v, v == 1, u == k - 1).copy()

@lru_cache(maxsize=256)
def _profile(k, d, left_at_start, right_at_start):
    m = k // 2
    special_count = int(not left_at_start) + int(not right_at_start)
    other_orders = factorial(2*m - 1 - d - special_count)
    grouped = slot_coefficients(k, left_at_start, right_at_start)
    result = {}
    for key, coefficients in grouped.items():
        total = sum(n * comb(d, h) * perm(later, d-h)
                    for (h, later), n in coefficients.items() if h <= d <= later+h)
        value, remainder = divmod(total * other_orders, 2**m)
        assert remainder == 0
        result[key] = value
    return result


@lru_cache(maxsize=16)
def slot_coefficients(k, left_at_start, right_at_start):
    """Group the span-independent slot multiplicities by first cut and later capacity."""
    moves = k // 2 + 1
    bins = {(i, j): defaultdict(int) for j in range(2, moves+1) for i in range(1, j)}
    def multiplicity(i, j, p, q, t, h):
        # Color 0 represents both fixed rim attachments; a positive color
        # labels one of the h edges removed in the first internal cut.
        if t <= i:
            return int(min(p,q) == i)
        if t > j:
            return 0
        def colors(cut):
            if cut >= t:
                return (0,)
            if cut < i:
                return (0,) if t == j else ()
            return range(0 if t == j else 1,h+1)

        count = 0
        for tail_color in colors(p):
            for head_color in colors(q):
                for step in {i,p,q}:
                    if i <= step < t:
                        x = tail_color if p <= step else 0
                        e = head_color if q <= step else 0
                        if x == e:
                            break
                else:
                    count += 1
        return count

    # Count choices of distinct labelled slots at their three fixed moves.
    # A boundary at the start contributes no reserved slot at a later move.
    later_moves = range(2, moves+1)
    for j in later_moves:
        for p in ((1,) if right_at_start else later_moves):
            for q in ((1,) if left_at_start else later_moves):
                placements = 2
                if p > 1:
                    placements *= 2 - (p == j)
                if q > 1:
                    placements *= 2 - (q == j) - (q == p)
                if not placements:
                    continue
                for t in range(2, j+1):
                    available = 2 - (j == t) - (p == t) - (q == t)
                    later = 2*(moves-t) - (j > t) - (p > t) - (q > t)
                    for h in range(1, available+1):
                        factor = placements * perm(available, h)
                        for i in range(1, j):
                            n = multiplicity(i, j, p, q, t, h)
                            if n:
                                bins[i,j][h,later] += factor * n
    return bins

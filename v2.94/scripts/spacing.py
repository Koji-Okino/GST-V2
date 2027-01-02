"""Check the exact enclosures and rounding used in the spacing theorem."""
from fractions import Fraction as Q

from pc_limit import limit_pc


def polynomial(x):
    y = 1
    for coefficient in (-30, -232, -2, -61, -24, -4):
        y = y * x + coefficient
    return y


def main():
    if not __debug__:
        raise RuntimeError("Run without -O")
    limit_pc()
    lower, upper = Q("36.3799337236384"), Q("36.3799337236385")
    assert polynomial(lower) < 0 < polynomial(upper)
    lo, hi = (lower - 36) / 2, (upper - 36) / 2
    assert 0 < 5*lo < 5*hi < 1 < 6*lo < 6*hi < 2
    gap_lo, gap_hi = 1 / hi, 1 / lo
    assert Q("5.2640755") < gap_lo < gap_hi < Q("5.2640765")
    assert Q("73.59235") < 100*(6-gap_hi) < 100*(6-gap_lo) < Q("73.59245")
    assert Q("26.40755") < 100*(gap_lo-5) < 100*(gap_hi-5) < Q("26.40765")
    assert Q("18.99665") < 100*lo < 100*hi < Q("18.99675")
    print("Verified root bracket, five- and six-window bounds, mean gap and frequencies.")


if __name__ == "__main__":
    main()

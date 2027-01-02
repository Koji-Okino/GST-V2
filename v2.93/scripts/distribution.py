"""Check rational enclosures used in the increment and distribution theorems."""
from fractions import Fraction as Q
from pc_limit import limit_pc


def polynomial_interval(coefficients, x_bounds):
    lower = upper = Q(0)
    for coefficient in coefficients:
        products = [v * x for x in x_bounds for v in (lower, upper)]
        lower, upper = min(products) + coefficient, max(products) + coefficient
    return lower, upper


def main():
    limit_pc()
    lo, hi = Q("36.3799337236384"), Q("36.3799337236385")
    root_poly = [1, -30, -232, -2, -61, -24, -4]
    assert polynomial_interval(root_poly, (lo, lo))[1] < 0
    assert polynomial_interval(root_poly, (hi, hi))[0] > 0

    # Substitute alpha = 1 - 1/x in the formula for c in GST v2.92, section 4.
    # Denominator is 16*x**2*(x+1)*(18*x**4+157*x**3-461*x**2+119*x-1).
    numerator = [-177, -256, 20068, -6696, 7234, 10352, 4212, 1208, 151]
    denominator = [288, 2800, -4864, -5472, 1888, -16, 0, 0]
    top = polynomial_interval(numerator, (lo, hi))
    bottom = polynomial_interval(denominator, (lo, hi))
    assert bottom[0] > 0
    ratios = [a/b for a in top for b in bottom]
    c_bounds = Q("-17.023549251"), Q("-17.023549250")
    assert c_bounds[0] < min(ratios) <= max(ratios) < c_bounds[1]

    # Each of two consecutive errors can use 1/10 arm of envelope slack.
    slack = Q(1, 10)
    assert 34 < lo - 2 - 2*slack < hi + 2 + 2*slack < 40
    p38 = ((lo-36)/2, (hi-36)/2)
    p36 = (1-p38[1], 1-p38[0])
    assert Q("81.00325") < 100*p36[0] < 100*p36[1] < Q("81.00335")
    assert Q("18.99665") < 100*p38[0] < 100*p38[1] < Q("18.99675")
    assert Q("16.023545") < -c_bounds[1]-1 < -c_bounds[0]-1 < Q("16.023555")
    print("Rational enclosures verified for lambda, c, both frequencies and the mean.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    main()

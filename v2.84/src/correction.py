"""First correction to the v2.48 profile of the scaled error Z=2m(F-R)."""
from fractions import Fraction
from occupancy import profile_value, scaled_error


def coefficient(t):
    """Coefficient D(t) of the discrepancy L-Z, multiplied by m."""
    return t * (48 - 44*t + 6*t**2 - t**3) / (4*(2-t)**4)


def evaluate(m, d):
    t = Fraction(d+3, 2*m)
    leading = profile_value(m, d)
    exact = scaled_error(m, d)
    adjustment = coefficient(t) + (Fraction(1, 2) if d == 1 else 0)
    corrected = leading - adjustment/m
    return t, exact, leading, adjustment, corrected

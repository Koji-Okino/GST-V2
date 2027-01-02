"""Derive all fixed-offset endpoint errors directly from the binomial expansion of BZ."""
from functools import cache
from math import factorial
import sympy as sp

m = sp.symbols('m')

def choose(n, r):
    if r < 0:
        return 0
    return sp.prod(n-i for i in range(r)) / sp.Integer(factorial(r))

@cache
def expression(offset):
    s = 2*m-offset
    numerator = 0
    for i in range(offset//2+1):
        j = m-i
        a = offset-2*i
        q = s-2-j
        weights = (a+5*q, 8*q, 4*q-3)
        row = sum(w*choose(j-4, a-2+e) for e,w in enumerate(weights))
        numerator += choose(m,i)*2**a*j*(s-2)*row
    z = numerator/(s*(s-1)*(s-2)*choose(2*m,offset))
    t = s/(2*m)
    approximation = (t/(2-t))**2 - t*(48-44*t+6*t**2-t**3)/(4*m*(2-t)**4)
    return sp.factor(approximation-z)

if __name__ == '__main__':
    err = expression(28)
    print(err)
    print('ascending coefficients:', sp.Poly(sp.fraction(err)[0],m).all_coeffs()[::-1])
    print('limit of m^2 E:', sp.limit(m**2*err,m,sp.oo))
    from runner import NUM, denominator_factor, poly
    assert not err.has(sp.Float)
    assert sp.cancel(err-poly(NUM,m)/(4*m*denominator_factor(m)))==0
    assert sp.limit(m**2*err,m,sp.oo)==sp.Rational(9,8)

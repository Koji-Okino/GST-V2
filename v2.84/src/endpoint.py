"""Fixed-offset endpoint derived by exact univariate polynomial arithmetic."""
from functools import cache
from math import factorial
import sympy as sp

m = sp.symbols('m')
X = sp.Poly(m, m, domain=sp.QQ)
ONE = X**0

@cache
def choose_linear(offset, length):
    if length < 0:
        return 0*X
    if length == 0:
        return ONE
    return (choose_linear(offset, length-1)*(X-offset-length+1)).mul_ground(sp.Rational(1,length))

@cache
def expression(offset):
    s = 2*X-offset
    numerator = 0*X
    for i in range(offset//2+1):
        j = X-i
        a = offset-2*i
        q = s-2-j
        weights = (a+5*q, 8*q, 4*q-3)
        row = sum(w*choose_linear(i+4,a-2+e) for e,w in enumerate(weights))
        numerator += choose_linear(0,i)*2**a*j*(s-2)*row
    b = (s*(s-1)*(s-2)*sp.prod(2*X-i for i in range(offset))).mul_ground(sp.Rational(1, factorial(offset)))
    b = sp.Poly(b,m,domain=sp.QQ)
    w = 4*X-s
    u = 4*X*s**2*w**2-48*s*(2*X)**3+44*s**2*(2*X)**2-6*s**3*(2*X)+s**4
    den = 4*X*w**4
    # Poly.cancel also returns a rational content which must be retained.
    c,n,d = (u*b-numerator*den).cancel(den*b)
    return sp.factor(c*n.as_expr()/d.as_expr())

if __name__ == '__main__':
    err = expression(33)
    print(err)
    from runner import NUM, FACTORS, poly
    L=(2*m+33)**4*sp.prod(a*m+b for a,b in FACTORS)
    assert sp.cancel(err-poly(NUM,m)/(4*m*L))==0
    assert sp.limit(m**2*err,m,sp.oo)==sp.Rational(9,8)
    print('m^2 limit:',sp.limit(m**2*err,m,sp.oo))

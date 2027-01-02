"""Symbolically verify the moving-span profile, signs, and limiting polynomial (SymPy)."""
import sympy as S

def main():
    from pc_limit import limit_pc
    limit_pc()
    t, x, n, j = S.symbols("t x n j")
    y = x*(2+x)
    moment1 = n*y/(2*(1+x)**2)
    moment2 = moment1 + n*(n-2)*y**2/(4*(1+x)**4)
    numerator = 0
    for ell, a, b, c in [(2,1,4,-10),(3,0,8,-16),(4,0,4,-11)]:
        first = a*moment2 + (b*ell+c)*moment1
        numerator += 2**(4-ell)*x**ell*((2+x)*first+b*x*(moment2-4*moment1))
    transformed = S.Poly(S.factor((numerator/(2+x)**5).subs(x,t/(1-t))),n)
    f2 = t**4/(2-t)**2
    f1 = t**3*(t*t-8*t-4)/(2*(2-t)**3)
    assert S.factor(transformed.nth(2)-f2) == S.factor(transformed.nth(1)-f1) == 0
    assert transformed.degree() == 2 and transformed.nth(0) == 0

    a = j*(j-1)/2
    b = j*(j-1)*(2*j-1)/6
    multipliers = [1, (1-1/t)*a, (1-1/t**2)*b/2+((1-1/t)*a)**2/2]

    def operator(f, multiplier):
        polynomial = S.Poly(multiplier,j)
        value = 0
        for order in reversed(range(polynomial.degree()+1)):
            coeff = polynomial.nth(order)
            value += coeff*t**order*S.diff(f,t,order)
            falling = S.FallingFactorial(j,order).expand(func=True)
            polynomial -= S.Poly(coeff*falling,j)
        return S.factor(value)

    bcoeff = [operator(f2,w) + (operator(f1,multipliers[i-1]) if i else 0)
              for i,w in enumerate(multipliers)]
    z = [S.factor(sum(bcoeff[i]/t**(2+k-i) for i in range(k+1))) for k in range(3)]
    h = -(t**6-12*t**5+62*t**4-12*t**3+128*t**2-432*t+256)/(8*(2-t)**6)
    assert S.factor(z[0]-t**2/(2-t)**2) == 0
    assert S.factor(z[1]+t*(48-44*t+6*t**2-t**3)/(2*(2-t)**4)) == 0
    assert S.factor(z[2]+4*h) == 0
    assert h.subs(t,1) == S.Rational(9,8) and h.subs(t,S.Rational(9,10)) > 0

    den = S.Rational(7,8)
    positive = S.factor(4*(2-t)**6*(h+den))
    derivative = S.factor(2*(2-t)**7*h.diff(t))

    def sign_row(poly, lo, hi):
        degree = S.degree(poly,t)
        expr = (1+x)**degree*poly.subs(t,(lo+hi*x)/(1+x))
        row = S.Poly(S.cancel(expr),x).clear_denoms()[1].primitive()[1]
        return row.all_coeffs()[::-1]

    half = S.Rational(1,2)
    assert sign_row(positive,0,half) == [6144,22272,31616,22192,8156,1632,183]
    assert sign_row(positive,half,1) == [183,564,2816,7056,7568,3456,512]
    assert sign_row(derivative,S.Rational(9,10),1) == [292089,1099990,1504900,877000,180000]

    poly = x**6-30*x**5-232*x**4-2*x**3-61*x**2-24*x-4
    crossing = 4*(2-t)**6*(h-den)
    assert S.cancel(x**6*crossing.subs(t,1-1/x)-poly) == 0
    lo = S.Rational(363799337236384,10**13)
    hi = lo + S.Rational(1,10**13)
    assert poly.subs(x,lo) < 0 < poly.subs(x,hi)
    print("Uniform profile, sign certificates and limiting root bracket verified.")

if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    main()

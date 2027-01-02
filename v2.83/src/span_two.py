"""Power-basis certificates for K+E(m,2) and K-E(m,2) from the threshold."""
import argparse
from pathlib import Path
import sympy as sp
from certificate import THRESHOLD, save
from endpoint import expression, m

def coefficients():
    s = 5
    # At s=5 the only nonzero coefficient of BZ is 54 at j=3.
    z = 54*sp.prod(m-i for i in range(3))/6
    z /= s*(s-1)*(s-2)*sp.prod(2*m-i for i in range(s))/sp.factorial(s)
    t = sp.Rational(s,2)/m
    error = (t/(2-t))**2-t*(48-44*t+6*t**2-t**3)/(4*m*(2-t)**4)-z
    for sign, mul in [('+',1),('-',-1)]:
        frac = sp.cancel(expression(32)+mul*error)
        n,d = [sp.Poly(f,m,domain=sp.ZZ) for f in sp.fraction(frac)]
        if d.LC()<0:
            n,d=-n,-d
        for kind,p in [('numerator',n),('denominator',d)]:
            cs=p.shift(THRESHOLD).all_coeffs()[::-1]
            assert all(c>0 for c in cs)
            for i,c in enumerate(cs):
                yield sign,kind,i,c

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('output',type=Path)
    save(p.parse_args().output,'span_two.tsv','sign polynomial power coefficient',coefficients())

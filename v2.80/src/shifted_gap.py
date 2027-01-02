"""Power-basis certificates after translating m=829+y in the reduced gap difference."""
import argparse
from pathlib import Path
import sympy as sp
from endpoint import expression, m
from certificate import save

def rows():
    gap=sp.cancel(2*expression(28)-expression(29)-expression(27))
    n,d=map(lambda f:sp.Poly(f,m,domain=sp.ZZ),sp.fraction(gap))
    if d.LC()<0:
        n,d=-n,-d
    assert n.eval(828)*d.eval(828)<0
    assert n.eval(829)*d.eval(829)>0
    for label,f in [('numerator',n),('denominator',d)]:
        shifted=f.shift(829)
        assert shifted.shift(-829)==f
        coeff=shifted.all_coeffs()[::-1]
        assert all(c>0 for c in coeff)
        print(label, "degree",f.degree(),"constant",coeff[0],"leading",coeff[-1])
        for i,c in enumerate(coeff):
            yield label,i,c

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('output',type=Path)
    save(p.parse_args().output,'shifted_gap.tsv','polynomial power coefficient',rows())

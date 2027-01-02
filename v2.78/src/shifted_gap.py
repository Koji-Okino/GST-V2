"""Power-basis certificates after translating m=771+y in the reduced gap difference."""
import argparse
from pathlib import Path
import sympy as sp
from endpoint import expression, m
from certificate import save

def rows():
    gap=sp.cancel(2*expression(26)-expression(27)-expression(25))
    n,d=map(lambda f:sp.Poly(f,m,domain=sp.ZZ),sp.fraction(gap))
    if d.LC()<0:
        n,d=-n,-d
    assert n.eval(770)*d.eval(770)<0
    assert n.eval(771)*d.eval(771)>0
    for label,f in [('numerator',n),('denominator',d)]:
        shifted=f.shift(771)
        assert shifted.shift(-771)==f
        coeff=shifted.all_coeffs()[::-1]
        assert all(c>0 for c in coeff)
        print(label, "degree",f.degree(),"constant",coeff[0],"leading",coeff[-1])
        for i,c in enumerate(coeff):
            yield label,i,c

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('output',type=Path)
    save(p.parse_args().output,'shifted_gap.tsv','polynomial power coefficient',rows())

"""Exact polynomial proofs for the comparisons involving the twenty-seventh gap."""
import argparse
from functools import cache
from math import factorial
from pathlib import Path
import sympy as sp

from certificate import THRESHOLD, save
from endpoint import expression, m
from runner import differences

@cache
def cleared_endpoints():
    fractions = [sp.fraction(expression(j)) for j in range(28)]
    pairs = [(sp.Poly(n,m,domain=sp.ZZ),sp.Poly(d,m,domain=sp.ZZ)) for n,d in fractions]
    denominator=sp.Poly(1,m,domain=sp.ZZ)
    for _,d in pairs:
        denominator=denominator.lcm(d)
    numerators=[n*denominator.exquo(d) for n,d in pairs]
    return denominator,numerators

def gap_numerators():
    _,endpoints=cleared_endpoints()
    return [a-b for a,b in zip(endpoints,endpoints[1:])]

def quantities():
    g=gap_numerators()
    yield 'g27',g[-1]
    for i in range(26):
        yield 'g27-g'+str(i+1),g[-1]-g[i]
    diffs=[b-a for a,b in zip(g,g[1:])]
    for r in range(2,27):
        diffs=[a-b for a,b in zip(diffs,diffs[1:])]
        yield f'T{r}_{27-r}',diffs[-1]

def spacing_rows():
    denominator,_=cleared_endpoints()
    print('Common denominator:',sp.factor(denominator.as_expr()),flush=True)
    print('Degree, leading coefficient:',denominator.degree(),denominator.LC(),flush=True)
    for name,f in quantities():
        base=THRESHOLD
        while f.eval(base)<=0:
            assert f.eval(base)<0 and base<772
            base+=1
        values=[int(f.eval(base+i)) for i in range(f.degree()+1)]
        coeff=differences(values)
        assert all(v>0 for v in coeff), (name,base)
        assert coeff[-1]==factorial(f.degree())*f.LC()
        print(name,base,f.degree(),f.LC()/denominator.LC(),flush=True)
        for i,value in enumerate(coeff):
            yield name,base,i,value

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('output',type=Path)
    args=parser.parse_args()
    save(args.output,'spacings.tsv','quantity base order coefficient',spacing_rows())

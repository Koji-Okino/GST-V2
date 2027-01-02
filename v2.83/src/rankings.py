"""Rank absolute discrepancies over all admissible widths using exact binomial rows."""
import argparse
from fractions import Fraction
from functools import cache
from math import comb
from pathlib import Path
from certificate import THRESHOLD, save
from correction import evaluate
from gap import newton_terms
from runner import endpoint_error

@cache
def coefficients(d):
    return tuple(newton_terms(d))

def discrepancies(m):
    choices=[comb(m,j) for j in range(m+1)]
    for d in range(1,2*m-2):
        s=d+3
        B=s*(s-1)*(s-2)*comb(2*m,s)
        N=sum(coef*choices[j] for j,coef in coefficients(d) if j<=m)
        z=Fraction(N,B)
        w=4*m-s
        U=4*m*s*s*w*w-48*s*(2*m)**3+44*s*s*(2*m)**2-6*s**3*(2*m)+s**4
        if d==1:
            U-=2*w**4
        a=Fraction(U,4*m*w**4)
        yield d,z,a,a-z

def build(dest):
    ranks, gaps, spans, boundaries = [], [], [], []
    for m in range(2,918):
        values=list(discrepancies(m))
        D=2*m-3
        if m==50:
            spans=[(101,d,Fraction(d+3,2*m),z,a,e) for d,z,a,e in values]
        ordered=sorted(values,key=lambda r:abs(r[-1]),reverse=True)
        assert all(abs(a[-1])>abs(b[-1]) for a,b in zip(ordered[:34],ordered[1:35]))
        rank=[r[0] for r in ordered[:34]]
        ranks.append((2*m+1,*rank,*(['-']*(34-len(rank)))))
        if m==591: assert rank==[*range(D,D-32,-1),2,D-32]
        if m==592: assert rank==[*range(D,D-33,-1),2]
        if m>=THRESHOLD:
            assert rank[:33]==list(range(D,D-33,-1))
            assert all(e>0 for *_,e in ordered[:33])
            assert ordered[32][-1]==endpoint_error(m)
            g=[a[-1]-b[-1] for a,b in zip(ordered[:32],ordered[1:33])]
            assert len(set(g))==32
            order=sorted(range(1,33),key=lambda i:g[i-1])
            assert (order==list(range(1,33)))==(m>=917)
            assert (g[-1]>g[-2])==(m>=917)
            gaps.append((2*m+1,*order))
        if m in (591,592,916,917):
            e=dict((r[0],r[-1]) for r in values)
            h=endpoint_error(m)-abs(e[2])
            delta=2*e[D-31]-e[D-32]-e[D-30]
            boundaries.append((2*m+1,h,delta))
    save(dest,'rankings.tsv','arms '+' '.join(f'rank{i}' for i in range(1,35)),ranks)
    save(dest,'gap_orders.tsv','arms '+' '.join(f'position{i}' for i in range(1,33)),gaps)
    save(dest,'spans101.tsv','arms span t Z A E',spans)
    save(dest,'boundaries.tsv','arms E_endpoint_minus_abs_E2 g32_minus_g31',boundaries)

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('output',type=Path)
    build(p.parse_args().output)

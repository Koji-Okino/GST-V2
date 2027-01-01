"""Sharp valuation gaps, exceptional primes, shorter windows and large-prime examples."""
from coeff149 import coefficients,recurrence,valuation,exponent_height,large_valuation,degree
from budget import ROOT,cap
from math import gcd
import json,sys

def run():
    gaps=[];upper=[]
    for p in [5,7,11,13]:
        for H in range(1,5):
            A=p**H
            C=coefficients((A,A),(1,3),2)
            assert C==recurrence((A,A),(1,3),2)
            assert valuation(gcd(C[1],C[2]),p)==H
            upper.append([p,H,2,H])
            exponents=list(range(1,min(H,2)+1))
            if p in [5,7] and H>=3:exponents.append(3)
            for s in exponents:
                y=p**s;C=coefficients((A,A),(1,3),y)
                assert C==recurrence((A,A),(1,3),y)
                vg=valuation(gcd(C[y-1],C[y]),p)
                v0,v1=valuation(C[y-1],p),valuation(C[y],p)
                assert exponent_height((A,A),p,y)==H
                assert vg==v1==H-s and v0>H-s
                gaps.append([p,H,s,y,v0,v1,vg])
    print('PASS sharp gaps',len(gaps),'and upper equalities',len(upper))
    examples=[]
    for a,r,y,p in [((50,99),(1,3),5,7),((122,243,365),(1,2,4),7,11),((170,339,508,677),(1,2,3,4),8,13)]:
        C=coefficients(a,r,y);assert C==recurrence(a,r,y)
        block=C[y-len(a)+1:y+1];g=gcd(*block)
        assert valuation(g,p)==exponent_height(a,p,y)==large_valuation(a,p,y)==2
        examples.append(dict(exponents=a,bases=r,y=y,p=p,coefficients=list(map(str,block)),gcd=str(g),valuation=2))
    exceptional=[]
    for a,r in [((1,8),(1,4)),((1,9),(3,1))]:
        C=coefficients(a,r,2);assert C==recurrence(a,r,2)
        g=gcd(C[1],C[2]);assert g==3 and degree(a,r,3,9)==0
        exceptional.append(dict(exponents=a,bases=r,p=3,Q=9,y=2,coefficients=C[1:],gcd=g,reduced_degree=0))
    C=coefficients((25,25),(1,3),5)
    assert C[4:]==[3572300,64368720] and gcd(*C[4:])==20
    shorter=[]
    for a,r,p,y in [((2,2),(1,4),5,3),((2,2,2),(1,2,4),7,5)]:
        C=coefficients(a,r);q=len(a);block=C[y-q+2:y+1]
        assert len(block)==q-1 and all(v%p==0 for v in block)
        assert degree(a,r,p,p)>y-(q-1) and C[y+1]%p!=0
        shorter.append(dict(exponents=a,bases=r,p=p,y=y,short_block=block,residual_degree=degree(a,r,p,p),next_coefficient=C[y+1]))
    print('PASS three exact large-prime examples, two exceptional-prime failures, two shorter windows and the inherited Q=25 counterexample')
    return dict(sharp_gap_columns=['p','H','s','y','v_p C_(y-1)','v_p C_y','v_p gcd'],sharp_gaps=gaps,
                upper_columns=['p','H','y','v_p gcd'],upper_equalities=upper,examples=examples,
                exceptional=exceptional,shorter_windows=shorter,inherited_counterexample=dict(C4=3572300,C5=64368720,gcd=20))
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    cap();assert sys.argv[1:] in ([],['--write'])
    v=(json.dumps(run(),indent=2)+'\n').encode('ascii');p=ROOT/'data/sharp149.json'
    if sys.argv[1:]:p.write_bytes(v)
    else:assert p.read_bytes()==v

"""Exhaustive small products: q consecutive coefficients and prime-adic bounds."""
from coeff149 import coefficients,recurrence,primes,valuation,degree,good,log_floor,exponent_height,large_valuation
from budget import ROOT,cap
from itertools import product
from math import gcd
from hashlib import sha256
import json,sys

def run():
    configs=[((1,),80),((3,),80),((1,3),32),((2,5),24),((3,6),20),((1,4),24),
             ((1,2,4),10),((1,3,7),10),((2,5,8),8),((1,2,3,4),5),((1,3,5,7),5),((1,2,3,4,5),3)]
    ps=primes(97);rows=[];digest=sha256()
    for r,limit in configs:
        q=len(r);counts=dict(products=0,blocks=0,prime_tests=0,necessary_powers=0,prime_equivalences=0,valuation_bounds=0,large_valuations=0,positive_large_valuations=0)
        for a in product(range(1,limit+1),repeat=q):
            C=coefficients(a,r);assert C==recurrence(a,r);counts['products']+=1
            for y in range(q,len(C)):
                g=gcd(*C[y-q+1:y+1]);assert g>0;counts['blocks']+=1
                for p in ps:
                    e=valuation(g,p);counts['prime_tests']+=1
                    for h in range(1,e+1):
                        assert degree(a,r,p,p**h)<=y-q,(a,r,y,p,h)
                        counts['necessary_powers']+=1
                    if p>y:
                        assert (e>0)==(degree(a,r,p,p)<=y-q)
                        counts['prime_equivalences']+=1
                    if good(r,p):
                        H=exponent_height(a,p,y);s=log_floor(y,p)
                        assert max(0,H-s)<=e<=H,(a,r,y,p,H,s,e)
                        counts['valuation_bounds']+=1
                        if p>y:
                            assert e==H==large_valuation(a,p,y)
                            counts['large_valuations']+=1
                            counts['positive_large_valuations']+=e>0
                    digest.update(f'{q}|{a}|{r}|{y}|{p}|{e}\n'.encode('ascii'))
        rows.append(dict(bases=r,exponent_limit=limit,**counts))
        print('PASS block family',r,counts,flush=True)
    keys=list(rows[0])[2:];totals={k:sum(r[k] for r in rows) for k in keys}
    print('PASS block totals',totals,flush=True)
    return dict(prime_limit=97,rows=rows,totals=totals,sha256=digest.hexdigest())
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    cap();assert sys.argv[1:] in ([],['--write'])
    v=(json.dumps(run(),indent=2)+'\n').encode('ascii');p=ROOT/'data/block149.json'
    if sys.argv[1:]:p.write_bytes(v)
    else:assert p.read_bytes()==v

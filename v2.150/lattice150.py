"""Finite exponent classes, moment kernels, determinantal divisors and clusters."""
from budget import ROOT,cap
from coeff150 import *
from itertools import product
from collections import Counter
from hashlib import sha256
import json,sys

def main():
    cap();rows=[];dig=sha256();total=0
    cases=[]
    for r in [(1,),(3,),(5,),(1,3),(1,4),(1,6),(3,6),(5,10),(1,2,4),(1,6,11),(1,26,51),(5,10,15),(1,2,3,4),(1,6,11,16)]:
        q=len(r)
        for p in [3,5,7]:
            if p<=q:continue
            for h in [1,2]:
                M=p**h
                if M**q>16000:continue
                for y in sorted({q,min(p-1,q+2)}):cases.append((r,p,h,y))
    for r,p,h,y in cases:
        q=len(r);M=p**h;ds=invariants(r);vs=[valuation(d,p) for d in ds]
        kernel=p**sum(min(h,v) for v in vs);image=p**sum(max(0,h-v) for v in vs)
        forward={};backward={};fibers=Counter();zero=0
        for a in product(range(M),repeat=q):
            C=coefficients(a,r,y);C=tuple([x%M for x in C]+[0]*(y+1-len(C)))
            assert C==tuple(residue(a,r,p,h,y))
            m=moments(a,r,q,M)
            if m in forward:assert forward[m]==C
            else:forward[m]=C
            if C in backward:assert backward[C]==m
            else:backward[C]=m
            fibers[m]+=1
            if not any(m):
                assert not any(C[1:]) and not any(moments(a,r,y,M));zero+=1
            dig.update((json.dumps([r,p,h,y,a,m,C],separators=(',',':'))+'\n').encode())
        assert zero==kernel and len(forward)==len(backward)==image
        assert set(fibers.values())=={kernel};total+=M**q
        rows.append(dict(bases=r,p=p,h=h,y=y,exponent_vectors=M**q,invariant_factors=ds,valuations=vs,kernel=kernel,distinct_products=image))
    clusters=[]
    for p in [5,7,11]:
        for q in range(1,min(5,p-1)+1):
            for t in range(1,4):
                r=tuple(1+i*p**t for i in range(q));ds=invariants(r)
                vs=[valuation(d,p) for d in ds];assert vs==[i*t for i in range(q)]
                for h in range(1,8):
                    image=p**sum(max(0,h-v) for v in vs)
                    clusters.append(dict(p=p,q=q,t=t,h=h,valuations=vs,distinct_products=image))
    # At small primes moments through q need not determine the truncation.
    assert moments((2,),(1,),1,2)==(0,) and residue((2,),(1,),2,1,2)==[1,0,1]
    obj=dict(cases=len(rows),exponent_vectors=total,digest=dig.hexdigest(),rows=rows,cluster_cases=len(clusters),clusters=clusters,small_prime_counterexample=dict(p=2,h=1,y=2,exponents=[0,2],base=1))
    data=(json.dumps(obj,indent=2)+'\n').encode()
    if '--write' in sys.argv:(ROOT/'data/lattice150.json').write_bytes(data)
    else:assert (ROOT/'data/lattice150.json').read_bytes()==data
    print('PASS',len(rows),'finite boxes;',total,'exponent vectors;',len(clusters),'cluster cases')
    print('digest',dig.hexdigest())
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    main()

"""Rebuild count polynomials by convolution, then certify the degree-eight tail."""
from collections import Counter, defaultdict
from math import comb
from pathlib import Path
import json, sys
from budget import cap, ROOT

def read(name):
    return json.loads((ROOT/'data'/name).read_bytes())

def powers(n):
    # [P^a L^b] (H-1)^k for 0 <= k <= n. Higher total degrees cannot return.
    layers=[Counter({(0,0):1})]
    for _ in range(n):
        t=Counter()
        for (a,b),v in layers[-1].items():
            for p,l,c in ((1,0,2),(0,1,4),(1,1,2),(0,2,3)):
                if a+b+p+l<=n:
                    t[a+p,b+l]+=c*v
        layers.append(t)
    return layers

def shift(v,m):
    return tuple(sum(c*comb(m,i-k) for i,c in enumerate(v) if i>=k) for k in range(len(v)))

def build():
    groups=read('catalog141.json')['groups']
    layers=powers(12)
    checks=[]
    for j in range(1,13):
        forms=defaultdict(list)
        for y in range(j+1):
            x=j-y
            for row in groups[0 if not y else 2 if not x else 1]:
                v=tuple(sum(n*t[x-i-k,y+k] for i,k,n in row['terms']) for t in layers[:j+1])
                assert v[-1]>0
                forms[v].append([x,y,row['code'],row['multiplicity']])
        assert len(forms)==(21 if j==1 else 18*j+7)
        assert sum(r[3] for g in forms.values() for r in g)==307*j+286
        checks.append([j,len(forms)])
        if j==8:
            bins=defaultdict(list)
            for v in forms:
                bins[shift(v,48)[0]].append(v)
            ties=[(n,sorted(vs)) for n,vs in bins.items() if len(vs)>1]
            assert len(bins)==150
            assert ties==[(2061614016000,[(0,)*6+(1152,5504,4352),(0,)*6+(1344,6784,4096)])]
            # Exact evaluations up to a fixed origin, then compare adjacent
            # polynomials in the binomial basis translated to that origin.
            for m in range(49,512):
                basis=[comb(m,k) for k in range(9)]
                assert len({sum(a*b for a,b in zip(v,basis)) for v in forms})==151
            order=sorted((shift(v,512),v) for v in forms)
            gaps=[tuple(b-a for a,b in zip(lo,hi)) for (lo,_),(hi,_) in zip(order,order[1:])]
            assert len(gaps)==150 and all(g[0]>0 and min(g)>=0 for g in gaps)
            rows=[dict(newton=v,source=forms[v],value48=shift(v,48)[0],at512=t) for t,v in order]
            print('PASS degree 8: 151 polynomials, 150 values at m=48, one tied pair')
            print('PASS 151 values at each m=49..511 and 150 positive adjacent gaps for all m>=512')
    print('PASS direct convolution of (H-1)^k, degrees 1..12, counts:',checks)
    return dict(counts=checks,degree8=rows)

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    cap()
    assert sys.argv[1:] in ([],['--write'])
    result=build()
    dest=ROOT/'data'/'audit141.json'
    if '--write' in sys.argv:
        dest.write_text(json.dumps(result,indent=2)+'\n',encoding='ascii')
    assert json.loads(dest.read_bytes())==json.loads(json.dumps(result))

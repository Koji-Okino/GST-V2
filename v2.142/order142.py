"""Integer collisions and the first permanent order, by exact differences."""
from budget import cap,ROOT
from collections import Counter,defaultdict
from math import comb
from functools import lru_cache
from hashlib import sha256
import json,sys
from audit141 import powers,read,shift
GROUPS=read('catalog141.json')['groups']
LIMIT=64

def forms(j,layers):
    f=defaultdict(list)
    for y in range(j+1):
        x=j-y
        for row in GROUPS[0 if not y else 2 if not x else 1]:
            v=tuple(sum(n*t[x-i-k,y+k] for i,k,n in row['terms']) for t in layers[:j+1])
            f[v].append((y,row['code']))
    a=sorted(f,key=lambda v:v[::-1])
    assert len(a)==(21 if j==1 else 18*j+7)
    return a,[f[v] for v in a]

@lru_cache(8192)
def basis(t,j):
    b=[1]
    for i in range(1,j+1):b.append(b[-1]*(t+1-i)//i)
    return b

def dot(v,b):
    return sum(x*y for x,y in zip(v,b))

def stabilise(a,j):
    def ordered(m):
        b=basis(m,j);last=-1
        for v in a:
            n=dot(v,b)
            if n<=last:return False
            last=n
        return True
    # Bisection is only a candidate finder. The two endpoint tests prove minimality.
    l=j;r=j+1
    while not ordered(r):l=r;r*=2
    while r-l>1:
        m=(l+r)//2
        if ordered(m):r=m
        else:l=m
    translated=[shift(v,r) for v in a]
    assert all(u[0]<v[0] and all(x<=y for x,y in zip(u,v)) for u,v in zip(translated,translated[1:]))
    b=basis(r-1,j)
    vals=[dot(v,b) for v in a]
    bad=[i for i in range(len(a)-1) if vals[i]>=vals[i+1]]
    assert bad and r>=j+2
    return r,bad

def analyse(j,layers):
    a,f=forms(j,layers);r,bad=stabilise(a,j)
    lo=j+1
    vs=[shift(v,lo) for v in a]
    hist=Counter();flips=Counter();ties=[];double=[];variations=Counter()
    for i,u in enumerate(vs):
        for k in range(i+1,len(a)):
            w=vs[k]
            if w[0]>u[0] and all(x<=y for x,y in zip(u,w)):
                variations[0]+=1;flips[0]+=1;continue
            d=[y-x for x,y in zip(u,w)]
            start=next(b for b,q in enumerate(d) if q)
            nz=[z>0 for z in d if z]
            v=sum(x!=y for x,y in zip(nz,nz[1:]))
            assert v<=2 and nz[-1]
            variations[v]+=1
            roots=list(range(start))
            if v==0:flips[0]+=1
            elif v==1:
                # A single negative-to-positive coefficient change.
                flips[1]+=1
                low=start;high=r-lo
                while high-low>1:
                    t=(low+high)//2
                    if dot(d,basis(t,j))<0:low=t
                    else:high=t
                if dot(d,basis(high,j))==0:roots.append(high)
            else:
                # These rare pairs are scanned until a nonnegative tail is certified.
                t=start;z=shift(d,start);neg=[]
                while min(z)<0 or not z[0]:
                    if z[0]==0:roots.append(t)
                    if z[0]<0:neg.append(t)
                    t+=1
                    assert t<=r-lo
                    z=tuple(x+y for x,y in zip(z,z[1:]))+z[-1:]
                flips[2 if neg else 0]+=1
                if neg:double.append([i,k,neg[0]+lo,neg[-1]+lo])
            for t in roots:
                m=lo+t
                assert lo<=m<r and dot(a[i],basis(m,j))==dot(a[k],basis(m,j))
                hist[m]+=1;ties.append([m,i,k])
    assert sum(variations.values())==sum(flips.values())==comb(len(a),2)
    assert hist and max(hist)<r
    sig=sha256(''.join(','.join(map(str,v))+'\n' for v in a).encode('ascii')).hexdigest()
    def triple(c):return [c[i] for i in range(3)]
    return dict(j=j,forms=len(a),order_start=r,last_equal=max(hist),previous_failures=bad,
                order_witnesses=[[f[i],f[i+1]] for i in bad],coefficient_sha256=sig,
                variations=triple(variations),reversals=triple(flips),ties=sorted(ties),
                tied_blocks=sorted([m,c] for m,c in hist.items()),two_reversals=double)

def report(x,y):
    layers=powers(y);rows=[]
    old=read('census141.json')['collisions']
    for j in range(x,y+1):
        row=analyse(j,layers)
        if j<=12:assert row['tied_blocks']==old[j-1]['pairs']
        print(j,row['forms'],row['last_equal'],row['order_start'],len(row['ties']),row['reversals'],flush=True)
        rows.append(row)
    return rows
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    cap()
    assert sys.argv[1:] in ([],['--write'])
    rows=report(1,LIMIT)
    dest=ROOT/'data/order142.json'
    raw=(json.dumps(rows,separators=(',',':'))+'\n').encode()
    if '--write' in sys.argv:dest.write_bytes(raw)
    else:assert dest.read_bytes()==raw

"""A second construction from the generating function differentiated in L."""
from budget import ROOT,cap
import sys,json
from math import comb
from collections import defaultdict,Counter
from hashlib import sha256
from cubic142 import floor_index
from functools import lru_cache
from inherited.tickets133 import CORE,ORDERS,HITS,requirements
import csv
def load(n):return json.loads((ROOT/'data'/n).read_bytes())
cat=load('catalog141.json')['groups']
def table(m,j):
    d=Counter()
    for a in range(min(m,j)+1):
        d[a,0]=comb(m,a)<<a
        for b in range(j-a):
            t=(4*m-3*a-4*b)*d[a,b]+(6*m-3*a-3*b+3)*d[a,b-1]
            assert t>=0 and t%(b+1)==0
            d[a,b+1]=t//(b+1)
    return d
def rows(j,d):
    for y in range(j+1):
        for r in cat[0 if y==0 else 2 if y==j else 1]:
            yield sum(c*d[j-y-i-k,y+k] for i,k,c in r['terms'])
def newton(z):
    a=[]
    while z:
        a.append(z[0]);z=[v-u for u,v in zip(z,z[1:])]
    return tuple(a)
def verify():
    D=load('order142.json');end=len(D);tables=[table(m,end) for m in range(end+1)]
    summary=[];total=0
    for case in D:
        j=case['j'];r=case['order_start'];h=case['last_equal']
        forms=[newton(list(v)) for v in zip(*(rows(j,t) for t in tables[:j+1]))]
        order=sorted(set(forms),key=lambda v:v[::-1])
        sig=sha256(''.join(','.join(map(str,v))+'\n' for v in order).encode('ascii')).hexdigest()
        assert sig==case['coefficient_sha256'] and len(order)==case['forms']
        pos=[forms.index(v) for v in order]
        def values(m):
            v=list(rows(j,table(m,j)))
            return [v[i] for i in pos]
        e=values(h);w=values(h+1);a=values(r-1);b=values(r)
        assert len(set(e))<len(e) and len(set(w))==len(w)
        assert [i for i in range(len(a)-1) if a[i]>=a[i+1]]==case['previous_failures']
        assert all(u<v for u,v in zip(b,b[1:]))
        # Forward differences from fresh evaluations at r through r+j.
        prev=None
        for vals in zip(*(values(r+k) for k in range(j+1))):
            z=newton(list(vals))
            if prev is not None:assert all(x<=y for x,y in zip(prev,z)) and prev[0]<z[0]
            prev=z
        total+=len(order)
        summary.append([j,h,len(set(e)),r,len(order),len(case['previous_failures'])])
    print('PASS second construction, all',total,'polynomials, and all adjacent translated differences')
    return summary
def witnesses():
    with (ROOT/'data/bases138.csv').open() as f:
        base=next(row for row in csv.DictReader(f) if row['r']=='13' and row['type']=='8')
    adr=load('addresses141.json')['rows']
    addr={(r,t,p,l):(u,v,z) for r,t,p,l,u,v,z in adr}
    T=load('templates140.json')
    for row in T:
        if row['r']==13 and row['t']==8:assert row['excess']==2 and row['h']==0
    def start(n,m,p):
        l=3*n-p;w=2*m+1-3*n
        x={o:int(base[o]) for o in ORDERS}
        for o,a,b in zip(CORE,(9,0,2,0,7,9,6),(0,p,-p-w,w,w-p,p,-w)):x[o]+=a*m+b
        assert min(x.values())>=0 and sum(x.values())==33*m+13
        assert all(sum(x[o]*HITS[o][i] for o in ORDERS)>=a for i,a in enumerate(requirements(33*m+13)))
        u,v,z=addr[13,8,min(3,p),min(3,l)]
        assert (u,v)==(1,-1) and z==[[0,0,0,1],[0,1,1,2],[1,-1,0,1],[1,0,1,2]]
        def R(a,b):
            return (comb(m,a)<<a)*sum(comb(m,i)*comb(m-a,b-i)*3**(b-i) for i in range(b+1))
        by=[0,0]
        for i,k,c,q in z:by[c]+=q*R(p+u-i-k,l+v+k)
        return dict(address=[13,8,p,l],start={o:a for o,a in x.items() if a},Q=sum(by),by_spare=by)
    examples=[]
    for n in range(1,101):
        k=floor_index(n)
        for m in (k,k+1):
            a,b=start(n,m,n),start(n,m,n-1)
            assert a['by_spare'][0]<b['by_spare'][0] and (a['Q']<b['Q'] if m==k else a['Q']>b['Q'])
            if n in (1,2,8,21,32,45):examples.append(dict(n=n,j=3*n,m=m,N=33*m+13,D=33*m+15,A=a,B=b))
    print('PASS same-size, same-distance witnesses on both sides, n=1..100')
    return examples
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    cap();assert sys.argv[1:] in ([],['--write'])
    rec=dict(columns=['degree','last_equal','distinct_at_last_equal','order_start','forms','adjacent_failures_before'],summary=verify(),examples=witnesses())
    raw=(json.dumps(rec,indent=2)+'\n').encode();p=ROOT/'data/direct142.json'
    if '--write' in sys.argv:p.write_bytes(raw)
    else:assert p.read_bytes()==raw

"""Exact geometry and optimal serial implementations at 33m tickets."""
from budget import ROOT,cap
from itertools import permutations
from math import comb
import csv,io,json,sys

CORE=('ABCD','ACBD','ACDB','ADCB','CABD','CADB','CBAD')
OPS={(1,0):(2,6,-3,-5),(0,1):(4,5,-3,-7),
     (1,1):(2,6,-3,4,-3,-7),(1,-1):(2,6,-5,7,-5,-4)}
for move,ops in list(OPS.items()):OPS[tuple(-x for x in move)]=tuple(-x for x in reversed(ops))

def points(m):return [(p,w) for p in range(2*m+1) for w in range(2*m-p+1)]
def vector(m,t):
    p,w=t;assert m>=1 and min(p,w)>=0 and p+w<=2*m
    return (9*m,p,2*m-p-w,w,7*m-p+w,9*m+p,6*m-w)
def support(x):return sum(a>0 for a in x)
def rewrites(x,y):return sum(max(0,a-b) for a,b in zip(x,y))
def distances(s,t):
    a,b=(abs(x-y) for x,y in zip(s,t));M=max(a,b);k=min(a,b)
    return a+b,2*(a+b),M,2*M+k
def choose(n,k):return comb(n,k) if 0<=k<=n else 0
def paths2(m,s,t):
    a,b=(y-x for x,y in zip(s,t));total=abs(a)+abs(b)
    if a*b>=0:return comb(total,abs(a))
    up=max(a,b);h=2*m-sum(s)
    return comb(total,up)-choose(total,up-h-1)
def paths3(s,t):
    a,b=(abs(x-y) for x,y in zip(s,t))
    return comb(max(a,b),min(a,b))
def path2(m,s,t):
    x=list(s);out=[s]
    for sign in (-1,1):
        for j in range(2):
            while (t[j]-x[j])*sign>0:
                x[j]+=sign;out.append(tuple(x))
    assert out[-1]==t and all(p>=0 and w>=0 and p+w<=2*m for p,w in out)
    return out
def path3(m,s,t):
    x=list(s);out=[s]
    while x!=list(t):
        for j in range(2):x[j]+=(t[j]>x[j])-(t[j]<x[j])
        out.append(tuple(x))
    assert all(p>=0 and w>=0 and p+w<=2*m for p,w in out)
    return out
def hits(order):
    pair=set(order[:2]);triple=set(order[:3])
    return (int(order[0]=='C'),int(order[0]=='A'),int(pair==set('AC')),
            int(pair==set('AB')),int(pair in (set('AD'),set('BC'))),
            int(triple==set('ABC')),int(triple==set('ACD')))
HITS=[hits(o) for o in CORE]
def requirements(n):
    a=2*n//3;b=6*n//11
    while b+(b+1)//2+(b+2)//3>n:b-=1
    return (a,(a+1)//2,b,(b+1)//2,(b+2)//3,a,(a+1)//2)
def optimal(x):
    return min(x)>=0 and all(sum(v*h[j] for v,h in zip(x,HITS))>=r
                            for j,r in enumerate(requirements(sum(x))))
def serial(m,s,t):
    x=list(vector(m,s));route=path3(m,s,t);out=[(0,tuple(x))]
    for a,b in zip(route,route[1:]):
        move=tuple(v-u for u,v in zip(a,b))
        for op in OPS[move]:
            x[abs(op)-1]+=1 if op>0 else -1
            assert 33*m<=sum(x)<=33*m+2 and optimal(x)
            out.append((op,tuple(x)))
        assert tuple(x)==vector(m,b)
    assert sum(op<0 for op,x in out)==rewrites(vector(m,s),vector(m,t))
    assert sum(op>0 for op,x in out)==sum(op<0 for op,x in out)
    return out
def main():
    cap();assert sys.argv[1:] in ([],['--write'])
    summaries=[];checks=0
    for m in range(1,13):
        pts=points(m);edges={2:0,3:0};hist={k:0 for k in (5,6,7)}
        for s in pts:
            x=vector(m,s);assert optimal(x);hist[support(x)]+=1
            for move,ops in OPS.items():
                t=tuple(a+b for a,b in zip(s,move))
                if min(t)<0 or sum(t)>2*m:continue
                route=serial(m,s,t);assert max(sum(v)-33*m for op,v in route)==2
                checks+=1
                if s<t:
                    c=rewrites(x,vector(m,t));edges[3]+=1
                    if c<=2:edges[2]+=1
        assert hist=={5:3,6:6*m-3,7:(2*m-1)*(m-1)}
        assert edges=={2:2*m*(2*m+1),3:2*m*(4*m+1)}
        q=2*m
        summaries.append(dict(m=m,tickets=33*m,states=len(pts),support_counts=hist,
            edges=edges,diameter_batches_2=4*m,diameter_rewrites_2=8*m,
            diameter_batches_3=2*m,diameter_rewrites_3=6*m,
            extreme_geodesics_2=comb(2*q,q)//(q+1),extreme_geodesics_3=1,
            boundary_components_2=1 if m==1 else 2*m-2,
            boundary_isolated_2=0 if m==1 else 2*m-3,
            boundary_main_size_2=6 if m==1 else 4*m+3))
    report=dict(version='v2.135 review v2135a',doi='10.5281/zenodo.24938466',date='2026-12-09',
                core=CORE,checked_m=list(range(1,13)),checked_directed_serial_moves=checks,
                serial_generators=[dict(delta=list(k),operations=list(v)) for k,v in OPS.items()],
                summaries=summaries,independent_verification=False)
    buf=io.StringIO();writer=csv.writer(buf,lineterminator='\n')
    writer.writerow(['example','m','step','operation','tickets','support',*CORE])
    examples=[(1,(2,0),(0,2)),(2,(4,0),(0,4)),(2,(2,2),(0,0)),
              (3,(0,0),(3,3)),(3,(1,4),(4,1)),(4,(2,1),(3,4))]
    for i,(m,s,t) in enumerate(examples,1):
        for step,(op,x) in enumerate(serial(m,s,t)):
            writer.writerow([i,m,step,op,sum(x),support(x),*x])
    products={'reconfigure135.json':json.dumps(report,indent=2)+'\n','serial135.csv':buf.getvalue()}
    for name,data in products.items():
        p=ROOT/'data'/name
        if sys.argv[1:]:p.write_text(data,encoding='ascii')
        else:assert p.read_text()==data
    print('PASS triangular state counts, support counts and exchange edge counts for m=1..12')
    print('PASS',checks,'directed elementary exchanges serialized with two spare tickets')
    print('PASS six complete minimum-cost serial examples; all intermediate lotteries optimal')

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    main()

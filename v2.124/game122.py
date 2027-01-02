"""Local comparison game on the 23 middle labels. Nonnegative credits use one bit mask per level."""
from mix116 import Q,limit_pc
from functools import lru_cache
from math import comb
from itertools import combinations
from pathlib import Path
import json
D=Path(__file__).resolve().parent/'data'
M=(1<<23)-1
def partition(q):
    ans=Q[q]['answers'][13:36]
    return tuple(sum(1<<i for i,v in enumerate(ans) if v==a) for a in dict.fromkeys(ans))
def cut(i):
    return (2**i-1,2**23-2**i)
def child(a,r):
    return tuple((x&r)|(y&~r) for x,y in zip(a,a[1:]+(0,)))
def start(q,e):
    return [child((0,)*e+(M,),b) for b in partition(q)]
def finer(p,q):return all(any(x&y==x for y in q) for x in p)
U=(85,86,89,90,91,92,93,94,97,99,100,101,102,103,104,106,108,110,113,117,120)
T=tuple(q for q in U if len(partition(q))==3)
A=(98,107,116,118)
def actions(ts):
    return {**{k:cut(k) for k in range(1,23)},**{q:partition(q) for q in ts}}
def zones(blocks):
    good={2**j-2**i for i in range(23) for j in range(i+3,24) if all(sum(bool(b&(2**j-2**i)) for b in pp)<=2 for pp in blocks)}
    return tuple(sorted(z for z in good if not any(z!=w and z&w==z for w in good)))
def game(ts,e,custom=None):
    P=actions(ts) if custom is None else custom;zs=zones(P.values())
    P={k:v for k,v in P.items() if not any(w!=v and finer(w,v) for w in P.values())}
    W=[[sum(comb(d,j) for j in range(i+1)) for i in range(e+1)] for d in range(3*e+7)]
    @lru_cache(None)
    def go(a,d):
        m=sum(a)
        if m.bit_count()<2:return 0
        if not d:return -1
        for z in zs:
            if sum(w*(b&z).bit_count() for w,b in zip(W[d],a))>1<<d:return -1
            v=3;cost=0
            for j in range(e,-1,-1):
                r=min(v,(a[j]&z).bit_count());cost+=r*j;v-=r
                if not v:break
            if v<=1 and cost+2-v>d:return -1
        opts=[];seen=set()
        for k,p in P.items():
            p=tuple(x&m for x in p if x&m)
            if len(p)<2 or p in seen:continue
            seen.add(p)
            cs=[child(a,b) for b in p]
            sc=sorted([(sum(w*b.bit_count() for w,b in zip(W[d-1],c)),c) for c in cs],reverse=True)
            opts.append((sc[0][0],-len(p),k,sc))
        for _,_,k,sc in sorted(opts):
            if all(go(c,d-1)>=0 for w,c in sc):return k
        return -1
    return go

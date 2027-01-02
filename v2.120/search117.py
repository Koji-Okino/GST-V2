"""Optional plan search. Proposals are verified separately by plans117.py."""
from adapt116 import *
from math import comb
import time
ids=strong('DwI')
parts={i:Q[i]['blocks'] for i in ids}
B16=((1<<16)-1)<<14
pieces=[B16,(1<<13)-1,((1<<13)-1)<<23,((1<<6)-1)<<36]
pieces=[p for p in pieces if all(len(split(p,j))<=2 for j in ids)]
def gen(e):
 w=[[sum(comb(d,l) for l in range(t+1)) for t in range(e+1)] for d in range(40)]
 def bound(a,d):
    if d==0:return True
    for p in pieces:
        if sum((p&x).bit_count()*v for x,v in zip(a,w[d]))>1<<d:return True
        z=3;t=0
        for k in range(e,-1,-1):
            h=min((a[k]&p).bit_count(),z);t+=k*h;z-=h
            if not z:break
        if t+max(0,2-z)>d:return True
    return False
 @lru_cache(None)
 def solve(a,d):
    m=sum(a)
    if m.bit_count()<2:return -1
    if d<=0 or bound(a,d):return -2
    opts=[];seen=set()
    for q,P in parts.items():
        blocks=tuple(sorted(b&m for b in P if b&m))
        if len(blocks)<=1 or blocks in seen:continue
        seen.add(blocks)
        br=[]
        for b in blocks:
            c=tuple((x&b)|(y&~b) for x,y in zip(a,a[1:]+(0,)))
            score=sum(x.bit_count()*v for x,v in zip(c,w[d-1]))
            br.append((score,c))
        br.sort(reverse=True)
        opts.append((br[0][0],-len(br),q,br))
    for _,_,q,br in sorted(opts):
        if all(solve(c,d-1)>=-1 for _,c in br):return q
    return -2
 return solve

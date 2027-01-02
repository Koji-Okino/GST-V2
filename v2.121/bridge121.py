"""An exact DP for the exceptional first query at two errors. Masks are local to G1."""
from functools import lru_cache
from math import comb
from mix116 import Q,limit_pc
from pathlib import Path
import sys,json
D=Path(__file__).resolve().parent/'data'
M=(1<<23)-1
def local(q):return tuple((b>>13)&M for b in Q[q]['blocks'] if (b>>13)&M)
def cut(k):return ((1<<k)-1,M^((1<<k)-1))
def child(s,b):return tuple((x&b)|(y&~b) for x,y in zip(s,s[1:]+(0,)))
def start(b):return (0,M^b,b)
def parts(s):
    m=sum(s)
    js=sorted({(b&m).bit_length() for b in [(1<<i)-1 for i in range(1,23)] if 0<(b&m)<m})
    return [(i,cut(i)) for i in js]
def volume(s,d):return s[0].bit_count()+(1+d)*s[1].bit_count()+(1+d+comb(d,2))*s[2].bit_count()
def options(s,d):
    choices=[]
    for q,P in parts(s):
        children=[child(s,b) for b in P]
        a,b=sorted(children,key=lambda t:volume(t,d-1),reverse=True)
        choices.append((volume(a,d-1),q,a,b))
    return sorted(choices)
@lru_cache(None)
def binary(s,d):
    if sum(s).bit_count()<=1:return 0
    if d==0 or volume(s,d)>1<<d:return -1
    for w,q,a,b in options(s,d):
        if w>1<<(d-1):break
        if binary(a,d-1)>=0 and binary(b,d-1)>=0:return q
    return -1
@lru_cache(None)
def one(s,d,t):
    # There may be one ternary node in the entire tree, including off-path branches.
    b=binary(s,d)
    if b>=0:return b
    if not d:return -1
    if all(binary(child(s,k),d-1)>=0 for k in local(t)):return t
    for _,q,a,b in options(s,d):
        if binary(b,d-1)>=0 and one(a,d-1,t)>=0:return q
        if binary(a,d-1)>=0 and one(b,d-1,t)>=0:return q
    return -1
def placements(root, types):
    """Search all positions with a binary-solvable sibling at each ancestor."""
    current={root}
    counts=[]
    hits=set()
    routes={}
    for d in range(11,0,-1):
        counts.append(len(current))
        following=set()
        for state in current:
            assert binary(state,d)<0
            for t in types:
                if all(binary(child(state,r),d-1)>=0 for r in local(t)):
                    hits.add((d,state,t))
            if d==1:continue
            for k,(left,right) in parts(state):
                a,b=child(state,left),child(state,right)
                for side,x,y in (('L',a,b),('R',b,a)):
                    if binary(y,d-1)<0:continue
                    following.add(x)
                    if d==11:routes.setdefault(x,set()).add((k,side))
        current=following
    assert counts==[1,22,256,1989,7247,9293,4693,1249,297,179,128]
    assert sum(counts)==25354 and len(hits)==2
    assert all(d==10 for d,_,_ in hits)
    paths=sorted((k,side,t) for d,x,t in hits for k,side in routes[x])
    assert paths==[(12,'R',104),(13,'L',117)]
    print('Placement states at d=11 down to 1:',counts,flush=True)
    print('All successful placements (second cut, branch, third type):',paths,flush=True)

def run():
    assert local(99)==cut(2)
    a,b=map(start,cut(2))
    assert binary(a,11)>=0 and binary(b,11)<0
    results={}
    for q in (97,100,102,104,106,108,110,113,117,120):
        results[str(q)]=one(b,11,q)
    print('One ternary node total, first action after majority:',results,flush=True)
    assert results=={'97':-1,'100':-1,'102':-1,'104':12,'106':-1,'108':-1,'110':-1,'113':-1,'117':13,'120':-1}
    assert binary(start(cut(1)[1]),11)<0
    from lower121 import U
    for q in U:
        P=local(q)
        assert 1<=len(P)<=3 and sum(P)==M
        assert all((x+(x&-x))&x==0 for x in P)  # contiguous blocks
    types=tuple(q for q in U if len(local(q))==3)
    assert list(types)==list(map(int,results))
    placements(b,types)
    for t,cut2,side in [(104,12,1),(117,13,0)]:
        # Construct the entire tree, counting nodes with multiplicity.
        count=[0,0];leaves=0
        def walk(s,d,allow):
            nonlocal leaves
            if sum(s).bit_count()<=1:
                leaves+=1;return
            assert d>0
            if allow and d==11:q=cut2
            elif allow and d==10:q=t
            else:q=binary(s,d)
            assert q>0
            if q==t:assert all(sum(s)&r for r in local(t))
            count[int(q==t)]+=1
            for j,r in enumerate(local(t) if q==t else cut(q)):
                walk(child(s,r),d-1,allow and d==11 and j==side)
        walk(a,11,False);walk(b,11,True)
        assert (count[0]+1,count[1],leaves)=={104:(1364,1,1367),117:(1371,1,1374)}[t]
        print('Type',t,'binary nodes incl. first',count[0]+1,'ternary',count[1],'leaves',leaves,flush=True)
    return results
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    limit_pc();run()


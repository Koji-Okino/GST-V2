"""Exact classification of every interval start for repertoires containing a minimum one."""
from game122 import *
from itertools import product
from lower122 import maximal
import sys
I=set(range(81,122));U0=set(U)
F=(97,106,108,110,113,117,120)
E0={82,83,84,85,87,88,96,99,101,103,105}
def allowed(p,e):
    if e==0:return p-E0
    if e==1:return (p&{91,107,116})|({90} if p&{102,104} else set())
    s=p-{82,83}
    if e>=3 or 104 not in p:s.discard(96)
    if e>=4 or (e==3 and 107 not in p):s.discard(87)
    if e>=4 or (e==3 and 116 not in p):s.discard(99)
    return s
def masks(a):
    return tuple(sum(1<<i for i,b in enumerate(a) if b==v) for v in dict.fromkeys(a))
@lru_cache(None)
def binary(b,d):
    if len(b)<2:return True
    if d==0 or sum(sum(comb(d,j) for j in range(x+1)) for x in b)>2**d:return False
    for k in range(1,len(b)):
        if all(binary(tuple(x-int((i<k)!=v) for i,x in enumerate(b) if x or ((i<k)==v)),d-1) for v in (False,True)):return True
    return False
def tests():
    menus=[set(r['queries']) for r in json.loads((D/'optimal119.json').read_bytes())['palettes']]
    fixed={86,89,90,91,92,94,97,106,108,110,113,117,120}
    pairs=[(85,93),(99,100),(101,102),(103,104)]
    cores=[fixed.union(*vv) for vv in product(*[[(a,),(b,),(a,b)] for a,b in pairs]) if {100,102,104}&set().union(*vv)]
    assert len(cores)==78 and len(menus)==14 and set.union(*menus)==U0
    assert {tuple(sorted(p)) for p in menus}=={tuple(sorted(p)) for p in cores if len(p)==17}
    assert all(any(m<=p for m in menus) for p in cores)
    assert I=={i for i,a in enumerate(Q) if a['kind']=='I'}
    groups=[(0,13),(13,36),(36,42)]
    for q in I:
        a=Q[q]['answers']
        assert all(len([i for i,j in groups if v in a[i:j]])==1 for v in set(a))==(q!=81)
        for i,j in groups:
            blocks=masks(a[i:j]);assert all((x+(x&-x))&x==0 for x in blocks)
    assert masks(Q[81]['answers'])==((1<<22)-1,(1<<36)-(1<<22),(1<<42)-(1<<36))
    for m in menus:
        assert set(F)<=m and {94,97}<=m
        for lo,hi in groups:
            for k in range(lo+1,hi):
                assert any(set(Q[q]['answers'][lo:k]).isdisjoint(Q[q]['answers'][k:hi]) for q in m)
    assert Q[120]['c']==63011 and finer(partition(120),cut(9))
    assert all({94,120}<=m for m in menus)
    assert [x.bit_count() for x in masks(Q[94]['answers'][:13])]==[6,7] and partition(94)==cut(15)
    assert [x.bit_count() for x in masks(Q[97]['answers'][:13])]==[7,6] and partition(97)[0]==1
    assert {q for q in I if len(partition(q))==1}=={82,83}
    special={82,83,87,96,99}
    assert {q for q in I if not any(finer(partition(q),cut(k)) for k in range(3,21))}==special
    assert {partition(q) for q in I if len(partition(q))==3}=={partition(q) for q in T+A}
    print('PASS 41 interval types, 14 minimum menus, 78 cores, 20 optional types, 546 cuts.')
    # Obtain all incidence totals by summing over three relevant outside types.
    # Other outside types have independent half-frequency.
    bits={87,107,116};rest=I-U0-bits
    assert len(rest)==17
    sums=[0]*6;reps=0
    for c in cores:
        for f in product((False,True),repeat=3):
            a=c|{i for i,v in zip(sorted(bits),f) if v}
            p=a|rest;reps+=2**17
            for i,s in enumerate([p]+[allowed(p,e) for e in range(5)]):
                sums[i]+=len(s&a)*2**17+len(s&rest)*2**16
    assert reps==81788928 and sums[0]==(1433+78*10)*2**20
    print('Repertoires',reps,'incidences (all, 0,1,2,3,4+)',sums)
    print('All 41, optimal counts',[len(allowed(I,e)) for e in range(5)])
    print('All 41, exclusions or inclusions',[(sorted(I-allowed(I,e)) if e!=1 else sorted(allowed(I,e))) for e in range(5)])
    for e,d in [(0,4),(1,7)]:
        g=game((),e,maximal(None))
        assert {q for q in I if all(g(s,d)>=0 for s in start(q,e))}==allowed(I,e)
        g.cache_clear()
        g=game(F,e)
        assert {q for q in I if all(g(s,d)>=0 for s in start(q,e))}==allowed(I,e)-({90} if e else set())
        for q in allowed(I,e)-{81}:
            for lo,hi in (groups[0],groups[2]):
                a=Q[q]['answers'][lo:hi]
                for v in set(a):assert binary(tuple(e-(x!=v) for x in a if e or x==v),d)
        g.cache_clear()
        print('PASS small budget',e,'mixed exclusions and interval constructions.')
    for x in [102,104]:
        g=game(F+(x,),1);assert all(g(a,7)>=0 for a in start(90,1));g.cache_clear()
    def run(q,e,ts,ok):
        g=game(ts,e);s=start(q,e)
        d=7 if e==1 else 3*e+5
        v=[g(a,d) for a in s];assert all(x>=0 for x in v)==ok
        print('PASS',q,e,'ternary options',ts,'children',v,flush=True)
        if ok:
            visited=set()
            def walk(a,d):
                if sum(a).bit_count()<=1 or (a,d) in visited:return
                visited.add((a,d));k=g(a,d);assert k>0 and d>0
                for b in actions(ts)[k]:walk(child(a,b),d-1)
            for a in s:walk(a,d)
            print('Positive states',len(visited),flush=True)
        g.cache_clear()
    run(90,1,tuple(x for x in T+A if x not in (102,104)),False)
    for q,e,t in [(96,2,104),(87,3,107),(99,3,116)]:
        run(q,e,tuple(x for x in T+A if x!=t),False)
        run(q,e,F+(t,) if q==96 else (t,),True)
    run(87,2,(108,),True);run(99,2,(117,),True)
    return dict(repertoires=reps,incidences=sums,full_starts=[sorted(allowed(I,e)) for e in range(5)],representatives={str(q):Q[q]['c'] for q in sorted(I)})
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    limit_pc();r=tests();fn=D/'starts122.json'
    if sys.argv[1:]==['--write']:fn.write_text(json.dumps(r,indent=2)+'\n')
    else:assert json.loads(fn.read_bytes())==r

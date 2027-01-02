"""Exact start rules for every repertoire whose non-81 types separate the classes."""
from game122 import *
from repertoires123 import clauses,minimize,bits,members,counter,polynomial,ALL,minimal_sets
from classify122 import allowed as old_allowed,binary,I,E0,masks
from lower122 import maximal
from itertools import product
from math import prod
import sys
H=(97,108,110)
def allowed(p,e):
    if e==0:return p-E0
    if e==1:return (p&{91,107,116})|({90} if p&{102,104} else set())
    a=p-{82,83}
    if e==2:
        if not (104 in p and p&{113,114}):a.discard(96)
        if not p&{104,116,117}:a.discard(99)
    else:
        a.discard(96)
        if e>=4 or 107 not in p:a.discard(87)
        if e>=4 or 116 not in p:a.discard(99)
    return a

def run(q,e,ts,want):
    g=game(ts,e);d=7 if e==1 else 3*e+5
    states=start(q,e);out=[g(s,d) for s in states]
    assert all(v>=0 for v in out)==want,(q,e,ts,out)
    visited=set()
    if want:
        def walk(s,d):
            if sum(s).bit_count()<2 or (s,d) in visited:return
            visited.add((s,d));k=g(s,d);assert k>0 and d>0
            for r in actions(ts)[k]:walk(child(s,r),d-1)
        for s in states:walk(s,d)
    print('PASS',q,e,'ternary',ts,'success',want,'children',out,'states',len(visited),flush=True)
    g.cache_clear()
    return dict(first=q,errors=e,ternary=list(ts),success=want,children=out,positive_states=len(visited))

def main(write=False):
    result=[]
    groups=((0,13),(13,36),(36,42))
    for q in I:
        a=Q[q]['answers']
        assert all(sum(v in a[lo:hi] for lo,hi in groups)==1 for v in set(a))==(q!=81)
        for lo,hi in groups:
            assert all((b+(b&-b))&b==0 for b in masks(a[lo:hi]))
    assert all(finer(partition(q),cut(9)) for q in (119,120,121))
    assert masks(Q[81]['answers'])==((1<<22)-1,(1<<36)-(1<<22),(1<<42)-(1<<36))
    assert [b.bit_count() for b in masks(Q[97]['answers'][:13])]==[7,6]
    assert [b.bit_count() for b in masks(Q[97]['answers'][13:22])]==[1,8]
    # Every positive e=0 start needs only ordered binary continuation locally.
    g=game((),0)
    assert {q for q in I if all(g(s,4)>=0 for s in start(q,0))}==allowed(I,0);g.cache_clear()
    for e,d in ((0,4),(1,7)):
        g=game((),e,maximal(None))
        assert {q for q in I if all(g(s,d)>=0 for s in start(q,e))}==allowed(I,e);g.cache_clear()
        for q in allowed(I,e)-{81}:
            for lo,hi in ((0,13),(36,42)):
                a=Q[q]['answers'][lo:hi]
                for v in set(a):assert binary(tuple(e-(x!=v) for x in a if e or x==v),d)
    for q in (91,107,116):result.append(run(q,1,H,True))
    for t in (102,104):result.append(run(90,1,(t,),True))
    result.append(run(90,1,tuple(t for t in T+A if t not in (102,104)),False))
    result.append(run(96,2,H+(104,113),True))
    assert [q for q in sorted(I) if partition(q)==partition(113)]==[113,114]
    assert {partition(q) for q in I if len(partition(q))==3}=={partition(q) for q in T+A}
    for removed,reps in (({104},{104}),({113,114},{113}),({104,116,117},{104,116,117})):
        assert {partition(q) for q in I-removed if len(partition(q))==3}=={partition(q) for q in T+A if q not in reps}
    result.append(run(96,2,tuple(t for t in T+A if t!=104),False))
    result.append(run(96,2,tuple(t for t in T+A if t!=113),False))
    for t in (104,116,117):result.append(run(99,2,(t,),True))
    result.append(run(99,2,tuple(t for t in T+A if t not in (104,116,117)),False))
    result.append(run(87,2,(108,),True))
    for q,t in ((87,107),(99,116)):
        result.append(run(q,3,(t,),True))
        result.append(run(q,3,tuple(x for x in T+A if x!=t),False))
    cs,_=clauses();cc=minimize([*cs,bits([119,120,121])]);count=counter(cc)
    total=sum(count([q]) for q in I);C=lambda *s:count(s)
    ex=[82,83,84,85,87,88,96,99,101,103,105]
    hit96=C(96,104,113)+C(96,104,114)-C(96,104,113,114)
    hit99=sum(C(99,x) for x in (104,116,117))-sum(C(99,x,y) for x,y in combinations((104,116,117),2))+C(99,104,116,117)
    totals=[total-sum(C(q) for q in ex),C(91)+C(107)+C(116)+C(90,102)+C(90,104)-C(90,102,104),total-C(82)-C(83)-C(96)+hit96-C(99)+hit99,total-C(82)-C(83)-C(96)-C(87)+C(87,107)-C(99)+C(99,116),total-sum(C(q) for q in (82,83,87,96,99))]
    # Separate direct summation of rule indicators over all relevant assignments per first type.
    check=[]
    for e in range(5):
        ans=0
        for q in I:
            deps=({102,104} if e==1 and q==90 else {104,113,114} if e==2 and q==96 else {104,116,117} if e==2 and q==99 else {107} if e==3 and q==87 else {116} if e==3 and q==99 else set())
            ds=sorted(deps-{q})
            for flags in product((False,True),repeat=len(ds)):
                on={q}|{x for x,v in zip(ds,flags) if v};off={x for x,v in zip(ds,flags) if not v}
                # The rule's one-budget branch assumes 90 is mandatory; all actual repertoires contain it.
                if q in allowed(on|{90},e):ans+=count(on,off)
        check.append(ans)
    assert check==totals
    strong=minimal_sets(cc)
    ex96=min((s|bits([96]) for s in strong if s&bits([104]) and not s&bits([113,114])),key=lambda s:(s.bit_count(),s))
    ex99=min((s|bits([99]) for s in strong if not s&bits([104,116,117])),key=lambda s:(s.bit_count(),s))
    for q,s in ((96,ex96),(99,ex99)):
        assert all(s&c for c in cc) and q in members(s) and q not in allowed(set(members(s)),2)
    # The new rules reduce exactly to the prior rules when a minimum menu is contained.
    old=json.loads((D/'optimal119.json').read_text())['palettes']
    for r in old:
        base=set(r['queries'])
        for flags in product((False,True),repeat=3):
            p=base|{x for x,v in zip((87,107,116),flags) if v}|(I-set(U)-{87,107,116})
            for e in range(5):assert allowed(p,e)==old_allowed(p,e)
    obj=dict(tests=result,repertoires=count(),incidences=total,optimal_incidences=totals,full_starts=[sorted(allowed(I,e)) for e in range(5)],examples={'96':members(ex96),'99':members(ex99)},representatives={str(q):Q[q]['c'] for q in I})
    fn=D/'starts123.json'
    if write:fn.write_text(json.dumps(obj,indent=2)+'\n')
    else:assert json.loads(fn.read_text())==obj
    print('PASS repertoires',count(),'incidences',total,'optimal',totals,flush=True)
    print('Examples',obj['examples'],flush=True)
    return obj
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    limit_pc();main(sys.argv[1:]==['--write'])

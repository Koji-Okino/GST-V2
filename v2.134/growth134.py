"""GST v2.134. Exact frontiers for success-optimal growing ticket allocations."""
from budget import ROOT,cap
from inherited.tickets133 import CORE,ORDERS,OTHER,UNIVERSAL,HITS,requirements,slack,laws,ticket_rule
from itertools import product,combinations
from collections import Counter
import json,sys
D=ROOT/'data'
V=(9,0,2,0,7,9,6)
U=(9,2,0,0,5,11,6)
ALL=set(range(7));SIX=ALL-{3};FIVE=SIX-{2}
FR=[(0,9),(1,7),(2,5),(3,3),(4,2),(6,1),(9,0)]
def minimum(n):return sum(x>0 for x in ticket_rule(n))
def pop(t):return sum(v>0 for v in t)
def loss(s,t):return sum(max(0,x-y) for x,y in zip(s,t))
def states(n):
    for a in laws(n):
        if set(a)<=set(CORE):yield tuple(a.get(o,0) for o in CORE)
def frontier(pairs):
    out={};last=10**9
    for (e,d),p in sorted(pairs.items()):
        if d<last:
            out[e,d]=p;last=d
    return out
def run(indices,strict=False):
    dp={(0,)*7:{(0,0):[]}};hist=[]
    for n in range(1,34):
        nxt={}
        for y in states(n):
            if any(y[j] for j in ALL-indices):continue
            excess=pop(y)-minimum(n); assert excess>=0
            cand={}
            for x,prior in dp.items():
                c=loss(x,y)
                if strict and (c>1 or excess>1):continue
                for (e,d),p in prior.items():
                    a=e+c,d+int(excess>0)
                    if a not in cand:cand[a]=p+[y]
            if cand:nxt[y]=frontier(cand)
        dp=nxt;hist.append(sorted(frontier({q:[] for f in dp.values() for q in f})))
    return hist,dp
def opt_path(indices,both,jumps):
    dp={(0,)*7:[]};c=0
    for n in range(1,34):
        dd={}
        for t in states(n):
            if any(t[j] for j in ALL-indices) or (both and pop(t)!=minimum(n)):continue
            for s,p in dp.items():
                if loss(s,t)==int(n in jumps):dd[t]=p+[t];break
        dp=dd
    return dp
def blocks():
    cut=[n for n in range(34) if slack(n)==(0,0)]
    lists=[]
    for a,b in zip(cut,cut[1:]):
        words=[]
        for word in product(range(7),repeat=b-a):
            row=requirements(a)
            for n,i in enumerate(word,a+1):
                row=tuple(x+y for x,y in zip(row,HITS[CORE[i]]))
                if any(x<y for x,y in zip(row,requirements(n))):break
            else:
                assert row==requirements(b)
                words.append(''.join(str(i+1) for i in word))
        lists.append(dict(first=a+1,last=b,choices=words))
    words=sorted(''.join(w) for w in product(*(r['choices'] for r in lists)))
    assert len(words)==len(set(words))==768
    hist=Counter((w.count('2'),w.count('3'),w.count('4')) for w in words)
    assert hist=={(0,0,2):64,(0,1,1):256,(0,2,0):192,(1,0,1):128,(1,1,0):128}
    assert sum(len(set(w))==5 for w in words)==256
    return lists,words,hist
def counts33():
    # Law paths, not labellings of physical tickets. All 24 orders allowed.
    dp={(0,)*24:(0,1,1,1)};hist=[]
    for n in range(1,34):
        nxt={}
        prev=min(x[0] for x in dp.values())
        for w in laws(n):
            if len(w)!=minimum(n):continue
            t=tuple(w.get(o,0) for o in ORDERS)
            rows=[]
            for s,(a,b,c,d) in dp.items():
                e=loss(s,t)
                rows.append((a+e,b,c*int(e<=1),d*int(a==prev)))
            v=min(row[0] for row in rows)
            nxt[t]=(v,)+tuple(sum(r[j] for r in rows if r[0]==v) for j in range(1,4))
        dp=nxt;hist.append(min(z[0] for z in dp.values()))
    out={''.join(str(i+1) for i,o in enumerate(CORE) if q[ORDERS.index(o)]):val for q,val in dp.items()}
    assert out=={'13567':(9,36,12,4),'12567':(9,36,12,4),'14567':(10,36,0,0)}
    return hist,out
def run_all():
    dom={o:next(t for t in CORE if all(x<=y for x,y in zip(HITS[o],HITS[t]))) for o in OTHER}
    seg,W,H=blocks()
    free,A=run(ALL);restricted,B=run(SIX,True)
    assert all(f==FR for f in free[25:]) and sorted(B[V])==FR
    assert free==restricted
    base=[min(e for e,d in f if d==0) for f in free]
    J=[i for i,x in enumerate(base,1) if x>(base[i-2] if i>1 else 0)]
    assert J==[7,10,12,16,18,19,24,25,26]
    all24,C=counts33();assert all24==base
    f5,_=run(FIVE)
    cum5=[min(e for e,d in f if not d) for f in f5]
    J5=[i for i,x in enumerate(cum5,1) if x>(cum5[i-2] if i>1 else 0)]
    assert J5==[7,10,12,14,16,18,19,20,24,25,26]
    assert [min(e for e,d in f) for f in f5]==[int(i>=8) for i in range(1,34)]
    choices={'free_minimum':opt_path(SIX,True,J)[V],'fixed_minimum':opt_path(FIVE,True,J5)[U],
             'fixed_success':opt_path(FIVE,False,[8])[U]}
    Wv=[w for w in W if tuple(w.count(str(j)) for j in range(1,8))==V]
    assert len(Wv)==192
    # Directly test all six-element catalogues that include the forced set U.
    alt={}
    for o in ORDERS:
        if o in UNIVERSAL:continue
        allowed=set(UNIVERSAL+[o]);costs={frozenset():0}
        for n in range(1,34):
            prev=costs;costs={}
            for law in laws(n):
                if len(law)==minimum(n) and set(law)<=allowed:
                    t=frozenset(law.items())
                    costs[t]=min(c+sum(max(0,k-law.get(j,0)) for j,k in s) for s,c in prev.items())
        alt[o]=min(costs.values())
    assert [o for o in alt if alt[o]==9]==['ACDB'] and min(alt.values())==9
    print('PASS 17 domination maps and',len(W),'words,',len(seg),'segments')
    print('PASS unrestricted and one-rewrite six-order frontiers through 33, stable from 26:',FR)
    print('PASS 24-order minimum support paths at 33:',C)
    print('PASS all 19 additions to U, unique nine-rewrite addition ACDB')
    print('PASS prefix-optimal schedules',J,J5,[8])
    report=dict(version='v2.134 v2134a',doi='10.5281/zenodo.24981736',date='2026-12-09',
       core=CORE,domination=dom,segments=seg,block_histogram=[[*k,v] for k,v in sorted(H.items())],
       six_order_set=sorted(CORE[i] for i in SIX),future_word=Wv[0],frontiers_N1_to_33=free,
       witness_paths={f'{e},{d}':p for (e,d),p in B[V].items()},prefix_paths=choices,
       free_minimum_jumps=J,fixed_minimum_jumps=J5,all24_path_counts=C,
       counts_columns=['minimum_edits','optimal_paths','optimal_paths_edit_cap_one','prefix_optimal_paths'],
       six_order_costs_at_33=alt)
    return {'growth134.json':(json.dumps(report,indent=2)+'\n').encode(),'blocks134.txt':('\n'.join(W)+'\n').encode()}
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    cap();assert sys.argv[1:] in ([],['--write'])
    for name,b in run_all().items():
        if sys.argv[1:]: (D/name).write_bytes(b)
        else:assert (D/name).read_bytes()==b

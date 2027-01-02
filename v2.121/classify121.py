"""Enumerate all separating subsets of the union and certify the small-budget inclusions."""
from itertools import combinations,product
from collections import Counter
from pathlib import Path
import json,sys
from small120 import Local,PALETTES,G,binary
from optimal119 import FORCED,PAIRS
from mix116 import Q,limit_pc
from bridge121 import local,cut,M
from lower121 import U
D=Path(__file__).resolve().parent/'data'
MIN=[tuple(p) for p in PALETTES]
def families():
    groups=[tuple(sorted(FORCED+sum(z,()))) for z in product(*[[(a,),(b,),(a,b)] for a,b in PAIRS]) if set(sum(z,()))&{100,102,104}]
    assert set(MIN)=={p for p in groups if len(p)==17}
    return MIN+sorted((p for p in groups if len(p)>17),key=lambda p:(len(p),p))
PALS=families()
def roots(p,e):
    if e==0:return sorted(set(p)-{85,99,101,103})
    if e==1:return [90,91] if set(p)&{102,104} else [91]
    if e==2:return list(p)
    return sorted(set(p)-{99})
def coarsen(q):
    return [k for k in range(3,21) if all(any(x&b==b for x in cut(k)) for b in local(q))]
def witness(p,q,e):
    return next(i for i,r in enumerate(MIN) if set(r)<=set(p) and q in roots(r,e))
def main():
    assert len(PALS)==len(set(PALS))==78
    edges={frozenset(q for q in U if Q[q]['answers'][i]!=Q[q]['answers'][j]) for i,j in combinations(range(42),2)}
    minimal={b for b in edges if not any(a<b for a in edges)}
    assert minimal=={frozenset([q]) for q in FORCED}|set(map(frozenset,PAIRS))|{frozenset([100,102,104])}
    assert len(minimal)==18
    for q in U:
        assert bool(coarsen(q))==(q!=99)
        assert all(sum(bool(b&((1<<j)-(1<<i))) for i,j in G)==1 for b in Q[q]['blocks'])
    assert [Q[q]['c'] for q in (90,91,99,104,117)]==[2477,2831,5177,6017,23009]
    assert local(99)==cut(2)
    assert {q for q in U if len(local(q))==3}=={97,100,102,104,106,108,110,113,117,120}
    assert [[b.bit_count() for b in local(q)] for q in [104,117]]==[[4,13,6],[8,13,2]]
    print('PASS: 861 pairs, 18 minimal constraints, 78 repertoires, coarsening tests.',flush=True)
    maxbad=tuple(sorted(set(U)-{102,104}))
    for p,e,d in [(U,0,5),(U,1,8),(maxbad,1,8)]:
        g=Local(p,1)
        assert sorted(g.roots(e,d))==roots(p,e)
        print('Middle range',len(p),e,roots(p,e),flush=True)
    rows=[]
    for i,p in enumerate(PALS):
        assert any(set(r)<=set(p) for r in MIN)
        for l,h in G:
            for k in range(l+1,h):
                assert any(all(not ((b&((1<<k)-1)) and (b>>k)) for b in Q[q]['blocks']) for q in p)
        for e in (0,1):
            for q in roots(p,e):witness(p,q,e)
        rows.append(dict(id=i,types=p,indices=[Q[q]['c'] for q in p],starts=[roots(p,e) for e in range(4)]))
    assert Counter(map(len,PALS))=={17:14,18:31,19:24,20:8,21:1}
    assert sum(99 in p for p in PALS)==51
    assert sum(roots(p,1)==[91] for p in PALS)==6
    for n in (14,78):
        print(n,'repertoires, total incidences',sum(map(len,PALS[:n])))
        for e in range(4):
            print('regime',e,'counts',dict(sorted(Counter(len(roots(p,e)) for p in PALS[:n]).items())),'total',sum(len(roots(p,e)) for p in PALS[:n]),'intersection',sorted(set.intersection(*(set(roots(p,e)) for p in PALS[:n]))))
    for e,d,expected in [(0,5,list(range(7,17))),(1,9,list(range(1,23)))]:
        got=[j for j in range(1,23) if all(binary(tuple(e-int((i<j)!=v) for i in range(23) if e or (i<j)==v),d-1) for v in (True,False))]
        assert got==expected
        print('Binary starts',e,got)
    from optimal119 import schedule
    def usable(p):
        return any(y in p and x not in p for x,y in PAIRS[1:]) or sum(y in p for x,y in PAIRS[1:])>=2
    supported={p for p in PALS if usable(p)}
    assert len(supported)==69 and sum(99 in p for p in supported)==42
    assert Counter(map(len,supported))=={17:14,18:25,19:21,20:8,21:1}
    for k in range(1,9):
        S={tuple(q for q,n in schedule(k,a,b,c,d).items() if n) for a,b,c,d in product(range(k+1),repeat=4) if b+c+d>=k}
        assert S==(set(MIN) if k==1 else supported)
    for row in rows:row['fixed_support_k_ge_2']=usable(row['types'])
    print('PASS: 14 fixed supports at k=1 and 69 at k=2..8, nine separating exceptions.')
    a=dict(regimes=['0','1','2','>=3'],union=U,coarsenings={str(q):coarsen(q) for q in U},repertoires=rows)
    return json.loads(json.dumps(a))
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    limit_pc();obj=main();fn=D/'starts121.json'
    if sys.argv[1:]==['--write']:fn.write_text(json.dumps(obj,indent=1)+'\n',encoding='ascii')
    else:assert json.loads(fn.read_bytes())==obj
    print('PASS: all first-type lists and 3,042 internal cut witnesses.')


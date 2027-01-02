"""Exact local minimax recursions for zero and one substitution, allowing a prescribed first call."""
from pathlib import Path
from functools import lru_cache
from mix116 import Q,limit_pc
from uniform119 import PALETTES
import sys,json
D=Path(__file__).resolve().parent/'data'
G=((0,13),(13,36),(36,42))
def mask(l,r):return (1<<r)-(1<<l)
def advance(state,b):
    s,t=state
    return (s&b,(t&b)|(s&~b))
class Local:
    def __init__(self,ids,g):
        self.ids=tuple(ids);self.g=g
        self.mask=mask(*G[g])
        self.blocks={q:tuple(v&self.mask for v in Q[q]['blocks'] if v&self.mask) for q in ids}
        @lru_cache(None)
        def choose(s,t,d):
            m=s|t
            if m.bit_count()<=1:return -1
            if d<1:return -2
            seen=set();opts=[]
            for q in self.ids:
                P=tuple(sorted(v&m for v in self.blocks[q] if v&m))
                if len(P)<2 or P in seen:continue
                seen.add(P)
                branches=sorted([advance((s,t),v) for v in P],key=lambda a:a[0].bit_count()*d+a[1].bit_count(),reverse=True)
                a=branches[0]
                opts.append((a[0].bit_count()*d+a[1].bit_count(),q,branches))
            for _,q,br in sorted(opts):
                if all(choose(*z,d-1)!=-2 for z in br):return q
            return -2
        self.choose=choose
    def start(self,e):return (self.mask,0) if e else (0,self.mask)
    def roots(self,e,d):
        s=self.start(e)
        return {q for q in self.ids if all(self.choose(*advance(s,v),d-1)!=-2 for v in self.blocks[q])}

@lru_cache(None)
def local(p,g):return Local(PALETTES[p],g)
@lru_cache(None)
def binary(s,d):
    # A list of surviving budgets in their original order. Deleted labels are omitted.
    if len(s)<2:return True
    if not d or len(s)+d*sum(s)>2**d:return False
    for j in sorted(range(1,len(s)),key=lambda j:abs(len(s)-2*j)):
        if all(binary(tuple(x-int((i<j)!=b) for i,x in enumerate(s) if x or (i<j)==b),d-1)
               for b in (True,False)):return True
    return False

def run():
    assert len(PALETTES)==14
    rows=[]
    for p,ids in enumerate(PALETTES):
        common=[]
        for e,d in [(0,5),(1,8)]:
            locs=[local(p,g) for g in range(3)]
            qs=[v.roots(e,d) for v in locs]
            roots=sorted(set.intersection(*qs))
            assert 91 in roots and all(Q[q]['kind']=='I' for q in roots)
            assert not locs[1].roots(e,d-1)
            if e:assert roots==([91] if p in (3,10) else [90,91])
            rows.append(dict(palette=p,e=e,local_roots=[sorted(x) for x in qs],common=roots))
            common.append(roots)
        print('palette',p,'no errors',common[0],'one error',common[1])
    assert [Q[i]['c'] for i in (90,91)]==[2477,2831]
    for n,d in [(13,8),(23,9)]:
        assert not binary((1,)*n,d-1) and binary((1,)*n,d)
        print('Ordered binary comparisons, one error:',n,'labels, exact depth',d)
    print('PASS: all 14 repertoires, local forced first questions at depths 5 and 8.')
    return rows

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    limit_pc();obj=run();fn=D/'small120.json'
    if sys.argv[1:]==['--write']:fn.write_text(json.dumps(obj,indent=2)+'\n',encoding='ascii')
    else:assert json.loads(fn.read_bytes())==obj

"""Liftable lower proof for type 99, with the union of the 14 repertoires for continuation."""
from pathlib import Path
from functools import lru_cache
from collections import Counter
from math import comb
import sys,json
from bridge121 import M,local,start,child,cut
from uniform119 import PALETTES
from mix116 import Q,limit_pc
D=Path(__file__).resolve().parent/'data'
U=tuple(sorted(set.union(*map(set,PALETTES))))
PARTS=[local(q) for q in U]
ZONES=[(1<<b)-(1<<a) for a,b in ((0,16),(1,17),(4,18),(5,19),(6,20),(7,21),(8,22),(9,23))]
ROOT=(0,0,3,M^3)
def obstruction(a,d,lost):
    for z in ZONES:
        u=sorted([i for i,b in enumerate(a) for _ in range((b&z).bit_count())],reverse=True)
        if len(u)>=3:
            if sum(u[:3])+2>d:return 'triple'
            if sum(sum(comb(d,j) for j in range(x+1)) for x in u)>1<<d:return 'volume'
        if len(u)==2 and z&lost and sum(u)+1>d:return 'pair_plus_one'
    return ''
def generate():
    from lift117 import trial,parts,suc
    parts.clear()
    parts.update({q:Q[q]['blocks'] for q in U})
    _,lose,term=trial(3,M<<13,14)
    allrows=set()
    def walk(a,d):
        if (d,a) in allrows:return
        assert d>0 and lose(a,d)
        allrows.add((d,a))
        for P in parts.values():
            moves=[(suc(a,b),a[0]&~b) for b in P if b&sum(a)]
            if len(moves)<2 or any(term(v,d-1,lost) for v,lost in moves):continue
            v=next(v for v,lost in sorted(moves,key=lambda z:((d-1,z[0]) in allrows,sum(x.bit_count()*(d+1)**i for i,x in enumerate(z[0]))),reverse=True) if lose(v,d-1))
            walk(v,d-1)
    walk(tuple(x<<13 for x in ROOT),14)
    return [[d,*[x>>13 for x in a]] for d,a in sorted(allrows)]
def check(cert):
    assert len(U)==21 and local(99)==cut(2)
    assert child((0,0,0,M),M^3)==ROOT
    for q,P in zip(U,PARTS):
        answers=Q[q]['answers'][13:36]
        rebuilt=sorted(sum(1<<j for j,x in enumerate(answers) if x==v) for v in set(answers))
        assert sorted(P)==rebuilt
        assert all(sum(bool(x&z) for x in P)<=2 for z in ZONES)
    good={(1<<j)-(1<<i) for i in range(23) for j in range(i+1,24)
          if all(sum(bool(((1<<j)-(1<<i))&x) for x in P)<=2 for P in PARTS)}
    assert set(ZONES)=={z for z in good if not any(z!=u and z&u==z for u in good)}
    proved=set();stats=Counter()
    for row in cert:
        d,*v=row
        a=tuple(v);m=sum(a)
        assert 1<=d<=14 and len(a)==4 and all(0<=x<=M for x in a)
        assert sum(x.bit_count() for x in a)==m.bit_count()>=3 and 0<m<=M
        assert (d,a) not in proved
        for P in PARTS:
            if any(b&m==m for b in P):
                stats['constant']+=1;continue
            for b in P:
                if not b&m:continue
                c=child(a,b)
                reason=obstruction(c,d-1,a[0]&~b)
                if reason or (d-1,c) in proved:
                    stats[reason or 'earlier']+=1
                    break
            else:raise ValueError('unproved branch')
        proved.add((d,a))
    assert (14,ROOT) in proved and sum(stats.values())==21*len(cert)
    assert len(cert)==1130 and stats==Counter(constant=1167,triple=17155,volume=3333,earlier=2075)
    print('PASS: type 99, e=3+h, excluded remaining depth 14+3h, rows',len(cert),'decisions',sum(stats.values()),dict(stats))
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    limit_pc();fn=D/'lower121.json'
    if sys.argv[1:]==['--write']:fn.write_text(json.dumps(generate(),separators=(',',':'))+'\n',encoding='ascii')
    check(json.loads(fn.read_bytes()))


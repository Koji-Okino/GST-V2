"""Replay positive 36-label certificates from the physical reply partitions. No game search."""
from mix116 import Q,limit_pc
from pathlib import Path
from collections import Counter
from itertools import groupby
from functools import lru_cache
import json,gzip,sys
DATA=Path(__file__).resolve().parent/'data'
A=(1<<13)-1
B=((1<<23)-1)<<13
AB=A|B
def partition36(q):
    t=Q[q]['answers'][:36]
    return [sum(1<<j for j,w in enumerate(t) if w==v) for v in dict.fromkeys(t)]
def refines(p,split):
    return all(any(x&y==x for y in split) for x in p)
def blocks(k):
    if k<0:
        assert -12<=k<=-1
        a=2**(-k)-1
        return [a,A-a,B]
    if 1<=k<=22:
        if k==9:return partition36(81)
        b=((1<<k)-1)<<13
        return [A,b,B-b]
    assert k in (97,102,104,107,108,110,113,116,117,118)
    return [A]+[x&B for x in partition36(k) if x&B]
def prepare():
    info=json.loads((DATA/'repertoires123.json').read_text())
    menus=[set(s) for s in info['minimal_sets'] if 81 in s]
    assert len(menus)==216
    assert partition36(81)==[(1<<22)-1,AB-((1<<22)-1)]
    assert blocks(113)==[A]+[x&B for x in partition36(114) if x&B]
    for s in menus:
        assert {81,97,108,110,118}<=s and not s&{119,120,121}
        for k in [*range(-12,0),*range(1,23),97,108,110,118]:
            assert any(refines(partition36(q),blocks(k)) for q in s)
        for i in range(1,6):
            assert any(set(Q[q]['answers'][36:36+i]).isdisjoint(Q[q]['answers'][36+i:]) for q in s)
    for q in range(81,122):
        t=Q[q]['answers']
        assert not set(t[:36])&set(t[36:])
    print('PASS 216 minimal menus, ordinary cuts, joint cut 22, guaranteed ternary choices, six-label cuts and separation')
def expected(e):
    h=(97,108,110,118)
    if e==1:return {h:{91,107,116},h+(102,):{90},h+(104,):{90}}
    out={h:set(range(81,119))-{82,83,87,96,99}}
    if e==2:
        out[h].add(87)
        out[h+(104,113,)]={96}
        for k in (104,116,117):out[h+(k,)]={99}
    if e==3:
        out[h+(107,)]={87};out[h+(116,)]={99}
    return out
def next_masks(state,r):
    return tuple((m&r)|((state[j+1] if j+1<len(state) else 0)&(AB-r)) for j,m in enumerate(state))
@lru_cache(None)
def six(a,d):
    if len(a)<=1:return True
    if d<=0:return False
    for k in range(1,len(a)):
        if all(six(tuple(b-(v!=(i<k)) for i,b in enumerate(a) if b>0 or v==(i<k)),d-1) for v in (0,1)):return True
    return False
def replay(e):
    d=8 if e==1 else 3*e+6
    assert six((e,)*6,d-1)
    obj=json.loads(gzip.decompress((DATA/f'joint124_{e}.json.gz').read_bytes()))
    todo=expected(e);stats=Counter()
    for ts,qs,rows in obj:
        ts=tuple(ts)
        assert set(qs)<=todo[ts] and len(set(qs))==len(qs)
        todo[ts]-=set(qs)
        if not todo[ts]:del todo[ts]
        table={}
        for row in rows:
            assert len(row)==2*(e+1)+2
            t,*ms,k=row
            u,v=ms[:e+1],ms[e+1:]
            assert all(0<=m<=A for m in u) and all(0<=m<(1<<23) for m in v)
            masks=tuple(a+(b<<13) for a,b in zip(u,v))
            assert sum(m.bit_count() for m in masks)==sum(masks).bit_count()>=2
            assert 1<=t<d and (t,masks) not in table
            assert k in ts or 1<=k<=22 or -12<=k<0
            table[t,masks]=k
        seen=set()
        def follow(t,masks):
            live=sum(masks)
            if live.bit_count()<=1:return
            if (t,masks) in seen:return
            assert t>0
            k=table[t,masks];seen.add((t,masks))
            stats['rows']+=1
            if k==9 and live&A and live&B:stats['crossing_while_both_live']+=1
            for r in blocks(k):
                if not live&r:continue
                stats['edges']+=1
                follow(t-1,next_masks(masks,r))
        for q in qs:
            for r in partition36(q):
                follow(d-1,next_masks((0,)*e+(AB,),r))
            stats['starts']+=1
        assert seen==table.keys()
    assert not todo
    print('PASS e',e,dict(stats),flush=True)
    return dict(stats)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    limit_pc();prepare()
    for e in range(1,1+int(sys.argv[1] if len(sys.argv)>1 else '5')):replay(e)

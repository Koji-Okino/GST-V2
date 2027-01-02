"""All separating interval repertoires, exact size polynomials and minimal supports."""
from mix116 import Q,limit_pc
from functools import lru_cache
from itertools import combinations,product
from collections import Counter
from math import comb
from pathlib import Path
import json,sys
D=Path(__file__).resolve().parent/'data';I=tuple(range(81,122));ALL=(1<<41)-1

def bits(s):return sum(1<<(q-81) for q in s)
def members(m):return [q for q in I if m>>(q-81)&1]
def minimize(cs):
    out=[]
    for c in sorted(set(cs),key=lambda x:(x.bit_count(),x)):
        if not any(a&c==a for a in out):out.append(c)
    return tuple(sorted(out))
def clauses():
    pair={}
    for a,b in combinations(range(42),2):
        c=bits(q for q in I if Q[q]['answers'][a]!=Q[q]['answers'][b]);assert c
        pair.setdefault(c,(a,b))
    cs=minimize(pair)
    return cs,pair

def plus(a,b):
    out=[0]*max(len(a),len(b))
    for i,x in enumerate(a):out[i]+=x
    for i,x in enumerate(b):out[i]+=x
    return tuple(out)
def times(a,b):
    out=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):out[i+j]+=x*y
    return tuple(out)
@lru_cache(None)
def polynomial(cs,vs):
    if 0 in cs:return (0,)
    if not cs:return tuple(comb(vs.bit_count(),j) for j in range(vs.bit_count()+1))
    union=0
    for c in cs:union|=c
    free=vs&~union
    if free:return times(polynomial(cs,union),tuple(comb(free.bit_count(),j) for j in range(free.bit_count()+1)))
    q=max((1<<j for j in range(41) if vs>>j&1),key=lambda b:sum(bool(c&b) for c in cs))
    yes=minimize(c for c in cs if not c&q);no=minimize(c&~q for c in cs)
    return plus((0,)+polynomial(yes,vs^q),polynomial(no,vs^q))

def components(cs,vs=ALL):
    work=list(cs);out=[]
    while work:
        group=[work.pop(0)];v=group[0]
        while True:
            hit=[c for c in work if c&v]
            if not hit:break
            for c in hit:work.remove(c);group.append(c);v|=c
        names=members(v);assignments=[]
        for mask in range(1<<len(names)):
            a=bits(q for j,q in enumerate(names) if mask>>j&1)
            if all(a&c for c in group):assignments.append(a)
        out.append((v,tuple(group),tuple(assignments)))
    used=0
    for v,_,_ in out:used|=v
    for q in members(vs&~used):out.append((bits([q]),(),(0,bits([q]))))
    return out

def minimal_sets(cs):
    supports={0}
    for c in sorted(cs,key=lambda x:(x.bit_count(),x)):
        candidates=set()
        for s in supports:
            if s&c:candidates.add(s)
            else:
                for q in members(c):candidates.add(s|bits([q]))
        supports=set(minimize(candidates))
    return sorted(supports,key=lambda x:(x.bit_count(),x))

def counter(cs):
    comps=components(cs)
    def count(on=(),off=()):
        a,b=bits(on),bits(off)
        if a&b:return 0
        value=1
        for v,_,choices in comps:
            value*=sum(x&(a&v)==a&v and not x&b for x in choices)
        return value
    return count

def main(write=False):
    cs,pairs=clauses();strong=minimize([*cs,bits([119,120,121])])
    assert len(pairs)==318 and len(cs)==len(strong)==22
    assert minimize(c&~1 for c in cs)==strong
    allsets=minimal_sets(cs);strongsets=minimal_sets(strong)
    for cc,ms in ((cs,allsets),(strong,strongsets)):
        local=[]
        for v,g,choices in components(cc):
            local.append([a for a in choices if not any(b!=a and b&a==b for b in choices)])
        cartesian=set()
        for choice in product(*local):
            a=0
            for b in choice:a|=b
            cartesian.add(a)
        assert cartesian==set(ms)
    assert len(allsets)==1080 and Counter(s.bit_count() for s in allsets)=={17:14,18:172,19:454,20:368,21:72}
    assert len(strongsets)==864 and all(s&bits([119,120,121]) for s in strongsets)
    assert set(strongsets)=={s for s in allsets if s&bits([119,120,121])}
    for s in allsets:
        assert all(s&c for c in cs)
        assert all(any((s^bits([q]))&c==0 for c in cs) for q in members(s))
    reports={}
    for name,cc in [('all',cs),('strong',strong)]:
        poly=polynomial(cc,ALL);cp=(1,);group=[]
        for v,g,choices in components(cc):
            p=[sum(a.bit_count()==j for a in choices) for j in range(v.bit_count()+1)]
            cp=times(cp,p);group.append(dict(types=members(v),clauses=[members(c) for c in g],count=len(choices),polynomial=p))
        assert tuple(poly)==cp and len(poly)==42
        count=counter(cc);assert count()==sum(poly)
        incidences=sum(j*n for j,n in enumerate(poly));assert incidences==sum(count([q]) for q in I)
        reports[name]=dict(count=sum(poly),incidences=incidences,polynomial=poly,components=group)
    assert reports['all']['count']==302818560 and reports['strong']['count']==289259520
    all_witnesses=0
    for s in allsets:
        for lo,hi in ((0,13),(13,36),(36,42)):
            for k in range(lo+1,hi):
                assert any(set(Q[q]['answers'][lo:k]).isdisjoint(Q[q]['answers'][k:hi]) for q in members(s))
                all_witnesses+=1
    assert all_witnesses==42120
    zero_excluded={82,83,84,85,87,88,96,99,101,103,105}
    all_count=counter(cs)
    all_zero_optimal=sum(all_count([q]) for q in I if q not in zero_excluded)
    assert all_zero_optimal==6567034624
    # Verify every ordered cut has a range-separating witness in every minimal strong set.
    witness_count=0
    for s in strongsets:
        p=members(s)
        assert {86,89,90,91,92,94,97,108,110}<=set(p)
        for lo,hi in ((0,13),(13,36),(36,42)):
            for k in range(lo+1,hi):
                assert any(q!=81 and set(Q[q]['answers'][lo:k]).isdisjoint(Q[q]['answers'][k:hi]) for q in p)
                witness_count+=1
    assert witness_count==33696
    old=[bits(x['queries']) for x in json.loads((D/'optimal119.json').read_text())['palettes']]
    assert set(old)=={s for s in allsets if s.bit_count()==17}
    result=dict(clauses=[dict(types=members(c),pair=pairs[c]) for c in cs],minimal_sets=[members(s) for s in allsets],minimal_histogram=dict(sorted(Counter(s.bit_count() for s in allsets).items())),strong_minimal_histogram=dict(sorted(Counter(s.bit_count() for s in strongsets).items())),reports=reports,all_cut_witnesses=all_witnesses,all_zero_optimal=all_zero_optimal,cut_witnesses=witness_count,old_covered=81788928,new_strong=207470592,forced81=13559040)
    fn=D/'repertoires123.json'
    if write:fn.write_text(json.dumps(result,indent=2)+'\n')
    else:assert json.loads(fn.read_text())==json.loads(json.dumps(result))
    print('PASS all',reports['all']['count'],'strong',reports['strong']['count'],'forced81',result['forced81'],flush=True)
    print('Minimal sizes',dict(sorted(Counter(s.bit_count() for s in allsets).items())),'cut witnesses',witness_count,flush=True)
    print('Incidences',[(k,v['incidences']) for k,v in reports.items()],flush=True)
    return result
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    limit_pc();main(sys.argv[1:]==['--write'])

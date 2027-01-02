"""Restrict the inherited uniform decoder to any of 14 minimum repertoires."""
from functools import lru_cache
from contextlib import redirect_stdout
from pathlib import Path
import argparse, io, json, random
import uniform117 as old
from optimal119 import certificate
from mix116 import Q, ALL, classes, split, limit_pc

ROOT=Path(__file__).resolve().parent
PALETTES=[p['queries'] for p in json.loads((ROOT/'data/optimal119.json').read_bytes())['palettes']]
BASE_ROUTE=old.routes()

def install(index):
    ids=PALETTES[index]
    route={}
    for q in ids:
        d={}
        for i,a in enumerate(Q[q]['answers']):d.setdefault(a,[]).append(i)
        assert all(len({old.GROUP[i] for i in block})==1 for block in d.values())
        route[q]=d
    cuts={}
    for h,(l,u) in enumerate(old.ranges):
        for c in range(l+1,u):
            cuts[h,c]=next(q for q in ids if all(min(b)>=c or max(b)<c for b in route[q].values()))
    assert len(ids)==17 and len(cuts)==39 and {90,94}<=set(ids)
    assert [list(route[q].values()) for q in (90,94)]==[list(BASE_ROUTE[q].values()) for q in (90,94)]
    old.route=route;old.cuts=cuts
    return cuts

def play(e,u,get,palette=0):
    if min(e,u)<0:raise ValueError('Budgets must be nonnegative')
    install(palette)
    games=[old.Local(h) for h in range(3)]
    focus=1;faults=[0]*42;ordinary=erasures=0;trace=[]
    while ordinary<3*e+9:
        active=games[focus];q=active.ask();received=get(q,list(old.route[q]))
        if received is None:
            erasures+=1
            if erasures>u:raise ValueError('Erasure budget exceeded')
            trace.append(dict(q=q,index=Q[q]['c'],received=None,remaining=sum(f<=e for f in faults)))
            continue
        ordinary+=1
        v=received if received in old.route[q] else next(iter(old.route[q]))
        block=old.route[q][v];group=old.GROUP[block[0]]
        if group==focus:active.answer(block)
        focus=group
        faults=[x+int(a!=v) for x,a in zip(faults,Q[q]['answers'])]
        left=[i for i,x in enumerate(faults) if x<=e]
        trace.append(dict(q=q,index=Q[q]['c'],received=received,normalized=v,remaining=len(left)))
        if len(left)==1:return left[0],trace
    raise ValueError('No unique class within the stated substitution budget')

def structural():
    with redirect_stdout(io.StringIO()):old.bounds()
    report=[]
    for index,ids in enumerate(PALETTES):
        cuts=install(index)
        @lru_cache(None)
        def depth(s):
            if s.bit_count()<2:return 0
            return 1+min(max(depth(t) for t in split(s,q)) for q in ids if len(split(s,q))>1)
        assert depth(ALL)==5
        report.append(dict(palette=index,queries=ids,indices=[Q[q]['c'] for q in ids],
            no_error_optimum=5,cuts=[dict(group=h,boundary=c,query=q) for (h,c),q in sorted(cuts.items())]))
    return report

def tests():
    rows=structural();rng=random.Random(119)
    runs=0;worst={}
    for p in range(14):
        for e in (0,1,2,3,8,20):
            for target in range(42):
                for mode in ('early','spread','unregistered'):
                    bad=set(range(1,e+1)) if mode!='spread' else set(rng.sample(range(1,3*e+10),e))
                    erased={1,4};state=[0,0]
                    def get(q,answers):
                        state[0]+=1
                        if state[0] in erased:return None
                        state[1]+=1;true=Q[q]['answers'][target]
                        if state[1] not in bad:return true
                        if mode=='unregistered':return 'not-an-interval'
                        return rng.choice([a for a in answers if a!=true])
                    got,trace=play(e,2,get,p)
                    assert got==target and len(trace)<=3*e+11
                    assert all(t['q'] in PALETTES[p] for t in trace)
                    runs+=1;worst[e]=max(worst.get(e,0),len(trace))
    return dict(structural=rows,simulations=runs,seed=119,
        budgets=[0,1,2,3,8,20],erasures=2,worst_calls={str(e):n for e,n in sorted(worst.items())},
        claim='Simulations supplement the exact structural certificate and inherited uniform proof.')

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    limit_pc();ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--write',action='store_true');ap.add_argument('--demo',action='store_true')
    ap.add_argument('--palette',type=int,default=0,choices=range(14))
    ap.add_argument('--errors',type=int,default=8);ap.add_argument('--erasures',type=int,default=1)
    args=ap.parse_args()
    if args.demo:
        target=next(i for i,g in enumerate(classes) if 502537 in g);state=[0,0]
        def get(q,answers):
            state[0]+=1
            if state[0]<=args.erasures:return None
            state[1]+=1;true=Q[q]['answers'][target]
            return next(a for a in answers if a!=true) if state[1]<=args.errors else true
        got,trace=play(args.errors,args.erasures,get,args.palette)
        assert got==target
        print(json.dumps(dict(class_id=got,histories=classes[got],calls=len(trace),trace=trace),indent=2))
    else:
        result=tests();path=ROOT/'data/uniform119.json'
        if args.write:path.write_text(json.dumps(result,indent=2)+'\n',encoding='ascii')
        else:assert result==json.loads(path.read_bytes())
        print('PASS: all 14 minimum repertoires; 546 cut witnesses; no-error optima all 5;',result['simulations'],'seeded simulations.')
        print('Observed maximum calls (two erasures):',result['worst_calls'])

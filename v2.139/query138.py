"""Read an optimal allocation as a JSON object. Optionally construct a shortest path."""
from budget import ROOT,cap
import csv,json,sys,argparse
from inherited.tickets133 import ORDERS,CORE,requirements,HITS
from functools import lru_cache
I=[ORDERS.index(o) for o in CORE]
def rows(name):
    with (ROOT/'data'/name).open(newline='') as f:
        a=csv.reader(f);next(a)
        return [tuple(map(int,row)) for row in a]
@lru_cache(None)
def db():
    return ({(r,tuple(x)):j for r,j,*x in rows('bases138.csv')},{x[:6]:x[6:] for x in rows('labels138.csv')})
def profile(x):
    if len(x)!=24 or any(type(i)!=int or i<0 for i in x):return None
    n=sum(x)
    if any(sum(u*HITS[o][i] for u,o in zip(x,ORDERS))<w for i,w in enumerate(requirements(n))):return None
    m,r=divmod(n-1,33) if n else (0,-1)
    r+=1;p,l,w=[x[t] for t in I[1:4]];v=list(x)
    for k,u,d in zip(I,(0,-p,p+w,-w,p-w,-p,w),(9,0,2,0,7,9,6)):v[k]+=u-m*d
    bases,labels=db();j=bases[r,tuple(v)]
    key=(r,j,p,l,w,9) if not m else (r,j,min(1,p),min(2,l),min(1,w),max(-1,min(p-m,2)))
    h,g,c=labels[key]
    if h<0:return 'isolated'
    a=c+(2*max(p-m,0) if m else 0)
    return dict(N=n,minimum_spares=h,steps_at_minimum=n+2*a+2*g,shortest_steps=n+2*a,spares_for_shortest=h+int(g>0))
def distance(x,ceiling):
    if sum(x)>ceiling:return None
    d=profile(x)
    if not isinstance(d,dict) or sum(x)+d['minimum_spares']>ceiling:return None
    return d['steps_at_minimum'] if ceiling==sum(x)+d['minimum_spares'] else d['shortest_steps']
def path(x,ceiling):
    steps=distance(x,ceiling)
    if steps is None:raise ValueError('No path under this ceiling')
    while steps:
        for s in [-1,1]:
            for i,o in enumerate(ORDERS):
                if x[i]+s<0:continue
                z=list(x);z[i]+=s
                if distance(z,ceiling)==steps-1:
                    yield ('+' if s==1 else '-')+o
                    x=tuple(z);steps-=1;break
            else:continue
            break
        else:raise RuntimeError('No descending edge')
    assert not any(x)
def test():
    examples=json.loads((ROOT/'data/examples138.json').read_bytes())
    for row in examples:
        x=tuple(row['start'].get(o,0) for o in ORDERS)
        ops=list(path(x,row['ceiling']));assert len(ops)==row['length']
        for op in row['operations']:
            z=list(x);z[ORDERS.index(op[1:])]+=1 if op.startswith('+') else -1
            assert distance(z,row['ceiling'])==distance(x,row['ceiling'])-1;x=tuple(z)
        assert not any(x)
    for m in [1,2,1000,10**9]:
        x=tuple(dict(zip(CORE,[9*m,2*m,0,0,5*m,11*m,6*m])).get(o,0) for o in ORDERS)
        assert profile(x)['shortest_steps']==37*m
    print('PASS six witness paths and 33k-ticket checks up to k=10^9')
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    cap();a=argparse.ArgumentParser();a.add_argument('allocation',nargs='?');a.add_argument('--ceiling',type=int);q=a.parse_args()
    if q.allocation is None:test()
    else:
        v=json.loads(q.allocation)
        if not isinstance(v,dict) or set(v)-set(ORDERS):raise ValueError('Unknown order')
        x=tuple(v.get(o,0) for o in ORDERS);d=profile(x)
        if d is None:raise ValueError('Not an optimal allocation')
        print(json.dumps(d))
        if q.ceiling is not None:
            for op in path(x,q.ceiling):print(op)

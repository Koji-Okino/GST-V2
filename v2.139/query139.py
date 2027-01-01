"""Return counts by exact peak. Optionally unrank an optimal path at a fixed ceiling."""
from budget import cap,ROOT
from query138 import ORDERS,profile,distance
from collections import Counter
from functools import lru_cache
import argparse,sys,json
from solve138 import put
from peaks139 import exponent
def count_paths(start,ceiling=None,rank=None,exact_peak=None):
    if len(start)!=24 or profile(start) is None:raise ValueError('Not an optimal allocation')
    n=sum(start)
    if ceiling is not None and (type(ceiling)!=int or ceiling<n):raise ValueError('Ceiling below start')
    @lru_cache(None)
    def dist(x):
        if ceiling is not None:return distance(x,ceiling)
        a=profile(x)
        return a['shortest_steps'] if isinstance(a,dict) else None
    L=dist(start)
    if L is None:return dict(reachable=False,count=0)
    layers=[set() for _ in range(L+1)];layers[L].add(start);adj={}
    for t in range(L,0,-1):
        for x in layers[t]:
            adj[x]=[]
            for sign in [-1,1]:
                for j,o in enumerate(ORDERS):
                    if x[j]+sign<0:continue
                    y=x[:j]+(x[j]+sign,)+x[j+1:]
                    if dist(y)==t-1:
                        layers[t-1].add(y);adj[x].append((('+' if sign>0 else '-')+o,y))
            assert adj[x]
    assert layers[0]=={(0,)*24}
    counts={(0,)*24:{0:1}}
    for layer in layers[1:]:
        for x in layer:
            z=Counter();h=sum(x)
            for _,y in adj[x]:
                for high,b in counts[y].items():z[max(h,high)]+=b
            counts[x]=dict(z)
    f=counts[start]
    assert all(v%(1<<exponent(H))==0 for H,v in f.items())
    ans=dict(reachable=True,N=n,absolute_ceiling=ceiling,length=L,count=sum(f.values()),by_exact_spares={k-n:v for k,v in sorted(f.items())})
    if rank is not None:
        if type(rank)!=int or rank<1:raise ValueError('Rank starts at one')
        if exact_peak is not None and exact_peak not in ans['by_exact_spares']:raise ValueError('Unavailable peak')
        initial=rank;seen=n;u=start;ops=[]
        for t in range(L):
            for op,v in adj[u]:
                weight=sum(a for h,a in counts[v].items() if exact_peak is None or max(seen,h)==n+exact_peak)
                if rank>weight:rank-=weight
                else:
                    ops.append(op);seen=max(seen,sum(v));u=v;break
            else:raise ValueError('Rank exceeds path count')
        if rank!=1:raise ValueError('Rank exceeds path count')
        assert not any(u) and (exact_peak is None or seen==n+exact_peak)
        ans.update(rank=initial,restricted_to=exact_peak,operations=ops,peak=seen)
    return ans
def parse(v):
    if not isinstance(v,dict) or set(v)-set(ORDERS):raise ValueError('Unknown order')
    return tuple(v.get(o,0) for o in ORDERS)
def test():
    out=[]
    for example in json.loads((ROOT/'data/examples139.json').read_bytes()).values():
        x=parse(example['start']);v=example['paths_by_peak'];a=count_paths(x)
        assert a['length']==example['distance'] and a['by_exact_spares']=={j:n for j,n in enumerate(v) if n}
        for j,c in enumerate(v):
            if not c:continue
            for rank in sorted({1,c}):
                t=count_paths(x,rank=rank,exact_peak=j);assert t['peak']==sum(x)+j
                out.append(dict(start=example['start'],**t))
    prev=json.loads((ROOT/'data/examples138.json').read_bytes())
    for row,(*_,length,cnt) in zip(prev,json.loads((ROOT/'data/bfs139.json').read_bytes())['earlier_examples']):
        x=parse(row['start']);a=count_paths(x,row['ceiling'],cnt)
        assert a['length']==length and a['count']==cnt
        out.append(dict(start=row['start'],**a))
    for j in (0,1,2,3,4):
        x=parse(prev[-1]['start']);a=count_paths(x,33+j)
        assert a['count']==(2560 if j<2 else 3072)
    put('paths139.json',out);print('PASS first and last paths for all ten supports, earlier examples and 33-ticket ceilings:',len(out),'records')
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    cap()
    if sys.argv[1:] in ([],['--write']):test()
    else:
        p=argparse.ArgumentParser(description=__doc__)
        p.add_argument('allocation');p.add_argument('--ceiling',type=int);p.add_argument('--rank',type=int);p.add_argument('--peak',type=int)
        a=p.parse_args()
        if a.rank is None and a.peak is not None:p.error('--peak requires --rank')
        if hasattr(sys,'set_int_max_str_digits'):sys.set_int_max_str_digits(0)
        print(json.dumps(count_paths(parse(json.loads(a.allocation)),a.ceiling,a.rank,a.peak),indent=2))

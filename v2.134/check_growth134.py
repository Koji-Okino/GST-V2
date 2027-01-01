"""Second calculation. Raw 24-order column search, cost DP and prefix trees."""
from budget import cap,ROOT
from itertools import permutations
from collections import Counter
from functools import lru_cache
import json,sys
D=ROOT/'data'
def col(o):
    p=set(o[:2]);t=set(o[:3])
    return tuple(map(int,(o[0]=='C',o[0]=='A',p==set('AC'),p==set('AB'),
              p in (set('AD'),set('BC')),t==set('ABC'),t==set('ACD'))))
O=sorted(map(''.join,permutations('ABCD')),key=lambda o:(sum(col(o)),o))
C=list(map(col,O));K=O[-7:]
@lru_cache(None)
def bounds(n):
    a=max(min(i,2*(n-i)) for i in range(n+1))
    b=max(min(i,2*j,3*(n-i-j)) for i in range(n+1) for j in range(n-i+1))
    return a,(a+1)//2,b,(b+1)//2,(b+2)//3,a,(a+1)//2
last=[max(i for i in range(24) if C[i][j]) for j in range(7)]
def layer(n):
    def visit(i,r,d):
        if not r:
            if not any(d):yield (0,)*(24-i)
            return
        if i==24 or any(j<i and z for j,z in zip(last,d)):return
        top=r
        for lo,hi in [(0,2),(2,5),(5,7)]:
            total=sum(d[lo:hi]);assert sum(C[i][lo:hi])<=1
            if total>r:return
            if not any(C[i][lo:hi]):top=min(top,r-total)
        for a,b in zip(C[i],d):
            if not a:top=min(top,r-b)
        start=max([0]+[z for z,j in zip(d,last) if j==i])
        for v in range(start,top+1):
            for s in visit(i+1,r-v,tuple(max(0,b-a*v) for a,b in zip(C[i],d))):
                yield (v,)+s
    return set(visit(0,n,bounds(n)))
def feasible(t,n):
    return min(t)>=0 and sum(t)==n and all(sum(q*c[j] for q,c in zip(t,C))>=need for j,need in enumerate(bounds(n)))
def cost(a,b):
    return (sum(abs(x-y) for x,y in zip(a,b))-1)//2
def minim(pairs):
    a=sorted(set(map(tuple,pairs)));best=999;f=[]
    for e,b in a:
        if b<best:f.append([e,b]);best=b
    return f
def main():
    z=json.loads((D/'growth134.json').read_bytes())
    assert K==z['core'] and z['doi']=='10.5281/zenodo.24981736'
    layers=[{(0,)*24}]+[layer(n) for n in range(1,34)]
    ns=[min(sum(x>0 for x in a) for a in L) for L in layers]
    opts=[{t for t in L if sum(q>0 for q in t)==k} for L,k in zip(layers,ns)]
    f={(0,)*24:[[0,0]]};g={(0,)*24:(0,1,1,1)}
    for n in range(1,34):
        d={}
        for t in layers[n]:
            b=int(t not in opts[n])
            d[t]=minim((e+k,r+b) for s,v in f.items() for k in [cost(s,t)] for e,r in v)
        f=d
        assert minim(p for v in f.values() for p in v)==z['frontiers_N1_to_33'][n-1]
        minimum=min(x[0] for x in g.values());new={}
        for t in opts[n]:
            best=min(x[0]+cost(s,t) for s,x in g.items())
            stat=[best,0,0,0]
            for s,(a,x,y,r) in g.items():
                if a+cost(s,t)==best:
                    stat[1]+=x;stat[2]+=y*(best-a<=1);stat[3]+=r*(a==minimum)
            new[t]=tuple(stat)
        g=new
    assert {''.join(str(i+1) for i,x in enumerate(t[-7:]) if x):list(q) for t,q in g.items()}==z['all24_path_counts']
    print('PASS raw 24-order enumeration, all 33 frontiers and support-minimal path counts')
    A=set('ABCD ACBD CABD CADB CBAD'.split())
    def allowed(add):
        return {i for i,x in enumerate(O) if x in A or x==add}
    for extra in [None]+[o for o in O if o not in A]:
        ok=allowed(extra);d={(0,)*24:0};old=0;jumps=[]
        for n in range(1,34):
            d={t:min(v+cost(s,t) for s,v in d.items()) for t in opts[n] if all(i in ok or x==0 for i,x in enumerate(t))}
            if min(d.values())>old:jumps.extend([n]*(min(d.values())-old))
            old=min(d.values())
        if extra is None: assert jumps==z['fixed_minimum_jumps']
        else:assert old==z['six_order_costs_at_33'][extra]==(9 if extra=='ACDB' else 11)
    print('PASS fixed catalogue and all 19 possible additions')
    W={'':(0,)*24}
    for n in range(1,34):
        nxt={}
        for word,t in W.items():
            for i in range(17,24):
                y=t[:i]+(t[i]+1,)+t[i+1:]
                if y in layers[n]:nxt[word+str(i-16)]=y
        W=nxt
    assert sorted(W)==(D/'blocks134.txt').read_text().splitlines() and len(W)==768
    hist=Counter(t[18:21] for t in W.values())
    assert [[*k,v] for k,v in sorted(hist.items())]==z['block_histogram']
    assert z['future_word'] in W and set(z['future_word'])==set('13567')
    print('PASS 768 complete 33-ticket words via direct prefix tree')
    paths={**z['witness_paths'],**z['prefix_paths']}
    for name,rows in paths.items():
        p=(0,)*24;ed=[];ex=[]
        for n,x in enumerate(rows,1):
            y=(0,)*17+tuple(x)
            assert y in layers[n] and cost(p,y)<=1 and y[20]==0
            if cost(p,y):ed.append(n)
            if y not in opts[n]:
                assert name=='fixed_success' or sum(a>0 for a in y)==ns[n]+1
                ex.append(n)
            p=y
        if ',' in name:
            assert [len(ed),len(ex)]==list(map(int,name.split(',')))
        else:
            if 'minimum' in name:assert not ex and ed==z[name+'_jumps']
            else:assert ed==[8]
        if name.startswith('fixed'):
            assert all(not x[2] for x in rows)
        else:
            assert p==W[z['future_word']]
            for i,c in enumerate(z['future_word'],34):
                j=int(c)+16;p=p[:j]+(p[j]+1,)+p[j+1:]
                assert feasible(p,i) and sum(x>0 for x in p)==5
    print('PASS all 10 witness paths and their stated restrictions')
    for m in range(1,5):
        walks={(0,0,0):1}
        for _ in range(m):
            x=Counter()
            for k,a in walks.items():
                for j,b in hist.items():x[tuple(u+v for u,v in zip(k,j))]+=a*b
            walks=x
        assert sum(walks.values())==768**m
        assert len(walks)==(m+1)*(3*m+2)//2
    print('PASS endpoint convolution through 132 tickets')
    return dict(checked_layers=33,law_counts=[len(t) for t in layers[1:]],minimum_support=ns[1:],
                total_laws=sum(map(len,layers[1:])),word_count=len(W),histogram=z['block_histogram'])
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    cap();assert sys.argv[1:] in ([],['--write'])
    data=(json.dumps(main(),indent=2)+'\n').encode()
    f=D/'second134.json'
    if sys.argv[1:]:f.write_bytes(data)
    else:assert f.read_bytes()==data

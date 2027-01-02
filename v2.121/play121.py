"""Decoder attaining the exact cost with a prescribed initial type in any of the 78 repertoires."""
from functools import lru_cache
from collections import Counter
import argparse,random,sys,json
from classify121 import PALS,MIN,witness,roots,coarsen
from small120 import local,advance,G
from play120 import ordered,compare,tail,response,horizon,stats,GROUP,Q,limit_pc
from certify120 import load,exact_mass,Fraction
from certify121 import extra,ROOT
from bridge121 import child,binary,cut,start,M,local as middle

@lru_cache(None)
def fulltable():
    base=load(23)
    assert not base.keys()&extra().keys()
    return {**base,**extra()}

@lru_cache(None)
def boundary(p,g,t):
    a,b=G[g]
    if t<=0 or t>=b-a:return 91
    return next(q for q in PALS[p] if all(not ((m&((1<<(a+t))-1)) and (m>>(a+t))) for m in Q[q]['blocks']))

def after_cut(e,rev):
    # Same local action interpreter as v2.120, with the harder asymmetric entry state.
    n=23;d=3*e+5;l,s=ROOT;table=fulltable()
    assert e>=2

    while d>0:
        assert d>=l and (d-l)%3==0 and all((d+x)%3==0 for x in s)
        if (l,s) not in table:
            assert exact_mass(tuple(sorted(s)))<Fraction(7,4)
            yield from tail(s,d,rev)
            return
        q=table[l,s]
        if q<n:
            stats['table_cut']+=1
            ans=yield from compare(q,rev,n)
            child=tuple(x+(1 if (i<q)==ans else -2) for i,x in enumerate(s))
            used=1;d-=1
        else:
            j,side=divmod(q-n,2)
            first_left=(side==0);L=first_left;inside=out=on_first=0
            assert l<3 and all(x<=-2 for i,x in enumerate(s) if i!=j)
            while d:
                yes=yield from compare(j if L else j+1,rev,n)
                d-=1
                if yes==L:
                    out+=1
                    if L==first_left:on_first+=1
                else:inside+=1;L=not L
                if 2*out>=inside:break
            if 2*out<inside:
                stats['unfinished']+=1
                assert all((x+d+inside+out)//3<inside//2 for i,x in enumerate(s) if i!=j)
                return
            left=tuple((i<j if first_left else i>j) for i in range(n))
            if not inside:
                stats['out']+=1
                child=tuple(x+(1 if z else -2) for z,x in zip(left,s));used=1
            elif inside==2*out:
                stats['even_restart']+=1
                continue
            elif on_first:
                stats['odd_restart']+=1
                if not d:return
                yield 0 # harmless extra call
                d-=1
                continue
            else:
                stats['odd_transfer']+=1
                child=tuple(x+(-1 if i==j else -4 if left[i] else 2) for i,x in enumerate(s));used=2
        l-=used
        if l<0:l+=3
        floor=-18+(-l)%3
        s=tuple(max(floor,t) for t in child)
        if s[::-1]<s:s=s[::-1];rev=not rev
    assert sum(v>=0 for v in s)<=1

def exceptional(p,first):
    # Use the 117 witness, valid in every repertoire. Work with local G1 masks.
    s=start(first)
    for d in range(11,0,-1):
        if sum(s).bit_count()<=1:return
        if d==11 and first==M^3:q=13
        elif d==10 and first==M^3 and s==child(start(first),cut(13)[0]):q=117
        else:q=binary(s,d)
        assert q>=1
        if q==117:
            b=(yield 117)>>13
            assert b in middle(117)
        else:
            a=(yield boundary(p,1,q))>>13
            b=next(r for r in cut(q) if a&r==a)
        s=child(s,b)
    assert sum(s).bit_count()<=1

def local_strategy(p,g,e,first):
    a,b=G[g]
    if e<=1:
        r=witness(PALS[p],first,e)
        game=local(r,g);s,t=game.start(e)
        for d in range(horizon(e),0,-1):
            if (s|t).bit_count()<=1:break
            q=first if d==horizon(e) else game.choose(s,t,d)
            assert q>=0
            v=yield q
            if not v&(s|t):v=next(x for x in game.blocks[q] if x&(s|t))
            s,t=advance((s,t),v)
    else:
        v=yield first
        if g==1 and first==99:
            assert e==2
            yield from exceptional(p,v>>13)
        else:
            if g==1:
                t=coarsen(first)[0]
                assert (v>>13) in middle(first)
                # A left reply is reflected to put the high budgets at the right end.
                it=after_cut(e,(v>>13)<(1<<t))
            else:it=ordered(13,e)
            k=next(it)
            while True:
                q=boundary(p,g,k)
                r=yield q
                assert r and r&~((1<<b)-(1<<a))==0
                assert r<(1<<(a+k)) or not r&((1<<(a+k))-1)
                try:k=it.send(r<(1<<(a+k)))
                except StopIteration:break
    while True:yield 91

def cost(p,e,u,first):
    if not (0<=p<len(PALS) and e>=0 and u>=0 and first in PALS[p]):raise ValueError('invalid input')
    return horizon(e)+u+int(first not in roots(PALS[p],e))

def play(p,e,u,first,read):
    bound=cost(p,e,u,first)
    calls=erased=0
    if first not in roots(PALS[p],e):
        # Spend a single call, even if marked erased. Retain the original budgets conservatively.
        read(first,tuple(response(first)));calls=1;first=91
    it=[local_strategy(p,g,e,first) for g in range(3)]
    qs=[next(t) for t in it];assert qs==[first]*3
    faults=[0]*42;group=None
    for t in range(horizon(e)):
        q=first if t==0 else qs[group]
        assert q in PALS[p]
        replies=response(q)
        while True:
            calls+=1;v=read(q,tuple(replies))
            if v is not None:break
            erased+=1
            if erased>u:raise ValueError('Too many erasures')
        if v not in replies:v=next(iter(replies))
        m=replies[v];g=GROUP[m.bit_length()-1]
        if t==0 or group==g:qs[g]=it[g].send(m)
        group=g
        faults=[f+(v!=z) for f,z in zip(faults,Q[q]['answers'])]
        live=[i for i,x in enumerate(faults) if x<=e]
        if len(live)==1:
            assert calls<=bound
            return live[0],calls
        if not live:break
    raise ValueError('Inconsistent input')

def test():
    rng=random.Random(121);done=Counter()
    for e in (0,1,2,3,8,25):
        for p,P in enumerate(PALS):
            for q in P:
                target=rng.randrange(42);calls=0;ordinary=0
                missing=set(rng.sample(range(1,horizon(e)+3),2))
                errors=set(rng.sample(range(1,horizon(e)+1),e))
                def read(i,values):
                    nonlocal calls,ordinary
                    calls+=1;assert calls>1 or i==q
                    if calls in missing:return None
                    ordinary+=1;v=Q[i]['answers'][target]
                    if ordinary in errors:
                        if rng.randrange(3)==0:return '?'
                        return rng.choice([x for x in values if x!=v])
                    return v
                got,n=play(p,e,2,q,read)
                assert got==target and n==calls<=cost(p,e,2,q)
                done[e]+=1
        print('PASS',e,done[e],flush=True)
    for label in (0,12,13,14,15,24,25,35,36,41):
        for q in (99,101,117):
            i=0
            def read(t,vals):
                nonlocal i
                i+=1
                if i<=3:return None
                truth=Q[t]['answers'][label]
                return next(x for x in vals if x!=truth) if i<=103 else truth
            found,n=play(0,100,3,q,read)
            assert found==label and n==i<=cost(0,100,3,q)
    assert sum(done.values())==8598
    print('PASS: 8598 seeded trials plus 30 high-budget tests.')
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    limit_pc()
    if sys.argv[1:]==['--test']:test()
    else:
        ap=argparse.ArgumentParser()
        for name,val in [('palette',0),('errors',2),('erasures',0),('first',99),('target',25)]:
            ap.add_argument('--'+name,type=int,default=val)
        v=ap.parse_args();trace=[]
        if not 0<=v.target<42:raise ValueError('Target must be in 0..41')
        def read(q,vals):
            ans=Q[q]['answers'][v.target]
            trace.append([q,Q[q]['c'],ans]);return ans
        label,n=play(v.palette,v.errors,v.erasures,v.first,read)
        print(json.dumps(dict(found=label,calls=n,worst=cost(v.palette,v.errors,v.erasures,v.first),type_index_reply=trace),indent=2))


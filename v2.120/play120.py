"""Optimal decoder for each minimum repertoire. Standard library, integer comparisons only."""
from functools import lru_cache
from collections import Counter
import json,random,argparse
from pathlib import Path
from small120 import local,advance,G,PALETTES,Q,limit_pc
from certify120 import load,R,exact_mass,Fraction
from uniform119 import install
from uniform117 import GROUP
D=Path(__file__).resolve().parent/'data'
rules=lru_cache(None)(load)
cuts=lru_cache(None)(install)
stats=Counter()

def horizon(e):return (5,8)[e] if e<2 else 3*e+6

def compare(t,rev,n):
    # Local ordered labels 0,...,n-1. Return True for the left side in current orientation.
    ans=yield (n-t if rev else t)
    return bool(ans)!=rev

def tail(s,d,rev):
    n=len(s)
    while d:
        # x^(-s_i) with x=151/200. Rescale by a common positive integer factor.
        a=min(s);b=max(s)
        vals={t:200**(t-a)*151**(b-t) for t in set(s)}
        w=[vals[t] for t in s];W=sum(w);left=0
        for j,f in enumerate(w):
            if (left+f)*R.denominator>=W*R.numerator:break
            left+=f
        right=W-left-f
        if right*R.denominator>=W*R.numerator:
            stats['weighted_balanced']+=1
            yes=yield from compare(j+1,rev,n)
            s=tuple(v+(1 if ((i<=j)==yes) else -2) for i,v in enumerate(s))
            d-=1
        else:
            stats['weighted_pivot']+=1
            L=left>=right;inside=out=0
            while d:
                t=j if L else j+1
                yes=yield from compare(t,rev,n)
                s=tuple(v+(1 if ((i<t)==yes) else -2) for i,v in enumerate(s))
                d-=1
                if yes==L:out+=1
                else:inside+=1;L=not L
                if 2*out>=inside:break
    assert sum(v>=0 for v in s)<=1

def ordered(n,e,rev=False):
    # Padding to 13 labels is permitted. Queries beyond the real labels then have constant truth.
    C,l={13:(5,2),23:(6,12)}[n]
    d=3*e+C; s=(-C,)*n; table=rules(n)
    assert d>=l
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

def local_queries(p,g,e):
    a,b=G[g];d=horizon(e)
    if e<2:
        loc=local(p,g);s=loc.start(e)
        for t in range(d):
            if (s[0]|s[1]).bit_count()<2:break
            q=91 if t==0 else loc.choose(*s,d-t)
            assert q>=0
            block=yield q
            if not block&(s[0]|s[1]):
                block=next(B for B in loc.blocks[q] if B&(s[0]|s[1]))
            s=advance(s,block)
    else:
        if g!=1:yield 91 # deliberately ignore the first local symbol on either outer range
        it=ordered(23 if g==1 else 13,e,rev=(g==1))
        first=True
        t=next(it)
        while True:
            if g==1 and first:
                assert t==12
                q=91
            elif t<=0 or t>=b-a:q=91
            else:q=cuts(p)[g,a+t]
            first=False
            block=yield q
            assert block and block&~((1<<b)-(1<<a))==0
            threshold=1<<(a+t)
            assert block<threshold or (block&(threshold-1))==0
            try:t=it.send(block<threshold)
            except StopIteration:break
    while True:yield 91

@lru_cache(None)
def response(q):
    d={}
    for i,v in enumerate(Q[q]['answers']):d[v]=d.get(v,0)|(1<<i)
    assert all(len({GROUP[i] for i in range(42) if m>>i&1})==1 for m in d.values())
    return d

def play(p,e,u,read,trace=None):
    if p not in range(14) or min(e,u)<0:raise ValueError('Bad repertoire or budget')
    it=[local_queries(p,g,e) for g in range(3)]
    qs=[next(t) for t in it]
    assert qs==[91]*3
    faults=[0]*42;group=None;erased=calls=0
    for t in range(horizon(e)):
        q=91 if t==0 else qs[group]
        assert q in PALETTES[p]
        replies=response(q)
        while True:
            calls+=1;v=read(q,tuple(replies))
            if trace is not None:trace.append([Q[q]['c'],v])
            if v is not None:break
            erased+=1
            if erased>u:raise ValueError('Too many erasures')
        if v not in replies:v=next(iter(replies))
        m=replies[v];g=GROUP[m.bit_length()-1]
        if t==0 or group==g:qs[g]=it[g].send(m)
        group=g
        faults=[f+(v!=z) for f,z in zip(faults,Q[q]['answers'])]
        live=[i for i,x in enumerate(faults) if x<=e]
        if len(live)==1:return live[0],calls
        if not live:break
    raise ValueError('No unique class within the specified budget')

def simulate(p,e,u,target,mode,rng,trace=None):
    bad=set(range(1,e+1)) if mode==0 else set(rng.sample(range(1,horizon(e)+1),e))
    erased=set(range(1,u+1)) if mode==0 else set(rng.sample(range(1,horizon(e)+u+1),u))
    a=b=0
    def read(q,alphabet):
        nonlocal a,b
        a+=1
        if a in erased:return None
        b+=1;truth=Q[q]['answers'][target]
        if b not in bad:return truth
        if mode==2 and b%2:return 'unregistered'
        if mode==2:
            pool=[v for v in alphabet if v!=truth and GROUP[response(q)[v].bit_length()-1]==GROUP[target]]
            if pool:return rng.choice(pool)
        return rng.choice([v for v in alphabet if v!=truth])
    found,steps=play(p,e,u,read,trace)
    assert found==target and steps<=horizon(e)+u
    return steps

def test():
    stats.clear();rng=random.Random(120);count=0;worst={}
    for p in range(14):
        for e in (0,1,2,3,8,9,12,25):
            for target in range(42):
                for mode in range(3):
                    k=simulate(p,e,2,target,mode,rng)
                    worst[str(e)]=max(worst.get(str(e),0),k);count+=1
    for target in (0,12,13,23,35,36,41):
        simulate(target%14,100,3,target,2,rng)
    assert count==14112
    print('All',count,'seeded trials and 7 stress trials passed. Observed maxima with two erasures:',worst)
    print('Observed transitions:',dict(stats))
    return dict(seed=120,trials=count,stress_trials=7,stress_e=100,worst=worst,observed=dict(stats))

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    limit_pc();ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--demo',action='store_true');ap.add_argument('--write',action='store_true')
    ap.add_argument('--palette',type=int,choices=range(14),default=3)
    ap.add_argument('--target',type=int,choices=range(42),default=26)
    ap.add_argument('--errors',type=int,default=9);ap.add_argument('--erasures',type=int,default=2)
    z=ap.parse_args()
    if z.demo:
        trace=[]
        steps=simulate(z.palette,z.errors,z.erasures,z.target,2,random.Random(120),trace)
        print(json.dumps(dict(target=z.target,calls=steps,bound=horizon(z.errors)+z.erasures,index_and_reply=trace),indent=2))
    else:
        obj=test();f=D/'sim120.json'
        if z.write:f.write_text(json.dumps(obj,indent=2)+'\n',encoding='ascii')
        else:assert obj==json.loads(f.read_bytes())

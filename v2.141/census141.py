"""Finite exact population checks, high-degree witnesses and same-block collisions."""
from catalog141 import *
from polynomial140 import polynomial,coeff,at
from separate141 import diff,roots
from math import comb
from itertools import combinations
def many(j):
    # Incidence data in class j, below the cap.
    return dict(starts=307*j+286,totals=18*j+7,profiles=25*j+12,single=13*j+3,double=3*j+3,triple=2*j+1,spares=[274*j+264,21*j+22,12*j])
def split(j,x,z):
    d=defaultdict(lambda:[0]*(j+1))
    for i,k,b,n in z:
        for h,v in enumerate(coeff(0,x-i-k,j-x+k)):d[b][h]+=n*v
    return tuple((b,tuple(a)) for b,a in sorted(d.items()))
def scan(j):
    d=defaultdict(Counter);S=Counter()
    for a in templates(j):
        y,z=address(*a);x=j-y;pk=split(j,x,z)
        v=tuple(map(sum,zip(*(row for b,row in pk))))
        if j<=12:
            u=polynomial(*a)
            assert v==tuple(u['newton']) and pk==tuple((b,tuple(w)) for b,w in sorted(u['by_exact_spares'].items()))
        d[v][pk]+=1;S[tuple(b for b,row in pk)]+=1
    n=sum(map(len,d.values()))
    assert (len(d),n)==(counts(j),counts(j,True))
    pairs=defaultdict(list)
    for v in d:pairs[v[-2:]].append(v)
    bad=[sorted(c) for c in pairs.values() if len(c)>1]
    assert len(bad)==int(j>0 and j%5==0)
    assert len(set(v[-3:] for v in d))==len(d)
    top=None
    if bad:
        a,b=sorted(bad[0],key=lambda v:v[-3])
        x=j//5;T=comb(j,4*x)<<(j+4*x)
        assert b[-1]==T and (b[-3]-a[-3])*8*j*(j-1)==T*x*(6*x-1)
        top=[list(a[-3:]),list(b[-3:])]
    if j>=2:
        H=Counter(map(len,d.values()))
        got=dict(starts=sum(S.values()),totals=len(d),profiles=n,single=H[1],double=H[2],triple=H[3],spares=[S[0,],S[1,],S[0,1]])
        assert got==many(j)
        hist=Counter(sum(r.values()) for r in d.values())
        assert hist=={1:6*j+4,2:4*j,3:j,4:1,5:2*j-1,6:j-1,10:1,12:j-1,13:1,20:1,42:j-1,44:1,47:1,62:j-1,64:1,138:1,158:j-1,227:1}
        for m in sorted(set([j+1,2*j-1,3*j-1,7*j,10*j+3])):
            A=(1<<j)*comb(m,j);B=(1<<(j-1))*comb(m,j-1)
            nextq=2*j*A+(j-1)*B
            low=Counter()
            for a,b,h in [(1,0,227),(1,2,47),(1,3,1),(2,0,20),(2,2,1),(2,4,4),(3,0,1)]:low[a*A+b*B]+=h
            assert len(low)>=5 and max(low)<nextq and sum(low.values())==301
            low[nextq]=62;actual=Counter()
            for v,w in d.items():
                q=at(v,m)
                if q<=nextq:actual[q]+=sum(w.values())
            assert actual==low
    return d,dict(j=j,total_forms=len(d),profile_forms=n,top_pair=top,spare_support={str(k):v for k,v in sorted(S.items())})
def collisions(j,d):
    # Every positive integer root in m >= j+1, by forward differences.
    out=Counter(); witnesses=[]
    for a,b in combinations(sorted(d),2):
        c=[u-v for u,v in zip(a,b)]
        w=[sum(c[i]*comb(j+1,i-k) for i in range(k,j+1)) for k in range(j+1)]
        while w and not w[-1]:w.pop()
        for u in roots(w):
            m=j+1+u
            assert at(a,m)==at(b,m)
            out[m]+=1
            if not witnesses or m>witnesses[0][0]:witnesses=[]
            if not witnesses or m==witnesses[0][0]:witnesses.append((m,a,b,at(a,m)))
    return dict(j=j,last=max(out),pairs=sorted(out.items()),last_witnesses=witnesses)
def main():
    cap()
    table=[];hits=[]
    for j in range(41):
        d,v=scan(j);table.append(v)
        if 1<=j<=12:
            h=collisions(j,d);hits.append(h)
            print('degree',j,'forms',len(d),'last equal evaluation',h['last'],flush=True)
    put('census141.json',dict(degrees=table,collisions=hits))
    print('PASS all addresses through 40, direct polynomial comparison through 12')
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    assert sys.argv[1:] in ([],['--write']);main()

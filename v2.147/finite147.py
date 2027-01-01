"""Finite prefix, strict enclosures, ceiling exceptions and optimal coefficient intervals."""
from budget import ROOT,cap
from fractions import Fraction as F
from math import ceil
import sys,json
sys.path.insert(0,str(ROOT/'inherited'))
from critical144 import coeff,at
from rational146 import reduced,sign

def terms(n):
    q=F(16*n*n+12*n-13,16)
    p=q+F(81,32*n);t=p+F(2463,256*n*n);w=t+F(18291,512*n**3)
    return [q,p,t,w,w+F(264447,2048*n**4)]
def run():
    rows=[];bad=[[] for _ in range(5)];limits={};last=None
    for n in range(2,46):
        j=3*n;x=n+1
        ts=terms(n);q,p,t,w,z=ts
        def sg(m):return sign(reduced(j,x,m.numerator,m.denominator))
        data={}
        if n<=15:
            poly=coeff(j,x)
            s=[sign(a) for a in poly if a]
            changes=sum(a*b<0 for a,b in zip(s,s[1:]))
            assert changes==(1 if n<=3 else 2)
            vals=[sign(at(poly,i)) for i in range(2*n*n+10)]
            assert vals[-1]>0 and 0 not in vals
            jumps=[j+1+i for i in range(1,len(vals)) if vals[i]*vals[i-1]<0]
            assert len(jumps)==changes
            k=jumps[-1]
            data.update(changes=jumps,variations=changes,coefficients=poly)
        else:
            lower=z+F(440,n**5);upper=z+F(560,n**5)
            assert q<lower<upper and sg(lower)<0<sg(upper)
            k=ceil(lower)
            assert k-1<lower<upper<k and k-1>=q-1
        assert sg(k-1)<0<sg(k)
        lo=F(k-1);hi=F(k)
        for _ in range(40):
            mid=(lo+hi)/2;s=sg(mid)
            if s==0:lo=hi=mid;break
            if s>0:hi=mid
            else:lo=mid
        assert [sg(lo),sg(hi)]==([-1,1] if lo<hi else [0,0])
        b1,b2=(lo-t)*n**3,(hi-t)*n**3
        if 4<=n<=16:
            if last is not None:assert last>b2
            last=b1
            if n==4:assert 105<b1<b2<106
        if n>=4:
            for a,r in zip(bad,ts):
                if ceil(r)!=k:a.append(n)
            assert ceil(t+F(128,n**3))==k
        rows.append(dict(n=n,k=k,approximations=list(map(str,ts)),ceilings=list(map(ceil,ts)),
                         root=list(map(str,[lo,hi])),scaled=list(map(str,[b1,b2])),**data))
    assert [max(a)+1 for a in bad]==[42,42,8,5,5]
    for i,start in enumerate([11,6,4],1):
        def bounds(r):
            n=r['n'];k=r['k'];p=terms(n)[i-1]
            return ((k-1-p)*n**i,(k-p)*n**i,n)
        zz=[bounds(r) for r in rows if r['n']>=start]
        lower=max(zz);upper=min(zz,key=lambda z:z[1])
        obstruction=bounds(rows[start-3])
        assert 0<lower[0]<upper[1]
        assert (upper[1]<obstruction[0] if i<3 else obstruction[1]<lower[0])
        # For n>=45 these upper constraints increase, and lower constraints are negative.
        assert upper[1]<=zz[-1][1] and zz[-1][0]<0
        limits[str(i)]=dict(start=start,open_left=str(lower[0]),left_n=lower[2],
          closed_right=str(upper[1]),right_n=upper[2],preceding_window=list(map(str,obstruction[:2])))
    assert terms(45)[4]+F(560,45**5)-terms(45)[0]<F(1,16)
    print('PASS 14 Descartes certificates, 44 final unit intervals, 44 bisections, 12 strict decreases')
    print('Failures for n>=4:',bad)
    for i,s in limits.items():print(i,s)
    return dict(ceiling_failures_from_n4=bad,coefficient_windows=limits,rows=rows)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    cap();assert sys.argv[1:] in ([],['--write'])
    b=(json.dumps(run(),indent=2)+'\n').encode();p=ROOT/'data/finite147.json'
    if sys.argv[1:]:p.write_bytes(b)
    else:assert p.read_bytes()==b

"""Exact phase, inverse, noncollision sieve and finite covering checks."""
from recover114 import *
from count_code import DATA,advance,choose
from periods113 import phase,width,zero
from cutoff112 import nd
from itertools import product
from math import isqrt
def symbolic():
    import sympy as S
    y,x,r,V,c,t,s=S.symbols('y x r V c t s')
    rows=[]
    for j in [y,None]:
        n,d=nd((s,r,V),c,j)
        for a,b in zip((n,d),nd((0,r,V-s/r),c+s/r,j)):
            assert S.cancel(a-b)==0
        n,d=nd((0,r,V),c,j)
        k=4*r*(y+1)/(y*(2*r-y)) if j is not None else 3
        N=S.Poly(n,c);D=S.Poly(d,c)
        h=(N.nth(2)-k*D.nth(1))/D.nth(2)
        if j is not None:
            beta=-2*(6*r**3*y-2*r**3-4*r*r*y*y+20*r*r*y+8*r*r+ r*y**3-9*r*y*y-8*r*y+2*y*y)/(r*y*(2*r-y)**2)
            scale=(2*r-y)**2
        else:beta=(-5*r*r-22*r+1)/(2*r*r);scale=r
        assert S.cancel(h-beta)==0
        num=S.Poly(S.cancel((n-(k*c+beta)*d)*scale),c)
        assert num.degree()==1
        lead=S.Poly(S.expand(num.nth(1).subs(r,(y*y+y)/2+t).subs(y,1413+x)),x,t,V)
        assert min(lead.coeffs())>0 and lead.TC()>0
        rows.append(dict(boundary='lower' if j is not None else 'upper',terms=len(lead.terms()),degree=lead.total_degree(),minimum=str(min(lead.coeffs())),constant=str(lead.TC())))
    return rows
def cover():
    p=601
    assert all(p%i for i in range(2,isqrt(p)+1))
    R={pow(8*i*i+4*i,-1,p) for i in range(p) if (8*i*i+4*i)%p}
    gaps=[]
    for j in range(1,p):
        a=sorted((j*v)%p for v in R)
        gaps.append(max(v-u for u,v in zip(a,a[1:]+[a[0]+p])))
    assert max(gaps)==16 and max(gaps)*30<p
    return dict(prime=p,residues=len(R),multipliers=len(gaps),maximum_gap=max(gaps),attaining=gaps.index(max(gaps))+1)
def samples():
    samples=0
    for n in range(4):
        for tail in product(range(1,6),repeat=n):
            h=history([5,200000,*tail]);s,r,V=h
            z=phase(h);B=z['B'];a=z['a'];j=z['phase']%B
            H,g,_=intercept(r)
            assert H+g*s==B*F(line(h,z['y'],2+F(a,B))[0]['intercept'])
            assert (H+g*s)//1==z['phase'] and j==signature(s,r)
            assert z['upper_const']==(6*r*s-5*r*r-22*r+1)//(2*r*r)
            L=list(candidates(r,j));assert (s,[5,200000,*tail]) in L
            if sufficient(r):assert len(L)==1
            samples+=1
    h=history([5,200000]);z=phase(h);B=z['B'];a=z['a'];C=22765084407
    i=(a*C+z['phase'])//B+1
    assert C<=zero(z,i)<zero(z,i+a-1)<C+B<=zero(z,i+a)
    total=sum(zero(z,j) for j in range(i,i+a))
    j=phase_from_sum(B,a,total)
    assert total%B==1409999681 and j==2822013133 and list(candidates(1000001,j))==[(5,[5,200000])]
    return dict(prefixes=samples,C=C,B=B,a=a,sum_of_indices=total,sum_mod_B=total%B,phase=j,recovered_history=h)
def census():
    y=1413;rows=[];ok=n=central=0
    for r in range(10**6,10**7+1):
        if 2*r>y*y+3*y:y+=1
        m=4*(y+1);H=y*(2*r-y);G=gcd(m*r,H)
        n+=1;central+=2*r==y*(y+2)
        d=H%m;e=2*d%m
        if min(d,m-d,e,m-e)>=G:ok+=1
        if r in (1100000,2000000,5000000,10000000):
            rows.append(dict(through=r,denominators=n,certified_unique=ok,undecided=n-ok,central=central))
    return rows
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    limit_pc()
    result=dict(identities=symbolic(),cover=cover(),sample=samples(),census=census())
    print(result)
    raw=(json.dumps(result,indent=2)+'\n').encode('ascii');f=DATA/'audit114.json'
    if sys.argv[1:]==['--write']:f.write_bytes(raw)
    else:assert f.read_bytes()==raw

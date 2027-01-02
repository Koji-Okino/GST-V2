"""Verify the census from divisors, actual witnesses and modular exclusions."""
from recover114 import *
from phase import DATA,ROOT,limit_pc
from math import isqrt
from collections import Counter
from functools import lru_cache
import csv

def divisors(y):
    v=4*y*y*(y+1);ds=[1]
    # Every prime dividing v is at most y+1. Factor y and y+1 separately.
    mult=Counter({2:2})
    for n,k in [(y,2),(y+1,1)]:
        j=2
        while j*j<=n:
            while n%j==0:mult[j]+=k;n//=j
            j+=1
        if n>1:mult[n]+=k
    for p,k in mult.items():ds=[x*p**i for x in ds for i in range(k+1)]
    assert max(ds)==v
    return ds

def sparse(X,low=10**6):
    for y in range(1413,isqrt(2*X)+1):
        m=4*(y+1)
        for G in divisors(y):
            d=G//gcd(G,2)
            t=min(G-1,y)
            for M in range(-t+(2*y*(y+1)+t)%d,t+1,d):
                if (y-M)%2:continue
                r=(y*(y+2)-M)//2
                if not low<=r<=X:continue
                H=y*(2*r-y)
                if gcd(m*r,H)!=G:continue
                if min(H%m,(-H)%m,2*abs(M))<G:
                    yield r,y,M,G

def genuine(s,r):
    if not 1<=s<r or gcd(s,r)!=1:return False
    u=pow(s,-1,r)
    v=min(u,r-u)
    return 5*v<r<6*v

def check_negative(r,y,G):
    # All candidate gaps are found afresh by centring on the nearest integer.
    H=y*(2*r-y);m=4*(y+1)
    theta,g,B=intercept(r)
    assert B*G==H and g*G==m
    period=G//gcd(G,m)
    k=gcd(period,r)
    raw=unit=tests=0
    W=(G*theta)//1
    for n in range(3):
        base=n*H//m;half=G//m+1
        for d in range(max(1,base-half),min(r-2,base+half)+1):
            if abs(m*d-n*H)>=G:continue
            if r%2==0 and d%2:continue
            raw+=1
            for a in range(1,min(period+1,r-d)):
                if gcd(a,k)>1 or gcd(a+d,k)>1:continue
                if (W+m*(a+d))//G-(W+m*a)//G!=n*B:continue
                unit+=1
                for i in range(a,r-d,period):
                    tests+=1
                    assert not(genuine(i,r) and genuine(i+d,r)),(r,i,d)
    return ('parity' if not raw else 'period_units' if not unit else 'inverse'),tests

def run():
    data={}
    for r,y,M,G in sparse(10**7):
        assert r not in data
        data[r]=(y,M,G)
    assert len(data)==64361
    rows=[];nums=Counter();trials=0
    with (DATA/'census115.tsv').open(encoding='ascii') as f:
        reader=csv.reader(f,delimiter='\t');next(reader)
        for rr in reader:
            r,y,M,G,s,t,gaps,steps=map(int,rr)
            assert data.pop(r)==(y,M,G)
            if s:
                assert s<t and genuine(s,r) and genuine(t,r)
                assert prefix(s,r) and prefix(t,r)
                u,g,B=intercept(r)
                assert ((u+g*t)//1-(u+g*s)//1)%B==0
                code='collision'
            else:
                assert t==0
                code,nt=check_negative(r,y,G);trials+=nt
            nums[code]+=1;rows.append((r,M,code))
    assert not data and nums['collision']==45803
    reports=[]
    for X in [1100000,2000000,5000000,10000000]:
        z=[(M,h) for r,M,h in rows if r<=X]
        n=sum(h=='collision' for M,h in z)
        reports.append(dict(through=X,denominators=X-999999,undecided_before=len(z),
            unique_recovered=len(z)-n,ambiguous=n,unique=X-999999-n,
            central_collisions=sum(h=='collision' and M==0 for M,h in z)))
    return dict(outcomes=dict(nums),inverse_pair_checks=trials,census=reports)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    limit_pc();result=run();print(result)
    out=DATA/'audit115.json';v=(json.dumps(result,indent=2)+'\n').encode('ascii')
    if sys.argv[1:]==['--write']:out.write_bytes(v)
    else:assert out.read_bytes()==v

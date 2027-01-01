"""Exact modular arithmetic for truncated binomial products; standard library only."""
from math import gcd
from itertools import combinations
from coeff149 import coefficients,recurrence,valuation,log_floor

def period(r,p,h,y):
    assert r>0 and p>=2 and h>=1 and y>=1
    v=valuation(r,p)
    return p**(h+log_floor(y,p) if v==0 else max(0,h-v))

def multiply(a,b,y,M):
    c=[0]*min(y+1,len(a)+len(b)-1)
    for i,x in enumerate(a):
        if x:
            for j in range(min(len(b),len(c)-i)):
                c[i+j]=(c[i+j]+x*b[j])%M
    return c

def power(r,a,y,M):
    assert a>=0
    c=[1];b=[1,r%M]
    while a:
        if a&1:c=multiply(c,b,y,M)
        a//=2
        if a:b=multiply(b,b,y,M)
    return c+[0]*(y+1-len(c))

def residue(a,r,p,h,y,reduce=True):
    M=p**h;c=[1]
    for A,R in zip(a,r):
        e=A%period(R,p,h,y) if reduce else A
        c=multiply(c,power(R,e,y,M),y,M)
    return c+[0]*(y+1-len(c))

def ceil_log(n,p):
    e=0;b=1
    while b<n:b*=p;e+=1
    return e

def window_valuation(a,r,p,lo,hi):
    assert len(a)==len(r)>0 and all(A>0 for A in a) and all(R>0 for R in r)
    assert 1<=lo<=hi<=sum(a)
    B=lo*ceil_log(sum(a)*max(r),p)
    left=0;right=B+1;tests=[]
    while right-left>1:
        h=(left+right)//2;c=residue(a,r,p,h,hi)
        divisible=all(x==0 for x in c[lo:hi+1]);tests.append([h,divisible])
        if divisible:left=h
        else:right=h
    return left,dict(upper_bound=B,tests=tests)

def moments(a,r,y,M):
    return tuple(sum(A*pow(R,k,M) for A,R in zip(a,r))%M for k in range(1,y+1))

def determinant(a):
    n=len(a)
    if n==0:return 1
    b=[list(row) for row in a];sign=1;previous=1
    for k in range(n-1):
        i=next((i for i in range(k,n) if b[i][k]),None)
        if i is None:return 0
        if i!=k:b[i],b[k]=b[k],b[i];sign=-sign
        pivot=b[k][k]
        for i in range(k+1,n):
            for j in range(k+1,n):
                v,rem=divmod(b[i][j]*pivot-b[i][k]*b[k][j],previous)
                assert rem==0;b[i][j]=v
            b[i][k]=0
        previous=pivot
    return sign*b[-1][-1]

def invariants(r):
    q=len(r);V=[[R**k for R in r] for k in range(1,q+1)]
    previous=1;out=[]
    for k in range(1,q+1):
        g=0
        for rows in combinations(range(q),k):
            for cols in combinations(range(q),k):
                g=gcd(g,determinant([[V[i][j] for j in cols] for i in rows]))
        assert g>0 and g%previous==0
        out.append(g//previous);previous=g
    assert all(v%u==0 for u,v in zip(out,out[1:]))
    return out

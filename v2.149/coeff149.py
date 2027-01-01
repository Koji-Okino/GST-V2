"""Exact coefficient and exponent arithmetic for the v2.149 certificates."""
from math import comb, gcd
from collections import Counter

def mul(a,b,limit=None):
    end=len(a)+len(b)-1
    if limit is not None:end=min(end,limit+1)
    out=[0]*end
    for i,x in enumerate(a):
        for j,y in enumerate(b[:max(0,end-i)]):out[i+j]+=x*y
    return out

def coefficients(a,r,limit=None):
    out=[1]
    for A,R in zip(a,r):
        top=A if limit is None else min(A,limit)
        out=mul(out,[comb(A,i)*R**i for i in range(top+1)],limit)
    return out

def recurrence(a,r,limit=None):
    q=len(a);top=sum(a) if limit is None else min(sum(a),limit)
    W=[1]
    for R in r:W=mul(W,[1,R])
    V=[0]*q
    for i,(A,R) in enumerate(zip(a,r)):
        row=[A*R]
        for j,S in enumerate(r):
            if i!=j:row=mul(row,[1,S])
        for j,x in enumerate(row):V[j]+=x
    C=[1]
    for k in range(top):
        num=sum(V[j]*C[k-j] for j in range(min(q-1,k)+1))
        num-=sum(W[j]*(k-j+1)*C[k-j+1] for j in range(1,min(q,k)+1))
        v,rem=divmod(num,k+1);assert rem==0
        C.append(v)
    return C

def primes(n):
    return [p for p in range(2,n+1) if all(p%d for d in range(2,int(p**.5)+1))]

def valuation(x,p):
    if x==0:return None
    x=abs(x);e=0
    while x%p==0:x//=p;e+=1
    return e

def degree(a,r,p,Q):
    counts=Counter()
    for A,R in zip(a,r):counts[R%p]+=A
    return sum(A%Q for R,A in counts.items() if R)

def good(r,p):return all(R%p for R in r) and len({R%p for R in r})==len(r)

def log_floor(y,p):
    e=0;Q=p
    while Q<=y:e+=1;Q*=p
    return e

def exponent_height(a,p,y):
    bound=y-len(a);h=0;Q=p
    while sum(A%Q for A in a)<=bound:h+=1;Q*=p
    return h

def large_valuation(a,p,y):
    alpha=[A%p for A in a]
    if sum(alpha)>y-len(a):return 0
    vals=[valuation(A-u,p) for A,u in zip(a,alpha) if A!=u]
    assert vals
    return min(vals)

def simplex(q,D):
    if q==1:
        for i in range(D+1):yield (i,)
    else:
        for i in range(D+1):
            for tail in simplex(q-1,D-i):yield (i,)+tail

def simplex_product(a,y):
    P=1
    for u in simplex(len(a),y-len(a)):
        g=gcd(*(A-v for A,v in zip(a,u)));assert g>0
        P*=g
    return P

def discriminant(r):
    D=1
    for i,R in enumerate(r):
        D*=R
        for S in r[:i]:D*=R-S
    return abs(D)

def coprime_part(x,M):
    while (g:=gcd(x,M))>1:x//=g
    return x

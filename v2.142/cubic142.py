"""The cubic reversal certificate. Exact integers and rational numbers only."""
from budget import cap,ROOT
from fractions import Fraction as F
from math import comb,prod
from functools import lru_cache
import sys,json

def floor_index(n):
    if n<1:raise ValueError('positive n required')
    return (432*n**3+396*n*n+246*n-89)//144-int(n==21)

@lru_cache(None)
def lin(a,k):
    return comb(a,k)*2**k*4**(a-k) if 0<=k<=a else 0

def delta(n,a,b):
    # [z^(n+1)] (1-z)(1+2z) (4+2z)^a (3+2z)^b
    return sum(comb(b,i)*2**i*3**(b-i)*(lin(a,n+1-i)+lin(a,n-i)-2*lin(a,n-1-i)) for i in range(b+1))

def term(n,t):
    k=3*n-t
    return sum(comb(k,h)*delta(n,k-h,h) for h in (t,t-1) if 0<=h<=k)

def edge(n):
    j=3*n
    d=[term(n,t) for t in range((j+1)//2+1)]
    assert d[0]*(n+1)*(2*n+1)==lin(j,n)
    assert d[1]*2==-d[0]*n*(2*n+1) and max(d[1:])<=0
    m=floor_index(n)
    def at(x):return sum(c*comb(x,j-t) for t,c in enumerate(d))
    left,right=at(m),at(m+1)
    assert left<0<right
    return [n,m,left,right]

def tests(n):
    j=3*n
    s=F(432*n**3+396*n*n-186*n+55,144)
    assert s-F(1,144)>3*n**3
    B=[None]+[F(-term(n,t)*prod(range(j-t+1,j+1)),term(n,0)) for t in range(1,6)]
    assert B[1]==F(3*n*n*(2*n+1),2)
    def product(x):return prod(x+i for i in range(1,5))
    def g(x):return x*product(x)-sum(B[t]*prod(x+i for i in range(t,5)) for t in range(1,6))
    return -g(s-F(1,144)),20*n*g(s)-product(s)

def positive(v,degree):
    co=[]
    while v:
        co.append(v[0]);v=[b-a for a,b in zip(v,v[1:])]
    assert all(x==0 for x in co[degree+1:])
    while not co[-1]:co.pop()
    assert co[0]>0 and min(co)>=0
    return [str(c) for c in co]

def proof():
    small=[edge(n) for n in range(1,32)]
    print('PASS strict reversals n=1..31, exceptional n=21 after',small[20][1])
    a,b=zip(*(tests(n) for n in range(32,52)))
    low,high=positive(a,16),positive(b,17)
    print('PASS positive Newton certificates from n=32; degrees',len(low)-1,len(high)-1)
    residues=[(432*n**3+396*n*n+246*n-89)%144 for n in range(1,25)]
    assert min(residues)==1
    print('PASS period 24 residues; minimum',min(residues))
    return dict(small=small,origin=32,lower=low,upper=high,residues=residues)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    cap()
    if sys.argv[1:] in ([],['--write']):
        s=(json.dumps(proof(),indent=2)+'\n').encode()
        path=ROOT/'data/cubic142.json'
        if '--write' in sys.argv:path.write_bytes(s)
        else:assert path.read_bytes()==s
    else:
        n=int(sys.argv[1]);m=floor_index(n)
        print('degree',3*n,'last reversed',m,'permanent order for this pair from',m+1)

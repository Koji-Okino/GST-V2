"""GST v2.112. Exact widths after c,1 and a universal three-digit code."""
from phase import history,advance,MIN,limit_pc,ROOT,DATA
from two_digits import choose,selector
from fractions import Fraction as F
from math import isqrt
import sys,argparse,json
def append(hist,word):
    for v in word:hist=advance(*hist,v)
    return hist

def unit_data(hist,c):
    s,r,V=hist
    if c<1 or r<MIN:raise ValueError('Need c>=1 and r>=1000000')
    _,p,W=advance(*hist,c)
    _,q,T=advance(r,p,W,1)
    n=p+q-2
    g=q*r-2*W+p*p-p-2
    R=2-F(g,q*r)
    def valley(a):
        S=a*q+p+n-2
        A=T+(p-1)*(2*a*q+2*p+q+n-4)//2
        return 4*n*(A-S)-(n-1)**2*(2*S+3-q)
    step=2*q*(n*r+1)
    U=F(valley(0),step)
    assert valley(0)-valley(1)==step
    return p,q,T,n,R,U

def narrow(hist,c):
    s,r,V=hist
    if r<1024*(c+1)**2:raise ValueError('Use the general interval procedure outside the sufficient range.')
    p,q,T,n,R,U=unit_data(hist,c)
    a=R.numerator//R.denominator+1
    S=a*q+p+n-2
    A=T+(p-1)*(2*a*q+2*p+q+n-4)//2
    g=n*S-2*A
    B=2*g+(4 if a==2 else 3)*n
    C=2*A-(0 if a==2 else n*n)
    k=n*B//(2*C)
    def rec(y):return n*B*y-C*y*y>2*(q-1)*n*n
    low=a+int(not any(rec(max(2,min(r+1,j))) for j in (k,k+1)))
    high=(U.numerator-1)//U.denominator
    assert low<=high and c<=high-low+1<=c+2
    return low,high

def slope(r):
    if r<MIN:raise ValueError('Need r>=1000000')
    y=(isqrt(8*r+5)-3)//2+1
    assert (y-1)**2+3*(y-1)+1<2*r<y*y+3*y+1
    return y,F(4*r*(y+1),y*(2*r-y))

def encode(hist,m,unit_only=False):
    s=hist[1]
    if m<0 or s<MIN:raise ValueError('Need m>=0 and last denominator >=1000000')
    if m==0:
        if unit_only:raise ValueError('Zero requires a different final digit')
        return (2,2,append(hist,(2,2))[1]),None
    if m==1:
        return ((100*s,1,1),(3,3)) if unit_only else ((2,2,3),(2,2))
    if m==2:return (5,1,1),(2,3)
    if m in (4,5):return (3,m-1,1),(2*m-3,3*m-4)
    e=10000*m*m
    if m==3:return (e,2,1),(3,5)
    if 6<=m<=9:return (e,m-1,1),(2*m-4,3*m-5)
    return (e,m,1),(2*m-2,3*m-3)

def show():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--prefix',nargs='+',type=int,default=[5,200000])
    ap.add_argument('--word',nargs='+',type=int)
    ap.add_argument('--unit-only',action='store_true')
    ap.add_argument('--c',type=int)
    op=ap.parse_args();h=history(op.prefix)
    if op.c:
        c=op.c;p,q,T,n,R,U=unit_data(h,c)
        ans=choose(*advance(*h,c),1);y,lam=slope(h[1])
        fast=narrow(h,c) if h[1]>=1024*(c+1)**2 else None
        if fast:assert fast==ans
        print(json.dumps(dict(c=c,interval=ans,count=ans[1]-ans[0]+1,one_test=fast,
                              R=str(R),U=str(U),limiting_y=y,limiting_lower_slope=str(lam))))
    for m in op.word or ([] if op.c else [1,3,5,2,0,10]):
        code,I=encode(h,m,op.unit_only)
        z=append(h,code[:2])
        assert choose(*z,code[2])==I
        h=advance(*z,code[2])
        print(json.dumps(dict(symbol=m,digits=code,interval=I)))
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    limit_pc();show()

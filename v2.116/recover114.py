"""Invert aligned eventual increment data. Never use an unaligned period."""
from math import gcd
from fractions import Fraction as F
from periods113 import arithmetic,history,limit_pc
from inverse113 import recover
from cutoff112 import line
import sys,json,argparse
def beta0(r,y):
    return F(-2*(6*r**3*y-2*r**3-4*r*r*y*y+20*r*r*y+8*r*r+r*y**3-9*r*y*y-8*r*y+2*y*y),r*y*(2*r-y)**2)
def intercept(r):
    z=arithmetic(r);B=z['B'];a=z['a']
    return B*beta0(r,z['y']),F(2*B+a,r),B
def prefix(s,r):
    if not 1<=s<r or gcd(s,r)!=1:return None
    w=[];u,v=r,s
    while v>1:
        k,t=divmod(u,v);w.append(k);u,v=v,t
    if u!=5:return None
    return [5]+w[::-1]
def signature(s,r):
    h,g,B=intercept(r)
    return ((h+g*s)//1)%B
def phase_from_sum(B,a,total):
    return ((-a*(a+1)//2)*pow(a,-1,B)-total)%B
def ceil(v):return -((-v)//1)
def candidates(r,j):
    h,g,B=intercept(r)
    j%=B
    kmin=((h+g)//1-j+B-1)//B
    kmax=((h+g*(r-1))//1-j)//B
    assert kmax-kmin<=2
    for k in range(kmin,kmax+1):
        lo=j+k*B-h
        for s in range(max(1,ceil(lo/g)),min(r,ceil((lo+1)/g))):
            digits=prefix(s,r)
            if digits:
                assert signature(s,r)==j
                yield s,digits
def sufficient(r):
    z=arithmetic(r);Y=z['y'];H=Y*(2*r-Y);G=z['G'];m=4*(Y+1)
    return G<=m and all(min(n*H%m,(-n*H)%m)>=G for n in (1,2))
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    limit_pc()
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('B',type=int);p.add_argument('a',type=int)
    g=p.add_mutually_exclusive_group(required=True)
    g.add_argument('--sum',type=int,help='sum of actual zero indices, one tail period')
    g.add_argument('--phase',type=int,help='lower phase modulo B')
    args=p.parse_args();B,a=args.B,args.a;r=recover(B,a)
    j=phase_from_sum(B,a,args.sum) if args.sum is not None else args.phase%B
    print(json.dumps(dict(r=r,phase=j,uniform_uniqueness_test=sufficient(r))))
    n=0
    for s,digits in candidates(r,j):
        n+=1;print(json.dumps(dict(prefix=digits,history=history(digits))))
    print('Candidates',n)

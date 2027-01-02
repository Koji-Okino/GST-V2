"""GST v2.111. Exact continuation intervals for a history followed by c,2."""
from two_digits import MIN,selector,prev,limit_pc
from pathlib import Path
import argparse,json
ROOT=Path(__file__).resolve().parent
DATA=ROOT/'data'

def advance(s,r,V,c):
    if c<1:raise ValueError('Digits must be positive')
    p=c*r+s
    return r,p,V+prev.subtotal(s,r,p)

def history(digits):
    if not digits or digits[0]!=5:raise ValueError('List digits after zero, starting at 5')
    h=(1,5,23)
    for k in digits[1:]:h=advance(*h,k)
    return h

def valley3(s,r,V):
    p=3*r+s
    W=V+prev.subtotal(s,r,p)
    q=2*p+r
    n=q+p-2
    Q=3*q+p
    T=W+prev.subtotal(r,p,q)
    A=T+(p-1)*(2*Q+q+n-4)//2
    S=Q+n-2
    return 4*n*(A-S)>(n-1)**2*(2*S+3-q)

def recover2(s,r,V,c):
    p=c*r+s
    q=2*p+r
    n=3*p+r-2
    U=3*p*r+2*r*r-2*V+14*p-r-2*c-14
    A=12*p*p+7*p*r+V+(r*r-7*r)//2-18*p+c+9
    k=n*U//(2*A)
    assert 2<=k<k+1<=p+r+1
    return any((n*U-A*y)*y>(q-1)*n*n for y in (k,k+1))

def thresholds(s,r,V):
    if not 1<=s<r or r<MIN:raise ValueError('Need a genuine prefix ending at r >= 1000000')
    assert (r-1)*(r+2)<=2*V<=(r-1)*(3*r-2)
    j=(9*r**3+156*r*r-128*V-96*s*r)//(96*r*r)
    lo=4-int(valley3(s,r,V))
    hi=j-1+int(recover2(s,r,V,j))
    assert lo<=hi
    return lo,hi,j

def interval(lo,hi,c):
    if c<1:raise ValueError('c must be positive')
    return (2,2) if c<lo else (2,3) if c<=hi else (3,3)

def five(s,r,V):
    if r//s!=2:raise ValueError('The five cases require the last digit leading to r to be 2')
    lo,h,_=thresholds(s,r,V)
    _,H,_=selector(s,r,V)
    assert lo==4 and 4<=h<H
    return [(1,1,0,[2]),(2,3,1,[2]),(4,h,1,[2,3]),(h+1,H,1,[3]),(H+1,None,0,[3])]

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--prefix',nargs='+',required=True,type=int)
    ap.add_argument('--c',type=int)
    args=ap.parse_args()
    try:
        s,r,V=history(args.prefix)
        lo,h,j=thresholds(s,r,V)
        obj=dict(s=s,r=r,V=V,first_3=lo,last_2=h,nearest=j)
        if r//s==2:obj['five_cmin_cmax_hit_at_p_digits_at_q']=five(s,r,V)
        if args.c is not None:
            p=args.c*r+s
            obj.update(c=args.c,p=p,q=2*p+r,interval=interval(lo,h,args.c))
        print(json.dumps(obj,indent=2))
    except ValueError as e:ap.error(str(e))
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    limit_pc();main()

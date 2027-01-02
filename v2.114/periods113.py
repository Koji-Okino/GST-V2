"""GST v2.113. Fixed-prefix widths and the arithmetic of their eventual periods."""
from math import isqrt, gcd
from fractions import Fraction as F
from cutoff112 import line,certificate
from count_code import history, slope, limit_pc
import argparse,json

def arithmetic(r):
    if r<10**6:raise ValueError("r must be at least one million")
    y=(isqrt(8*r+5)-3)//2+1
    M=y*(y+2)-2*r
    H=y*(2*r-y)
    G=gcd(H,4*r*(y+1)); B=H//G; a=4*r*(y+1)//G-2*B
    d=y*a-4*B
    assert abs(M)<=y and (y-M)%2==0 and 0<a<B and gcd(a,B)==1
    assert 2*abs(d)<a and d%2==0 and M*(a*y+d)==2*d*y*(y+1)
    k,rem=divmod(d*d*(a-d),a*y+d)
    assert not rem and (d==0)==(M==0)
    assert (M==0 and B==y//gcd(y,4)) or (M!=0 and 6*B*B>y**3)
    return dict(r=r,y=y,M=M,G=G,B=B,a=a,d=d,k=k,zeros=a,ones=B-a,
                short_gap=B//a,long_gaps=B%a,short_gaps=a-B%a)

def phase(h):
    _,r,_=h
    z=arithmetic(r);B=z['B'];a=z['a'];y=z['y']
    def affine(j,sl,scale,upper):
        f,_=line(h,j,sl)
        v=scale*F(f['intercept'])
        sign=f['scaled_remainder_step'] or f['scaled_remainder_at_2']
        # Upper endpoint = ceil(U)-1. Lower threshold is rounded down.
        return v.numerator//v.denominator-int(v.denominator==1 and (sign<=0 if upper else sign<0))
    z['phase']=affine(y,2+F(a,B),B,False)
    z['upper_const']=affine(None,F(3),1,True)
    z['safe_from']=certificate(h)['sufficient_c']
    return z

def width(z,c):return c+z['upper_const']-(z['a']*c+z['phase'])//z['B']
def zero(z,j):return (j*z['B']-z['phase']-1)//z['a']

def sharp(l):
    if l<4 or l%2:raise ValueError("use even l >= 4")
    b=l*l+1;t=2*b+l;a=4*b+4*l+1
    y=t*(t+b);M=-2*b*(t+b);r=(y*(y+2)-M)//2
    B=(a*y+t)//4
    z=arithmetic(r)
    assert a*b==t*t+1 and (z['y'],z['M'],z['B'],z['a'],z['k'])==(y,M,B,a,1)
    return dict(l=l,b=b,t=t,**z)

def local(p,k):
    # p must be prime. Probability of p^k dividing G.
    if k<=0:return F(1)
    if p==2:
        j=max(0,k-2)
        return F(1,2**(1+j+(j+1)//2))
    return F(1,p**(k+(k+1)//2))+F(1,p**(2*k))

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    limit_pc();ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--prefix',type=int,nargs='+');ap.add_argument('--r',type=int)
    ap.add_argument('--c',type=int);ap.add_argument('--length',type=int,default=20)
    args=ap.parse_args()
    if args.r is not None:z=arithmetic(args.r)
    else:
        z=phase(history(args.prefix or [5,200000]));c=z['safe_from'] if args.c is None else args.c
        if c<z['safe_from']:raise ValueError("before certified generic cutoff")
        if not 1<=args.length<=10000:raise ValueError("length must be 1 to 10000")
        z['c']=c;z['width']=width(z,c)
        z['increments']=[width(z,i+1)-width(z,i) for i in range(c,c+args.length)]
        j=(z['a']*c+z['phase'])//z['B']+1
        z['next_five_zero_positions']=[zero(z,j+i) for i in range(5)]
    print(json.dumps(z,indent=2))

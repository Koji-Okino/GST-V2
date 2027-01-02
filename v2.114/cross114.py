"""Compare sparse polynomials with unscaled rational boundary formulas at test points."""
from fractions import Fraction as F
from collections import defaultdict
from pathlib import Path
import csv

def boundaries(b,s,c,E,first):
    r=8*b*b+4*b
    V=F(3*r*r-2*r*s+E*r,2)
    p=c*r+s
    q=p+r
    if first:W=V+p*p-r*r-r-2*s+2
    else:W=V+(3*p*p-2*p*r-2*r*r-7*p+6*r+2*c+4)/2
    T=W+q*q-p*p-p-2*r+2
    n=p+q-2
    def A(v):return T+(p-1)*(2*(v*q+p)+q+n-4)/2
    def S(v):return v*q+p+n-2
    def valley(v):return 4*n*(A(v)-S(v))-(n-1)**2*(2*S(v)+3-q)
    def loss(v,y):
        extra=2*(y-1) if v==2 else F((y-1)*(y+4),2)
        return 2*(y*(2*n+y)*A(v)-n*n*(y*S(v)+3-q+extra))
    def quad(v):
        C=loss(v,0)
        A=(loss(v,2)-2*loss(v,1)+C)/2
        return A,loss(v,1)-A-C,C
    return valley,loss,quad

def evaluate(x,z,t):
    s=100+x
    b=100*s+z
    y=4*b
    res={}
    def finite(key,c,k=1):
        c=F(c)
        if c<10:low,high=[(3,3),(3,5),(5,7),(7,10),(8,13),(10,16),(12,19),(14,22),(16,25)][int(c)-1]
        else:
            high=3*c-3
            low=2*c+c//b-2+int(any(i*b-n<=c<i*b for i,n in enumerate([4,2,1,1],1)))
        v,L,Q=boundaries(b,s,c,-10,c==1)
        w,M,_=boundaries(b,s,c,0,c==1)
        A,H,C=Q(low-1)
        res[key+' U lower']=v(high)*k**3
        res[key+' U upper']=-w(high+1)*k**3
        res[key+' fail convex']=A*k**3
        res[key+' fail linear']=H*k**3
        res[key+' fail disc']=(4*A*C-H*H)*k**6
        res[key+' success']=-M(low,y)*k**3
    for c in range(1,10):finite('c'+str(c),c)
    for i,n in enumerate([4,2,1,1]+[0]*17,1):
        def piece(key,l,h):
            if l==h:finite(key,l)
            else:
                finite(key,F(l+h*t,1+t),1+t)
                finite(key+'Right',h)
        piece('block'+str(i),max(10,(i-1)*b),i*b-n-1)
        if n:piece('edge'+str(i),i*b-n,i*b-1)
    c=F(21*b+t)
    v,L,Q=boundaries(b,s,c,-10,False)
    w,M,_=boundaries(b,s,c,0,False)
    star=2*c+c/b-3
    res['tail U lower']=v(3*c-3)
    res['tail U upper']=-w(3*c-2)
    res['tail F lower']=b*L(star-F(1,b),y)
    res['tail F upper']=-b*M(star,y)
    def D(j):return L(0,j)-L(1,j)
    def cross(j):return L(0,j)*D(y)-L(0,y)*D(j)
    for d in [-1,1]:res['tail neighbor '+str(d)]=cross(y+d)
    res['tail convex']=(cross(y-1)+cross(y+1))/2
    return res

def main():
    if not __debug__:raise RuntimeError('Enable assertions')
    terms=defaultdict(list)
    with (Path(__file__).resolve().parent/'data/coeff114.tsv').open(encoding='ascii') as f:
        rows=csv.reader(f,delimiter='\t')
        next(rows)
        for name,*line in rows:terms[name].append(tuple(map(int,line)))
    assert len(terms)==292
    points=[(0,0,0),(1,2,3),(17,0,4),(0,37,21),(7,43,1),(50,71,9),(102,301,57),(12345,100003,9876)]
    for x,z,t in points:
        vals=evaluate(x,z,t)
        for key,row in terms.items():
            v=sum(m*x**a*z**b*t**c for a,b,c,m in row)
            assert 0<v==vals[key],(x,z,t,key,v,vals[key])
    print('PASS',len(terms)*len(points),'exact rational spot comparisons for 292 polynomials')
if __name__=='__main__':main()

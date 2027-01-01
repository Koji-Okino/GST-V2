"""First crossing. Homogeneous strip certificates and exact derivative boxes."""
from budget import ROOT,cap
from proof147 import P,reduce_pair
from fractions import Fraction as F
import sys,json

def polys():
    n=16+P({(1,0):1});v=P({(0,1):1});d=1+v
    q=n*n+F(3,4)*n-F(13,16)
    out={}
    for name,left,right,r in [('left',3*n+1,4*n,8),('middle',F(43,10)*n,q-1,5)]:
        y,a,b,G,H=reduce_pair(n,left+right*v,d)
        for i in range(r):G,H=G*a(y-1-i)+H,G*b(y-1-i)
        out[name+'G']=G;out[name+'H']=H
    y,a,b,G,H=reduce_pair(n,v,1)
    W=G.dv()*H-H.dv()*G-3*G*G
    assert max(j for i,j in W)<=6
    out['crossing']=sum(c*(n-16)**i*(4*n+F(43,10)*n*v)**j*d**(6-j) for (i,j),c in W.items())
    return out

def interval(i,j):
    t,T=4+F(3*i,40),4+F(3*i+3,40)
    h,H=F(j,64),F(j+1,64)
    p,q,r,s=F(5),F(26),F(0),F(32,5)
    for k in range(8,0,-1):
        e,f=2-(1+k)*H,2-(1+k)*h
        a,b=4*t-11+(5+4*k)*h,4*T-11+(5+4*k)*H
        c,d=e*(6*t-9+(9+3*k)*h),f*(6*T-9+(9+3*k)*H)
        assert 0<e<=f and 0<a<=b and 0<c<=d and 0<p<=q and 0<=r<=s
        p,q,r,s=a+c/q,b+d/p,max(F(0),4+6*e/q-d*s/p**2),min(F(32,5),4+6*f/p-c*r/q**2)
    assert 3<r<=s
    return [i,j,str(r),str(s),int(10000*r)]
def run():
    results={}
    for name,g in polys().items():
        expected=1 if name.startswith('left') else -1
        assert all(expected*a>0 for a in g.values()) and (0,0) in g
        i=max(t[0] for t in g);j=max(t[1] for t in g)
        print(name,'degrees',i,j,'nonzero terms',len(g),'sign',expected)
        results[name]=dict(degrees=[i,j],nonzero=len(g),sign=expected,
                           coefficients=[[r,s,str(a)] for (r,s),a in sorted(g.items())])
    boxes=[interval(i,j) for i in range(4) for j in range(4)]
    print('PASS 16 rational boxes, minimum lower endpoint times 10000 rounded down',min(z[-1] for z in boxes))
    return dict(tables=results,interval_columns=['t index','h index','lower','upper','floor(10000 lower)'],boxes=boxes)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    cap();assert sys.argv[1:] in ([],['--write'])
    b=(json.dumps(run(),indent=2)+'\n').encode();p=ROOT/'data/first147.json'
    if sys.argv[1:]:p.write_bytes(b)
    else:assert p.read_bytes()==b

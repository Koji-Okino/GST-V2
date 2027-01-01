"""Exact sparse polynomials in u=n-16 and v=m-Q+1. Only the standard library."""
from budget import ROOT,cap
from fractions import Fraction as F
import json,sys

class P(dict):
    def __init__(self,z=0):
        super().__init__({k:x for k,x in z.items() if x} if isinstance(z,dict) else ({(0,0):z} if z else {}))
    def __add__(self,o):
        h=dict(self)
        for k,a in P(o).items():h[k]=h.get(k,0)+a
        return P(h)
    __radd__=__add__
    def __neg__(self):return P({k:-a for k,a in self.items()})
    def __sub__(self,o):return self+(-o)
    def __rsub__(self,o):return -self+o
    def __mul__(self,o):
        h={};b=P(o)
        for (i,j),x in self.items():
            for (r,s),y in b.items():
                k=(i+r,j+s);h[k]=h.get(k,0)+x*y
        return P(h)
    __rmul__=__mul__
    def __pow__(self,k):
        assert k>=0
        z=P(1)
        for _ in range(k):z=z*self
        return z
    def dv(self):return P({(i,j-1):j*a for (i,j),a in self.items() if j})
    def at(self,u,v):return sum(a*u**i*v**j for (i,j),a in self.items())

def reduce_pair(n,M,d):
    x=n+1;y=2*n-1
    def a(l):return 4*M+d*(4-3*x-4*l)
    def b(l):return l*d*(6*M+d*(9-3*x-3*l))
    K=x*(x-1)*((M+d)*a(y+1)+3*d*(y+2)*(M+d*(x-1)))
    G=K*a(y)+x*(x-1)*((M+d)*b(y+1)+9*d**3*(x-2)*(y+2)*(y+1))-4*(y+2)*(y+1)*(M+d)*(M+d*(3-x))*(M+d*(2-x))
    H=K*b(y)
    return y,a,b,G,H

def generate():
    n=16+P({(1,0):1});v=P({(0,1):1})
    q=n*n+F(3,4)*n-F(13,16)
    y,a,b,G,H=reduce_pair(n,q-1+v,1)
    A=a(y-1);B=a(y-2);W=A*B+b(y-1)
    Z=G.dv()*W*A*A*B+H.dv()*A*A*B*B-H*(4*B+6*(y-1))*W
    out={'Z':Z}
    d=2048*n**5
    for s in (0,440,560):
        M=(3*n+1 if not s else d*q+5184*n**4+19704*n**3+73164*n**2+264447*n+2048*s)
        y,a,b,G,H=reduce_pair(n,M,d if s else 1)
        for i in range(9 if s else 8):
            G,H=G*a(y-1-i)+H,G*b(y-1-i)
        out[f'G{s}']=G;out[f'H{s}']=H
    return out
def run():
    results={}
    for name,g in generate().items():
        expected=-1 if '440' in name else 1
        assert all(expected*a>0 for a in g.values()) and (0,0) in g
        i=max(t[0] for t in g);j=max(t[1] for t in g)
        if j==0:assert len(g)==i+1
        print(name,'degrees',i,j,'nonzero terms',len(g),'sign',expected)
        results[name]=dict(degrees=[i,j],nonzero=len(g),sign=expected,
                           coefficients=[[r,s,str(a)] for (r,s),a in sorted(g.items())])
    return dict(variables=['n-16','m-Q+1'],coefficient_format=['u exponent','v exponent','exact value'],tables=results)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    cap();assert sys.argv[1:] in ([],['--write'])
    b=(json.dumps(run(),indent=2)+'\n').encode();p=ROOT/'data/proof147.json'
    if sys.argv[1:]:p.write_bytes(b)
    else:assert p.read_bytes()==b

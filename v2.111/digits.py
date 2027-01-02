"""V2.109. The interval of next partial quotients allowing a contained window."""
from rectangles import ROOT,prev,limit_pc,rect
from fractions import Fraction as F
from math import isqrt
import sys,json
DATA=ROOT/'data'
def band(p,q,T):
    if p<3 or q<=p:return None
    d=q-p;n=q+p-2
    def first(a):
        Q=a*q+p
        S=Q+n-2
        An=T+(p-1)*(2*Q+q+n-4)//2
        return S,An
    def valley(a):
        S,A=first(a)
        return 4*n*(A-S)-(n-1)**2*(2*S+3-q)
    slope=2*q*(n*d+1)
    assert valley(2)-valley(3)==slope
    upper=(valley(2)-1)//slope+2
    if upper<2:return None
    assert valley(upper)>0>=valley(upper+1)
    def recover(a,y):
        S,A=first(a)
        inc=y*S+3-q+((y-1)*2 if a==2 else (y-1)*(y+4)//2)
        return n*n*inc-y*(2*n+y)*A
    # a=2 has a constant plateau after its first exception.
    S,A=first(2)
    j=(n*n*(S+2)-2*n*A)//(2*A)
    if any(recover(2,max(2,min(d+1,i)))>0 for i in (j,j+1)):
        return 2,upper
    if upper<3:return None
    # For a>=3, the recovery condition is a>P(y)/D(y).
    S,A=first(0)
    c2=2*A-n*n;c1=4*n*A-(2*S+3)*n*n;c0=2*(q-1)*n*n
    b2=-2*q*(p-1);b1=2*q*n*d
    def threshold(y):
        D=y*(b2*y+b1);P=(c2*y+c1)*y+c0
        assert D>0 and 2*recover(3,y)==3*D-P
        return P//D+1
    # P'D-PD' is quadratic. Include integer neighbours of both roots.
    g=c2*b1-c1*b2;h=-2*c0*b2;k=-c0*b1
    candidates={2,d+1}
    def add(y):
        candidates.update(i for i in range(y-1,y+3) if 2<=i<=d+1)
    if g:
        det=h*h-4*g*k
        if det>=0:
            z=isqrt(det)
            for a in (-z,z):add((-h+a)//(2*g))
    elif h:add((-k)//h)
    lower=max(3,min(map(threshold,candidates)))
    return (lower,upper) if lower<=upper else None

def rows():
    T=0
    for p,q,Q in prev.blocks(prev.bracket()[-1]):
        a=(Q-p)//q if q!=1 else 5
        z=band(p,q,T)
        lo,hi=z or (0,0)
        yield dict(p=p,q=q,T=T,actual=a,low=lo,high=hi,count=(hi-lo+1 if z else 0),hit=int(lo<=a<=hi))
        T+=prev.subtotal(p,q,Q)

def family(k,d=26):
    # [0;5,5,k,1] for d=26 or [0;5,4,k,1] for d=21.
    assert d in (26,21,16)
    p=k*d+5;q=p+d
    T=23+prev.subtotal(1,5,d)+prev.subtotal(5,d,p)+prev.subtotal(d,p,q)
    return p,q,T

def save(name,s):
    path=DATA/name
    if sys.argv[1:]==['--write']:path.write_bytes(s.encode('ascii'))
    else:assert path.read_bytes()==s.encode('ascii'),name

def main():
    limit_pc()
    items=list(rows())
    save('digits.tsv','\t'.join(items[0])+'\n'+''.join('\t'.join(map(str,r.values()))+'\n' for r in items))
    eligible=[r for r in items if r['count']]
    maximum=max(eligible,key=lambda r:r['count'])
    report=dict(prefixes=len(items),eligible=len(eligible),single=sum(r['count']==1 for r in items),
                multiple=sum(r['count']>=2 for r in items),hits=sum(r['hit'] for r in items),
                total_digits=sum(r['count'] for r in items),largest=maximum)
    print(report)
    for r in items[:13]:print(r)
    assert report['hits']==33
    demo=[]
    for k in [1,2,5,10,100,1000,10**6,10**12,10**50]:
        p,q,T=family(k)
        lo,hi=band(p,q,T) or (0,0)
        demo.append(dict(k=k,p=p,q=q,T=T,lo=lo,hi=hi,count=hi-lo+int(lo>0)))
    print(demo[:7])
    save('summary109.json',json.dumps(dict(GST=report,family26=demo),indent=2)+'\n')
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    main()

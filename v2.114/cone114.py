"""Exact polynomial sign certificates for the common interval on the full cone."""
from sympy.polys.rings import ring
from sympy.polys.domains import ZZ
from hashlib import sha256
from phase import limit_pc,DATA
import sys,json
R,x,z,t=ring('x,z,t',ZZ)
s=100+x
b=100*s+z
r=8*b*b+4*b
y=4*b
rows=[]
coeff=[]
def check(key,f):
    terms=sorted(f.items())
    bad=[(e,int(v)) for e,v in terms if v<0]
    if bad or f.get((0,0,0),0)<=0:
        print('FAIL',key,'terms',len(terms),'neg',len(bad),'first',bad[:1],flush=True)
        raise ValueError(key)
    coeff.extend('%s\t%d\t%d\t%d\t%d\n'%(key,*e,int(v)) for e,v in terms)
    rows.append(dict(test=key,terms=len(terms),degree=max(sum(e) for e,v in terms),constant=int(f[(0,0,0)]),
        sha256=sha256(''.join('%d,%d,%d:%d\n'%(*e,int(v)) for e,v in terms).encode('ascii')).hexdigest()))
def form(c,k,E,first=False):
    # c/k is the trial digit, E is the coefficient of r in the error of 2V.
    p=c*r+s*k;q=p+r*k;n=q+p-2*k
    W=(3*r*r-2*r*s+E*r)*k*k
    if first:W+=2*(p*p-(r*r+r+2*s-2)*k*k)
    else:W+=3*p*p-2*p*r*k-2*r*r*k*k-7*p*k+6*r*k*k+2*c*k+4*k*k
    T=W+2*(q*q-p*p-p*k-2*r*k*k+2*k*k)
    S=p+n-2*k
    A=T+(p-k)*(2*p+q+n-4*k)
    U=2*n*(A-2*S*k)-(n-k)**2*(2*S+3*k-q)
    D=2*q*(n*r+k)
    def lower(v,two=False):
        # k^3 times the failed-recovery quadratic; v is scaled by k.
        return ((A-(0 if two else n*n))*k+2*q*(p-k)*v,
          -(2*(n*S-A)+(4 if two else 3)*n*k)*n-2*q*n*r*v,2*(q-k)*n*n)
    return U,D,lower
def at(P,u):
    a,h,d=P
    return (a*u+h)*u+d
def run():
    rows.clear()
    coeff.clear()
    K=R.one
    for i,(l,u) in enumerate([(3,3),(3,5),(5,7),(7,10),(8,13),(10,16),(12,19),(14,22),(16,25)],1):
        finite('c%d'%i,i*K,i*K,l-2*i,u-3*i,first=i==1)
    for i,n in enumerate([4,2,1,1]+[0]*16,1):
        L=10*K if i==1 else (i-1)*b
        finite('block%d'%i,L,i*b-n-1,i-1-2,-3)
        if n:finite('edge%d'%i,i*b-n,i*b-1,i-2,-3)
    # At 20b the correction is still zero. At 21b and later multiples it is -1.
    finite('block21',20*b,21*b-1,18,-3)
    c=21*b+t;k=R.one
    for E in [-10,0]:
        U,D,lo=form(c,k,E)
        v=2*b*c+c-3*b
        P=lo(0*K)
        P1=lo(K)
        N=at(P,y);d=N-at(P1,y)
        if E==0:
            check('tail U upper',(3*c-2)*D-U)
            check('tail F upper',v*d-b*N)
        else:
            check('tail U lower',U-(3*c-3)*D)
            check('tail F lower',b*N-(v-1)*d)
            for j in [-1,1]:
                nn=at(P,y+j);dd=nn-at(P1,y+j)
                check('tail neighbor %d'%j,nn*d-N*dd)
            check('tail convex',P[0]*d-N*(P[0]-P1[0]))
    return rows
def finite(name,l,h,offset,top,first=False):
    if l!=h:finite(name+'Right',h,h,offset,top,first)
    k=R.one+t if l!=h else R.one
    c=l+h*t if l!=h else l
    a=2*c+offset*k
    u=3*c+top*k
    for E in [-10,0]:
        U,D,lo=form(c,k,E,first)
        if E==-10:
            check(name+' U lower',U-u*D)
            A,H,C=lo(a-k,name in ['c1','c2'])
            check(name+' fail convex',A)
            if all(v>=0 for v in H.values()) and H.get((0,0,0),0)>0:check(name+' fail linear',H)
            else:check(name+' fail disc',4*A*C-H*H)
        else:
            check(name+' U upper',(u+k)*D-U)
            check(name+' success',-at(lo(a),y))
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    limit_pc();res=run();print(len(res),sum(v['terms'] for v in res),max(v['degree'] for v in res))
    raw=(json.dumps(res,indent=2)+'\n').encode('ascii')
    f=DATA/'cone114.json'
    if sys.argv[1:]==['--write']:f.write_bytes(raw)
    else:assert f.read_bytes()==raw
    tab=('test\tx\tz\tt\tcoefficient\n'+''.join(coeff)).encode('ascii')
    target=DATA/'coeff114.tsv'
    if sys.argv[1:]==['--write']:target.write_bytes(tab)
    else:assert target.read_bytes()==tab

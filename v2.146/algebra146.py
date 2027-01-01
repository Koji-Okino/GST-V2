"""Exact fifth endpoint coefficient, fourth root coefficient and one-sided error.

Standard-library verification: 121-point polynomial identity grid,
231 original-definition interpolation audits, and exact formal series.
The analytic all-orders argument is in the proof and is not a finite test.
"""
from budget import ROOT,cap
from fractions import Fraction as F
from math import factorial,comb
from hashlib import sha256
from itertools import product
from functools import lru_cache
import json,sys
from original146 import difference
if hasattr(sys,'set_int_max_str_digits'):sys.set_int_max_str_digits(0)
forms=json.loads((ROOT/'data/endpoint_formulas146.json').read_text())
cat={r['code']:r['terms'] for r in json.loads((ROOT/'data/catalog141.json').read_text())['groups'][1]}
def ff(x,n):
    v=1
    for i in range(n):v*=x-i
    return v
def rf(x,n):return ff(x+n-1,n)
def mul(a,b,limit=None):
    c=[F(0)]*(len(a)+len(b)-1)
    for i,u in enumerate(a):
        for k,v in enumerate(b):c[i+k]+=u*v
    return c if limit is None else c[:limit]
def power(a,n):
    v=[F(1)]
    for _ in range(n):v=mul(v,a)
    return v
partitions=[[v for v in product(range(k+1),repeat=5) if v[0]+sum(h*n for h,n in enumerate(v[1:],1))==k] for k in range(5)]
@lru_cache(None)
def rcoeff(x,y):
    sums=[None,F(x*(x-1),2),F(x*(x-1)*(2*x-1),6),F(x*x*(x-1)**2,4),F((x-1)*x*(2*x-1)*(3*x*x-3*x-1),30)]
    fall=[F(1)]
    for k in range(1,5):fall.append(-sum(sums[h]*fall[k-h] for h in range(1,k+1))/k)
    coef=[]
    for k in range(5):
        value=F(0)
        for ell,*nn in partitions[k]:
            deg=ell+sum((d+1)*n for d,n in enumerate(nn,1))
            term=F(ff(y,deg),4**deg)*F((-3)**ell*rf(x,ell),factorial(ell))
            for d,n in enumerate(nn,2):term*=F((-1)**(d+1)*(1+3**d),d)**n/factorial(n)
            value+=term
        coef.append(value)
    return [sum(fall[i]*coef[k-i] for i in range(k+1)) for k in range(5)]
def recipe(x,y):
    D=[F(0)]*5
    for code,d,sign in [('10120',2,1),('10420',0,-1)]:
        for i,k,w in cat[code]:
            a=d+i+k;b=d+k;assert b<=2
            lead=F(2)**(-a)*F(4)**b*ff(x,a)*(F(1,rf(y+1,b)) if b>=0 else ff(y,-b))
            r=rcoeff(x-a,y+b)
            for n in range(i,5):D[n]+=sign*w*lead*r[n-i]
    r=rcoeff(x,y);f=[]
    for n in range(5):f.append(D[n]-sum(f[k]*r[n-k] for k in range(n)))
    return f
def formula(x,y):
    return [F(sum(v*x**a*y**b for a,b,v in z['terms']),z['scale']*(y+1)*(y+2)) for z in forms]
def ray_series(n,c):
    z=forms[n];num={}
    for a,b,v in z['terms']:
        co=mul(power([1,c],a),power([2,-c],b));shift=n+2-a-b
        for k,w in enumerate(co):num[k+shift]=num.get(k+shift,F(0))+F(v,3**(a+b))*w
    assert all(v==0 for k,v in num.items() if k<0)
    den=[F(4,9),F(18-4*c,9),F((3-c)*(6-c),9)];ret=[]
    for k in range(5-n):ret.append((num.get(k,F(0))/z['scale']-sum(den[i]*ret[k-i] for i in range(1,min(k,2)+1)))/den[0])
    return ret
def expected(c):
    return [[0,3*c-F(15,2),F(15*c*c-87*c+117,4),3*c**3-30*c*c+F(387*c,4)-F(783,8),F(3*(11*c**4-158*c**3+846*c*c-1971*c+1647),16)],
        [-F(1,6),F(17*c,6)-F(67,8),F(33*c*c,8)-27*c+F(645,16),F(3*(40*c**3-429*c*c+1457*c-1533),32)],
        [-F(1,36),F(215*c,72)-F(881,96),F(2753*c*c-19785*c+32481,576)],
        [F(17,216),F(3224*c-10507,1152)],[F(79,576)]]
def P6(c):return 56244*c**6-880424*c**5+5736298*c**4-19912700*c**3+38844861*c*c-40377468*c+17472546
def correction(c):return -F(9*P6(c),32*(2*c-5)**4)
def quadratic(j,c):
    t=2*c-5
    return F(j*j,9*t)-F((122*c*c-680*c+933)*j,36*t*t)-F(27932*c**4-290404*c**3+1130246*c*c-1952184*c+1262871,144*t**3)
def ceil(q):return -((-q.numerator)//q.denominator)
def root_coefficients(series):
    r=[F(0)]*5
    for n in range(1,5):
        residual=F(0)
        for k,s in enumerate(series):
            a=mul(s,power(r,k));residual+=a[n] if n<len(a) else 0
        r[n]=-residual/series[1][0]
    return r[1:]
def coefficients(values,start):
    delta=values[:];ds=[]
    while delta:
        ds.append(delta[0]);delta=[b-a for a,b in zip(delta,delta[1:])]
    basis=[F(1)];out=[F(0)]*len(values)
    for k,d in enumerate(ds):
        for i,v in enumerate(basis):out[i]+=d*v
        basis=[z/(k+1) for z in mul(basis,[-start-k,1])]
    return out
def audit():
    h=sha256();pairs=0
    for j in range(4,25):
        for x in range(3,j):
            y=j-x;start=j+1
            D=coefficients([difference(j,x,m) for m in range(start,start+j+2)],start)
            R=coefficients([(comb(m,x)<<x)*sum(comb(m,l)*comb(m-x,y-l)*3**(y-l) for l in range(y+1)) for m in range(start,start+j+2)],start)
            assert D[-1]==R[-1]==0
            lead=F(2**x*4**y,factorial(x)*factorial(y));assert R[j]==lead
            rr=[R[j-i]/lead for i in range(5)];assert rr==rcoeff(x,y)
            f=[]
            for i in range(5):f.append(D[j-i]/lead-sum(f[k]*rr[i-k] for k in range(i)))
            assert f==formula(x,y)
            h.update((f'{j},{x},'+','.join(str(v) for v in f)+'\n').encode());pairs+=1
    return dict(pairs=pairs,coefficients=5*pairs,sha256=h.hexdigest())
def run():
    for x in range(3,14):
        for y in range(1,12):assert recipe(x,y)==formula(x,y)
    print('PASS five rational identities on an unisolvent 11 by 11 grid',flush=True)
    series=[]
    for c in range(-2,12):
        s=expected(c);assert [ray_series(k,c) for k in range(5)]==s
        A,B,C,D=root_coefficients(s)
        assert A==9*(2*c-5) and B==F(9*(122*c*c-680*c+933),4)
        assert C==F(27*(3568*c**3-29107*c*c+78924*c-71112),8)
        assert D==F(9*(4435696*c**4-48281056*c**3+196629012*c*c-355113540*c+239969439),64)
        assert -B**3/A**4+2*B*C/A**3-D/A**2==correction(c)
        series.append(dict(c=c,rho=list(map(str,[A,B,C,D])),error=str(correction(c))))
    p=[17472546,-40377468,38844861,-19912700,5736298,-880424,56244]
    translated=[sum(p[k]*comb(k,h)*4**(k-h) for k in range(h,7)) for h in range(7)]
    assert translated==[381186,1684524,3082669,2992548,1626378,469432,56244]
    assert P6(3)==-27 and correction(3)==F(243,32) and all(v>0 for v in translated)
    # Independent expansion of the rational limit via rho*(2+7v)=12v+6v^2.
    v=[F(0)]*5
    for n in range(1,5):v[n]=((2 if n==1 else 7*v[n-1])-6*mul(v,v)[n])/12
    numerator=mul(v,[-8]+[F(0)]*4)
    for power_,co in [(2,44),(3,6),(4,3)]:
        temp=power(v,power_)
        for k in range(5):numerator[k]+=co*temp[k]
    u=[F(1)-v[0]]+[-q for q in v[1:]];w=[F(2)-v[0]]+[-q for q in v[1:]]
    denominator=mul(power(u,2),power(w,3));out=[]
    for n in range(5):out.append((numerator[n]-sum(out[k]*denominator[n-k] for k in range(n)))/denominator[0])
    assert out==[0,-F(1,6),-F(1,36),F(17,216),F(79,576)]
    print('PASS exact endpoint series, fourth root coefficient, inverse-degree term and sign proof',flush=True)
    a=audit();assert a['pairs']==231
    print('PASS 231 original-definition audits and 1155 coefficients',flush=True)
    return dict(identity_grid_points=121,identities=5,endpoint_audit=a,series=series,shifted_P6=translated,limit_coefficients=list(map(str,out)))
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    cap();assert sys.argv[1:] in ([],['--write'])
    data=(json.dumps(run(),indent=2)+'\n').encode();p=ROOT/'data/algebra146.json'
    if sys.argv[1:]:p.write_bytes(data)
    else:assert p.read_bytes()==data

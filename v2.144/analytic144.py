"""Exact algebra and endpoint certificates. This does not certify C2 convergence."""
from budget import ROOT,cap
from fractions import Fraction as F
from math import comb, factorial
from hashlib import sha256
from recheck144 import difference
import json,sys

def add(a,b):
    r=a+[0]*max(0,len(b)-len(a))
    for i,x in enumerate(b):r[i]+=x
    return r

def mul(a,b):
    r=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):r[i+j]+=x*y
    return r

def power(a,k):
    r=[1]
    for _ in range(k):r=mul(r,a)
    return r

def scale(a,c):return [c*x for x in a]

def at(a,x):
    y=0
    for c in reversed(a):y=y*x+c
    return y

def endpoint_audit():
    total=0;digest=sha256()
    def highest(values,j,start):
        work=values[:];a=[]
        while work:
            a.append(work[0]);work=[b-a for a,b in zip(work,work[1:])]
        assert a[j+1]==0 and a[j]!=0
        leading=F(a[j],factorial(j))
        next_ratio=F(j*a[j-1],a[j])-j*start-F(j*(j-1),2)
        return leading,next_ratio
    for j in range(4,25):
        for x in range(3,j):
            y=j-x;start=j+1
            Ds=[difference(j,x,m) for m in range(start,start+j+2)]
            Rs=[(comb(m,x)<<x)*sum(comb(m,ell)*comb(m-x,y-ell)*3**(y-ell) for ell in range(y+1)) for m in range(start,start+j+2)]
            ld,nd=highest(Ds,j,start);lr,nr=highest(Rs,j,start)
            r=F(4*x*(x-1),(y+1)*(y+2))
            f0=ld/lr;fp=f0*(nd-nr)/j
            assert f0==r-1
            assert fp==r*(F(x,j)+F(1,2)-F(17,8*j))-1
            digest.update(f'{j},{x},{f0},{fp}\n'.encode('ascii'));total+=1
    assert total==231
    return dict(pairs=total,exact_endpoint_derivatives_sha256=digest.hexdigest())

def run():
    # F(v) numerator after substituting h=2, t=v/(1-v), z=(2+v)/(2-v).
    # Clear the positive denominator (1-v)^2 (2-v)^3.
    v=[0,1];one=[1];W=[1,-1];Z=[2,1];Y=[2,-1]
    zz=add(power(Z,2),scale(power(Y,2),-1))
    numer=add(mul(zz,add(mul(W,Y),scale(mul(Z,v),2))),scale(mul(v,power(Y,3)),-3))
    assert numer==[0,-8,44,6,3]
    den=mul(power(W,2),power(Y,3))
    fv1=F(numer[1],den[0]);fv2=(numer[2]-den[1]*fv1)/den[0]
    assert (fv1,fv2)==(-1,2)
    rho1=F(12,2);rho2=(6-7*rho1)/2
    inv1=1/rho1;inv2=-rho2*inv1**2/rho1
    assert fv1*inv1==F(-1,6) and 2*(fv1*inv2+fv2*inv1**2)==F(-1,18)
    cubic=[-8,44,6,3]
    # The change of variables rho=(12v+6v^2)/(2+7v).
    # Substitution into 48*k^3-72*k^2+11*k-6, k=1/rho.
    a=[2,7];b=[0,12,6]
    p=add(add(scale(power(a,3),48),scale(mul(power(a,2),b),-72)),
          add(scale(mul(a,power(b,2)),11),scale(power(b,3),-6)))
    assert p==scale(mul(cubic,[4,28,67,36]),-12)
    vk=[F(1771592491,10**10),F(1771592492,10**10)]
    kk=[F(1400087287,10**9),F(1400087288,10**9)]
    assert at(cubic,vk[0])<0<at(cubic,vk[1])
    assert at([-6,11,-72,48],kk[0])<0<at([-6,11,-72,48],kk[1])
    # Exact expansions at rho=0; three values prove each cleared quadratic
    # identity because the displayed expressions have degree at most two in c.
    rows=[]
    for c in [-2,0,3,7]:
        n1=F(4*c-10,3);n0=F((c-3)*(c+2),3)
        d2=F(4,9);d1=F(18-4*c,9)
        A=n1/d2;B=n0/d2-n1*d1/d2**2
        L=F(5,6)*A+F(c,3)-F(17,8)
        assert A==3*c-F(15,2)
        assert B==F(15*c*c-87*c+117,4)
        assert L==F(17*c,6)-F(67,8)
        rho1=6*A;rho2=6*(B+L*rho1-rho1*rho1/36)
        assert rho2==F(549*c*c,2)-1530*c+F(8397,4)
        beta=-rho2/rho1**2
        assert beta==-F(122*c*c-680*c+933,36*(2*c-5)**2)
        rows.append([c,str(A),str(B),str(L),str(rho1),str(rho2),str(beta)])
    # Original fixed interval: exact first eligible positive tail and last
    # nonpositive tail. Above 1000, the three residue inequalities suffice.
    first=[];bad=[]
    for j in range(1,1002):
        for x in range((334*j+999)//1000,337*j//1000+1):
            (first if 3*x-j>=3 else bad).append([j,x])
    assert min(first)==[273,92] and max(bad)==[1000,334]
    assert F(337*272,1000)<F(272,3)+1
    # For j=3n+r, the lower endpoint exceeds ceil(j/3) precisely at
    # j>0 (r=0), j>1000 (r=1), and j>500 (r=2).
    assert [F(1500)*(1-F(r,3)) for r in [1,2]]==[1000,500]
    report=dict(endpoint_audit=endpoint_audit(),v_root_bracket=list(map(str,vk)),kappa_bracket=list(map(str,kk)),
                first_positive_tail=[273,92],last_negative_tail=[1000,334],
                all_positive_tails_from=1001,expansion_rows=rows,
                F_limit_first_derivative='-1/6',F_limit_second_derivative='-1/18',
                onset_of_all_double_reversals='not established')
    print('PASS 231 exact leading-coefficient and endpoint-derivative comparisons')
    print('PASS limit factorization, cubic substitution and rational root brackets')
    print('PASS exact expansion identities and tail-order barriers 273 and 1001')
    return report
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    cap();assert sys.argv[1:] in ([],['--write'])
    raw=(json.dumps(run(),indent=2)+'\n').encode('ascii');dest=ROOT/'data/analytic144.json'
    if sys.argv[1:]:dest.write_bytes(raw)
    else:assert raw==dest.read_bytes()

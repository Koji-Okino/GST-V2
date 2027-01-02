"""Optional symbolic review of the local identities, separate from standard replay."""
import sympy as sp
from phase import limit_pc
if not __debug__:raise RuntimeError('Enable assertions')
limit_pc()
r,s,c,b,a,V,y,p=sp.symbols('r s c b a V y p')
W=V+(3*p*p-2*p*r-2*r*r-7*p+6*r+2*c+4)/2
q=p+r;n=p+q-2;T=W+q*q-p*p-p-2*r+2
S=a*q+p+n-2;A=T+(p-1)*(2*a*q+2*p+q+n-4)/2
g=n*S-2*A;R=2-(q*r-2*W+p*p-p-2)/(q*r)
val=4*n*(A-S)-(n-1)**2*(2*S+3-q)
H=(g/n+sp.Rational(3,2))*y-(A/n**2-sp.Rational(1,2))*y*y-q+1
delta=(q-1)*n/(q*r*y)-3*n/(2*q*r)+(R+(p-2)/q)*y/(2*r)
x=p/r
def check(name,z):
    assert sp.cancel(z)==0,name
    print('OK',name)
check('g',g-q*r*(a-R))
check('R',R-(2*x-3+(2+2*V/r**2)/(x+1)+(-6*p+6*r+2*c+6)/(q*r)))
check('g at c=1',(q*r-2*(V+p*p-r*r-r-2*s+2)+p*p-p-2).subs(p,r+s)-(3*r*r-2*V-r*s-s*s+r+3*s-6))
check('valley',val-((q-3)*(n-1)**2-2*S-2*n*g))
check('valley slope',sp.diff(val,a)+2*q*(n*r+1))
check('recovery threshold',H*n/(q*r*y)-((a-R)*(1-(p-1)*y/(n*r))-delta))
check('next history',T-(V+3*p*p/2+p*r-9*p/2+r+c+4))
f=4*r*(y+1)/(y*(2*r-y))
check('limiting difference',(f.subs(y,y+1)-f)*y*(y+1)*(2*r-y)*(2*r-y-1)-4*r*(y*y+3*y+1-2*r))
q=b*p+r;n=q+p-2;S=2*q+p+n-2
A=W+(3*q*q-2*q*p-2*p*p-7*q+6*p+2*b+4)/2+(p-1)*(6*q+2*p+n-q-4)/2
check('b at least two',n*S-2*A-(p*q-2*W+p*p-5*p+3*q-2*b-2))
# Reconstruct both thresholds from the uncollected record inequalities.
from phase import DATA
import json
ev=json.loads((DATA/'sharp112.json').read_bytes())
t=ev['last_failure']
r=1000001;s=5;V=1499994700008
p=c*r+s;q=p+r;n=p+q-2
T=V+sp.Rational(3,2)*p*p+p*r-sp.Rational(9,2)*p+r+c+4
S=a*q+p+n-2;A=T+(p-1)*(2*a*q+2*p+q+n-4)/2
g=n*S-2*A
low=sp.expand((2*g+3*n)*n*y-(2*A-n*n)*y*y-2*(q-1)*n*n)
high=sp.expand((n-1)**2*(2*S+3-q)-4*n*(A-S))
def pair(f):
    return -f.subs(a,0),f.coeff(a)
N,D=pair(low.subs(y,1413));P,Q=pair(high)
def line(N,D):
    u,v=sp.div(N,D,c,domain=sp.QQ)
    den=sp.lcm_list([z.q for z in sp.Poly(u,c).all_coeffs()])
    e=den//u.coeff(c).q
    gap=e-(den*u.subs(c,0))%e
    return u,v*den,den,e,gap
u,J,G,E,L=line(N,D);v,K,_,_,R=line(P,Q)
assert [G,E,L]==[ev[x] for x in ('grid','stride','nearest_gap')]
assert int(G*u.subs(c,t))%G==G-L and int(u.coeff(c).q)==ev['modulus']
assert v==3*c-sp.Rational(2500000999998,1000002000001)
assert (L*D-J).subs(c,t)==ev['at_last_failure']<0
polys=[J,K,R*Q-K,(L+E)*D-J]
for z in (1412,1414):
    i,j=pair(low.subs(y,z))
    polys.append(i*D-j*N)
polys.append(L*D-J)
for i,pol in enumerate(polys):
    origin=t+(i==6)*ev['modulus']
    shifted=sp.Poly(sp.expand(pol.subs(c,c+origin)),c)
    assert shifted.degree()<=5 and shifted.TC()>0 and min(shifted.all_coeffs())>=0
    assert all(shifted.eval(k)==sum(sp.binomial(k,j)*v for j,v in enumerate(ev['forward_differences'][i])) for k in range(6))
print('OK seven polynomials in the shifted monomial basis and all 42 Newton coefficients')

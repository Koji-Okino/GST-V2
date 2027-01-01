"""Exact endpoint identities, independent small-degree audit and rounding phases.

Uses only the standard library. Polynomial grid identities have explicit
bidegree bounds explained in PROOF_en.md; the numerical finite-difference
audit and period examples are separate corroboration.
"""
from budget import ROOT,cap
from fractions import Fraction as F
from math import factorial,comb,gcd
from hashlib import sha256
from itertools import product
import json,sys
from original145 import difference
if hasattr(sys,'set_int_max_str_digits'):sys.set_int_max_str_digits(0)
forms=json.loads((ROOT/'data/endpoint_formulas145.json').read_text())
cat={r['code']:r['terms'] for r in json.loads((ROOT/'data/catalog141.json').read_text())['groups'][1]}

def ff(x,n):
 v=1
 for i in range(n):v*=x-i
 return v

def rf(x,n):return ff(x+n-1,n)

def multiply(a,b):
 c=[F(0)]*(len(a)+len(b)-1)
 for i,u in enumerate(a):
  for k,v in enumerate(b):c[i+k]+=u*v
 return c

def power(a,n):
 v=[F(1)]
 for _ in range(n):v=multiply(v,a)
 return v

def rcoeff(x,y):
 s1=F(x*(x-1),2);s2=F(x*(x-1)*(2*x-1),6);s3=F(x*x*(x-1)**2,4)
 fall=[F(1),-s1,(s1*s1-s2)/2,(-s1**3+3*s1*s2-2*s3)/6]
 coef=[]
 for k in range(4):
  v=F(0)
  for l,a,b,d in product(range(k+1),repeat=4):
   if l+a+2*b+3*d!=k:continue
   deg=l+2*a+3*b+4*d
   v+=F(ff(y,deg),4**deg)*F((-3)**l*rf(x,l),factorial(l))*F((-5)**a,factorial(a))*F(28,3)**b/factorial(b)*F(-41,2)**d/factorial(d)
  coef.append(v)
 return [sum(fall[i]*coef[k-i] for i in range(k+1)) for k in range(4)]

def from_recipe(x,y):
 D=[F(0)]*4
 for code,d,sign in [('10120',2,1),('10420',0,-1)]:
  for i,k,a in cat[code]:
   rr=d+i+k;ss=d+k
   lead=F(2)**(-rr)*F(4)**ss*ff(x,rr)*(F(1,rf(y+1,ss)) if ss>=0 else ff(y,-ss))
   r=rcoeff(x-rr,y+ss)
   for n in range(i,4):D[n]+=sign*a*lead*r[n-i]
 r=rcoeff(x,y);f=[]
 for n in range(4):f.append(D[n]-sum(f[k]*r[n-k] for k in range(n)))
 return f

def formula(x,y):
 return [F(sum(a*x**i*y**k for i,k,a in z['terms']),z['scale']*(y+1)*(y+2)) for z in forms]

def ray_series(n,c):
 z=forms[n];num={}
 for a,b,v in z['terms']:
  co=multiply(power([1,c],a),power([2,-c],b));shift=n+2-a-b
  for k,w in enumerate(co):num[k+shift]=num.get(k+shift,F(0))+F(v,3**(a+b))*w
 assert all(v==0 for k,v in num.items() if k<0)
 den=[F(4,9),F(18-4*c,9),F((3-c)*(6-c),9)]
 ret=[]
 for k in range(4-n):ret.append((num.get(k,F(0))/z['scale']-sum(den[i]*ret[k-i] for i in range(1,min(k,2)+1)))/den[0])
 return ret

def expected_series(c):
 return [[0,3*c-F(15,2),F(15*c*c-87*c+117,4),3*c**3-30*c*c+F(387*c,4)-F(783,8)],
         [-F(1,6),F(17*c,6)-F(67,8),F(33*c*c,8)-27*c+F(645,16)],
         [-F(1,36),F(215*c,72)-F(881,96)],[F(17,216)]]

def q(j,c):
 t=2*c-5;P=122*c*c-680*c+933;V=27932*c**4-290404*c**3+1130246*c*c-1952184*c+1262871
 return F(j*j,9*t)-F(P*j,36*t*t)-F(V,144*t**3)

def ceil(z):return -((-z.numerator)//z.denominator)

def coefficients(values,start):
 delta=values[:];ds=[]
 while delta:
  ds.append(delta[0]);delta=[b-a for a,b in zip(delta,delta[1:])]
 basis=[F(1)];out=[F(0)]*len(values)
 for k,d in enumerate(ds):
  for i,v in enumerate(basis):out[i]+=d*v
  basis=[z/(k+1) for z in multiply(basis,[-start-k,1])]
 return out

def audit():
 digest=sha256();total=0
 for j in range(4,25):
  for x in range(3,j):
   y=j-x;start=j+1
   D=coefficients([difference(j,x,m) for m in range(start,start+j+2)],start)
   R=coefficients([(comb(m,x)<<x)*sum(comb(m,l)*comb(m-x,y-l)*3**(y-l) for l in range(y+1)) for m in range(start,start+j+2)],start)
   assert D[-1]==R[-1]==0
   lead=F(2**x*4**y,factorial(x)*factorial(y));assert R[j]==lead
   r=[R[j-i]/lead for i in range(4)];assert r==rcoeff(x,y)
   f=[]
   for i in range(4):f.append(D[j-i]/lead-sum(f[k]*r[i-k] for k in range(i)))
   assert f==formula(x,y)
   digest.update((f'{j},{x},'+','.join(str(f[i]/j**i) for i in range(4))+'\n').encode());total+=1
 return dict(pairs=total,derivative_coefficients=4*total,sha256=digest.hexdigest())

def run():
 # Compose the independently displayed rational limit through rho^3.
 v1,v2,v3=F(1,6),F(1,12),F(5,144)
 assert 6*v2-18*v1*v1==0
 assert 6*v3-36*v1*v2+63*v1**3==0
 assert -v1==-F(1,6)
 assert -v2+2*v1*v1==-F(1,36)
 assert -v3+4*v1*v2+F(25,2)*v1**3==F(17,216)
 # Clearing (y+1)(y+2), the loss-n recipe has total degree at most 2n+2 <= 8.
 for x in range(3,12):
  for y in range(1,10):assert from_recipe(x,y)==formula(x,y)
 print('PASS four rational identities on an unisolvent 9 by 9 grid',flush=True)
 expansions=[]
 for c in [-2,0,3,7,11]:
  S=expected_series(c);assert [ray_series(n,c) for n in range(4)]==S
  A=-S[0][1]/S[1][0]
  B=-(S[0][2]+S[1][1]*A+S[2][0]*A*A)/S[1][0]
  C=-(S[0][3]+S[1][1]*B+S[1][2]*A+2*S[2][0]*A*B+S[2][1]*A*A+S[3][0]*A**3)/S[1][0]
  assert A==9*(2*c-5) and B==F(9*(122*c*c-680*c+933),4)
  assert C==F(27*(3568*c**3-29107*c*c+78924*c-71112),8)
  gamma=B*B/A**3-C/A**2
  assert gamma==q(0,c)
  expansions.append(dict(c=c,A=str(A),B=str(B),C=str(C),gamma=str(gamma)))
 print('PASS exact fixed-c series, third root coefficient and return constant',flush=True)
 phases=[]
 for c in range(3,9):
  t=2*c-5;T=4*t*t//gcd(3,t)
  correction=[ceil(q(3*x-c,c))-q(3*x-c,c) for x in range(T)]
  assert all(0<a<1 for a in correction)
  assert all((q(3*(x+T)-c,c)-q(3*x-c,c)).denominator==1 for x in range(T))
  assert not any(all(correction[i]==correction[(i+d)%T] for i in range(T)) for d in range(1,T) if T%d==0)
  if c==3:
   for n in range(4):assert ceil(q(3*n,c))==n*n+3*n//4
  phases.append(dict(c=c,t=t,period=T,correction=list(map(str,correction))))
 a=audit();assert a['pairs']==231
 print('PASS 231 original-definition audits, 924 coefficients and 904 exact phases',flush=True)
 return dict(polynomial_grid_points=81,polynomial_identities=4,endpoint_audit=a,expansions=expansions,phase_count=sum(r['period'] for r in phases),phases=phases)
if __name__=='__main__':
 if not __debug__:raise RuntimeError('Enable assertions')
 cap();assert sys.argv[1:] in ([],['--write'])
 raw=(json.dumps(run(),indent=2)+'\n').encode();p=ROOT/'data/algebra145.json'
 if sys.argv[1:]:p.write_bytes(raw)
 else:assert p.read_bytes()==raw

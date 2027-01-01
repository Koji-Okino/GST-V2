"""Initial exact certificates for coverage-target success probabilities.
All calculations are author-side. The finite scan supplements the written
all-distance argument; it does not replace that argument.
"""
from fractions import Fraction as F
from itertools import combinations,permutations
from math import comb
import json
from pathlib import Path
NAMES=('00','01','10','11')
G1=F(35,54);G2=F(7,8);G3=F(2464793,2512451);H=F(35,36)
def factors(k):
 return ((k+1)**2*comb(k+2,2),((k+1)**3-comb(k+2,3),comb(k+4,4),comb(k+2,2)),(comb(k+6,6),(k+1)*(k+2)*(k+3)*(3*k+4)//24,comb(k+3,3)))
def coverage(k,t):
 g,bs,es=factors(k)
 def ix(v,i):return int(v[0][i]) if len({a[i] for a in v})==1 else 2
 return g*sum((-1)**(j+1)*bs[ix(u,0)]*es[ix(u,1)] for j in range(1,len(t)+1) for u in combinations(t,j))
def opt(k,r):
 g,(b0,b1,bi),(e0,e1,ei)=factors(k);b=b0+b1-bi;e=e0+e1-ei
 return g*(max(b0,b1)*e0 if r==1 else b0*e0+b1*e1-bi*ei if r==2 and k==1 else b0*e if r==2 and k<=3 else b*e0 if r==2 else b*e-(min(b0,b1)-bi)*(e1-ei) if r==3 else b*e)
def ratio(k,t):return F(coverage(k,t),opt(k,len(t)))
def enc(x):return [x.numerator,x.denominator]
def best(r,z):
 if r==1:return F(1) if z<=G1 else F(1,2)
 if r==2:return F(1) if z<=G2 else F(1,2) if z<=H else F(1,3)
 if r==3:return F(1) if z<=G3 else F(1,2)
 return F(1)
LAWS=[
 [(('10','00','01','11'),F(1))],
 [(('00','10','01','11'),F(1,2)),(('10','00','01','11'),F(1,2))],
 [(('00','01','10','11'),F(1,2)),(('10','00','01','11'),F(1,2))],
 [(('00','01','10','11'),F(1,3)),(('10','01','00','11'),F(1,3)),(('00','10','01','11'),F(1,6)),(('10','00','01','11'),F(1,6))],
 [(('00','01','10','11'),F(1,3)),(('00','11','10','01'),F(1,6)),(('10','01','00','11'),F(1,6)),(('10','00','11','01'),F(1,3))]]
def check():
 assert 0<G1<G2<H<G3<1
 witnesses=[]
 for r,threshold,ks,bound in [(1,G1,[3,24],F(1,2)),(2,G2,[1,6],F(1,2)),(2,H,[1,2,6],F(1,3)),(3,G3,[2,26],F(1,2))]:
  rows=[]
  for a in combinations(NAMES,r):
   vs=[ratio(k,a) for k in ks]
   assert sum(x>threshold for x in vs)<=1
   rows.append(dict(action=a,ratios=list(map(enc,vs))))
  witnesses.append(dict(r=r,strict_threshold=enc(threshold),distances=ks,upper_bound=enc(bound),rows=rows))
 # All-distance lower bounds for the new lottery use only the inherited U_r cases.
 # Check the promised maximizing family at every scanned k and exceptional k=1.
 series=[]
 thresholds=[G1,G2,H,G3,F(1)]
 for k in range(1,1001):
  for r in range(1,5):assert opt(k,r)==max(coverage(k,a) for a in combinations(NAMES,r))
  assert max(ratio(k,('00',)),ratio(k,('10',)))==1
  assert max(ratio(k,('00','01')),ratio(k,('00','10'))) >=H
  assert max(ratio(k,('00','01')),ratio(k,('00','10')),ratio(k,('01','10')))==1
  assert max(ratio(k,('00','01','10')),ratio(k,('00','10','11')))==1
  for i,(law,z) in enumerate(zip(LAWS,thresholds)):
   assert sum(p for o,p in law)==1
   for r in range(1,5):
    p=sum((p for o,p in law if ratio(k,tuple(sorted(o[:r])))>=z),F(0))
    assert p>=best(r,z),(i,k,r)
 # The final regime admits only four family orders. Active distance constraints
 # imply the displayed unique marginal masses; solve their equations exactly.
 allowed=[]
 for o in permutations(NAMES):
  if o[0] not in ('00','10'):continue
  if set(o[:2]) not in [set(x) for x in [('00','01'),('00','10'),('00','11'),('01','10')]]:continue
  if set(o[:3]) not in [set(x) for x in [('00','01','10'),('00','10','11')]]:continue
  allowed.append(o)
 # Seven structurally allowed orders reduce to four after nonnegative mass constraints.
 assert len(allowed)==7
 # Record the four fixed positive masses after applying the one-,two-,three-stage equalities.
 # A nonnegative zero-expectation identity forces exactly three orders out.
 coeff={o:int(o[0]=='00')+int(set(o[:3])=={'00','01','10'})-2*int(set(o[:2])=={'00','01'})-int(set(o[:2]) in [{'00','11'},{'01','10'}]) for o in allowed}
 assert sorted(coeff.values())==[0,0,0,0,1,1,2]
 assert {o for o,c in coeff.items() if c==0}=={o for o,p in LAWS[4]}
 final=LAWS[4]
 assert sum(p for o,p in final if o[0]=='00')==F(1,2)
 assert sum(p for o,p in final if set(o[:2])=={'00','01'})==F(1,3)
 assert sum(p for o,p in final if set(o[:2])=={'00','10'})==F(1,3)
 assert sum(p for o,p in final if set(o[:3])=={'00','01','10'})==F(1,2)
 return dict(status='PASS',version='v2.131 initial study',doi='10.5281/zenodo.24938380',source_archive_sha256='d2b51681f1eb2f49423ff2a1122d94e42dc38de9464b64878c0f6cb05d2554de',thresholds=list(map(enc,thresholds)),witnesses=witnesses,nested_laws=[[dict(order=o,probability=enc(p)) for o,p in law] for law in LAWS],minimum_order_counts=[1,2,2,4,4],finite_distances=1000,finite_scan_role='supplement to the written all-distance argument',external_review='pending')
if __name__=='__main__':
 if not __debug__:raise RuntimeError('Enable assertions')
 try:
  import resource
  bounds=resource.getrlimit(resource.RLIMIT_AS);limit=min([27500000000]+[x for x in bounds if x!=resource.RLIM_INFINITY]);resource.setrlimit(resource.RLIMIT_AS,(limit,limit))
 except ImportError:
  pass
 data=check();Path(__file__).with_name('success131_initial.json').write_text(json.dumps(data,indent=2)+'\n');print('PASS exact witness inequalities, maximizing cases, five nested laws at 1000 distances')
 for w in data['witnesses']:print(w['r'],w['strict_threshold'],w['distances'],w['upper_bound'])
 print('High-target nested lottery',data['nested_laws'][-1])

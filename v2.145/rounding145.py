"""Exact reduced-polynomial certificates for the eventual rounding theorem.

The complete n=9..512 range is selected in advance. Larger c=3 cases and
fixed x grids for c=4..8 are reported including every mismatch to the
asymptotic rounding formula. Finite checks do not prove an infinite onset.
"""
from budget import ROOT,cap
from fractions import Fraction as F
from hashlib import sha256
import json,sys
sys.path.insert(0,str(ROOT/'inherited'))
from critical144 import certify

def prediction(j,c):
 t=2*c-5
 p2=122*c*c-680*c+933
 p4=27932*c**4-290404*c**3+1130246*c*c-1952184*c+1262871
 return F(j*j,9*t)-F(p2*j,36*t*t)-F(p4,144*t**3)

def ceil(a):return -((-a.numerator)//a.denominator)

def row(c,x):
 r=certify(3*x-c,x);q=prediction(r['j'],c)
 assert q.denominator%2==0
 r.update(Q_numerator=q.numerator,Q_denominator=q.denominator,predicted_return=ceil(q),return_error=r['changes'][1]-ceil(q))
 return r

def run():
 rows=[]
 for n in range(9,513):
  r=row(3,n+1);assert r['predicted_return']==n*n+3*n//4
  r['n']=n;rows.append(r)
  if n%64==0:print('c3 through n',n,flush=True)
 extra=[row(3,n+1) for n in [513,514,515,516,1000,1024,2000]]
 rays=[row(c,x) for c in range(4,9) for x in [301,501,701,1001]]
 bad=[r['n'] for r in rows if r['return_error']]
 assert bad==[9,10,13,17,21,25,29,33,37,41]
 assert all(r['return_error']==(1 if r['n'] in bad else 0) for r in rows)
 assert all(r['return_error']==0 for r in extra)
 out=dict(c3_n_range=[9,512],pairs=len(rows)+len(extra)+len(rays),rows=rows,extra=extra,rays=rays,c3_formula_failures=bad,c3_last_failure_in_range=41,c3_sufficient_infinite_onset='not established',c3_extra_n=[r['j']//3 for r in extra],ray_mismatches=[[r['c'],r['x'],r['return_error']] for r in rays if r['return_error']])
 print('PASS complete c3 range',len(rows),'extra',len(extra),'rays',len(rays),'failures',bad,flush=True)
 print('ray mismatches',out['ray_mismatches'],flush=True)
 return out
if __name__=='__main__':
 if not __debug__:raise RuntimeError('Enable assertions')
 cap();assert sys.argv[1:] in ([],['--write'])
 raw=(json.dumps(run(),indent=2)+'\n').encode();p=ROOT/'data/rounding145.json'
 if sys.argv[1:]:p.write_bytes(raw)
 else:assert p.read_bytes()==raw

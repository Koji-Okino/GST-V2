"""Read-only cross-file and receipt audit; large calculations are not rerun."""
from budget import ROOT,cap
from hashlib import sha256
from fractions import Fraction as F
from math import comb
import json

def js(name):return json.loads((ROOT/name).read_text(encoding='utf8'))
def sha(name):return sha256((ROOT/name).read_bytes()).hexdigest()
def main():
 cap();src=js('SOURCE146.json')
 for r in src['files']:assert sha(r['path'])==r['sha256'],r['path']
 stages='algebra146 tail146 recheck146 boundary146 ray96 pool227 weights227 rotation146 expanded227 decode227'.split();count=0
 for s in stages:
  r=js('checks/'+s+'.json');assert r['exit_code']==0 and 0<r['max_child_rss_so_far_bytes']<=27500000000
  assert r['stdout_sha256']==sha('checks/'+s+'.log')
  for n,h in r['inputs'].items():assert sha(n)==h,n;count+=1
 print('PASS source provenance, 10 generation receipts and',count,'selected input hashes')
 a=js('data/algebra146.json');assert a['identity_grid_points']==121 and a['identities']==5
 assert a['endpoint_audit']['pairs']==231 and a['endpoint_audit']['coefficients']==1155
 assert a['shifted_P6']==[381186,1684524,3082669,2992548,1626378,469432,56244]
 assert a['limit_coefficients']==['0','-1/6','-1/36','17/216','79/576']
 base=js('data/baseline145.json');old=base['rows']+base['extra']+base['rays']
 t=js('data/tail146.json');rows=t['rows'];assert t['pairs']==len(rows)==len(old)==531
 assert [r['n'] for r in rows[:504]]==list(range(9,513))
 assert [r['n'] for r in rows[504:511]]==[513,514,515,516,1000,1024,2000]
 assert [(r['c'],r['x']) for r in rows[511:]]==[(c,x) for c in range(4,9) for x in [301,501,701,1001]]
 assert t['c3_corrected_failures']==[r['n'] for r in rows[:511] if r['new_error']]==[10,41]
 assert [r['n'] for r in rows[:511] if r['old_error']]==[9,10,13,17,21,25,29,33,37,41]
 assert len(t['ray_corrected_failures'])==12 and [min(z[2] for z in t['ray_corrected_failures']),max(z[2] for z in t['ray_corrected_failures'])]==[-14,-1]
 assert t['sufficient_infinite_onset']=='not established' and t['rational_sign_evaluations']==1062
 intervals=[]
 for r,b in zip(rows,old):
  for k in ['j','x','y','c','degree','tail_numerator','power_variations','changes','integer_ties','power_coefficients_sha256']:assert r[k]==b[k],(r['j'],k)
  assert r['c']==3*r['x']-r['j'] and r['power_variations']==2 and r['integer_ties']==0
  assert r['changes'][1]-r['new_prediction']==r['new_error']
  assert r['sign_at_Q']==(-1 if r['c']==3 else 1)
  if 'root_interval' in r:
   z=r['root_interval'];lo=F(z['mu_lower']);hi=F(z['mu_upper']);q=F(r['Q'])
   assert r['changes'][1]-1<=lo<=hi<=r['changes'][1]
   assert F(z['scaled_error_lower'])==r['j']*(lo-q) and F(z['scaled_error_upper'])==r['j']*(hi-q)
   assert r['j']*(hi-lo)<=F(1,1048576)
   assert z['endpoint_signs']==([-1,1] if lo<hi else [0,0])
   intervals.append((r['c'],r['j']))
 assert len(intervals)==t['root_enclosures']==29
 assert t['rational_reduced_values_sha256']=='55fd9ebc5989ed67816155023fd8ae3a579c0ebd96f30057680d5619baba4492'
 b=js('data/recheck146.json');assert b['pairs']==531 and b['evaluations']==2182 and b['all_signs_match']
 assert b['values_sha256']=='00f97bebb1c5fbf383f3baa35c28d0c0caaa3eeac9f8041736589edd760a8d3c'
 assert b['exact_scale_identity_points']==462 and b['exact_scale_identity_sha256']=='fd0cb1687e199bac2a1c0fa109d8f926aa5f0b3aaf06f9e4596901e8043ee2d0'
 print('PASS 5 identities, 531 certificates, 29 root intervals, 2182 values and 462 scale identities')
 s=js('data/spans96.json');assert s['total']==sum(d['spans'] for d in s['rows'])==24311 and s['mismatches']==0
 assert all(d['direct_sha256']==d['moments_sha256'] for d in s['rows'])
 assert [(d['arms'],d['candidate_rank']) for d in js('data/rank96.json')]==[(n,97 if n<3477 else 96) for n in range(3471,3484,2)]
 q=js('data/ray96.json');assert q==js('checks/ray96.log') and (q['q'],q['base'],q['degreeBound'])==(95,1738,202)
 grid=[d for g in q['quadrants'] for d in g['signs']]
 assert all(d['pos']+d['zero']==comb(614,2) and d['neg']==0 for d in grid)
 assert [sum(d[k] for d in grid) for k in ['pos','zero','neg']]==[628524,124240,0]
 assert q['small']['translated']==1640 and q['small']['signRows']==4788 and not q['small']['fail']
 print('PASS threshold 3477, 24311 spans and 752764 Newton entries')
 p=js('data/pool227.json');assert p['compressed_sha256']==sha('data/timing227_profiles.tsv')
 assert p['integerEntries']==5777577 and p['summary']['nonzero']==321361603 and p['zero']==7612472
 assert p['summary']['nArcs']==51075 and p['summary']['profiles']==897
 assert js('data/rotation146.json')['start_arc_pairs']==11594025
 e=js('data/expanded227.json');assert e==js('data/decoded227.json')
 assert e['size_bytes']==sum(d[2] for d in e['parts'])==132515080511
 assert e['lines_excluding_header']==51075*6441==328974075
 assert [d[:2] for d in e['parts']]==[[i,min(i+8,226)] for i in range(0,227,9)]
 assert e['sha256']=='cc6ffd8691fe7c35c78d0cee5e484a38ccaeb57301e0551c6b269797d58bdc65'
 print('PASS 227 arms, 897 profiles, whole stream and 26 parts')
 zen=(ROOT/'ZENODO.md').read_text(encoding='utf8');en=(ROOT/'PROOF_en.md').read_text(encoding='utf8');ja=(ROOT/'PROOF_ja.md').read_text(encoding='utf8')
 assert zen.splitlines()[2]=='Generative Structural Theory v2.146 — '+en.splitlines()[2][3:]
 refs=en.split('### References\n\n')[1].strip()
 assert refs==ja.split('## \u53c2\u8003\u6587\u732e\n\n')[1].strip()==zen.split('# References\n\n')[1].split('# Record details')[0].strip()
 for proof in [en,ja]:
  for value in ['10.5281/zenodo.25003469','3,477','628,524','124,240','132,515,080,511','2,182']:assert value in proof,value
 print('PASS title, references, DOI and principal totals')
if __name__=='__main__':
 if not __debug__:raise RuntimeError('Enable assertions')
 main()

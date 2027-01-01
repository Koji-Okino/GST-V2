"""Cross-file and receipt audit; this does not regenerate large computations."""
from budget import ROOT,cap
from hashlib import sha256
from math import comb,gcd
import json

def js(name):return json.loads((ROOT/name).read_text())
def sha(name):return sha256((ROOT/name).read_bytes()).hexdigest()
def main():
 cap();src=js('SOURCE145.json')
 for r in src['files']:assert sha(r['path'])==r['sha256'],r['path']
 stages='algebra145 rounding145 recheck145 boundary145 ray95 pool225 weights225 rotation145 expanded225 decode225'.split();count=0
 for s in stages:
  r=js('checks/'+s+'.json');assert r['exit_code']==0 and 0<r['max_child_rss_so_far_bytes']<=27500000000
  assert r['stdout_sha256']==sha('checks/'+s+'.log')
  for n,h in r['inputs'].items():assert sha(n)==h,n;count+=1
 print('PASS source provenance, 10 generation receipts and',count,'selected input hashes')
 a=js('data/algebra145.json');assert a['polynomial_grid_points']==81 and a['polynomial_identities']==4
 assert a['endpoint_audit']['pairs']==231 and a['endpoint_audit']['derivative_coefficients']==924
 assert a['phase_count']==sum(r['period'] for r in a['phases'])==904
 assert [(r['c'],r['period']) for r in a['phases']]==[(3,4),(4,12),(5,100),(6,196),(7,108),(8,484)]
 r=js('data/rounding145.json');assert r['pairs']==531
 assert [d['n'] for d in r['rows']]==list(range(9,513))
 assert [(d['c'],d['x']) for d in r['rays']]==[(c,x) for c in range(4,9) for x in [301,501,701,1001]]
 assert r['c3_formula_failures']==[9,10,13,17,21,25,29,33,37,41]
 assert r['c3_last_failure_in_range']==41 and r['c3_sufficient_infinite_onset']=='not established'
 assert all(d['return_error']==0 for d in r['extra'])
 assert len(r['ray_mismatches'])==20
 for d in r['rows']+r['extra']+r['rays']:
  assert d['c']==3*d['x']-d['j'] and d['power_variations']==2 and d['integer_ties']==0
  assert d['j']+1<d['changes'][0]<3*d['j']<d['changes'][1]
  assert d['changes'][1]-d['predicted_return']==d['return_error']
  assert d['Q_denominator']%2==0
 b=js('data/recheck145.json');assert b['pairs']==531 and b['evaluations']==3233 and b['all_signs_match']
 assert b['values_sha256']=='7ebd665be0beb5429a77faefa04b2621c890f542bf2adc563a9b6f65944a6807'
 print('PASS algebra, 904 phases, 531 finite certificates and 3233 original-definition values')
 s=js('data/spans95.json');assert s['total']==sum(d['spans'] for d in s['rows'])==24059 and s['mismatches']==0
 assert all(d['direct_sha256']==d['moments_sha256'] for d in s['rows'])
 assert [(d['arms'],d['candidate_rank']) for d in js('data/rank95.json')]==[(n,96 if n<3441 else 95) for n in range(3435,3448,2)]
 q=js('data/ray95.json');assert q==js('checks/ray95.log') and (q['q'],q['base'],q['degreeBound'])==(94,1720,200)
 grid=[d for g in q['quadrants'] for d in g['signs']]
 assert all(d['pos']+d['zero']==comb(608,2) and d['neg']==0 for d in grid)
 assert [sum(d[k] for d in grid) for k in ['pos','zero','neg']]==[616302,121810,0]
 assert q['small']['translated']==1623 and q['small']['signRows']==4788 and not q['small']['fail']
 print('PASS threshold 3441, 24059 spans and 738112 Newton entries')
 p=js('data/pool225.json');assert p['compressed_sha256']==sha('data/timing225_profiles.tsv')
 assert p['integerEntries']==5625592 and p['summary']['nonzero']==310095967 and p['zero']==7411433
 assert js('data/rotation145.json')['start_arc_pairs']==11289375
 e=js('data/expanded225.json');assert e==js('data/decoded225.json')
 assert e['size_bytes']==sum(d[2] for d in e['parts'])==126531826450
 assert e['lines_excluding_header']==50175*6328==317507400
 assert [d[:2] for d in e['parts']]==[[i,min(i+8,224)] for i in range(0,225,9)]
 assert e['sha256']=='cbbb3cd6d8c4b99e08966fde7928a272e4177161e2c1e177e5a572cb1f6ab28c'
 print('PASS 225 arms, 889 profiles, whole stream and 25 parts')
 zen=(ROOT/'ZENODO.md').read_text();en=(ROOT/'PROOF_en.md').read_text();ja=(ROOT/'PROOF_ja.md').read_text()
 assert zen.splitlines()[2]=='Generative Structural Theory v2.145 — '+en.splitlines()[2][3:]
 refs=en.split('### References\n\n')[1].strip()
 assert refs==ja.split('## \u53c2\u8003\u6587\u732e\n\n')[1].strip()==zen.split('# References\n\n')[1].split('# Record details')[0].strip()
 for proof in [en,ja]:
  for value in ['10.5281/zenodo.25003449','3,441','616,302','121,810','126,531,826,450','3,233']:assert value in proof,value
 print('PASS title, references, DOI and principal totals')
if __name__=='__main__':
 if not __debug__:raise RuntimeError('Enable assertions')
 main()

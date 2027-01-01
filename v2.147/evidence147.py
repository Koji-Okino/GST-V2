"""Read-only consistency checks for the generated evidence."""
from budget import ROOT,cap
from hashlib import sha256
from fractions import Fraction as F
from math import comb,ceil
import json
def js(name):return json.loads((ROOT/name).read_bytes())
def sha(name):return sha256((ROOT/name).read_bytes()).hexdigest()
def main():
 cap();src=js('SOURCE147.json')
 for r in src['files']:assert sha(r['path'])==r['sha256'],r['path']
 stages='proof147 first147 grid147 finite147 cross147 boundary147 ray97 pool229 weights229 rotation147 expanded229 decode229'.split()
 count=0
 for s in stages:
    r=js('checks/'+s+'.json')
    assert r['exit_code']==0 and 0<r['max_child_rss_so_far_bytes']<=27500000000
    assert r['stdout_sha256']==sha('checks/'+s+'.log')
    for n,h in r['inputs'].items():assert sha(n)==h,n;count+=1
 print('PASS provenance, 12 receipts and',count,'selected input hashes')
 f=js('data/first147.json');a=js('data/proof147.json')
 assert min(F(r[2]) for r in f['boxes'])>3 and len(f['boxes'])==16
 assert [p['nonzero'] for p in f['tables'].values()]==[168,195,132,160,77]
 assert [p['nonzero'] for p in a['tables'].values()]==[72,14,15,79,85,79,85]
 for name,p in (a['tables']|f['tables']).items():
    deg=p['degrees'][1]
    assert any(i==0 and j==deg for i,j,k in p['coefficients'])
    assert all(F(k)*p['sign']>0 for i,j,k in p['coefficients'])
 assert js('data/grid147.json')['grid_checks']==3480
 t=js('data/finite147.json');b=t['rows']
 assert [max(v)+1 for v in t['ceiling_failures_from_n4']]==[42,42,8,5,5]
 assert [r['n'] for r in b]==list(range(2,46))
 assert [int(F(r['scaled'][0])) for r in b[2:15]]==[105,95,79,69,62,58,55,52,50,49,47,46,45]
 assert all(int(F(r['scaled'][0]))==int(F(r['scaled'][1])) for r in b[2:15])
 for n,c in [(41,1711005529),(42,1794753749),(45,2057998927)]:
    lo,hi=map(F,b[n-2]['root']);assert c<10**6*lo<=10**6*hi<c+1
 z=js('data/cross147.json')
 assert (z['cases'],z['prior'],z['evaluations_per_implementation'])==(518,511,2044)
 assert all([r['n'],r['k']]==p[:2] for r,p in zip(b,z['rows']))
 assert [r[:2] for r in z['rows'][7:]]==[[r['n'],r['changes'][1]] for r in js('data/tail146.json')['rows'] if r['c']==3]
 print('PASS polynomial tables, 16 boxes, 3480 checks, 44 enclosures and 511 previous blocks')
 s=js('data/spans97.json');assert s['total']==sum(d['spans'] for d in s['rows'])==24563 and s['mismatches']==0
 assert all(d['direct_sha256']==d['moments_sha256'] for d in s['rows'])
 assert [(d['arms'],d['candidate_rank']) for d in js('data/rank97.json')]==[(n,98 if n<3513 else 97) for n in range(3507,3520,2)]
 q=js('data/ray97.json');assert q==js('checks/ray97.log') and (q['q'],q['base'],q['degreeBound'])==(96,1756,204)
 grid=[d for g in q['quadrants'] for d in g['signs']]
 assert all(d['pos']+d['zero']==comb(620,2) and d['neg']==0 for d in grid)
 assert [sum(d[k] for d in grid) for k in ['pos','zero','neg']]==[640866,126694,0]
 assert q['small']['translated']==1657 and q['small']['signRows']==4788 and not q['small']['fail']
 print('PASS threshold 3513, 24563 spans and 767560 Newton entries')
 p=js('data/pool229.json');assert p['compressed_sha256']==sha('data/timing229_profiles.tsv')
 assert p['integerEntries']==5932275 and p['summary']['nonzero']==332931451 and p['zero']==7817114
 assert p['summary']['nArcs']==51983 and p['summary']['profiles']==905
 assert js('data/rotation147.json')['start_arc_pairs']==11904107
 e=js('data/expanded229.json');assert e==js('data/decoded229.json')
 assert e['size_bytes']==sum(d[2] for d in e['parts'])==138694884802
 assert e['lines_excluding_header']==51983*6555==340748565
 assert [d[:2] for d in e['parts']]==[[i,min(i+8,228)] for i in range(0,229,9)]
 assert e['sha256']=='b24d27ef73002343416c761273360ec844565c9580066e06a4cc45fc323fc16a'
 print('PASS 229 arms, 905 profiles, whole stream and 26 parts')
 zen=(ROOT/'ZENODO.md').read_text(encoding='utf8');en=(ROOT/'PROOF_en.md').read_text(encoding='utf8');ja=(ROOT/'PROOF_ja.md').read_text(encoding='utf8')
 assert zen.splitlines()[2]=='Generative Structural Theory v2.147 — '+en.splitlines()[2][3:]
 refs=en.split('### References\n\n')[1].strip()
 assert refs==ja.split('## \u53c2\u8003\u6587\u732e\n\n')[1].strip()==zen.split('# References\n\n')[1].split('# Record details')[0].strip()
 for proof in [en,ja]:
    for value in ['10.5281/zenodo.25003548','3,513','640,866','126,694','138,694,884,802','2,044']:assert value in proof,value
 print('PASS title, references, DOI and principal totals')
if __name__=='__main__':
 if not __debug__:raise RuntimeError('Enable assertions')
 main()

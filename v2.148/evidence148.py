"""Audit the source map, receipts, summaries, metadata and PDF integrity."""
from budget import ROOT,cap
from hashlib import sha256,md5
from fractions import Fraction as F
from math import comb
import json
def data(f):return (ROOT/f).read_bytes()
def obj(f):return json.loads(data(f))
def digest(f):return sha256(data(f)).hexdigest()
def check():
    cap()
    src=obj('SOURCE148.json')
    assert src['source_sha256']=='ff62c684609d85930f08dd09cef9ea07da9f29a373f6c964b34ce704ad20d0c3'
    for r in src['files']:
        assert digest(r['path'])==r['sha256']
        assert (r['sha256']==r['source_sha256'])==(r['status']=='identical')
    steps='height148 tail148 strip148 audit148 gcd148 boundary148 ray98 pool231 weights231 rotation148 expanded231 decode231'.split()
    for name in steps:
        r=obj('checks/'+name+'.json')
        assert r['exit_code']==0 and 0<r['max_child_rss_so_far_bytes']<=27500000000
        assert r['stdout_sha256']==digest('checks/'+name+'.log')
        assert len(r['inputs'])==7
        for f,d in r['inputs'].items():assert digest(f)==d
    inputs=data('checks/quick_inputs.txt').decode().splitlines()
    assert len(inputs)==61
    for row in inputs:
        h,f=row.split('  ',1)
        assert h==digest(f)
    q=data('checks/quick148.log').decode()
    assert 'PASS quick (large reruns omitted)' in q and 'FAIL' not in q
    for name in steps:
        if name not in ('ray98','expanded231','decode231'):
            assert 'stdout_sha256 '+digest('checks/'+name+'.log') in q
    print('PASS source mappings',len(src['files']),'receipts',len(steps),'quick inputs',len(inputs))
    t=obj('data/tail148.json')
    assert t['range_inclusive']==[720,1500] and t['cases']==781
    assert (t['even'],t['odd'],t['failures'])==(391,390,0)
    assert len(t['checks'])==9 and set(t['checks'].values())=={781}
    assert [r[:5] for r in t['rows']]==[[n,n%2,33*n//10,(n+1)//2,n//2] for n in range(720,1501)]
    assert sha256(b''.join(bytes.fromhex(r[5]) for r in t['rows'])).hexdigest()==t['sha256']
    assert t['sha256'] in data('checks/tail148.log').decode()
    print('PASS Section 6 tail record: 781 cases, nine checks per case, 391 even and 390 odd')
    g=obj('data/gcd148.json')
    assert g['totals']==[320000,7966133,5270080,403005]
    s=obj('data/strip148.json')['rows']
    assert [r[:3] for r in s]==[[n,y,m] for n in range(2,21) for m in range(1,43*n//10+1)
                                  for y in range(1,m-n-1) if 2*y>=3*n]
    assert len(s)==4222 and sum(r[3]>0 for r in s)==2042 and all(r[3] for r in s)
    h=obj('data/height148.json')
    assert h['pairs']==sum(33*n//10-n-(n+1)//2-1 for n in range(21,720))==464345
    assert [r[0] for r in h['rows']]==list(range(21,720))
    assert min((F(r[-1]),r[0],r[3]) for r in h['rows'])==(F(117699060128104808379,70461371981127221248),22,71)
    assert obj('data/audit148.json')==dict(column_pairs=464345,minima=699,previous=531,in_strip=519)
    assert min(F(r[2]) for r in obj('data/first147.json')['boxes'])>3
    assert [max(v)+1 for v in obj('data/finite147.json')['ceiling_failures_from_n4']]==[42,42,8,5,5]
    print('PASS prime powers, 4222 exact cases, 464345 height tests and 531 jumps')
    s=obj('data/spans98.json')
    assert s['total']==sum(r['spans'] for r in s['rows'])==24815 and s['mismatches']==0
    assert all(r['direct_sha256']==r['moments_sha256'] for r in s['rows'])
    assert [(r['arms'],r['candidate_rank']) for r in obj('data/rank98.json')]==[(n,99 if n<3549 else 98) for n in range(3543,3556,2)]
    q=obj('data/ray98.json')
    assert q==obj('checks/ray98.log') and (q['q'],q['base'],q['degreeBound'],q['adjacentPairs'])==(97,1774,206,97)
    grid=[r for t in q['quadrants'] for r in t['signs']]
    assert len(grid)==4 and all(r['pos']+r['zero']==comb(626,2) and r['neg']==0 for r in grid)
    assert [sum(r[k] for r in grid) for k in ('pos','zero','neg')]==[653328,129172,0]
    assert [r['edgeMin'] for r in grid[:2]]==[97,98]
    assert q['small']['translated']==1674 and q['small']['signRows']==4788 and not q['small']['fail']
    print('PASS K(98)=3549, 24815 spans and 782500 Newton entries')
    a=obj('data/pool231.json')
    assert a['compressed_sha256']==digest('data/timing231_profiles.tsv')
    assert a['integerEntries']==6089710 and a['zero']==8025391 and a['summary']['nonzero']==344810939
    assert a['summary']['nArcs']==52899 and a['summary']['profiles']==913
    assert obj('data/rotation148.json')['start_arc_pairs']==12219669
    e=obj('data/expanded231.json')
    assert e==obj('data/decoded231.json') and e['size_bytes']==sum(d[2] for d in e['parts'])==145276923604
    assert e['lines_excluding_header']==52899*6670==352836330
    assert [d[:2] for d in e['parts']]==[[i,min(i+8,230)] for i in range(0,231,9)]
    assert e['sha256']=='ad809dec3cd7e7b8f13ca4dad70dd631a1f3194229242a4d475c50f7ddf08fa1'
    print('PASS 231 arms, 913 profiles, whole stream and 26 parts')
    en,ja,zen=(data(k).decode() for k in ('PROOF_en.md','PROOF_ja.md','ZENODO.md'))
    refs=en.split('### References\n\n')[1].strip()
    assert refs==ja.split('## \u53c2\u8003\u6587\u732e\n\n')[1].strip()==zen.split('# References\n\n')[1].split('# Record details')[0].strip()
    for t in [en,ja]:
        for key in ['10.5281/zenodo.25003589','3,549','653,328','129,172','145,276,923,604','464,345','4,222','7,966,133','117699060128104808379','70461371981127221248']:
            assert key in t,key
    f='GST_v2.148_EN.pdf'
    a=obj('checks/layout148.json');z=obj('checks/pdf_delivery148.json')
    assert a['title']==zen.splitlines()[2]=='Generative Structural Theory v2.148 — '+en.splitlines()[2][3:]
    assert a['pages']==len(a['render'])==13 and digest(f)==a['sha256']==z['delivery_sha256']
    assert md5(data(f)).hexdigest()==a['md5'] and len(data(f))==a['pdf_bytes']==z['delivery']
    print('PASS PDF delivery, titles, DOI, references, principal totals')
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    check()

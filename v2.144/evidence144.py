"""Check saved receipts and cross-file invariants; does not repeat large jobs."""
from budget import ROOT,cap
from hashlib import sha256
from math import comb
import json

def read(n):return (ROOT/n).read_bytes()
def js(n):return json.loads(read(n))
def data(n):return js('data/'+n+'.json')
def sha(n):return sha256(read(n)).hexdigest()

def main():
    cap();src=js('SOURCE144.json')
    for r in src['files']:assert sha(r['path'])==r['sha256'],r['path']
    stages='analytic144 critical144 recheck144 boundary144 ray94 pool223 weights223 rotation144 expanded223 decode223'.split()
    n=0
    for k in stages:
        rec=js('checks/'+k+'.json')
        assert rec['exit_code']==0 and 0<rec['max_child_rss_so_far_bytes']<=27500000000
        assert rec['stdout_sha256']==sha('checks/'+k+'.log')
        for path,digest in rec['inputs'].items():assert sha(path)==digest,path;n+=1
    print('PASS source list',len(src['files']),'files, 10 receipts,',n,'selected input hashes')
    a=data('critical144');rows=a['rows'];rays=a['rays']
    assert [(r['j'],r['x']) for r in rows]==[(j,x) for j in range(1,1025) for x in range((334*j+999)//1000,337*j//1000+1)]
    assert len(rows)==a['pairs']==1575
    assert [sum(len(r['changes'])==i for r in rows) for i in (1,2)]==[410,1165]
    assert [(r['c'],r['x']) for r in rays]==[(c,x) for c in [1,2,3,4,5,8] for x in [301,501,701,1001]]
    for r in rows+rays:
        j,x,y=r['j'],r['x'],r['y'];d=4*x*(x-1)-(y+1)*(y+2)
        assert x+y==j and r['c']==3*x-j and r['tail_numerator']==d and d!=0
        assert r['degree']==y+3 and r['integer_ties']==0
        assert len(r['changes'])==r['power_variations']==(2 if d>0 else 1)
        assert j+1<r['changes'][0]<=3*j
        if d>0:assert r['changes'][1]>3*j
    double=[r for r in rows if len(r['changes'])==2]
    single=[r for r in rows if len(r['changes'])==1]
    assert [double[0]['j'],double[0]['x'],*double[0]['changes']]==a['first_double']==[273,92,383,8349]
    assert [single[-1]['j'],single[-1]['x'],*single[-1]['changes']]==a['last_single']==[1000,334,1377]
    assert list(max((r['changes'][1]-r['changes'][0],r['j'],r['x'],*r['changes']) for r in double))==a['longest_window_interval']==[115103,1023,342,1433,116536]
    pairs={(r['j'],r['x']) for r in rows+rays};b=data('recheck144')
    assert len(pairs)==b['pairs']==1594 and b['evaluations']==8730 and b['all_signs_match']
    assert b['values_sha256']=='1909c5d2ad58f649be97faeb2e5b4f37fb3191c9f18a93de0e299833a91841b8'
    assert next(r['changes'] for r in rays if r['j']==3000)==[4201,1000750]
    t=data('analytic144')
    assert t['first_positive_tail']==[273,92] and t['last_negative_tail']==[1000,334]
    assert t['all_positive_tails_from']==1001 and t['onset_of_all_double_reversals']=='not established'
    assert t['endpoint_audit']['pairs']==231
    print('PASS 1575 window pairs, 24 ray cases, 1594 distinct pairs, 8730 evaluations')
    s=data('spans94');assert s['total']==sum(r['spans'] for r in s['rows'])==23793
    assert s['mismatches']==0 and all(r['direct_sha256']==r['moments_sha256'] for r in s['rows'])
    assert [(r['arms'],r['candidate_rank']) for r in data('rank94')]==[(i,95 if i<3403 else 94) for i in range(3397,3410,2)]
    q=data('ray94');assert q==js('checks/ray94.log')
    assert (q['q'],q['base'],q['degreeBound'],q['adjacentPairs'])==(93,1701,198,93)
    grid=[r for g in q['quadrants'] for r in g['signs']]
    assert [sum(r[k] for r in grid) for k in ['pos','zero','neg']]==[604200,119404,0]
    assert all(r['pos']+r['zero']==comb(602,2) for r in grid)
    assert q['small']['translated']==1606 and q['small']['posBase']==[2394]*2 and not q['small']['fail']
    print('PASS 23793 spans, threshold 3403, four grids, 723604 entries')
    p=data('pool223');assert p['compressed_sha256']==sha('data/timing223_profiles.tsv')
    assert p['integerEntries']==5476296 and p['summary']['nonzero']==299129163 and p['zero']==7213965
    assert data('rotation144')['start_arc_pairs']==10990109
    s=data('decoded223');assert s==data('expanded223') and s['lines_excluding_header']==49283*6216
    assert sum(r[2] for r in s['parts'])==s['size_bytes']==120653379891
    assert [r[:2] for r in s['parts']]==[[i,min(i+8,222)] for i in range(0,223,9)]
    assert s['sha256']=='683961130f2591af5d2d6f7a32d3ba255b37c302660c7e82606953e80ac165cc'
    print('PASS 223 arms, 881 profiles, whole stream and 25 parts')
    zen=read('ZENODO.md').decode()
    for lang in ['en','ja']:
        proof=read('PROOF_'+lang+'.md').decode()
        for text in ['10.5281/zenodo.25003361','1,575','1,165','1,000,750','604,200','119,404','120,653,379,891']:
            assert text in proof,text
        assert proof.split('1. Okino, K. (2026).')[-1].strip()==zen.split('1. Okino, K. (2026).')[-1].split('# Record details')[0].strip()
    assert zen.splitlines()[2]=='Generative Structural Theory v2.144 — '+read('PROOF_en.md').decode().splitlines()[2][3:]
    print('PASS key totals, references and title')

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions; do not use -O')
    main()

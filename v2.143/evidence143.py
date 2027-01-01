"""Check saved computation records and cross-file invariants, without rerunning the large jobs."""
from budget import cap,ROOT
import json,hashlib,sys,re
from math import comb
def read(n):return (ROOT/n).read_bytes()
def js(n):return json.loads(read(n))
def data(n):return js('data/'+n+'.json')
def sha(n):return hashlib.sha256(read(n)).hexdigest()
def main():
    cap()
    src=js('SOURCE143.json')
    for rec in src['files']:assert sha(rec['path'])==rec['sha256']
    stages='limit143 census143 recheck143 boundary143 ray93 pool221 weights221 rotation143 expanded221 decode221'.split()
    quick=read('checks/quick143.log').decode()
    n=0
    for k in stages:
        rec=js('checks/'+k+'.json')
        assert rec['exit_code']==0 and 0<rec['max_child_rss_so_far_bytes']<=27500000000
        assert rec['stdout_sha256']==sha('checks/'+k+'.log')
        for path,digest in rec['inputs'].items():assert sha(path)==digest;n+=1
        if k in ['limit143','boundary143','pool221','weights221','rotation143']:assert rec['stdout_sha256'] in quick
    parity=b'{"leastPositive":[92,93],"checkedThrough":94}\n'
    assert hashlib.sha256(parity).hexdigest() in quick and 'PASS quick (large reruns omitted)' in quick
    print('PASS source list',len(src['files']),'files, 10 receipts,',n,'input hashes and 6 quick hashes')
    t=data('limit143');r=t['trees'];assert [sum(x[k] for x in r) for k in [1,2]]==[2763,36837] and max(x[3] for x in r)==18
    codes=data('catalog141')['groups'][1]
    for row,(name,d,_) in zip(codes,t['bounds'],strict=True):
        assert row['code']==name and all(0<=i<=3 and 0<=i+k<=2 and c>0 for i,k,c in row['terms'])
        assert sum(c for i,k,c in row['terms'] if i==k==0)>=1
        assert sum((d if i==0 else -2)*c for i,k,c in row['terms'] if i+k==0 and i<=1)>0
    assert [[codes[i]['code'],codes[k]['code']] for i,k in t['refined']]==[['11462','11000'],['11582','11120'],['10420','10000'],['20840','20000']]
    print('PASS 18 codes, 2763 comparisons, 36837 leaves, depth 18')
    A=data('census143');B=data('recheck143')
    assert len(A)==len(B['rows'])==128 and sum(r['forms'] for r in A)==B['forms']==149500
    events=[];gaps=[]
    for j,(a,b) in enumerate(zip(A,B['rows']),1):
        assert b==[j,a['forms'],len(a['events']),a['translated_sha256']] and j==a['j']
        assert a['at_least'][0]==sum(a['reversals'])==comb(a['forms'],2)
        assert a['at_least'][2]==len(a['events']) and a['at_least'][3]==0
        assert a['reversals'][2]==sum(len(e[7])==2 for e in a['events'])
        for e in a['events']:
            assert e[6]==2 and not e[8] and len(e[7]) in (0,2)
            if e[7]:
                f,g=e[7];events.append([g-f,j,e[0],e[1],f,g]);gaps.append(abs(e[2]-e[4]))
    assert max(events)==B['longest']==[207096,117,1855,1857,141,207237] and max(gaps)==7
    assert [sum(v) for v in zip(*(r['at_least'] for r in A))]==[115545318,8967973,1139,0]
    assert [sum(v) for v in zip(*(r['reversals'] for r in A))]==[106577363,8966834,1121,0]
    print('PASS 149500 forms, 115545318 pairs, 1139 candidates, 1121 double reversals, longest interval 207096')
    a=data('spans93');assert sum(r['spans'] for r in a['rows'])==a['total']==23541
    assert all(r['direct_sha256']==r['moments_sha256'] for r in a['rows'])
    assert [(r['arms'],r['candidate_rank']) for r in data('rank93')]==[(i,94 if i<3367 else 93) for i in range(3361,3374,2)]
    q=data('ray93');assert q==js('checks/ray93.log')
    assert (q['q'],q['base'],q['degreeBound'],q['adjacentPairs'])==(92,1683,196,92)
    grid=[r for g in q['quadrants'] for r in g['signs']]
    assert [sum(r[k] for r in grid) for k in ['pos','zero','neg']]==[592218,117022,0]
    assert all(r['pos']+r['zero']==comb(596,2) for r in grid)
    assert q['small']['translated']==1588 and q['small']['posBase']==[2394]*2 and not q['small']['fail']
    print('PASS 23541 spans, threshold 3367, four grids, 709240 entries')
    p=data('pool221');assert p['compressed_sha256']==sha('data/timing221_profiles.tsv')
    assert p['integerEntries']==5329665 and p['summary']['nonzero']==288455859 and p['zero']==7020036
    assert data('rotation143')['start_arc_pairs']==10696179
    s=data('decoded221');assert s==data('expanded221') and s['lines_excluding_header']==48399*6105
    assert sum(r[2] for r in s['parts'])==s['size_bytes']==115156471704
    assert [r[:2] for r in s['parts']]==[[i,min(i+8,220)] for i in range(0,221,9)]
    assert s['sha256']=='8dc907d1060cbc2bd3507535e3c8dfe5525d6878cf6270831096ecf979bea4c6'
    print('PASS 221 arms, 873 profiles, whole stream and 25 parts')
    zen=read('ZENODO.md').decode()
    for lang in ['en','ja']:
        proof=read('PROOF_'+lang+'.md').decode()
        for text in ['10.5281/zenodo.25003345','115,545,318','1,121','36,837','592,218','117,022','115,156,471,704']:
            assert text in proof
        assert proof.split('1. Okino, K. (2026).')[-1].strip()==zen.split('1. Okino, K. (2026).')[-1].split('# Record details')[0].strip()
        for row in B['degree12']:
            assert all(format(x,',') in proof for x in row[1:3])
    assert zen.splitlines()[2].endswith(read('PROOF_en.md').decode().splitlines()[2][3:])
    print('PASS key totals, example, references and title')
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    main()

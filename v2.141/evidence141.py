"""Audit the packaged receipts, tables, examples and stored reports."""
from budget import ROOT,cap,BUDGET
from hashlib import sha256
from math import comb
import sys,json,re
def load(n):return json.loads((ROOT/n).read_bytes())
def sha(n):return sha256((ROOT/n).read_bytes()).hexdigest()
def main():
    cap()
    s=load('SOURCE141.json')
    assert len(s['inherited_files'])==20 and len(s['adapted'])==11
    for a in s['inherited_files']:assert sha(a['destination'])==a['sha256']
    for k,a in s['adapted'].items():assert sha(k)==a['sha256']
    files='catalog141.py separate141.py graph141.py census141.py query141.py boundary141.py pool217.mjs weights217.py rotation141.py ray91.mjs expanded217.mjs decode217.py'.split()
    log=(ROOT/'checks/quick141.log').read_text(encoding='utf8')
    assert 'PASS quick (large reruns omitted) 110.046 seconds' in log and 'FAIL' not in log
    for i,f in enumerate(files):
        n=f.split('.')[0];r=load('checks/'+n+'.json')
        assert r['argv']==(['python','-B','-X','utf8'] if f.endswith('.py') else ['node','--max-old-space-size=4096'])+[f]+([] if n=='ray91' else ['--write'])
        assert 0<r['max_child_rss_so_far_bytes']<BUDGET and r['exit_code']==0 and r['elapsed']>0
        assert r['stdout_sha256']==sha('checks/'+n+'.log')
        assert len(r['inputs'])==9 and f in r['inputs'] and all(sha(k)==h for k,h in r['inputs'].items())
        assert (r['stdout_sha256'] in log)==(i<9)
    print('PASS 20 inherited files, 11 adaptations, 12 receipts, 9 quick rerun hashes')
    c=load('data/catalog141.json')
    assert len(load('data/addresses141.json')['rows'])==4872
    for h,g in enumerate(c['groups']):
        assert len(g)==[15,18,10][h] and sum(len(r['profiles']) for r in g)==[23,25,14][h]
        assert sum(r['multiplicity'] for r in g)==[314,307,279][h]
        for r in g:
            a,b,t,d,e=map(int,r['code'])
            assert a>=1 and t<=5*a and d<=3*a+5*b and e<=2*b
            assert sum(w for w,v in r['profiles'])==r['multiplicity']
            if not b:assert t<=4*a and d<=3*a
    L=load('data/separate141.json')
    assert L['tests']['interior_resultants']==3564
    assert [len(q['possible_resultant_roots']) for q in L['cross']]==[13,7,7,9]+7*[7]
    u=load('data/census141.json')
    assert [t['last'] for t in u['collisions']]==[4,8,13,11,17,17,20,48,26,29,32,35]
    assert len(u['degrees'])==41
    for j,r in enumerate(u['degrees']):
        assert r['total_forms']==([4,21][j] if j<2 else 18*j+7)
        assert r['profile_forms']==([8,33][j] if j<2 else 25*j+12)
        assert bool(r['top_pair'])==bool(j and j%5==0)
    for j,t in enumerate(load('data/polynomials140.json')['layers']):
        assert t['polynomials']==u['degrees'][j]['total_forms']
    assert load('data/graph141.json')['lower_checked']==66525
    v=load('data/examples141.json')['examples']
    assert [a['N'] for a in v]==[211,211,1609,1613]
    assert [a['quotient'] for a in v]==[73930,71940,2061614016000,2061614016000]
    assert all(sum(b*comb(a['block'],k) for k,b in enumerate(a['newton']))==a['quotient'] for a in v)
    print('PASS all table sizes, coefficient bounds, examples, last equalities and old counts')
    z=load('data/ray91.json')
    assert z==load('checks/ray91.log') and (z['q'],z['base'],z['adjacentPairs'],z['degreeBound'])==(90,1647,90,192)
    assert [g['pos'] for g in z['quadrants']]==[[0,600],[1200,-192]]
    signs=[s for g in z['quadrants'] for s in g['signs']]
    assert len(signs)==4 and all(v['pos']+v['zero']==comb(584,2) and v['neg']==0 for v in signs)
    assert [sum(v[k] for v in signs) for k in ['pos','zero','neg']]==[568614,112330,0]
    assert [v['edgeMin'] for v in signs[:2]]==[90,91] and z['small']['translated']==1554
    assert z['small']['posBase']==[2394,2394] and z['small']['signRows']==4788 and not z['small']['neg'] and not z['small']['fail']
    sp=load('data/spans91.json')
    assert sp['total']==sum(v['spans'] for v in sp['rows'])==23037 and all(v['direct_sha256']==v['moments_sha256'] for v in sp['rows'])
    assert [v['candidate_rank'] for v in load('data/rank91.json')]==[92]*3+[91]*4
    r=load('data/expanded217.json')
    assert r==load('data/decoded217.json')
    assert (r['lines_excluding_header'],r['size_bytes'])==(274611330,104577074399)
    assert r['sha256']=='6e4466d2b57ff08988e86b18566038b5a33d5d8654fbf320de95a0c24361334c'
    parts=r['parts'];assert len(parts)==25 and sum(a[2] for a in parts)==r['size_bytes'] and max(a[2] for a in parts)==4407689065
    for i,(a,b,n,h) in enumerate(parts):
        assert (a,b)==(9*i,min(9*i+8,216)) and 0<n<BUDGET and re.fullmatch('[0-9a-f]{64}',h)
    for n in ['expanded217','decode217']:
        t=(ROOT/('checks/'+n+'.log')).read_text()
        assert all(h in t for h in [r['sha256']]+[z[3] for z in parts])
    v=load('data/pool217.json')
    assert v['compressed_sha256']==sha('data/timing217_profiles.tsv') and v['integerEntries']==5044302
    assert (v['summary']['nonzero'],v['zero'])==(267968663,6642667)
    assert load('data/rotation141.json')['start_arc_pairs']==10124135
    print('PASS rank 91, 680944 coefficients, two 217-arm reports, whole and 25 parts')
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    main()

"""Audit stored evidence. No new large calculation is performed here."""
import json, re
from collections import Counter
from fractions import Fraction
from hashlib import sha256
from math import comb
from budget import ROOT, BUDGET, cap

def read(p):
    return (ROOT/p).read_text(encoding='utf8')

def digest(p):
    return sha256((ROOT/p).read_bytes()).hexdigest()

def load(p):
    return json.loads(read(p))

def data(name):
    return load('data/'+name+'.json')

def receipts():
    src=load('SOURCE142.json')
    assert len(src['inherited'])==20 and len(src['adapted'])==12
    assert src['source']['sha256']=='f74a959421d2b0539c75b771834fdfa81ba93005db8eacc8c0f5661df2f5f577'
    for record in src['inherited']+src['adapted']:
        assert digest(record['path'])==record['sha256']
    names='cubic142 direct142 boundary142 pool219 weights219 rotation142 order142 ray92 expanded219 decode219'.split()
    assert {p.stem for p in (ROOT/'checks').glob('*.json')}==set(names)
    hashes=[]
    for a in names:
        item=load('checks/'+a+'.json')
        file=a+('.mjs' if a in ('ray92','pool219','expanded219') else '.py')
        assert item['exit_code']==0 and file in item['argv'] and file in item['inputs']
        assert len(item['inputs'])==9 and 0<item['max_child_rss_so_far_bytes']<=BUDGET==27500000000
        assert all(digest(f)==v for f,v in item['inputs'].items())
        assert digest('checks/'+a+'.log')==item['stdout_sha256']
        hashes.append(item['stdout_sha256'])
    quick=read('checks/quick142.log')
    edge='{"leastPositive":[91,92],"checkedThrough":93}'+'\n'
    assert edge in quick and 'FAIL' not in quick and 'PASS quick (large reruns omitted)' in quick
    assert re.findall(r'stdout_sha256 ([a-f0-9]{64})',quick)==hashes[:6]+[sha256(edge.encode()).hexdigest()]
    print('PASS 20 inherited and 12 adapted members, 10 receipts, 90 input digests, 7 quick hashes')

def order():
    cub=data('cubic142')
    assert cub['origin']==32 and len(cub['small'])==31
    for n,(i,t,a,b) in enumerate(cub['small'],1):
        assert i==n and a<0<b and 3*n<t==(432*n**3+396*n**2+246*n-89)//144-(n==21)
    for name in ['lower','upper']:
        assert len(cub[name])==13 and min(map(Fraction,cub[name]))>0
    assert len(cub['residues'])==24 and min(cub['residues'])==1
    docs=[read('PROOF_'+lang+'.md') for lang in ('ja','en')]
    z=read('ZENODO.md')
    refs=z.split('# References\n\n')[1].split('\n\n# Record details')[0]
    assert all(text.strip().endswith(refs) and '10.5281/zenodo.24975488' in text for text in docs)
    assert len(refs.split('\n\n'))==4 and len(z.split('# Keywords\n\n')[1].split('\n\n# References')[0].splitlines())==8
    assert z.splitlines()[2]=='Generative Structural Theory v2.142 — '+docs[1].splitlines()[2][3:]
    rows=data('order142')
    direct=data('direct142')['summary']
    old=data('census141')['collisions']
    assert len(rows)==len(direct)==64
    for j,(r,check) in enumerate(zip(rows,direct),1):
        f,L,S=r['forms'],r['last_equal'],r['order_start']
        assert r['j']==j and f==(21 if j==1 else 18*j+7)
        assert check==[j,L,check[2],S,f,1] and check[2]<f
        assert len(r['previous_failures'])==len(r['order_witnesses'])==1
        hist=Counter(m for m,i,k in r['ties'])
        assert sorted([m,c] for m,c in hist.items())==r['tied_blocks'] and j<min(hist)<=max(hist)==L<S
        assert all(0<=i<k<f for m,i,k in r['ties'])
        assert sum(r['variations'])==sum(r['reversals'])==comb(f,2)
        assert len(r['two_reversals'])==r['reversals'][2]
        if j<=12:assert r['tied_blocks']==old[j-1]['pairs']
        if j>=9:assert L==3*j-1
        assert all(f'| {j} | {L:,} | {S:,} |' in text for text in docs)
    assert sum(x['forms'] for x in rows)==37884 and sum(len(x['ties']) for x in rows)==652
    assert list(map(sum,zip(*(r['reversals'] for r in rows))))==[13542752,1190861,281]
    assert max((r['order_start'],r['j']) for r in rows)==(1004410,61)
    assert direct[7]==[8,48,150,367,151,1]
    print('PASS cubic records, 64 order thresholds in both proofs, 14733894 pairs, 652 tie instances')

def continuations():
    spans=data('spans92')
    assert spans['total']==sum(x['spans'] for x in spans['rows'])==23289 and spans['mismatches']==0
    assert all(x['direct_sha256']==x['moments_sha256'] for x in spans['rows'])
    ranks=data('rank92')
    assert [r['arms'] for r in ranks]==list(range(3325,3338,2))
    assert [r['candidate_rank'] for r in ranks]==[93]*3+[92]*4
    ray=data('ray92')
    assert digest('checks/ray92.log')==digest('data/ray92.json')
    assert (ray['q'],ray['base'],ray['degreeBound'])==(91,1665,194)
    signs=[s for q in ray['quadrants'] for s in q['signs']]
    assert len(signs)==4 and [sum(x[k] for x in signs) for k in ('pos','zero','neg')]==[580356,114664,0]
    small=ray['small']
    assert [small[k] for k in ('signRows','translated','neg','fail')]==[4788,1571,0,[]]
    print('PASS 23289 span comparisons, rank boundary 3331, four lattice summaries')
    p=data('pool219')
    s=p['summary']
    assert s['profiles']*5995==p['integerEntries']==5185675
    assert p['compressed_sha256']==digest('data/timing219_profiles.tsv')
    assert s['nArcs']==219*217 and s['nonzero']+p['zero']==s['nBins']==47523*5995
    assert data('rotation142')['start_arc_pairs']==219*47523
    x=data('expanded219')
    assert x==data('decoded219') and x['lines_excluding_header']==s['nBins']
    assert len(x['parts'])==25 and sum(t[2] for t in x['parts'])==x['size_bytes']==109740608337
    for name in ['expanded219','decode219']:
        log=read('checks/'+name+'.log')
        assert re.findall('[0-9a-f]{64}',log)==[x['sha256']]+[item[3] for item in x['parts']]
    for i,(lo,hi,size,h) in enumerate(x['parts']):
        assert lo==9*i and hi==min(9*i+8,218) and size>0
    print('PASS 219 arms, 865 profiles, two stream reports, 25 parts and whole SHA-256')

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    cap()
    receipts()
    order()
    continuations()

"""Check reports for the ticket, rank and timing calculations."""
from budget import cap,ROOT
from hashlib import sha256
import json,sys
from math import comb
D=ROOT/'data'
def obj(name):return json.loads((D/(name+'.json')).read_bytes())
def main():
    a=obj('tickets133');b=obj('dp133')
    assert len(b)==132 and sum(x['total'] for x in b)==a['laws_enumerated']==72363
    assert [b[n-1]['total'] for n in (33,66,99,132)]==[6,15,28,45]
    for n,row in enumerate(b,1):
        assert row['N']==n and sum(row['support'])==row['total']
        k=next(i for i,x in enumerate(row['support']) if x)
        assert k==(n if n<=2 else 3 if n in [3,4,5,7] else 4 if n in [6,8,9,10,12,13,16,18,24] else 5)
    r=obj('ray83');s=obj('spans83');w=obj('rank83')
    assert [r[x] for x in ('q','base','adjacentPairs','degreeBound')]==[82,1501,82,176]
    assert s['total']==sum(x['spans'] for x in s['rows'])==20993 and s['mismatches']==0
    assert all(x['direct_sha256']==x['moments_sha256'] for x in s['rows'])
    assert [(x['arms'],x['candidate_span'],x['candidate_rank'],x['span_two_rank']) for x in w[2:4]]==[(3001,2915,84,83),(3003,2917,83,84)]
    assert [x['pos'] for x in r['quadrants']]==[[0,600],[1200,-176]]
    v=[j for g in r['quadrants'] for j in g['signs']]
    assert [x['pos'] for x in v]==[101923,101472,137843,137760]
    assert all(x['neg']==0 and x['pos']+x['zero']==comb(536,2)==143380 for x in v)
    assert r['small']==dict(signRows=4788,translated=1415,zeroBase=[0,0],posBase=[2394,2394],neg=0,fail=[],endpointZero=0,minLinearOK=0)
    assert json.loads((ROOT/'checks/edge83.log').read_bytes())==dict(leastPositive=[82,83],checkedThrough=84)
    print('PASS support classification through 132, rank boundary and 573520 Newton entries by sign reports')
    p=obj('pool201');z=p['summary'];d=obj('decoded201')
    assert p['compressed_sha256']==sha256((D/'timing201_profiles.tsv').read_bytes()).hexdigest()
    assert z['k']==201 and z['nArcs']==201*199==39999 and z['profiles']==793
    assert p['integerEntries']==793*5050==4004650
    assert z['nonzero']==196726599 and p['zero']==5268351
    assert z['nBins']==z['nonzero']+p['zero']==d['lines_excluding_header']==201994950
    assert obj('expanded201')==d and len(d['parts'])==23
    assert [x[:2] for x in d['parts']]==[[i,min(i+8,200)] for i in range(0,201,9)]
    assert d['size_bytes']==sum(x[2] for x in d['parts'])==69920465439
    assert d['sha256']=='fe3d0f5980ff8bf50f3586a95506a464f4a67f261ff523d447d183f4f0f929e8'
    print('PASS stored direct and decoded reports, all 23 parts and 69920465439 logical bytes')
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    cap();main()

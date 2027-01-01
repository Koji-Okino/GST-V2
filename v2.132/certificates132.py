"""Consistency of rank, boundary and stream reports with the printed summary."""
from pathlib import Path
import json,sys
from generate132 import cap
R=Path(__file__).resolve().parent
def get(key):return json.loads((R/'data'/(key+'.json')).read_bytes())
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    cap()
    a=get('ray82')
    assert (a['q'],a['base'],a['adjacentPairs'],a['degreeBound'])==(81,1483,81,174)
    assert [z['pos'] for z in a['quadrants']]==[[0,600],[1200,-174]]
    rows=[y for z in a['quadrants'] for y in z['signs']]
    assert [z['pos'] for z in rows]==[99678,99232,134754,134672]
    assert all(z['neg']==0 and z['first'] is None and z['pos']+z['zero']==529*530//2 for z in rows)
    assert [v['edgeMin'] for v in rows[:2]]==[81,82]
    assert a['small']==dict(signRows=4788,translated=1398,zeroBase=[0,0],posBase=[2394,2394],neg=0,fail=[],endpointZero=0,minLinearOK=0)
    rank=get('rank82');sp=get('spans82')
    assert sp['total']==20727 and sp['mismatches']==0 and len(rank)==len(sp['rows'])==7
    for n,x,y in zip(range(2959,2972,2),rank,sp['rows']):
        assert x['arms']==y['arms']==n and x['rank']==82 and x['candidate_span']==n-85
        assert (x['candidate_rank'],x['span_two_rank'],x['strict_prefix'])==((83,82,81) if n<2967 else (82,83,82))
        assert x['candidate_minus_two_denominator']>0 and x['candidate_minus_two_numerator']*(n-2966)>0
        assert y['direct_sha256']==y['moments_sha256'] and y['first_span']==1 and y['last_span']==y['spans']==n-4
    a=get('expanded199');assert a==get('decoded199')
    assert a['size_bytes']==66324047255==sum(p[2] for p in a['parts'])
    assert a['sha256']=='6e61578e12a098caa2eb09168ea9d0eb71b823cb54c2407bf94c8d090346f956'
    assert [p[:2] for p in a['parts']]==[[i,min(i+8,198)] for i in range(0,199,9)]
    assert all(0<p[2]<27500000000 and len(bytes.fromhex(p[3]))==32 for p in a['parts'])
    z=get('pool199');assert z['integerEntries']==3885750 and z['zero']==5111239
    assert z['summary']['nonzero']==188943611 and z['summary']['nBins']==a['lines_excluding_header']==194054850
    assert z['checks']==dict(physicalFiveArmBins=45,emptyFive='18',checkedArms=199,distinctInteriorWeights199=195,interiorArcs199=19110)
    print('PASS rank, boundary, pool and paired stream report consistency')

"""Representative answers, cut witnesses, and rank and timing checks."""
from pathlib import Path
from collections import Counter
from itertools import combinations
from fractions import Fraction
import sys, json
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT))
from mix116 import Q,classes,limit_pc
from count_code import history,choose,advance
from periods113 import phase

def prefix(s,r=1003944):
    rev=[]
    while s>1:
        q,t=divmod(r,s)
        rev.append(q)
        s,r=t,s
    if (s,r)!=(1,5):return None
    return [5]+rev[::-1]

def truths():
    theta=Fraction(-1511149059517,1422588648)
    actual={}
    for z in (-3,-2,-1):
        low=(354*z-theta)*1416
        start=-(-low.numerator//low.denominator)
        for s in range(max(start,1),min(start+1416,1003944)):
            v=prefix(s)
            if v:actual[s]=history(v)
    assert len(actual)==70 and set(actual)=={s for g in classes for s in g}
    assert len(Q)==122 and len(classes)==42
    checked=0
    for i,g in enumerate(classes):
        for s in g:
            h=actual[s]
            assert h[:2]==(s,1003944)
            z=phase(h)
            assert (z['B'],z['a'],z['phase']%354)==(354,1,0)
            def interval(c):return choose(*advance(*h,c),1)
            for item in Q:
                c=item['c']
                l,r=interval(c)
                if item['kind']=='D':
                    a,b=interval(c+1)
                    ans=str(b-a-r+l)
                elif item['kind']=='w':ans=str(r-l+1)
                else:ans=f'{l},{r}'
                assert ans==item['answers'][i],(s,c,ans,item['answers'][i])
                checked+=1
    assert checked==8540
    print('PASS: 70 histories from the phase inequality, 70 phase checks, 8540 representative answers.')

def check():
    from uniform119 import PALETTES,install
    from uniform117 import GROUP
    from weights177 import C,formula
    from math import factorial
    import csv
    assert len(PALETTES)==14
    rows=json.loads((ROOT/'data/small120.json').read_bytes())
    counts=Counter()
    for p,ids in enumerate(PALETTES):
        assert len(set(ids))==17 and 91 in ids and 90 in ids
        for q in ids:
            a=Q[q]['answers']
            assert all(len({GROUP[i] for i in range(42) if a[i]==v})==1 for v in set(a))
        for q,j in [(90,11),(91,12)]:
            a=Q[q]['answers'][13:36]
            assert len(set(a[:j]))==len(set(a[j:]))==1 and a[0]!=a[-1]
        cuts=install(p)
        assert len(cuts)==39
        for (g,c),q in cuts.items():
            a=Q[q]['answers'];assert q in ids and set(a[:c]).isdisjoint(a[c:])
        assert rows[2*p]['common']==sorted(set(ids)-{85,99,101,103})
        assert rows[2*p+1]['common']==([91] if {100,101,103}<=set(ids) else [90,91])
        counts[len(rows[2*p]['common'])]+=1
    assert counts=={14:3,15:6,16:4,17:1}
    print('PASS: 546 cut witnesses, range blocks, first-call classifications and central cuts.')
    data=ROOT/'data'
    r=json.loads((data/'ray71.json').read_bytes());rows=json.loads((data/'rank71.json').read_bytes())
    assert (r['q'],r['base'],r['adjacentPairs'],r['degreeBound'])==(70,1283,70,152)
    assert [a['pos'] for a in r['quadrants']]==[[0,600],[1200,-152]]
    signs=[t for a in r['quadrants'] for t in a['signs']]
    assert [t['pos'] for t in signs]==[76633,76242,103085,103014]
    assert all(t['pos']+t['zero']==107416 and t['neg']==0 for t in signs)
    assert [t['edgeMin'] for t in signs[:2]]==[70,71]
    assert r['small']['signRows']==4788 and r['small']['translated']==1208
    assert r['small']['zeroBase']==[0,0] and not r['small']['fail'] and not r['small']['neg']
    assert [v['arms'] for v in rows]==list(range(2559,2572,2))
    assert [v['candidate_rank'] for v in rows]==[72]*4+[71]*3
    assert [v['strict_prefix'] for v in rows]==[70]*4+[71]*3
    assert [v['span_two_rank'] for v in rows]==[71]*4+[72]*3
    spans=json.loads((data/'spans71.json').read_bytes())
    assert spans['total']==17927 and not spans['mismatches']
    assert all(x['direct_sha256']==x['moments_sha256'] for x in spans['rows'])
    print('PASS: saved ray and boundary reports, 429664 differences and signed small rows.')
    weights={(int(r['tail']),int(r['head'])):int(r['weight']) for r in
             csv.DictReader((data/'arcs.tsv').read_text(encoding='ascii').splitlines(),delimiter='\t')}
    assert C*2**88==factorial(176) and weights[0,2]*15400==C
    assert weights[176,1]!=weights[174,1]
    assert list(formula('interior',1))[88]==16*173*factorial(172)//2**88
    a=json.loads((data/'decoded177.json').read_bytes())
    assert a==json.loads((data/'expanded177.json').read_bytes())
    assert a['sha256']=='2cbd58fac0d05a7aee65bb160c24bb2c1e889aaf12a2f86e53055df4887da00b'
    assert a['size_bytes']==sum(z[2] for z in a['parts'])==35847713574
    assert a['lines_excluding_header']==121298100 and len(a['parts'])==20
    assert [z[:2] for z in a['parts']]==[[i,min(i+8,176)] for i in range(0,177,9)]
    print('PASS: both saved 177-arm stream reports, 20 parts, rotation and factorial checks.')
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    limit_pc();truths();check()

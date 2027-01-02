"""All minimum-length interval schedules, counted by partition multiplicity.

The canonical 41 interval partitions come from mix116.py. Order of readings
and alternative indices inducing the same partition are not counted separately.
"""
from collections import Counter
from itertools import combinations, product
from math import comb
from pathlib import Path
import argparse, json
from mix116 import Q, classes, limit_pc

ROOT = Path(__file__).resolve().parent
IDS = tuple(i for i, q in enumerate(Q) if q['kind'] == 'I')
FORCED = (86, 89, 90, 91, 92, 94, 97, 106, 108, 110, 113, 117, 120)
PAIRS = ((85, 93), (99, 100), (101, 102), (103, 104))
SINGLES = (86, 89, 90, 91, 92, 94, 97, 108, 110)
DUAL = tuple((q,) for q in SINGLES) + PAIRS + ((105,106), (111,113), (81,119,120,121), (87,117))

def schedule(k, a, b, c, d):
    """a is multiplicity at 705; b,c,d at 5309,5663,6017."""
    if k < 1 or any(not 0 <= z <= k for z in (a,b,c,d)) or b+c+d < k:
        raise ValueError('Require k>=1, 0<=a,b,c,d<=k and b+c+d>=k')
    x = dict.fromkeys(IDS, 0)
    for q in FORCED: x[q] = k
    for (p,q), z in zip(PAIRS, (k-a,b,c,d)): x[p],x[q] = k-z,z
    return x

def decompose(k,a,b,c,d):
    """Construct k distance-one minimum schedules by cyclic placement."""
    rows = [[int(i<a),0,0,0] for i in range(k)]
    start = 0
    for j,z in enumerate((b,c,d),1):
        for i in range(start,start+z): rows[i%k][j] = 1
        start += z
    assert all(sum(r[1:]) >= 1 for r in rows)
    assert [sum(r[j] for r in rows) for j in range(4)] == [a,b,c,d]
    return rows

def number(k):
    return (k+1)*((k+1)**3-comb(k+2,3))

def support_polynomial(k):
    # Coefficient of t^j counts schedules with 17+j distinct partitions.
    h=k-1
    triple=[comb(3,j)*2**(3-j)*h**j - comb(3,j)*(comb(h,j) if h>=j else 0) for j in range(4)]
    ans=[0]*5
    for j,v in enumerate(triple): ans[j]+=2*v; ans[j+1]+=h*v
    return ans

def constraints():
    witness={}
    for i,j in combinations(range(len(classes)),2):
        e=frozenset(q for q in IDS if Q[q]['answers'][i]!=Q[q]['answers'][j])
        assert e
        witness.setdefault(e,(i,j))
    minimal=[e for e in witness if not any(f<e for f in witness)]
    return sorted(minimal,key=lambda e:(len(e),sorted(e))),witness

def certificate():
    edges,witness=constraints()
    assert len(edges)==22 and len(DUAL)==17
    used=set()
    for e in DUAL:
        assert frozenset(e) in edges and not (used & set(e))
        used.update(e)
    zero=set(IDS)-used
    steps=[]
    while True:
        changed=False
        for e in edges:
            live=e-zero
            for block in map(set,DUAL):
                if live <= block:
                    new=block-live-zero
                    if new:
                        steps.append(dict(constraint=sorted(e),equal_sum_block=sorted(block),forced_zero=sorted(new)))
                        zero.update(new);changed=True
        if not changed:break
    active=set(FORCED)|set(sum(PAIRS,()))
    assert set(IDS)-zero==active and len(active)==21
    remaining={frozenset(e-zero) for e in edges}
    target={frozenset((q,)) for q in FORCED}|{frozenset(e) for e in PAIRS}|{frozenset((100,102,104))}
    assert remaining==target
    # Sufficiency on every one of the original 861 pairs. The constructive
    # decomposition extends these 14 checks to every positive integer k.
    palettes=[]
    for a,b,c,d in product(range(2),repeat=4):
        if b+c+d<1:continue
        x=schedule(1,a,b,c,d)
        assert sum(x.values())==17
        distances=[sum(x[q] for q in IDS if Q[q]['answers'][i]!=Q[q]['answers'][j]) for i,j in combinations(range(42),2)]
        assert min(distances)==1
        palettes.append(dict(parameters=[a,b,c,d],queries=[q for q,v in x.items() if v],indices=[Q[q]['c'] for q,v in x.items() if v]))
    tables=[];profiles=0
    for k in range(1,9):
        support=Counter()
        for a,b,c,d in product(range(k+1),repeat=4):
            if b+c+d<k:continue
            x=schedule(k,a,b,c,d)
            assert sum(x.values())==17*k and min(sum(x[q] for q in e) for e in edges)==k
            rows=decompose(k,a,b,c,d)
            summed=Counter()
            for r in rows:summed.update(schedule(1,*r))
            assert dict(summed)==x
            support[sum(v>0 for v in x.values())-17]+=1;profiles+=1
        coeff=[support[j] for j in range(5)]
        assert coeff==support_polynomial(k) and sum(coeff)==number(k)
        assert number(k)*6==(k+1)**2*(5*k*k+10*k+6)
        tables.append(dict(k=k,length=17*k,count=number(k),support17_to21=coeff))
    for k in (10,100,10**6):
        for a,b,c,d in ((0,k,0,0),(k,k,k,k),(k//2,k//3,k//3,k-2*(k//3))):
            # Large k uses only parameter arithmetic; no million-row allocation.
            assert sum(schedule(k,a,b,c,d).values())==17*k
        assert sum(support_polynomial(k))==number(k)
    return dict(class_count=42,pairs=861,interval_partitions=41,
        minimal_constraints=[dict(queries=sorted(e),witness=list(witness[e])) for e in edges],
        disjoint_lower_bound=[list(e) for e in DUAL],equality_steps=steps,
        forced_queries=list(FORCED),forced_indices=[Q[q]['c'] for q in FORCED],
        zero_queries=sorted(zero),choice_pairs=[dict(queries=list(p),indices=[Q[q]['c'] for q in p]) for p in PAIRS],
        palettes=palettes,tables=tables,enumerated_profiles=profiles,
        distance_one_pair_checks=14*861)

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    limit_pc();ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--write',action='store_true');ap.add_argument('--schedule',nargs=5,type=int,metavar=('k','a','b','c','d'))
    args=ap.parse_args()
    if args.schedule:
        x=schedule(*args.schedule)
        print('index\tmultiplicity')
        for q,v in x.items():
            if v:print(Q[q]['c'],v,sep='\t')
    else:
        result=certificate();path=ROOT/'data/optimal119.json'
        if args.write:path.write_text(json.dumps(result,indent=2)+'\n',encoding='ascii')
        else:assert result==json.loads(path.read_bytes())
        print('PASS: 22 constraints, 17 disjoint witnesses, all equality cases, 14 generators,',result['enumerated_profiles'],'enumerated schedules.')
        print(json.dumps(result['tables'],indent=2))

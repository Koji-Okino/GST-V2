"""Check the serialized bins and rotation formula, and compare two gap computations."""
import csv
from fractions import Fraction
from math import factorial
from pathlib import Path
from pool import query, timing as arc_timing
from spacings import gap_numerators, cleared_endpoints

DATA=Path(__file__).resolve().parents[1]/'data'

def records(name):
    with (DATA/name).open(encoding='ascii',newline='') as stream:
        yield from csv.DictReader(stream,delimiter='\t')

def check_counts():
    weights = {}
    family_totals = {}
    family_sizes = {}
    for row in records('weights.tsv'):
        arc = int(row['tail']), int(row['head'])
        assert int(row['arms']) == 91 and arc not in weights
        weight = int(row['weight'])
        weights[arc] = weight
        family = row['family']
        family_totals[family] = family_totals.get(family, 0) + weight
        family_sizes[family] = family_sizes.get(family, 0) + 1
    allowed={(u,v) for u in range(91) for v in range(91) if v not in (u,(u+1)%91)}
    assert set(weights)==allowed
    timing=iter(records('timing.tsv'))
    bins=0
    for u,v in sorted(weights):
        profile=arc_timing(91,u,v)
        total=0
        for j in range(2,47):
            for i in range(1,j):
                r=next(timing)
                assert tuple(map(int,(r['arms'],r['tail'],r['head'],r['introduction'],r['removal'])))==(91,u,v,i,j)
                n=int(r['chains'])
                assert n>=0 and n==profile[i,j]
                total+=n
                bins+=1
        assert total==weights[u,v]
    assert next(timing,None) is None and bins==8382465
    empty=3*factorial(90)//2**45
    groups = {
        'empty': (), 'forward': ('forward',), 'interior': ('interior',),
        'one_boundary': ('one_boundary',),
        'backward': ('interior', 'one_boundary', 'across'),
        'full': tuple(family_totals),
    }
    seen = set()
    for row in records('pools.tsv'):
        name = row['pool']
        assert name not in seen
        seen.add(name)
        families = groups[name]
        assert (int(row['arms']), int(row['distance'])) == (91, 46)
        assert int(row['arcs']) == sum(family_sizes[f] for f in families)
        assert int(row['shortest_chains']) == empty + sum(family_totals[f] for f in families)
    assert seen == set(groups)
    fixed=[(5,9),(10,3)]
    for b in range(91):
        expected=empty+sum(weights[(u-b)%91,(v-b)%91] for u,v in fixed)
        assert query(91,b,[f'{u},{v}' for u,v in fixed])==expected
    print('All 8,382,465 bins and 8,099 sums match. Six pool totals agree. Rotation checked at all 91 starts.')

def check_spacings():
    denominator,endpoints=cleared_endpoints()
    gaps=gap_numerators()
    for row in records('gap_orders.tsv'):
        m=(int(row['arms'])-1)//2
        order=sorted(range(1,28),key=lambda i:gaps[i-1].eval(m))
        assert order==[int(row[f'position{i}']) for i in range(1,28)]
    for row in records('boundaries.tsv'):
        m=(int(row['arms'])-1)//2
        v=(gaps[26]-gaps[25]).eval(m)/denominator.eval(m)
        assert Fraction(int(v.p),int(v.q))==Fraction(row['g27_minus_g26'])
    print('All tabulated gap-order rows and all four exact gap boundary values match.')

if __name__=='__main__':
    check_counts()
    check_spacings()

"""Separate verification by bounded-vector enumeration and pairwise class rows.

Does not import minimal127.py. Finite checks supplement the all-budget proof.
"""
from pathlib import Path
from itertools import product,combinations
from collections import Counter
from fractions import Fraction
from math import comb,factorial
import json,sys

ROOT=Path(__file__).resolve().parent


def minimal_vectors(types,rows,k):
    indexed=[[types.index(q) for q in row] for row in rows]
    for x in product(range(k+1),repeat=len(types)):
        totals=[sum(x[j] for j in row) for row in indexed]
        if any(n<k for n in totals):continue
        protected=set(j for row,n in zip(indexed,totals) if n==k for j in row)
        if all(n==0 or j in protected for j,n in enumerate(x)):
            yield x


def main():
    from generate127 import cap
    if not __debug__:raise RuntimeError('Enable assertions')
    cap()
    db=json.loads((ROOT/'data/minimal127.json').read_text())
    from mix116 import Q
    pairs=[frozenset(q for q in range(81,122) if Q[q]['answers'][i]!=Q[q]['answers'][j])
           for i,j in combinations(range(42),2)]
    distinct=set(pairs)
    rows={r for r in distinct if not any(s<r for s in distinct)}
    wanted={frozenset([q]) for q in db['mandatory']}|{
        frozenset(row) for c in db['local'] for row in c['rows']}
    assert len(pairs)==861 and len(distinct)==318 and len(rows)==22 and rows==wanted
    assert set(range(81,122))-set().union(*rows)==set(db['free'])
    print('PASS rebuilt 861 pair constraints, 318 distinct rows, 22 minimal rows',flush=True)
    examined=0;cases=0;component_results=[];global_inputs={1:[],2:[]}
    for c in db['local']:
        types=c['types'];rs=c['rows'];label=c['component']
        units=list(minimal_vectors(types,rs,1))
        assert {tuple(q for q,n in zip(types,x) if n) for x in units}==set(map(tuple,c['units']))
        ws=[[2 if q in p['double_price_types'] else 1 for q in types] for p in db['price_systems']]
        unit_costs=[min(sum(a*b for a,b in zip(w,x)) for x in units) for w in ws]
        spectra=[]
        for k in range(5):
            counts=Counter();members=[];cover_counts=Counter()
            examined+=(k+1)**len(types)
            for x in minimal_vectors(types,rs,k):
                length=sum(x);counts[length]+=1
                mask=sum(1<<i for i,(w,best) in enumerate(zip(ws,unit_costs))
                         if sum(a*b for a,b in zip(w,x))==k*best)
                assert mask,(label,k,x)
                cover_counts[mask]+=1
                if k in global_inputs:members.append((length,mask))
            if label=='A':expected={k:k+1}
            elif label=='B':
                expected={3*k:(k+1)**3-(comb(k+2,3) if k else 0)}
                expected.update({3*k+h:(h+1)*comb(k-h+2,2) for h in range(1,k+1)})
            elif label=='C':expected={k+h:1 for h in range(k+1)}
            elif label=='D':expected={k+h:h+1 for h in range(k+1)}
            else:expected={2*k+h:comb(h+5,5)+h*comb(h+2,2) for h in range(k+1)}
            assert counts==expected,(label,k,counts,expected)
            if k in global_inputs:global_inputs[k].append(members)
            spectra.append(dict(k=k,candidates=(k+1)**len(types),minimal=sum(counts.values()),
                                length_counts=dict(sorted(counts.items())),price_memberships=dict(sorted(cover_counts.items()))))
            cases+=1
        component_results.append(dict(component=label,cases=spectra))
        print('PASS exhaustive component',label,'k=0,...,4',flush=True)
    global_checks=[]
    for k,inputs in global_inputs.items():
        counts=Counter();multiplicity=Counter();per_system=[0]*4
        for local in product(*inputs):
            length=9*k+sum(x[0] for x in local);mask=15
            for _,m in local:mask&=m
            assert mask
            counts[length]+=1;multiplicity[mask.bit_count()]+=1
            for i in range(4):per_system[i]+=bool(mask>>i&1)
        record=db['series'][k]
        assert [counts[i] for i in range(17*k,21*k+1)]==record['counts_by_excess_length']
        assert multiplicity=={int(a):b for a,b in record['cover_multiplicity_counts'].items()}
        assert sum(counts.values())==record['total']
        global_checks.append(dict(k=k,designs=sum(counts.values()),by_cover_multiplicity=dict(multiplicity),per_price_system=per_system))
        print('PASS global distinct vectors',k,sum(counts.values()),flush=True)
    # Unit witnesses are feasible, irredundant, and pairwise incompatible with
    # simultaneous positive-cost optimality: their average has a reducible used coordinate.
    witnesses=[set(x['types']) for x in db['incompatible_unit_designs']]
    for selected in witnesses:
        assert all(selected&r for r in rows)
        assert all(any(selected&r=={q} for r in rows) for q in selected)
    for cert in db['incompatibility_certificates']:
        i,j=cert['pair'];q=cert['decreasable_coordinate_in_average'];x,y=witnesses[i],witnesses[j]
        assert q in x|y
        assert all(len(x&r)+len(y&r)>2 for r in rows if q in r)
    assert len(db['incompatibility_certificates'])==6
    # Independent totals from local exhaustive formulas and exact polynomial arithmetic.
    def total(k):
        B=(k+1)**3-comb(k+2,3)+comb(k+4,4)-comb(k+2,2)
        E=comb(k+6,6)+3*comb(k+3,4)
        return (k+1)**2*comb(k+2,2)*B*E
    for k in range(1,81):
        actual=sum(n*comb(k,j) for j,n in enumerate(db['total_newton']) if j<=k)
        assert actual==total(k)
        if k>=13:
            m=(k+1)**2*comb(k+2,2)*comb(k+4,4)*comb(k+6,6)
            ratio=(1+Fraction(4*k*(5*k+7),(k+2)*(k+3)*(k+4)))*(1+Fraction(90*k,(k+4)*(k+5)*(k+6)))
            assert Fraction(actual,m)==ratio
    assert Fraction(db['total_newton'][-1],factorial(14))==Fraction(1,34560)
    result=dict(pair_rows=861,distinct_rows=318,minimal_rows=22,
                local_cases=cases,bounded_vectors_examined=examined,components=component_results,
                global_checks=global_checks,incompatible_pairs=6,polynomial_values_checked=80,
                ratio_values_checked=68,all_passed=True)
    text=(json.dumps(result,indent=2)+'\n').encode();path=ROOT/'data/verification127.json'
    if sys.argv[1:]==['--write']:path.write_bytes(text)
    else:assert path.read_bytes()==text
    print('PASS bounded vectors examined',examined,'local cases',cases,flush=True)
    print('PASS four-system lower bound, degree and exact concentration ratio',flush=True)


if __name__=='__main__':main()

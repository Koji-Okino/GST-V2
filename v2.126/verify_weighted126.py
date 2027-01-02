"""Separate closure enumeration and capped-coverage DP for GST v2.126.
Does not import the catalog generator. Finite checks supplement the proofs.
"""
from pathlib import Path
from itertools import combinations,product
from fractions import Fraction
from collections import Counter
from math import comb
import json,sys
ROOT=Path(__file__).resolve().parent

def dp(types,rows,prices,k):
    """One pass per type; each multiplicity is chosen once, so no ordering factor."""
    states={(0,)*len(rows):(0,1)}
    for q,w in zip(types,prices):
        out={};column=[int(q in r) for r in rows]
        for coverage,(cost,count) in states.items():
            for m in range(k+1):
                t=tuple(min(k,a+m*b) for a,b in zip(coverage,column));v=cost+m*w
                if t not in out or v<out[t][0]:out[t]=(v,count)
                elif v==out[t][0]:out[t]=(v,out[t][1]+count)
        states=out
    return states.get((k,)*len(rows))

def newton(values):
    row=values[:];out=[]
    while row:
        out.append(row[0]);row=[row[i+1]-row[i] for i in range(len(row)-1)]
    while len(out)>1 and out[-1]==0:out.pop()
    return tuple(out)

def evaluate(c,k):return sum(x*comb(k,j) for j,x in enumerate(c) if j<=k)

def affine_rank(vectors):
    # Incremental rational basis, separate from the generator's elimination.
    origin=vectors[0];basis={}
    for v in vectors[1:]:
        row=[Fraction(x-y) for x,y in zip(v,origin)]
        for j,b in sorted(basis.items()):
            factor=row[j];row=[a-factor*c for a,c in zip(row,b)]
        j=next((i for i,x in enumerate(row) if x),None)
        if j is not None:
            f=row[j];basis[j]=[x/f for x in row]
    return len(basis)

def main():
    if not __debug__:raise RuntimeError('Enable assertions')
    from rectangles import limit_pc
    limit_pc()
    db=json.loads((ROOT/'data/weighted126.json').read_text())
    from mix116 import Q
    pair_rows=[frozenset(q for q in range(81,122) if Q[q]['answers'][i]!=Q[q]['answers'][j]) for i,j in combinations(range(42),2)]
    unique=set(pair_rows);minimal={r for r in unique if not any(s<r for s in unique)}
    expected={frozenset([q]) for q in db['mandatory']}|{frozenset(r) for c in db['local'] for r in c['rows']}
    assert len(pair_rows)==861 and len(unique)==318 and len(minimal)==22 and minimal==expected
    assert sorted(set().union(*map(set,minimal))|set(db['free']))==list(range(81,122))
    print('PASS physical pair rows 861, distinct 318, minimal 22',flush=True)
    checks=0;subsets=0;restricted=0;local_polys=[];closure_counts=[]
    for c in db['local']:
        types=c['types'];rows=list(map(set,c['rows']));n=len(types)
        covers=[]
        for mask in range(1<<n):
            s={types[j] for j in range(n) if mask>>j&1}
            if all(s&r for r in rows):
                if all(not all((s-{q})&r for r in rows) for q in s):covers.append(s)
        assert {frozenset(s) for s in covers}=={frozenset(s) for s in c['units']}
        U=list(map(set,c['units']));closed={}
        for mask in range(1,1<<len(U)):
            ids=tuple(i for i in range(len(U)) if mask>>i&1);support=set().union(*(U[i] for i in ids))
            tight=[r for r in rows if all(len(r&U[i])==1 for i in ids)]
            if any(not any(q in r for r in tight) for q in support):continue
            closure=tuple(i for i,s in enumerate(U) if s<=support and all(len(s&r)==1 for r in tight))
            if ids==closure:
                witness=[sum(q in r for r in tight)+(q not in support) for q in types]
                assert min(witness)>=1 and max(witness)<=3
                costs=[sum(w for q,w in zip(types,witness) if q in s) for s in U]
                assert ids==tuple(i for i,x in enumerate(costs) if x==min(costs))
                closed[ids]=witness
        assert set(closed)=={tuple(f['ids']) for f in c['families']}
        closure_counts.append(len(closed));freq=Counter()
        for f in c['families']:
            ids=f['ids'];vectors=[[int(q in U[i]) for q in types] for i in ids]
            dimension=affine_rank(vectors);assert dimension==f['dimension']
            costs=[sum(w for q,w in zip(types,f['prices']) if q in s) for s in U]
            assert ids==[i for i,x in enumerate(costs) if x==min(costs)]
            values=[]
            for k in range(dimension+3):
                cost,count=dp(types,rows,f['prices'],k)
                assert cost==k*min(costs) and count==f['counts'][k],(c['name'],ids,k)
                values.append(count);checks+=1
            poly=newton(values[:dimension+1]);assert list(poly)==f['newton']
            assert all(evaluate(poly,k)==v for k,v in enumerate(values));freq[poly]+=1
        # Every separating local restriction, with a deterministic nonuniform
        # rational price vector; compare k=1,2,3 with the full catalog family.
        for mask in range(1<<n):
            P={types[j] for j in range(n) if mask>>j&1}
            if not all(P&r for r in rows):continue
            subsets+=1;qs=sorted(P)
            ws=[Fraction((q*17+mask*13)%11+1,(q+mask)%4+1) for q in qs];w=dict(zip(qs,ws))
            costs={i:sum(w[q] for q in s) for i,s in enumerate(U) if s<=P};best=min(costs.values())
            ids=[i for i,v in costs.items() if v==best]
            f=next(f for f in c['families'] if f['ids']==ids)
            for k in (1,2,3):
                assert dp(qs,rows,ws,k)==(k*best,evaluate(f['newton'],k));restricted+=1
        local_polys.append(freq)
        print('PASS',c['name'],'closure families',len(closed),'DP cases cumulative',checks,flush=True)
    global_counts={(1,):1}
    for freq in local_polys:
        out=Counter()
        for a,n in global_counts.items():
            for b,m in freq.items():
                poly=newton([evaluate(a,k)*evaluate(b,k) for k in range(len(a)+len(b)-1)])
                out[poly]+=n*m
        global_counts=out
    assert global_counts=={tuple(p['newton']):p['families'] for p in db['global_polynomials']}
    assert sum(global_counts.values())==498015 and len(global_counts)==245
    degrees=Counter()
    for p,n in global_counts.items():degrees[len(p)-1]+=n
    assert dict(degrees)=={int(k):v for k,v in db['degree_frequencies'].items()}
    # Maximal families exhaust all inclusions. Only B and E have two maxima.
    maxima=[]
    for c in db['local']:
        families=c['families'];maximal=[f for f in families if not any(set(f['ids'])<set(g['ids']) for g in families)]
        assert [f['ids'] for f in maximal]==c['maximal_families'];maxima.append(maximal)
    assert list(map(len,maxima))==[1,2,1,1,2]
    bpolys={tuple(f['newton']) for f in maxima[1]};epolys={tuple(f['newton']) for f in maxima[4]}
    assert bpolys=={(1,6,10,5),(1,4,6,4,1)}
    assert epolys=={(1,6,15,20,15,6,1),(1,6,12,10,3)}
    # E difference is strictly positive for every k>=2: all shifted Newton
    # coefficients are nonnegative and the constant is positive.
    ediff=newton([comb(k+6,6)-evaluate((1,6,12,10,3),k) for k in range(2,9)])
    assert ediff[0]>0 and min(ediff)>=0
    for k in range(5):
        assert 24*(comb(k+4,4)-((k+1)**3-comb(k+2,3)))==k*(k+1)*(k*k-11*k-14)
    assert 12**2-11*12-14<0<13**2-11*13-14
    # A binary price alphabet cannot make {105,107} uniquely cheapest.
    assert all(a+c>=b for a,b,c in product((1,2),repeat=3))
    report=dict(physical_pairs=861,distinct_rows=318,minimal_rows=22,closure_families=closure_counts,
                family_dp_cases=checks,restricted_local_repertoires=subsets,rational_restriction_dp_cases=restricted,
                global_families=498015,polynomial_classes=245,max_degree=14,
                E_difference_shifted_newton=list(ediff),maximal_family_counts=list(map(len,maxima)),all_passed=True)
    data=(json.dumps(report,indent=2)+'\n').encode();path=ROOT/'data/verification126.json'
    if sys.argv[1:]==['--write']:path.write_bytes(data)
    else:assert path.read_bytes()==data
    print(json.dumps(report,indent=2),flush=True)
if __name__=='__main__':main()

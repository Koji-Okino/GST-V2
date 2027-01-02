"""Independent capped-coverage dynamic programs and finite-sum checks for fixed125."""
from pathlib import Path
from itertools import combinations,product
from collections import Counter,defaultdict,deque
from fractions import Fraction
from random import Random
from math import comb
import json,sys,time
from mix116 import Q
from generate125 import cap

ROOT=Path(__file__).resolve().parent;DATA=ROOT/'data';TYPES=list(range(81,122))

def minimal_clauses():
    raw={frozenset(q for q in TYPES if Q[q]['answers'][a]!=Q[q]['answers'][b])
         for a,b in combinations(range(42),2)}
    rows=sorted([a for a in raw if not any(b<a for b in raw)],key=lambda z:(min(z),len(z),sorted(z)))
    return rows,len(raw)

def connected(rows):
    left=list(rows);out=[]
    while left:
        r=[left.pop()];v=set(r[0])
        while True:
            extra=[s for s in left if s&v]
            if not extra:break
            for s in extra:left.remove(s);r.append(s);v|=s
        out.append((sorted(v),r))
    return sorted(out,key=lambda z:z[0])

def choices(types,rows):
    return [tuple(q for q,f in zip(types,flags) if f) for flags in product((0,1),repeat=len(types))
            if all(any(q in c and f for q,f in zip(types,flags)) for c in rows)]

def det(matrix):
    a=[list(map(Fraction,row)) for row in matrix];n=len(a);value=Fraction(1)
    for i in range(n):
        j=next((j for j in range(i,n) if a[j][i]),None)
        if j is None:return 0
        if j!=i:a[i],a[j]=a[j],a[i];value=-value
        pivot=a[i][i];value*=pivot
        for j in range(i+1,n):
            ratio=a[j][i]/pivot
            for k in range(i+1,n):a[j][k]-=ratio*a[i][k]
    assert value.denominator==1
    return value.numerator

def dp(types,rows,k,weights):
    """Process each available type once; count multiplicities, not query order."""
    masks=[tuple(q in c for c in rows) for q in types]
    table={(0,)*len(rows):(0,1)}
    for mask,price in zip(masks,weights):
        nxt={}
        for coverage,(cost,count) in table.items():
            for n in range(k+1):
                dest=tuple(min(k,a+n*b) for a,b in zip(coverage,mask));v=cost+n*price
                if dest not in nxt or v<nxt[dest][0]:nxt[dest]=v,count
                elif v==nxt[dest][0]:nxt[dest]=v,nxt[dest][1]+count
        table=nxt
    return table[(k,)*len(rows)]

def covers(types,rows,prices):
    vals=[]
    for flags in product((0,1),repeat=len(types)):
        if all(any(f and q in c for q,f in zip(types,flags)) for c in rows):
            vals.append((sum(p*f for p,f in zip(prices,flags)),flags))
    cost=min(v for v,f in vals)
    return cost,[f for v,f in vals if v==cost]

def sums(previous,unit):
    return {tuple(a+b for a,b in zip(x,y)) for x in previous for y in unit}

def main():
    from fixed125 import GROUPS,local_formula,catalogue,minimum_size,design_count,unit_covers,decompose
    rows,nraw=minimal_clauses();old=json.loads((DATA/'repertoires123.json').read_text())
    assert {tuple(sorted(c)) for c in rows}=={tuple(c['types']) for c in old['clauses']}
    assert len(rows)==22 and nraw==318
    comps=connected(rows);minors=0
    for types,cc in comps:
        for size in range(1,min(len(types),len(cc))+1):
            for rr in combinations(range(len(cc)),size):
                for qq in combinations(types,size):
                    value=det([[int(q in cc[j]) for q in qq] for j in rr])
                    assert value in (-1,0,1)
                    minors+=1
    columns={q:tuple(i for i,c in enumerate(rows) if q in c) for q in TYPES}
    assert max(map(len,columns.values()))==2
    graph={i:[] for i in range(22)}
    for q,v in columns.items():
        if len(v)==2:a,b=v;graph[a].append(b);graph[b].append(a)
    colors={}
    for node in graph:
        if node in colors:continue
        colors[node]=0;todo=[node]
        while todo:
            a=todo.pop()
            for b in graph[a]:
                if b in colors:assert colors[b]!=colors[a]
                else:colors[b]=1-colors[a];todo.append(b)
    print('PASS 861 physical pairs, 318 distinct clauses, 22 minimal clauses, bipartite signs and',minors,'square minors',flush=True)

    totals=Counter();weighted=Counter();local_tables=[];rng=Random(2125)
    for i,group in enumerate(GROUPS):
        types,cc=next((t,c) for t,c in comps if set(t)==group)
        menu=choices(types,cc);distribution=Counter()
        for p in menu:
            unit_cost,unit=covers(p,cc,[1]*len(p))
            monoid={(0,)*len(p)}
            for k in range(5):
                want_m,want_n=local_formula(set(p),i,k)
                got_cost,got_count=dp(p,cc,k,[1]*len(p))
                assert (got_cost,got_count)==(k*want_m,want_n),(p,k,got_cost,got_count,want_m,want_n)
                assert len(monoid)==got_count
                assert all(sum(x)==got_cost and all(sum(n for q,n in zip(p,x) if q in c)>=k for c in cc) for x in monoid)
                totals['dp_cases']+=1;totals['monoid_vectors']+=len(monoid)
                if k<4:monoid=sums(monoid,unit)
            vals=tuple(local_formula(set(p),i,k)[1] for k in range(12))
            distribution[(unit_cost,vals)]+=1
            for trial in range(2):
                prices=[rng.randrange(1,10) for _ in p]
                cost,base=covers(p,cc,prices);monoid={(0,)*len(p)}
                for k in range(1,4):
                    monoid=sums(monoid,base)
                    got_cost,got_count=dp(p,cc,k,prices)
                    assert (got_cost,got_count)==(k*cost,len(monoid)),(p,prices,k)
                    weighted['dp_cases']+=1;weighted['monoid_vectors']+=len(monoid)
        local_tables.append(distribution)
        print('PASS local group',i,'menus',len(menu),'unit-cost and positive-price DP',flush=True)

    # Rebuild the joint count from the independent local binary-cover minima.
    table=Counter({(9,(1,)*12):64})
    for group in local_tables:
        nxt=Counter()
        for (m,a),n in table.items():
            for (v,b),c in group.items():nxt[m+v,tuple(x*y for x,y in zip(a,b))]+=n*c
        table=nxt
    saved=json.loads((DATA/'fixed125.json').read_text());rebuilt=catalogue()
    assert json.loads(json.dumps(rebuilt))==saved
    restored={}
    for row in saved['classes']:
        coeff=row['newton_coefficients']
        vals=tuple(sum(c*comb(k,j) for j,c in enumerate(coeff) if j<=k) for k in range(12))
        restored[row['minimum_size'],vals]=row['repertoires']
    assert dict(table)==restored and sum(table.values())==302818560

    # Exercise the public decomposition implementation on whole repertoires.
    examples=[set(TYPES),set(TYPES)-{113,117},set(TYPES)-{106,113,117}]
    examples += [set(row['example']) for row in saved['classes']]
    for i,p in enumerate(examples):
        prices={q:(1 if i%2==0 else rng.randrange(1,10)) for q in p}
        price,base=unit_covers(p,prices);k=2+i%4
        chosen=[rng.choice(base) for _ in range(k)];x=Counter(q for s in chosen for q in s)
        answer=decompose(p,k,dict(x),prices)
        assert len(answer)==k and Counter(q for s in answer for q in s)==x
        assert all(sum(prices[q] for q in s)==price for s in answer)
        totals['whole_decompositions']+=1
    assert design_count(set(TYPES),1)==14
    for k in [0,1,2,3,4,5,17,1000,1000000]:
        assert design_count(set(TYPES),k)==(k+1)**2*(5*k*k+10*k+6)//6
        p=set(TYPES)-{113,117}
        assert design_count(p,k)==(k+1)**2*((k+1)**3-comb(k+2,3))*comb(k+5,5)
    result=dict(minimal_clauses=22,distinct_pair_clauses=nraw,checked_square_minors=minors,
                local_repertoires=394,unit_cost=dict(totals),positive_prices=dict(weighted),
                all_repertoires=sum(table.values()),polynomial_classes=saved['polynomial_classes'],
                cost_polynomial_classes=len(restored),max_degree=max(map(int,saved['degree_histogram'])))
    print('PASS',json.dumps(result,sort_keys=True),flush=True)
    return result

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    cap();t=time.monotonic();result=main()
    if sys.argv[1:]==['--write']:(DATA/'verification125.json').write_text(json.dumps(result,indent=2)+'\n')
    elif sys.argv[1:]:raise ValueError('Use no arguments or --write')
    else:assert json.loads((DATA/'verification125.json').read_text())==result
    print('PASS fixed-design checks seconds',round(time.monotonic()-t,3),flush=True)

"""Separate check via class pairs, common equalities, finite prices and bit sets.
The formula program is not imported. Run from a clean copy with Python -B.
"""
import json, sys
from collections import Counter
from itertools import combinations, product
from pathlib import Path
from math import prod, comb
from generate128 import cap

ROOT=Path(__file__).resolve().parent


def vectors(n, rows, k):
    for x in product(range(k+1),repeat=n):
        totals=[sum(x[i] for i in r) for r in rows]
        if min(totals)<k:continue
        protected={i for r,v in zip(rows,totals) if v==k for i in r}
        if all(i in protected or z==0 for i,z in enumerate(x)):yield x


def closure(U,rows):
    # Vertices sharing zeros and tight covering rows form a bounded face if
    # every used column is protected by at least one common tight row.
    n=len(U[0]);families=set()
    support=[{j for j,a in enumerate(u) if a} for u in U]
    tight=[{j for j,r in enumerate(rows) if sum(u[i] for i in r)==1} for u in U]
    for bits in range(1,1<<len(U)):
        ids=[i for i in range(len(U)) if bits>>i&1]
        used=set.union(*(support[i] for i in ids))
        common=set.intersection(*(tight[i] for i in ids))
        if not used <= {v for j in common for v in rows[j]}:continue
        full=frozenset(i for i in range(len(U)) if support[i]<=used and common<=tight[i])
        if full==set(ids):families.add(full)
    return families


def scan(U,H):
    supports=[[j for j,z in enumerate(u) if z] for u in U]
    freq=Counter();reps={}
    for w in product(range(1,H+1),repeat=len(U[0])):
        costs=[sum(w[j] for j in s) for s in supports]
        lo=min(costs)
        key=frozenset(i for i,z in enumerate(costs) if z==lo)
        freq[key]+=1
        reps.setdefault(key,w)
    return freq,reps


def argmin(X,w):
    costs=[sum(a*b for a,b in zip(x,w)) for x in X]
    lo=min(costs)
    return frozenset(i for i,v in enumerate(costs) if v==lo)


def box(B,E,width):
    line=sum(1<<j for j in E)
    return sum(line<<(i*width) for i in B)


def main():
    cap()
    from mix116 import Q
    db=json.loads((ROOT/'data/coverage128.json').read_bytes())
    raw=[frozenset(q for q in range(81,122) if Q[q]['answers'][i]!=Q[q]['answers'][j])
         for i,j in combinations(range(42),2)]
    diff=set(raw)
    rows={r for r in diff if not any(s<r for s in diff)}
    assert (len(raw),len(diff),len(rows))==(861,318,22)
    forced=set().union(*(r for r in rows if len(r)==1))
    unused=set(range(81,122))-set().union(*rows)
    assert len(forced)==9 and len(unused)==6
    left=set(range(81,122))-unused-forced
    comps=[]
    while left:
        c={min(left)}
        while True:
            z=set().union(*(r for r in rows if r&c))
            if z==c:break
            c=z
        left-=c;comps.append(sorted(c))
    comps.sort(key=lambda c:len(c))
    assert list(map(len,comps))==[2,3,4,8,9]
    names=list(db['double_price_types'])
    assert names==['00','01','10','11']
    budgets=range(1,5)
    groups=[];bounded=0;scans=0
    for label,qs in zip('ACDBE',comps):
        rs=sorted(tuple(sorted(qs.index(i) for i in r)) for r in rows if r&set(qs))
        X={k:list(vectors(len(qs),rs,k)) for k in budgets}
        bounded+=sum((k+1)**len(qs) for k in budgets)
        U=X[1];families=closure(U,rs)
        freq={};reps=None
        for H in budgets:
            freq[H],rep=scan(U,H)
            assert set(freq[H])<=families
            if H==3:reps=rep;assert set(rep)==families
            scans+=H**len(qs)
        assert len(families)==dict(A=3,C=3,D=7,B=51,E=155)[label]
        fg={k:{f:argmin(X[k],w) for f,w in reps.items()} for k in budgets}
        canonical={}
        for k in budgets:
            assert len(set(fg[k].values()))==len(families)
            ab={n:argmin(X[k],[1+(q in db['double_price_types'][n]) for q in qs]) for n in names}
            mx=set(ab.values())
            assert mx=={v for v in fg[k].values() if not any(v<w for w in fg[k].values())}
            assert set.union(*(set(v) for v in mx))==set(range(len(X[k])))
            canonical[k]=ab
        groups.append(dict(label=label,qs=qs,X=X,freq=freq,fg=fg,canonical=canonical,
                           families=families,rs=rs))
        print('PASS',label,'local families',len(families),'minimal counts',[len(X[k]) for k in budgets],flush=True)
    assert prod(len(g['families']) for g in groups)==498015
    assert bounded==2699698
    print('PASS class-pair reduction, common-equality closures, bounded vectors',bounded,
          'and local price vectors',scans,flush=True)
    simple=groups[:3];B,E=groups[3:]
    results=[];all_tests=0
    for k in budgets:
        f=db['series'][k-1]
        gsize=prod(len(g['X'][k]) for g in simple)
        assert gsize==f['G']
        nE=len(E['X'][k])
        def rect(n):return box(B['canonical'][k][n],E['canonical'][k][n],nE)
        canonical={n:rect(n) for n in names}
        def join(seq):
            v=0
            for q in seq:v|=q
            return v
        full=join(canonical.values())
        assert full.bit_count()==len(B['X'][k])*nE
        alone={n:canonical[n]&~join(v for m,v in canonical.items() if n!=m) for n in names}
        assert all(alone.values())
        # Every optimal collection has a unique selected corner for each
        # member and must include all points private to that corner.
        options={n:[] for n in names}
        for b,bx in B['fg'][k].items():
            for e,ex in E['fg'][k].items():
                v=box(bx,ex,nE)
                for n in names:
                    if v&alone[n]==alone[n] and v|canonical[n]==canonical[n]:
                        weights=[]
                        for H in budgets:
                            w=H**(len(forced)+len(unused))
                            for a in simple:w*=a['freq'][H][frozenset(range(len(a['X'][1])))]
                            weights.append(w*B['freq'][H][b]*E['freq'][H][e])
                        options[n].append((v,weights))
        sizes={n:len(o) for n,o in options.items()}
        assert len(set(v for o in options.values() for v,w in o))==sum(sizes.values())
        if k>=2:assert set(sizes.values())=={1}
        # Global expansion into individual multiplicity vectors for k=1,2,3.
        if k<=3:
            tally=Counter()
            member_masks=[]
            for a in groups:
                member_masks.append([sum(1<<j for j,n in enumerate(names)
                                     if i in a['canonical'][k][n]) for i in range(len(a['X'][k]))])
            for a,c,d,b,e in product(*member_masks):
                mask=a&c&d&b&e
                assert mask
                tally[mask]+=1
            for subset,value in f['all_canonical_unions'].items():
                t=sum(1<<names.index(n) for n in subset.split(','))
                assert sum(v for m,v in tally.items() if m&t)==value
        kc=[]
        for r in budgets:
            scored={c:join(canonical[n] for n in c).bit_count()*gsize for c in combinations(names,r)}
            assert {','.join(c):v for c,v in scored.items()}=={a:b for a,b in f['all_canonical_unions'].items() if len(a.split(','))==r}
            maximum=max(scored.values())
            winners=[c for c,v in scored.items() if v==maximum]
            assert maximum==f['maxima'][r-1] and list(map(list,winners))==f['canonical_winners'][r-1]
            count=binary=tried=0;totals=[0]*4
            for c in winners:
                goal=join(canonical[n] for n in c)
                for choice in product(*(options[n] for n in c)):
                    tried+=1
                    if join(z[0] for z in choice)!=goal:continue
                    count+=1
                    binary+=all(z[1][1] for z in choice)
                    for h in range(4):totals[h]+=prod(z[1][h] for z in choice)
            assert [count,binary]==[f[a][r-1] for a in ('real_family_collections','binary_family_collections')]
            for H,number in enumerate(totals,1):
                assert number==db['price_table'][H-1]['by_k'][str(k if k!=3 else 2)][r-1]
            all_tests+=tried
            kc.append(dict(r=r,maximum=maximum,tested=tried,real=count,binary=binary,
                           price_counts_H1_to_4=totals))
        results.append(dict(k=k,options=sizes,counts=kc))
        print('PASS k',k,'real',[v['real'] for v in kc],'binary',[v['binary'] for v in kc],flush=True)
    # Directly evaluate all 15 unions from membership cells, using sums
    # of binomials for the local cardinalities at every stored distance.
    for row in db['series']:
        k=row['k'];G=(k+1)**2*sum(range(1,k+2))
        i=comb(k+2,2);j=sum(comb(t+2,2) for t in range(k+1))
        B0=sum(k+1-max(0,k-u-v) for u in range(k+1) for v in range(k+1))
        B1=sum((h+1)*comb(k-h+2,2) for h in range(k+1))
        E0=sum(comb(t+5,5) for t in range(k+1))
        E1=sum((t+1)*comb(t+2,2) for t in range(k+1))
        assert [B0,B1,i]==row['B'] and [E0,E1,j]==row['E'] and G==row['G']
        for tag,value in row['all_canonical_unions'].items():
            cells=sum(a*b for A,a in [('0',B0-i),('1',B1-i),('01',i)]
                      for L,b in [('0',E0-j),('1',E1-j),('01',j)]
                      if any(m in A and n in L for m,n in tag.split(',')))
            assert G*cells==value
        if k>=4:
            for tag,nc in db['pair_gap_newton_at_four'].items():
                assert len(nc)==11 and min(nc)>=0 and nc[0]>0
                delta=row['all_canonical_unions']['00,10']-row['all_canonical_unions'][tag]
                assert G*sum(c*comb(k-4,j) for j,c in enumerate(nc) if j<=k-4)==delta
    # Verify the large-distance branch by assigning explicit vertex weights
    # to every full local face, also for the alternative winning triple.
    for H in budgets:
        z=H**15*prod(a['freq'][H][frozenset(range(len(a['X'][1])))] for a in simple)
        weights={}
        for n in names:
            weights[n]=z*prod(g['freq'][H][g['canonical'][1][n]] for g in (B,E))
        for row in db['series'][1:]:
            branch='2' if row['k']<=3 else '4' if row['k']<=12 else '13'
            values=[prod(weights[n] for n in choice[0]) for choice in row['canonical_winners']]
            assert db['price_table'][H-1]['by_k'][branch]==values
    report=dict(pair_rows=len(raw),distinct_rows=len(diff),minimal_rows=len(rows),
        local_vectors=bounded,price_vectors=scans,global_explicit=sum(db['series'][k-1]['maxima'][3] for k in (1,2,3)),
        tested_collections=all_tests,local=[dict(component=g['label'],types=g['qs'],rows=[[g['qs'][i] for i in r] for r in g['rs']],
        count=len(g['families'])) for g in groups],by_distance=results,union_values=15*len(db['series']),passed=True)
    data=(json.dumps(report,indent=2)+'\n').encode()
    p=ROOT/'data/verification128.json'
    if sys.argv[1:]==['--write']:p.write_bytes(data)
    else:assert p.read_bytes()==data
    print('PASS',all_tests,'candidate collections,',report['global_explicit'],'global designs and 1200 union values')


if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    main()

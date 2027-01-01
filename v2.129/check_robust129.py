"""Separate row, local-face, price and membership-cell checks; no formula import."""
from pathlib import Path
from itertools import combinations,product
from collections import Counter
from math import comb,prod
from fractions import Fraction as F
import json,argparse
from generate129 import cap
ROOT=Path(__file__).resolve().parent

def vectors(n,rows,k):
    for x in product(range(k+1),repeat=n):
        sums=[sum(x[i] for i in r) for r in rows]
        if min(sums)<k:continue
        protected={i for r,s in zip(rows,sums) if s==k for i in r}
        if all(not v or i in protected for i,v in enumerate(x)):yield x

def scan(U,H):
    freq=Counter()
    for w in product(range(1,H+1),repeat=len(U[0])):
        scores=[sum(a*b for a,b in zip(w,x)) for x in U];lo=min(scores)
        freq[frozenset(i for i,s in enumerate(scores) if s==lo)]+=1
    return freq

def main(path):
    from mix116 import Q
    db=json.loads(path.read_text())
    rows={frozenset(q for q in range(81,122) if Q[q]['answers'][i]!=Q[q]['answers'][j]) for i,j in combinations(range(42),2)}
    assert len(rows)==318
    rows={r for r in rows if not any(s<r for s in rows)};assert len(rows)==22
    forced=set().union(*(r for r in rows if len(r)==1));unused=set(range(81,122))-set().union(*rows)
    assert len(forced)==9 and len(unused)==6
    groups=[('A',[85,93]),('B',[84,98,99,100,101,102,103,104]),('C',[105,106,107]),('D',[111,112,113,114]),('E',[81,87,115,116,117,118,119,120,121])]
    names=('00','01','10','11');freqs={};unit={};masks={};finite={k:{} for k in range(1,5)};ncandidates=0;nprices=0
    for label,qs in groups:
        rr=[tuple(qs.index(i) for i in r) for r in rows if r&set(qs)]
        X={k:list(vectors(len(qs),rr,k)) for k in range(1,5)}
        ncandidates+=sum((k+1)**len(qs) for k in range(1,5));unit[label]=X[1]
        selected={}
        for nm in names:
            twos={106,113,117 if nm[1]=='0' else 120}|({100,102,104} if nm[0]=='1' else set())
            w=[1+(q in twos) for q in qs]
            for k in range(1,5):
                costs=[sum(a*b for a,b in zip(w,x)) for x in X[k]];lo=min(costs)
                selected[k,nm]=frozenset(i for i,v in enumerate(costs) if v==lo)
                finite[k][label,nm]=selected[k,nm]
        masks[label]=selected[1,'10']
        freqs[label]={}
        for H in range(1,5):
            freq=scan(X[1],H);nprices+=H**len(qs)
            freqs[label][H]={nm:freq[selected[1,nm]] for nm in names}
        if label=='B':
            private=selected[1,'00']-selected[1,'10'];assert len(private)==4
            # Every exposed positive-price unit family containing these four is full B0.
            freq=scan(X[1],3)
            assert {t for t in freq if private<=t}=={selected[1,'00']}
    # Counts obtained by local price enumeration, with 15 unconstrained coordinates.
    wins=[['10'],['00','10'],['00','01','10'],list(names)]
    assert db['winners']==wins
    for row in db['price_counts'][:4]:
        H=row['H'];by_name={nm:H**15*prod(freqs[g][H][nm] for g,_ in groups) for nm in names}
        assert row['counts']==[prod(by_name[n] for n in w) for w in wins]
    def cells(k):
        b0=sum(max(0,k+1-max(0,k-a-b)) for a in range(k+1) for b in range(k+1))
        b1=sum((h+1)*comb(k-h+2,2) for h in range(k+1));i=sum(k-a+1 for a in range(k+1))
        e0=sum(comb(s+5,5) for s in range(k+1));e1=sum((t+1)*comb(t+2,2) for t in range(k+1));j=sum(comb(t+2,2) for t in range(k+1))
        return ((b0-i,b1-i,i),(e0-j,e1-j,j))
    assert db['version']=='v2.129' and db['doi']=='10.5281/zenodo.24891520'
    assert [r['k'] for r in db['series']]==list(range(1,201))
    ratios={r:[] for r in range(1,5)}
    for row in db['series']:
        k=row['k'];B,E=cells(k);G=(k+1)**2*sum(t+1 for t in range(k+1))
        if k<=4:
            for label,axis in [('B',B),('E',E)]:
                x=finite[k][label,'00'];y=finite[k][label,'10' if label=='B' else '01']
                assert (len(x-y),len(y-x),len(x&y))==axis
        def covered(t):
            return G*sum(B[a]*E[b] for a in range(3) for b in range(3) if any((a==2 or a==int(n[0])) and (b==2 or b==int(n[1])) for n in t))
        allu={','.join(t):covered(t) for r in range(1,5) for t in combinations(names,r)}
        assert allu==row['unions']
        opt=[max(covered(t) for t in combinations(names,r)) for r in range(1,5)]
        assert opt==row['optima']
        rr=[F(covered(t),o) for t,o in zip(wins,opt)]
        assert [[v.numerator,v.denominator] for v in rr]==row['winning_ratios']
        for r,v in enumerate(rr,1):ratios[r].append((v,k))
    expected=[F(35,54),F(7,8),F(2464793,2512451),F(1)]
    assert db['guarantees']==[[v.numerator,v.denominator] for v in expected]
    assert db['worst_distances']==[3,1,26,'all']
    assert [min(ratios[r]) for r in range(1,4)]==[(expected[0],3),(expected[1],1),(expected[2],26)]
    assert db['triple_newton_base']==26
    co=db['triple_newton_coefficients'];assert len(co)==11 and co[0]==0 and all(x>0 for x in co[1:])
    for k in range(13,201):
        row=db['series'][k-1];G=(k+1)**2*comb(k+2,2)
        value=(2512451*row['unions']['00,01,10']-2464793*row['optima'][2])//G
        if k<26:assert db['triple_finite_gaps'][k-13]==dict(k=k,gap=value) and value>0
        else:assert value==sum(c*comb(k-26,j) for j,c in enumerate(co) if j<=k-26)
    for field,r,n in [('finite_single',1,12),('finite_pair',2,3)]:
        assert db[field]==[dict(k=k,ratio=[v.numerator,v.denominator]) for v,k in ratios[r][:n]]
    for w in db['exclusion_witnesses']:
        if w['limit']:assert '10' not in w['names'] and w['k'] is None and w['ratio']==[0,1]
        else:
            row=db['series'][w['k']-1];v=F(row['unions'][','.join(w['names'])],row['optima'][len(w['names'])-1])
            assert w['ratio']==[v.numerator,v.denominator] and v<expected[len(w['names'])-1]
    # Higher H values from directly counted local equalities, using sums rather than T identities.
    for row in db['price_counts']:
        h=row['H'];common=h**16*sum(h-a for a in range(1,h))**2
        B=[h**5,sum((h-y)**3 for y in range(1,h))];E=[h*sum(h-t for t in range(1,h)),h**3*sum(h-t for t in range(1,h))]
        assert row['counts']==[prod(common*B[int(n[0])]*E[int(n[1])] for n in t) for t in wins]
    return dict(candidate_local_vectors=ncandidates,price_vectors=nprices,distances=200,unions=3000,rows=22,
                status='PASS',scope='author-side separate checker; inherited 70-history inputs')
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    cap();ap=argparse.ArgumentParser();ap.add_argument('--input',type=Path,default=ROOT/'data/robust129.json');ap.add_argument('--write',action='store_true');a=ap.parse_args()
    obj=main(a.input);print(json.dumps(obj,indent=2))
    data=(json.dumps(obj,indent=2)+'\n').encode();p=ROOT/'data/check_robust129.json'
    if a.write:p.write_bytes(data)
    elif a.input==ROOT/'data/robust129.json':assert data==p.read_bytes()

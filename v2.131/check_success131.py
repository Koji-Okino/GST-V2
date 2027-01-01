"""Separate exact checker: local rows, membership cells and reconstructed witnesses.
Does not import success131.py. Finite checks support the written all-distance proof.
"""
from pathlib import Path
from itertools import combinations,product,permutations
from math import comb
from fractions import Fraction as F
import argparse,json
from generate131 import cap
ROOT=Path(__file__).resolve().parent

def vectors(n,rows,k):
    for x in product(range(k+1),repeat=n):
        sums=[sum(x[i] for i in r) for r in rows]
        if min(sums)<k:continue
        protected={i for r,s in zip(rows,sums) if s==k for i in r}
        if all(not v or i in protected for i,v in enumerate(x)):yield x

def cells(k):
    b0=(k+1)**3-sum(comb(s+2,2) for s in range(k))
    b1=sum((h+1)*comb(k-h+2,2) for h in range(k+1));bi=sum(k-a+1 for a in range(k+1))
    e0=sum(comb(s+5,5) for s in range(k+1));e1=sum((t+1)*comb(t+2,2) for t in range(k+1));ei=sum(comb(t+2,2) for t in range(k+1))
    return (b0-bi,b1-bi,bi),(e0-ei,e1-ei,ei)
def counts(k):
    B,E=cells(k);G=(k+1)**2*sum(t+1 for t in range(k+1));names=('00','01','10','11')
    def cover(t):return G*sum(B[a]*E[b] for a in range(3) for b in range(3) if any((a==2 or a==int(n[0])) and (b==2 or b==int(n[1])) for n in t))
    unions={','.join(t):cover(t) for r in range(1,5) for t in combinations(names,r)}
    opt=[max(cover(t) for t in combinations(names,r)) for r in range(1,5)]
    return G,unions,opt

def main(path,local=True):
    db=json.loads(path.read_text());names=('00','01','10','11')
    assert db['version']=='v2.131' and db['doi']=='10.5281/zenodo.24938380'
    import re
    proof=(ROOT/'PROOF_en.md').read_text()
    prices={a:set(map(int,re.findall(r'\d+',b))) for a,b in re.findall(r'^\| (00|01|10|11) \| ([0-9, ]+) \|$',proof,re.M)}
    assert len(prices)==4
    nc=0
    if local:
        from mix116 import Q
        rows={frozenset(q for q in range(81,122) if Q[q]['answers'][i]!=Q[q]['answers'][j]) for i,j in combinations(range(42),2)}
        assert len(rows)==318
        rows={r for r in rows if not any(s<r for s in rows)};assert len(rows)==22
        for label,qs in [('A',[85,93]),('B',[84,98,99,100,101,102,103,104]),('C',[105,106,107]),('D',[111,112,113,114]),('E',[81,87,115,116,117,118,119,120,121])]:
            rr=[tuple(qs.index(i) for i in r) for r in rows if r&set(qs)]
            for k in range(1,5):
                X=list(vectors(len(qs),rr,k));nc+=(k+1)**len(qs);selected={}
                for nm in names:
                    twos=prices[nm]
                    costs=[sum((1+(q in twos))*v for q,v in zip(qs,x)) for x in X];lo=min(costs)
                    selected[nm]={i for i,v in enumerate(costs) if v==lo}
                if label in ('B','E'):
                    a=selected['00'];b=selected['10' if label=='B' else '01']
                    assert (len(a-b),len(b-a),len(a&b))==cells(k)[label=='E']
                elif label in ('A','C'):assert all(len(v)==k+1 for v in selected.values())
                else:assert all(len(v)==sum(t+1 for t in range(k+1)) for v in selected.values())
    encode=lambda v:[v.numerator,v.denominator]
    targets=[F(35,54),F(7,8),F(35,36),F(2464793,2512451),F(1)]
    expected=[[F(1),F(1),F(1),F(1)], [F(1,2),F(1),F(1),F(1)], [F(1,2),F(1,2),F(1),F(1)], [F(1,2),F(1,3),F(1),F(1)], [F(1,2),F(1,3),F(1,2),F(1)]]
    assert db['thresholds']==list(map(encode,targets))
    rebuilt={};assert len(db['series'])==1000
    laws=db['nested_laws'];assert len(laws)==5
    for law in laws:
        assert sum(F(*v['probability']) for v in law)==1
        assert all(sorted(v['order'])==list(names) and F(*v['probability'])>0 for v in law)
    for k,row in enumerate(db['series'],1):
        g,u,o=counts(k);rebuilt[k]=(g,u,o)
        assert row['k']==k and row['unions']==u and row['optima']==o
        allp=[]
        for z,law,minimum in zip(targets,laws,expected):
            probs=[sum((F(*v['probability']) for v in law if F(u[','.join(sorted(v['order'][:r]))],o[r-1])>=z),F(0)) for r in range(1,5)]
            assert all(a>=b for a,b in zip(probs,minimum));allp.append(list(map(encode,probs)))
        assert row['success_probabilities']==allp
    def ratio(k,t):
        g,u,o=rebuilt[k];return F(u[','.join(sorted(t))],o[len(t)-1])
    specs=[(1,targets[0],[3,24],F(1,2)),(2,targets[1],[1,6],F(1,2)),(2,targets[2],[1,2,6],F(1,3)),(3,targets[3],[2,26],F(1,2))]
    assert len(db['witnesses'])==4
    for rec,(r,t,ks,bound) in zip(db['witnesses'],specs):
        assert (rec['r'],rec['strict_threshold'],rec['distances'],rec['upper_bound'])==(r,encode(t),ks,encode(bound))
        actions=list(combinations(names,r));assert len(rec['rows'])==len(actions)
        for row,a in zip(rec['rows'],actions):
            vs=[ratio(k,a) for k in ks];bits=[int(v>t) for v in vs]
            assert sum(bits)<=1
            assert row==dict(action=list(a),ratios=list(map(encode,vs)),strict_success=bits)
    fixed=db['fixed_certificates']
    assert fixed['single_finite']==[encode(ratio(k,['10'])) for k in range(1,13)]
    assert fixed['pair_early']==[encode(ratio(k,['00','10'])) for k in range(1,4)]
    rec=fixed['triple_newton'];assert (rec['base'],rec['degree'],rec['finite_start'])==(26,10,13)
    def gap(k):
        g,u,o=rebuilt[k];n=2512451*u['00,01,10']-2464793*o[2];assert n%g==0;return n//g
    assert rec['finite']==[gap(k) for k in range(13,26)] and min(rec['finite'])>0
    values=[gap(k) for k in range(26,37)];co=[]
    while values:co.append(values[0]);values=[b-a for a,b in zip(values,values[1:])]
    assert co==rec['coefficients'] and co[0]==0 and min(co[1:])>0
    for k in range(26,1001):assert gap(k)==sum(c*comb(k-26,j) for j,c in enumerate(co) if j<=k-26)
    # Independently enumerate support restrictions at the finite witnesses.
    minimum=[1]
    assert all(any(ratio(k,[o[0]])<=targets[0] for k in (3,24)) for o in permutations(names))
    minimum.extend([2,2])
    assert len(db['nested_uniqueness'])==2
    for regime,rec in zip((4,5),db['nested_uniqueness']):
        one=[a for a in combinations(names,1) if any(ratio(k,a)>targets[2] for k in (3,24))]
        pairs=[a for a in combinations(names,2) if any(ratio(k,a)>targets[2] for k in (1,2,6))]
        triples=[a for a in combinations(names,3) if (all(ratio(k,a)>targets[2] for k in (2,26)) if regime==4 else any(ratio(k,a)>targets[3] for k in (2,26)))]
        allowed=[o for o in permutations(names) if (o[0],) in one and tuple(sorted(o[:2])) in pairs and tuple(sorted(o[:3])) in triples]
        ds=[int(o[0]=='00')+int(set(o[:3])=={'00','01','10'})-2*int(set(o[:2])=={'00','01'})-int(set(o[:2]) in [{'00','11'},{'01','10'}]) for o in allowed] if regime==5 else []
        keep=[o for o,d in zip(allowed,ds) if d==0] if ds else allowed
        if ds:assert min(ds)>=0
        assert rec['regime']==regime and rec['allowed_orders']==list(map(list,allowed)) and rec['nonnegative_D']==ds and rec['remaining_orders']==list(map(list,keep))
        A=[[1 for o in keep],[int(o[0]=='00') for o in keep],[int(set(o[:2])=={'00','01'}) for o in keep],[int(set(o[:2])=={'00','10'}) for o in keep]]
        rhs=[F(1),F(1,2),F(1,3),F(1,3)]
        if regime==5:A.append([int(set(o[:3])=={'00','01','10'}) for o in keep]);rhs.append(F(1,2))
        # Compute determinant of the first four rows by the Leibniz formula.
        det=0
        for perm in permutations(range(4)):
            term=(-1)**sum(perm[i]>perm[j] for i in range(4) for j in range(i+1,4))
            for i in range(4):term*=A[i][perm[i]]
            det+=term
        assert det!=0 and rec['rank']==4 and rec['unique'] is True
        assert rec['matrix']==A and rec['rhs']==list(map(encode,rhs))
        mass=[F(*v) for v in rec['masses']];assert len(mass)==len(keep)==4 and min(mass)>0
        assert all(sum(x*y for x,y in zip(row,mass))==v for row,v in zip(A,rhs))
        assert {tuple(v['order']):F(*v['probability']) for v in laws[regime-1]}==dict(zip(keep,mass))
        support=sum(v>0 for v in mass);assert rec['minimum_support']==support;minimum.append(support)
    assert db['minimum_order_counts']==minimum==[len(law) for law in laws]
    return dict(status='PASS',scope='author-side separate checker; no success131 import',local_candidate_vectors=nc,distances=1000,unions=15000,success_probabilities=20000,upper_witness_rows=20,newton_coefficients=11,nested_permutations=24,unique_intervals=[4,5],minimum_order_counts=minimum)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    cap();ap=argparse.ArgumentParser();ap.add_argument('--input',type=Path,default=ROOT/'data/success131.json');ap.add_argument('--write',action='store_true');ap.add_argument('--skip-local',action='store_true');a=ap.parse_args()
    obj=main(a.input,not a.skip_local);print(json.dumps(obj,indent=2))
    data=(json.dumps(obj,indent=2)+'\n').encode();p=ROOT/'data/check_success131.json'
    if a.write:p.write_bytes(data)
    elif a.input==ROOT/'data/success131.json' and not a.skip_local:assert p.read_bytes()==data

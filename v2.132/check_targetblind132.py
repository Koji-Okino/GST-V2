"""Separate exact checker: local rows, membership cells and reconstructed witnesses.
Does not import targetblind132.py. Finite checks support the written all-distance proof.
"""
from pathlib import Path
from itertools import combinations,product,permutations
from math import comb
from fractions import Fraction as F
import argparse,json
from generate132 import cap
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
from functools import lru_cache
@lru_cache(None)
def counts(k):
    B,E=cells(k);G=(k+1)**2*sum(t+1 for t in range(k+1));names=('00','01','10','11')
    def cover(t):return G*sum(B[a]*E[b] for a in range(3) for b in range(3) if any((a==2 or a==int(n[0])) and (b==2 or b==int(n[1])) for n in t))
    unions={','.join(t):cover(t) for r in range(1,5) for t in combinations(names,r)}
    opt=[max(cover(t) for t in combinations(names,r)) for r in range(1,5)]
    return G,unions,opt

def main(path,local=True):
    db=json.loads(path.read_text());names=('00','01','10','11')
    assert db['version']=='v2.132' and db['doi']=='10.5281/zenodo.24938398'
    import re
    proof=(ROOT/'PROOF_en.md').read_text(encoding='utf-8')
    prices={a:set(map(int,re.findall(r'\d+',b))) for a,b in re.findall(r'^\| (00|01|10|11) \| ([0-9, ]+) \|$',proof,re.M)}
    assert prices=={'00':{106,113,117},'01':{106,113,120},'10':{100,102,104,106,113,117},'11':{100,102,104,106,113,120}}
    nc=0
    if local:
        from mix116 import Q
        rows={frozenset(q for q in range(81,122) if Q[q]['answers'][i]!=Q[q]['answers'][j]) for i,j in combinations(range(42),2)}
        assert len(rows)==318
        rows={r for r in rows if not any(s<r for s in rows)};assert len(rows)==22
        assert {next(iter(r)) for r in rows if len(r)==1}=={86,89,90,91,92,94,97,108,110}
        assert set(range(81,122))-set.union(*(set(r) for r in rows))=={82,83,88,95,96,109}
        assert {tuple(sorted(r)) for r in rows if len(r)>1}=={(85,93),(99,100),(101,102),(103,104),(84,98,100,102,104),(105,106),(106,107),(111,113),(112,113,114),(87,117),(115,116,117,118),(118,120),(81,119,120,121)}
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
                    assert all(selected[nm]==(a if nm[int(label=='E')]=='0' else b) for nm in names)
                    assert (len(a-b),len(b-a),len(a&b))==cells(k)[label=='E']
                elif label in ('A','C'):assert all(len(v)==k+1 for v in selected.values())
                else:assert all(len(v)==sum(t+1 for t in range(k+1)) for v in selected.values())
    encode=lambda v:[v.numerator,v.denominator]
    assert db['status']=='PASS' and db['date']=='2026-12-09'
    assert db['predecessor_zip_sha256']=='2074c14626cb4dacbd4e7b59a44760fd51c2def3b2fceea739b9c895362f4177'
    eta=[F(2,3),F(6,11),F(2,3),F(1)]
    targets=[[F(35,54),F(1)],[F(7,8),F(35,36),F(1)],[F(2464793,2512451),F(1)],[F(1)]]
    def enc(xs):return list(map(encode,xs))
    assert db['competitive_ratios']==enc(eta) and db['endpoint_targets']==list(map(enc,targets))
    def ratio(k,a):
        g,u,o=counts(k)
        return F(u[','.join(sorted(a))],o[len(a)-1])
    assert len(db['upper_certificates'])==3
    support=[]
    for r,ks in enumerate([[24,3],[6,2,1],[2,26]],1):
        row=db['upper_certificates'][r-1];z=targets[r-1]
        prices=[F(1,j+1) for j in range(len(z))]
        weights=[v/sum(prices) for v in prices]
        assert row['r']==r and row['dual_weights']==enc(weights) and row['bound']==encode(1/sum(prices))==encode(eta[r-1])
        assert row['witnesses']==[dict(k=k,rho=encode(t),benchmark=encode(p)) for k,t,p in zip(ks,z,prices)]
        actions=list(combinations(names,r));assert len(row['rows'])==len(actions)
        winners=[set() for _ in ks]
        for a,rec in zip(actions,row['rows']):
            vals=[ratio(k,a) for k in ks];bits=[int(v>=t) for v,t in zip(vals,z)]
            for j,b in enumerate(bits):
                if b:winners[j].add(a)
            assert sum(bits)<=1
            scores=[b/p for b,p in zip(bits,prices)]
            assert rec==dict(action=list(a),coverage_ratios=enc(vals),success=bits,normalized_scores=enc(scores),weighted_score=encode(sum(x*y for x,y in zip(scores,weights))))
        assert list(map(len,winners))==([1,1,2] if r==2 else [1,1])
        support.append(set.union(*winners))
    orders=[o for o in permutations(names) if all(tuple(sorted(o[:r])) in support[r-1] for r in range(1,4))]
    s=db['nested'];assert s['orders']==list(map(list,orders)) and len(orders)==7
    A=[[1]*7,[int(o[0]=='00') for o in orders]]
    for a in [('00','01'),('00','10'),('00','01','10')]:
        A.append([int(set(o[:len(a)])==set(a)) for o in orders])
    b=[F(1),F(1,3),F(3,11),F(6,11),F(2,3)]
    assert A==s['matrix'] and enc(b)==s['rhs']
    from math import prod
    def det(M):
        return sum((-1)**sum(p[i]>p[j] for i,j in combinations(range(5),2))*prod(M[i][p[i]] for i in range(5)) for p in permutations(range(5)))
    # Every vertex of Ax=b, x>=0 has a basis among these 21 column sets.
    vertices=set();nonzero=0
    for cols in combinations(range(7),5):
        M=[[row[j] for j in cols] for row in A];d=det(M)
        if not d:continue
        nonzero+=1;x=[F(0)]*7
        for j,h in enumerate(cols):
            R=[row.copy() for row in M]
            for i in range(5):R[i][j]=b[i]
            x[h]=det(R)/d
        if min(x)>=0:vertices.add(tuple(x))
    assert nonzero and s['rank']==5 and len(vertices)==3
    assert s['parameter_constraints']=='t>=0, u>=0, t+u<=2/33'
    assert len(s['vertices'])==3 and len(s['affine_mass'])==7
    laws=[]
    for v in s['vertices']:
        x=tuple(F(*p) for p in v['mass']);laws.append(x)
        assert x in vertices and v['t']==encode(x[1]) and v['u']==encode(x[2])
        assert v['positive_orders']==sum(y>0 for y in x)==5
        assert all(len(row)==3 and sum(F(*p)*z for p,z in zip(row,[1,x[1],x[2]]))==y for row,y in zip(s['affine_mass'],x))
    assert set(laws)==vertices and [(x[1]*33,x[2]*33) for x in laws]==[(0,0),(2,0),(0,2)]
    assert s['minimum_support']==5 and s['minimum_laws']==3
    assert s['always_positive_orders']==[i for i in range(7) if all(x[i]>0 for x in laws)]==[0,4,5,6]
    assert s['remaining_order_mass']==[2,33] and all(sum(x[1:4])==F(2,33) for x in laws)
    assert s['edge_interior_support']==6 and s['triangle_interior_support']==7
    assert all(sum(a+b>0 for a,b in zip(x,y))==6 for x,y in combinations(laws,2))
    laws.append(tuple(sum(v)/3 for v in zip(*laws)));assert min(laws[-1])>0
    def newton(values):
        return [sum((-1)**(j-i)*comb(j,i)*values[i] for i in range(j+1)) for j in range(11)]
    gaps={}
    for r in range(1,5):
        for a in combinations(names,r):
            key=','.join(a);v=[]
            for k in range(13,24):
                g,u,o=counts(k);n=o[r-1]-u[key];assert n%g==0;v.append(n//g)
            gaps[key]=newton(v);assert min(gaps[key])>=0
    assert db['normalized_gap_newton_at_13']==gaps
    assert {a for a,c in gaps.items() if not any(c)}=={'10','00,10','00,10,11','00,01,10,11'}
    fixed=db['fixed_certificates']
    assert fixed['single']==enc([ratio(k,['10']) for k in range(1,13)])
    assert fixed['pair']==enc([ratio(k,['00','10']) for k in range(1,4)])
    def gap(k):
        g,u,o=counts(k);v=2512451*u['00,01,10']-2464793*o[2];assert v%g==0;return v//g
    co=newton([gap(k) for k in range(26,37)])
    assert co[0]==0 and min(co[1:])>0
    assert fixed['triple']==dict(base=26,degree=10,finite_start=13,finite=[gap(k) for k in range(13,26)],coefficients=co)
    assert min(fixed['triple']['finite'])>0
    assert len(db['series'])==1000
    minima=[[[F(2)]*len(z) for z in targets] for _ in laws]
    eq=[[[] for _ in targets] for _ in laws]
    for k,row in enumerate(db['series'],1):
        g,u,o=counts(k);assert row['k']==k and row['unions']==u and row['optima']==o
        probs=[[] for _ in laws]
        for r,z in enumerate(targets,1):
            rs=[ratio(k,a[:r]) for a in orders]
            for j,t in enumerate(z):
                for l,x in enumerate(laws):
                    p=sum((w for w,v in zip(x,rs) if v>=t),F(0))
                    assert p*(j+1)>=eta[r-1]
                    if p*(j+1)==eta[r-1] and len(eq[l][r-1])<6:eq[l][r-1].append(dict(k=k,rho=encode(t),success=encode(p)))
                    probs[l].append(encode(p));minima[l][r-1][j]=min(minima[l][r-1][j],p)
        assert row['success']==probs
    assert all(v==[[e/(j+1) for j in range(len(z))] for e,z in zip(eta,targets)] for v in minima)
    assert db['finite_scan']==dict(distances=1000,laws=4,normalized_checks=32000,minimum_ratios=[enc(eta)]*4,endpoint_minimum_success=[list(map(enc,v)) for v in minima],equality_examples=eq)
    return dict(status='PASS',scope='Separate author-side implementation',local_candidate_vectors=nc,distances=1000,unions=15000,success_probabilities=32000,upper_action_rows=14,gap_coefficients=165,triple_coefficients=11,permutations=24,bases=21,nonsingular=nonzero,vertices=3,minimum_support=5)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    cap();ap=argparse.ArgumentParser();ap.add_argument('--input',type=Path,default=ROOT/'data/targetblind132.json');ap.add_argument('--write',action='store_true');a=ap.parse_args()
    obj=main(a.input);print(json.dumps(obj,indent=2))
    data=(json.dumps(obj,indent=2)+'\n').encode();p=ROOT/'data/check_targetblind132.json'
    if a.write:p.write_bytes(data)
    else:assert p.read_bytes()==data

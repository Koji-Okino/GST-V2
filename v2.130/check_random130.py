"""Separate exact checker: local rows, membership cells and reconstructed witnesses.
Does not import random130.py. Finite checks support the written all-distance proof.
"""
from pathlib import Path
from itertools import combinations,product,permutations
from math import comb
from fractions import Fraction as F
import argparse,json
from generate130 import cap
ROOT=Path(__file__).resolve().parent

def vectors(n,rows,k):
    for x in product(range(k+1),repeat=n):
        sums=[sum(x[i] for i in r) for r in rows]
        if min(sums)<k:continue
        protected={i for r,s in zip(rows,sums) if s==k for i in r}
        if all(not v or i in protected for i,v in enumerate(x)):yield x

def cells(k):
    b0=sum(max(0,k+1-max(0,k-a-b)) for a in range(k+1) for b in range(k+1))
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
    assert db['version']=='v2.130' and db['doi']=='10.5281/zenodo.24891524'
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
                    twos={106,113,117 if nm[1]=='0' else 120}|({100,102,104} if nm[0]=='1' else set())
                    costs=[sum((1+(q in twos))*v for q,v in zip(qs,x)) for x in X];lo=min(costs)
                    selected[nm]={i for i,v in enumerate(costs) if v==lo}
                if label in ('B','E'):
                    a=selected['00'];b=selected['10' if label=='B' else '01']
                    assert (len(a-b),len(b-a),len(a&b))==cells(k)[label=='E']
                elif label in ('A','C'):assert all(len(v)==k+1 for v in selected.values())
                else:assert all(len(v)==sum(t+1 for t in range(k+1)) for v in selected.values())
    support=[[['00'],['10']],[['00','10'],['01','10']],[['00','01','10'],['00','10','11']]]
    assert db['supports']==support
    p=list(map(lambda v:F(*v),db['first_probabilities']));rho=list(map(lambda v:F(*v),db['guarantees']))
    assert p==[F(19,73),F(705640,943577),F(50249020,60106283)]
    assert rho==[F(54,73),F(855372,943577),F(59153123,60106283),F(1)]
    enc=lambda v:[v.numerator,v.denominator]
    assert [r['k'] for r in db['series']]==list(range(1,201))
    rebuilt={};eq=[[] for _ in range(4)]
    for row in db['series']:
        k=row['k'];G,U,O=counts(k);rebuilt[k]=(G,U,O)
        assert row['unions']==U and row['optima']==O
        ex=[(p[i]*U[','.join(support[i][0])]+(1-p[i])*U[','.join(support[i][1])])/O[i] for i in range(3)]+[F(1)]
        assert row['expected_ratios']==list(map(enc,ex))
        for i,v in enumerate(ex):
            assert v>=rho[i]
            if v==rho[i]:eq[i].append(k)
    assert eq[:3]==[[3],[1,15],[2,26]] and eq[3]==list(range(1,201))
    def ratio(k,t):
        if k is None:return F(int('10' in t))
        _,u,o=rebuilt[k];return F(u[','.join(t)],o[len(t)-1])
    assert len(db['dual'])==3
    for r,record in enumerate(db['dual'],1):
        assert record['r']==r and record['distances']==[[3,None],[1,15],[2,26]][r-1]
        x,y=record['distances'];a,b=support[r-1];ax,bx,ay,by=[ratio(k,t) for k,t in [(x,a),(x,b),(y,a),(y,b)]]
        pp=(by-bx)/(ax-bx-ay+by);lam=(by-ay)/(ax-ay-bx+by)
        assert pp==p[r-1] and enc(lam)==record['first_probability'] and 0<lam<1
        assert pp*ax+(1-pp)*bx==rho[r-1]
        assert [row['names'] for row in record['rows']]==list(map(list,combinations(names,r)))
        for row in record['rows']:
            t=row['names'];v1=ratio(x,t);v2=ratio(y,t);v=lam*v1+(1-lam)*v2;slack=rho[r-1]-v
            assert row==dict(names=t,at_first=enc(v1),at_second=enc(v2),score=enc(v),slack=enc(slack))
            assert slack>=0 and (slack==0)==(t in support[r-1])
    for label,base,start,coeffs,den,num,sel,r in [
        ('pair_newton',15,4,11,237937,149732,'01,10',2),
        ('triple_newton',26,13,11,2512451,2464793,'00,01,10',3)]:
        rec=db[label];co=rec['coefficients'];assert rec['base']==base and rec['degree']==10 and len(co)==coeffs
        assert co[0]==0 and all(c>0 for c in co[1:])
        diffs=[]
        values=[(den*rebuilt[k][1][sel]-num*rebuilt[k][2][r-1])//rebuilt[k][0] for k in range(base,base+11)]
        while values:diffs.append(values[0]);values=[b-a for a,b in zip(values,values[1:])]
        assert diffs==co
        finite=[]
        for k in range(start,201):
            G,U,O=rebuilt[k];n=den*U[sel]-num*O[r-1];assert n%G==0;value=n//G
            if k<base:finite.append(dict(k=k,gap=value));assert value>0
            else:assert value==sum(c*comb(k-base,j) for j,c in enumerate(co) if j<=k-base)
        assert rec['finite']==finite
    assert db['single_finite']==[dict(k=k,ratio=enc(ratio(k,['10']))) for k in range(1,13)]
    assert db['pair_initial']==[dict(k=k,ratio=db['series'][k-1]['expected_ratios'][1]) for k in range(1,4)]
    assert db['triple_initial']==[dict(k=k,ratio=enc(ratio(k,support[2][1]))) for k in range(1,13)]
    a,b,c=p;lo=max(F(0),a+c-1);hi=min(a,b+c-1);ns=db['nested']
    assert ns['lower']==enc(lo) and ns['upper']==enc(hi) and ns['minimum_support']==4
    orders=[list(o) for o in permutations(names) if all(sorted(o[:r]) in support[r-1] for r in range(1,4))]
    assert ns['orders']==orders and len(orders)==5
    assert [r['t'] for r in ns['examples']]==list(map(enc,[lo,(lo+hi)/2,hi]))
    assert 0<lo<hi==a<b+c-1 and 0<1-b
    for rec in ns['examples']:
        t=F(*rec['t']);mass=list(map(lambda x:F(*x),rec['mass']))
        assert mass==[t,a-t,b+c-1-t,1-c-a+t,1-b] and sum(mass)==1 and min(mass)>=0
        marg=[]
        for r in range(1,4):
            mm={','.join(s):sum(v for o,v in zip(orders,mass) if sorted(o[:r])==s) for s in support[r-1]}
            assert list(mm.values())==[p[r-1],1-p[r-1]];marg.append({s:enc(v) for s,v in mm.items()})
        assert rec['marginals']==marg and rec['support']==sum(v>0 for v in mass)
    return dict(status='PASS',scope='author-side separate checker; no random130 import',local_candidate_vectors=nc,distances=200,unions=3000,dual_collections=14,newton_coefficients=22,nested_permutations=24)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    cap();ap=argparse.ArgumentParser();ap.add_argument('--input',type=Path,default=ROOT/'data/random130.json');ap.add_argument('--write',action='store_true');ap.add_argument('--skip-local',action='store_true');a=ap.parse_args()
    obj=main(a.input,not a.skip_local);print(json.dumps(obj,indent=2))
    data=(json.dumps(obj,indent=2)+'\n').encode();p=ROOT/'data/check_random130.json'
    if a.write:p.write_bytes(data)
    elif a.input==ROOT/'data/random130.json' and not a.skip_local:assert p.read_bytes()==data

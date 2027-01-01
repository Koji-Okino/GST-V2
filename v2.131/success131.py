"""Exact certificates for coverage-target success probabilities.
All calculations are author-side. The finite scan supplements the written
all-distance argument; it does not replace that argument.
"""
from fractions import Fraction as F
from itertools import combinations,permutations
from math import comb
import json
from pathlib import Path
NAMES=('00','01','10','11')
G1=F(35,54);G2=F(7,8);G3=F(2464793,2512451);H=F(35,36)
def factors(k):
 return ((k+1)**2*comb(k+2,2),((k+1)**3-comb(k+2,3),comb(k+4,4),comb(k+2,2)),(comb(k+6,6),(k+1)*(k+2)*(k+3)*(3*k+4)//24,comb(k+3,3)))
def coverage(k,t):
 g,bs,es=factors(k)
 def ix(v,i):return int(v[0][i]) if len({a[i] for a in v})==1 else 2
 return g*sum((-1)**(j+1)*bs[ix(u,0)]*es[ix(u,1)] for j in range(1,len(t)+1) for u in combinations(t,j))
def opt(k,r):
 g,(b0,b1,bi),(e0,e1,ei)=factors(k);b=b0+b1-bi;e=e0+e1-ei
 return g*(max(b0,b1)*e0 if r==1 else b0*e0+b1*e1-bi*ei if r==2 and k==1 else b0*e if r==2 and k<=3 else b*e0 if r==2 else b*e-(min(b0,b1)-bi)*(e1-ei) if r==3 else b*e)
def ratio(k,t):return F(coverage(k,t),opt(k,len(t)))
def enc(x):return [x.numerator,x.denominator]
def best(r,z):
 if r==1:return F(1) if z<=G1 else F(1,2)
 if r==2:return F(1) if z<=G2 else F(1,2) if z<=H else F(1,3)
 if r==3:return F(1) if z<=G3 else F(1,2)
 return F(1)
LAWS=[
 [(('10','00','01','11'),F(1))],
 [(('00','10','01','11'),F(1,2)),(('10','00','01','11'),F(1,2))],
 [(('00','01','10','11'),F(1,2)),(('10','00','01','11'),F(1,2))],
 [(('00','01','10','11'),F(1,3)),(('10','01','00','11'),F(1,3)),(('00','10','01','11'),F(1,6)),(('10','00','01','11'),F(1,6))],
 [(('00','01','10','11'),F(1,3)),(('00','11','10','01'),F(1,6)),(('10','01','00','11'),F(1,6)),(('10','00','11','01'),F(1,3))]]

def solve_unique(A,b):
    """Exact rectangular Gauss-Jordan elimination; require a unique solution."""
    rows=[[F(x) for x in a]+[F(v)] for a,v in zip(A,b)];n=len(A[0]);piv=[]
    for col in range(n):
        pos=next((i for i in range(len(piv),len(rows)) if rows[i][col]),None)
        if pos is None:continue
        j=len(piv);rows[j],rows[pos]=rows[pos],rows[j];v=rows[j][col]
        rows[j]=[x/v for x in rows[j]]
        for i in range(len(rows)):
            if i!=j:
                v=rows[i][col];rows[i]=[x-v*y for x,y in zip(rows[i],rows[j])]
        piv.append(col)
    assert all(any(r[:n]) or not r[n] for r in rows)
    assert len(piv)==n
    x=[F(0)]*n
    for i,col in enumerate(piv):x[col]=rows[i][-1]
    return x,len(piv)

def nested_certificate(regime):
    one=[('00',),('10',)];pairs=[('00','01'),('00','10'),('00','11'),('01','10')]
    triples=[('00','01','10')] if regime==4 else [('00','01','10'),('00','10','11')]
    orders=[o for o in permutations(NAMES) if tuple(o[:1]) in one and tuple(sorted(o[:2])) in pairs and tuple(sorted(o[:3])) in triples]
    original=orders[:];Ds=[]
    if regime==5:
        Ds=[int(o[0]=='00')+int(set(o[:3])=={'00','01','10'})-2*int(set(o[:2])=={'00','01'})-int(set(o[:2]) in [{'00','11'},{'01','10'}]) for o in orders]
        assert min(Ds)>=0
        # Its expectation follows from the active marginal equations.
        assert F(1,2)+F(1,2)-2*F(1,3)-F(1,3)==0
        orders=[o for o,d in zip(orders,Ds) if d==0]
    functions=[lambda o:1,lambda o:int(o[0]=='00'),lambda o:int(set(o[:2])=={'00','01'}),lambda o:int(set(o[:2])=={'00','10'})]
    rhs=[F(1),F(1,2),F(1,3),F(1,3)]
    if regime==5:
        functions.append(lambda o:int(set(o[:3])=={'00','01','10'}));rhs.append(F(1,2))
    A=[[f(o) for o in orders] for f in functions]
    masses,rank=solve_unique(A,rhs)
    assert all(p>0 for p in masses)
    assert dict(zip(orders,masses))==dict(LAWS[regime-1])
    return dict(regime=regime,allowed_orders=original,nonnegative_D=Ds,remaining_orders=orders,matrix=A,rhs=list(map(enc,rhs)),rank=rank,masses=list(map(enc,masses)),minimum_support=sum(p>0 for p in masses),unique=True)

def check():
    assert 0<G1<G2<H<G3<1
    witnesses=[]
    for r,t,ks,bound in [(1,G1,[3,24],F(1,2)),(2,G2,[1,6],F(1,2)),(2,H,[1,2,6],F(1,3)),(3,G3,[2,26],F(1,2))]:
        rows=[]
        for a in combinations(NAMES,r):
            vs=[ratio(k,a) for k in ks];bits=[int(v>t) for v in vs]
            assert sum(bits)<=1
            rows.append(dict(action=a,ratios=list(map(enc,vs)),strict_success=bits))
        witnesses.append(dict(r=r,strict_threshold=enc(t),distances=ks,upper_bound=enc(bound),rows=rows))
    # Exact fixed guarantees; the last one has a degree-ten tail certificate.
    singles=[enc(ratio(k,('10',))) for k in range(1,13)]
    assert min(F(*v) for v in singles)==G1
    pair_early=[enc(ratio(k,('00','10'))) for k in range(1,4)]
    assert min(F(*v) for v in pair_early)==G2
    def Q(k):
        g,(b0,b1,i),(e0,e1,j)=factors(k);be=(b0+b1-i)*(e0+e1-j)
        a=be-(b1-i)*(e1-j);d=be-(b0-i)*(e1-j)
        return G3.denominator*a-G3.numerator*d
    finite=[Q(k) for k in range(13,26)];assert min(finite)>0
    vals=[Q(k) for k in range(26,37)];coeff=[]
    while vals:coeff.append(vals[0]);vals=[b-a for a,b in zip(vals,vals[1:])]
    assert coeff[0]==0 and min(coeff[1:])>0
    for k in range(26,1001):assert Q(k)==sum(c*comb(k-26,j) for j,c in enumerate(coeff) if j<=k-26)
    # Additional support exclusions used throughout regime 4 and regime 5.
    assert all(sum(ratio(k,(a,))>H for k in (3,24))==int(a in ('00','10')) for a in NAMES)
    assert all(any(ratio(k,a)<=H for k in (2,26)) for a in combinations(NAMES,3) if a!=('00','01','10'))
    certificates=[nested_certificate(4),nested_certificate(5)]
    thresholds=[G1,G2,H,G3,F(1)];series=[]
    for k in range(1,1001):
        unions={','.join(a):coverage(k,a) for r in range(1,5) for a in combinations(NAMES,r)}
        optima=[opt(k,r) for r in range(1,5)]
        for r in range(1,5):assert optima[r-1]==max(coverage(k,a) for a in combinations(NAMES,r))
        assert max(ratio(k,('00',)),ratio(k,('10',)))==1
        assert max(ratio(k,('00','01')),ratio(k,('00','10')))>=H
        assert max(ratio(k,('00','01')),ratio(k,('00','10')),ratio(k,('01','10')))==1
        assert max(ratio(k,('00','01','10')),ratio(k,('00','10','11')))==1
        probabilities=[]
        for law,z in zip(LAWS,thresholds):
            assert sum(p for _,p in law)==1
            pp=[]
            for r in range(1,5):
                p=sum((p for o,p in law if ratio(k,tuple(sorted(o[:r])))>=z),F(0))
                assert p>=best(r,z),(k,r,z,p)
                pp.append(enc(p))
            probabilities.append(pp)
        series.append(dict(k=k,unions=unions,optima=optima,success_probabilities=probabilities))
    # A one-order law has 0 success at one of the two singleton witnesses above G1.
    deterministic_impossible=all(min(int(ratio(k,(o[0],))>G1) for k in (3,24))==0 for o in permutations(NAMES))
    assert deterministic_impossible
    minimum=[len(LAWS[0]),2 if deterministic_impossible else None,2 if deterministic_impossible else None]+[c['minimum_support'] for c in certificates]
    assert minimum==[len(law) for law in LAWS]
    return dict(status='PASS',version='v2.131',doi='10.5281/zenodo.24938380',thresholds=list(map(enc,thresholds)),witnesses=witnesses,
      fixed_certificates=dict(single_finite=singles,pair_early=pair_early,triple_newton=dict(base=26,degree=10,finite_start=13,finite=finite,coefficients=coeff)),
      nested_laws=[[dict(order=o,probability=enc(p)) for o,p in law] for law in LAWS],nested_uniqueness=certificates,minimum_order_counts=minimum,
      series=series,finite_distances=len(series),finite_scan_role='supplement to written all-distance proof',review_status='confirmation draft; external review pending')

if __name__=='__main__':
    import argparse
    from generate131 import cap
    if not __debug__:raise RuntimeError('Enable assertions')
    cap();ap=argparse.ArgumentParser();ap.add_argument('--write',action='store_true');a=ap.parse_args()
    obj=check();out=(json.dumps(obj,indent=2)+'\n').encode();p=Path(__file__).parent/'data/success131.json'
    if a.write:p.write_bytes(out)
    else:assert p.read_bytes()==out
    print('PASS 1000 distances, 15000 unions, 20000 success probabilities; exact finite upper witnesses and degree-ten all-distance certificate')
    print('Minimum order counts',obj['minimum_order_counts'])
    for c in obj['nested_uniqueness']:print('Unique regime',c['regime'],'allowed',len(c['allowed_orders']),'rank',c['rank'],'positive masses',c['masses'])

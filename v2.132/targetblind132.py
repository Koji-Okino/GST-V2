"""Exact certificates for the target-oblivious problem, GST v2.132."""
from generate132 import cap
from fractions import Fraction as F
from itertools import combinations,permutations
from math import comb
from pathlib import Path
import json,argparse,hashlib
NAMES=('00','01','10','11')
G1=F(35,54);G2=F(7,8);H=F(35,36);G3=F(2464793,2512451)
RATIOS=[F(2,3),F(6,11),F(2,3),F(1)]

def factors(k):
    return ((k+1)**2*comb(k+2,2),
      ((k+1)**3-comb(k+2,3),comb(k+4,4),comb(k+2,2)),
      (comb(k+6,6),(k+1)*(k+2)*(k+3)*(3*k+4)//24,comb(k+3,3)))

def coverage(k,t):
    g,bs,es=factors(k)
    def ix(u,i):return int(u[0][i]) if len({a[i] for a in u})==1 else 2
    return g*sum((-1)**(j+1)*bs[ix(u,0)]*es[ix(u,1)] for j in range(1,len(t)+1) for u in combinations(t,j))

def opt(k,r):
    g,(b0,b1,i),(e0,e1,j)=factors(k);b=b0+b1-i;e=e0+e1-j
    return g*(max(b0,b1)*e0 if r==1 else b0*e0+b1*e1-i*j if r==2 and k==1 else b0*e if r==2 and k<=3 else b*e0 if r==2 else b*e-(min(b0,b1)-i)*(e1-j) if r==3 else b*e)

def ratio(k,t):return F(coverage(k,t),opt(k,len(t)))
def enc(x):return [x.numerator,x.denominator]
def benchmark(r,rho):
    if r==1:return F(1) if rho<=G1 else F(1,2)
    if r==2:return F(1) if rho<=G2 else F(1,2) if rho<=H else F(1,3)
    if r==3:return F(1) if rho<=G3 else F(1,2)
    return F(1)

# At each stage only the right endpoints of the benchmark's constant intervals
# need be considered. The target and distance are independent of the draw.
ENDPOINTS=[[G1,F(1)],[G2,H,F(1)],[G3,F(1)],[F(1)]]
SPEC=[(1,[(24,G1),(3,F(1))],[F(2,3),F(1,3)]),
      (2,[(6,G2),(2,H),(1,F(1))],[F(6,11),F(3,11),F(2,11)]),
      (3,[(2,G3),(26,F(1))],[F(2,3),F(1,3)])]

def solve_unique(A,b):
    n=len(A[0]);rows=[[F(x) for x in a]+[F(v)] for a,v in zip(A,b)];piv=[]
    for col in range(n):
        pos=next((i for i in range(len(piv),len(rows)) if rows[i][col]),None)
        if pos is None:continue
        q=len(piv);rows[q],rows[pos]=rows[pos],rows[q];z=rows[q][col];rows[q]=[x/z for x in rows[q]]
        for i in range(len(rows)):
            if i!=q:
                z=rows[i][col];rows[i]=[x-z*y for x,y in zip(rows[i],rows[q])]
        piv.append(col)
    assert len(piv)==n and all(any(row[:n]) or row[-1]==0 for row in rows)
    result=[F(0)]*n
    for i,c in enumerate(piv):result[c]=rows[i][-1]
    return result

def nested_certificate():
    pairs=[('00','01'),('00','10'),('00','11'),('01','10')]
    triples=[('00','01','10'),('00','10','11')]
    orders=[o for o in permutations(NAMES) if o[0] in ('00','10') and tuple(sorted(o[:2])) in pairs and tuple(sorted(o[:3])) in triples]
    assert len(orders)==7
    funcs=[lambda o:1,lambda o:int(o[0]=='00'),lambda o:int(set(o[:2])=={'00','01'}),lambda o:int(set(o[:2])=={'00','10'}),lambda o:int(set(o[:3])=={'00','01','10'})]
    matrix=[[f(o) for o in orders] for f in funcs];rhs=[F(1),F(1,3),F(3,11),F(6,11),F(2,3)]
    # The second and third orders are the free variables t and u.
    free=[1,2];dependent=[i for i in range(7) if i not in free]
    def solve(t,u):
        vals=[F(0)]*7;vals[1]=t;vals[2]=u
        A=[[row[i] for i in dependent] for row in matrix]
        b=[v-row[1]*t-row[2]*u for v,row in zip(rhs,matrix)]
        for i,v in zip(dependent,solve_unique(A,b)):vals[i]=v
        assert all(sum(a*x for a,x in zip(row,vals))==v for row,v in zip(matrix,rhs))
        return vals
    c=solve(F(0),F(0));dt=[a-b for a,b in zip(solve(F(1),F(0)),c)];du=[a-b for a,b in zip(solve(F(0),F(1)),c)]
    expected=[(F(3,11),0,0),(F(0),1,0),(F(0),0,1),(F(2,33),-1,-1),(F(3,11),-2,-1),(F(3,11),1,0),(F(4,33),1,1)]
    assert list(zip(c,dt,du))==expected
    vertices=[(F(0),F(0)),(F(2,33),F(0)),(F(0),F(2,33))]
    vv=[solve(t,u) for t,u in vertices]
    assert all(min(v)>=0 and sum(v)==1 for v in vv)
    always=[i for i in range(7) if min(v[i] for v in vv)>0]
    rest=[i for i in range(7) if i not in always]
    assert always==[0,4,5,6] and rest==[1,2,3]
    assert all(sum(v[i] for i in rest)==F(2,33) for v in vv)
    minimum=len(always)+1
    assert minimum==5 and all(sum(x>0 for x in v)==minimum for v in vv)
    # Interior and edge supports; strict positivity follows from affine forms.
    interior=solve(F(1,99),F(1,99));assert sum(x>0 for x in interior)==7
    for t,u in [(F(1,33),F(0)),(F(0),F(1,33)),(F(1,33),F(1,33))]:assert sum(x>0 for x in solve(t,u))==6
    return dict(orders=orders,matrix=matrix,rhs=list(map(enc,rhs)),rank=5,
      affine_mass=[[enc(a),enc(b),enc(c)] for a,b,c in zip(c,dt,du)],
      parameter_constraints='t>=0, u>=0, t+u<=2/33',
      vertices=[dict(t=enc(t),u=enc(u),mass=list(map(enc,v)),positive_orders=sum(x>0 for x in v)) for (t,u),v in zip(vertices,vv)],
      always_positive_orders=always,remaining_order_mass=enc(F(2,33)),minimum_support=minimum,
      minimum_laws=len(vertices),edge_interior_support=6,triangle_interior_support=7)

def check():
    upper=[]
    # For k>=13 use the fixed maximizers below. All normalized gaps have
    # degree at most 10. Take forward differences through degree 10.
    best=[('10',),('00','10'),('00','10','11'),NAMES]
    gaps={}
    for r,chosen in enumerate(best,1):
        for a in combinations(NAMES,r):
            differences=[]
            for k in range(13,24):
                g=factors(k)[0]
                assert coverage(k,chosen)==opt(k,r)
                gap=coverage(k,chosen)-coverage(k,a)
                assert gap%g==0
                differences.append(gap//g)
            cc=[]
            while differences:
                cc.append(differences[0])
                differences=[y-x for x,y in zip(differences,differences[1:])]
            assert min(cc)>=0 and (cc[0]>0)==(a!=chosen)
            gaps[','.join(a)]=cc
    assert len(gaps)==15
    assert [factors(k)[1][:2] for k in [12,13]]==[(1833,1820),(2289,2380)]
    for r,witnesses,weights in SPEC:
        assert sum(weights)==1 and min(weights)>0
        rows=[]
        for a in combinations(NAMES,r):
            values=[ratio(k,a) for k,rho in witnesses]
            indicators=[int(v>=rho) for v,(_,rho) in zip(values,witnesses)]
            scores=[F(bit)/benchmark(r,rho) for bit,(_,rho) in zip(indicators,witnesses)]
            dual=sum(w*s for w,s in zip(weights,scores));assert dual<=RATIOS[r-1]
            rows.append(dict(action=a,coverage_ratios=list(map(enc,values)),success=indicators,normalized_scores=list(map(enc,scores)),weighted_score=enc(dual)))
        upper.append(dict(r=r,witnesses=[dict(k=k,rho=enc(rho),benchmark=enc(benchmark(r,rho))) for k,rho in witnesses],dual_weights=list(map(enc,weights)),bound=enc(RATIOS[r-1]),rows=rows))
    # Reconstruct all support and marginal masses forced by the sharp upper bounds.
    assert [[row['action'] for row in q['rows'] if F(*row['weighted_score'])==F(*q['bound'])] for q in upper]==[[('00',),('10',)],[('00','01'),('00','10'),('00','11'),('01','10')],[('00','01','10'),('00','10','11')]]
    nested=nested_certificate()
    # Exact deterministic triple certificate from inherited counts, independently
    # regenerated here as forward differences with an explicit degree-ten bound.
    def Q(k):
        g,(b0,b1,i),(e0,e1,j)=factors(k);be=(b0+b1-i)*(e0+e1-j)
        return 2512451*(be-(b1-i)*(e1-j))-2464793*(be-(b0-i)*(e1-j))
    finite=[Q(k) for k in range(13,26)];assert min(finite)>0
    vals=[Q(k) for k in range(26,37)];coeff=[]
    while vals:coeff.append(vals[0]);vals=[b-a for a,b in zip(vals,vals[1:])]
    assert coeff[0]==0 and min(coeff[1:])>0
    single=[ratio(k,('10',)) for k in range(1,13)];assert min(single)==G1
    pair=[ratio(k,('00','10')) for k in range(1,4)];assert min(pair)==G2
    # Test all three extreme nested laws and one interior law at every relevant
    # target endpoint. Convexity then covers the parameter triangle.
    laws=[[F(*x) for x in v['mass']] for v in nested['vertices']]
    laws.append([sum(v[i] for v in laws)/3 for i in range(7)])
    minima=[[F(10)]*4 for _ in laws];endpoint_minima=[[[F(10)]*len(z) for z in ENDPOINTS] for _ in laws]
    equality=[[[ ] for _ in range(4)] for _ in laws]
    series=[]
    for k in range(1,1001):
        counts={','.join(a):coverage(k,a) for r in range(1,5) for a in combinations(NAMES,r)}
        results=[[] for _ in laws]
        series.append(dict(k=k,unions=counts,optima=[opt(k,r) for r in range(1,5)],success=results))
        for r in range(1,5):assert opt(k,r)==max(coverage(k,a) for a in combinations(NAMES,r))
        if k>=26:assert Q(k)==sum(c*comb(k-26,j) for j,c in enumerate(coeff) if j<=k-26)
        for l,masses in enumerate(laws):
            for r in range(1,5):
                for j,rho in enumerate(ENDPOINTS[r-1]):
                    success=sum((p for o,p in zip(nested['orders'],masses) if ratio(k,tuple(sorted(o[:r])))>=rho),F(0))
                    results[l].append(enc(success))
                    value=success/benchmark(r,rho);assert value>=RATIOS[r-1],(l,k,r,rho,value)
                    minima[l][r-1]=min(minima[l][r-1],value)
                    endpoint_minima[l][r-1][j]=min(endpoint_minima[l][r-1][j],success)
                    if value==RATIOS[r-1] and len(equality[l][r-1])<6:equality[l][r-1].append(dict(k=k,rho=enc(rho),success=enc(success)))
    assert all(m==RATIOS for m in minima)
    return dict(status='PASS',version='v2.132',doi='10.5281/zenodo.24938398',date='2026-12-09',
      predecessor_zip_sha256='2074c14626cb4dacbd4e7b59a44760fd51c2def3b2fceea739b9c895362f4177',
      competitive_ratios=list(map(enc,RATIOS)),endpoint_targets=[[enc(x) for x in e] for e in ENDPOINTS],upper_certificates=upper,nested=nested,
      fixed_certificates=dict(single=list(map(enc,single)),pair=list(map(enc,pair)),triple=dict(degree=10,base=26,finite_start=13,finite=finite,coefficients=coeff)),
      finite_scan=dict(distances=1000,laws=4,normalized_checks=1000*4*sum(map(len,ENDPOINTS)),minimum_ratios=[[enc(v) for v in a] for a in minima],endpoint_minimum_success=[[[enc(v) for v in row] for row in law] for law in endpoint_minima],equality_examples=equality),
      normalized_gap_newton_at_13=gaps,series=series,
      scope='Exact author-side certificates. The family reduction is inherited. The finite scan supplements the polynomial proof.')

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    cap();ap=argparse.ArgumentParser();ap.add_argument('--write',action='store_true');args=ap.parse_args()
    result=check();p=Path(__file__).resolve().parent/'data/targetblind132.json';content=(json.dumps(result,indent=2)+'\n').encode()
    if args.write:p.write_bytes(content)
    else:assert p.read_bytes()==content
    print('PASS exact finite upper certificates; competitive ratios',result['competitive_ratios'])
    print('PASS seven orders, rank five, two-parameter triangle; minimum support',result['nested']['minimum_support'],'minimum laws',result['nested']['minimum_laws'])
    print('PASS',result['finite_scan']['normalized_checks'],'exact endpoint comparisons at 1000 distances')
    print('PASS 15 gap polynomials, 165 coefficients at base 13')
    print('DOI' ,result['doi'],'date',result['date'])

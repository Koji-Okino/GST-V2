"""Exact randomized coverage, dual, Newton and nested-lottery certificates."""
from fractions import Fraction as F
from itertools import combinations,permutations
from math import comb
from pathlib import Path
import argparse,json
from generate130 import cap
ROOT=Path(__file__).resolve().parent
NAMES=('00','01','10','11')
SUPPORTS=((('00',),('10',)),(('00','10'),('01','10')),(('00','01','10'),('00','10','11')))
PROBS=(F(19,73),F(705640,943577),F(50249020,60106283))
RHO=(F(54,73),F(855372,943577),F(59153123,60106283),F(1))
ACTIVE=((3,None),(1,15),(2,26))
DUAL=(F(54,73),F(705640,943577),F(9857263,60106283))
def factors(k):
    return ((k+1)**2*comb(k+2,2),
        ((k+1)**3-comb(k+2,3),comb(k+4,4),comb(k+2,2)),
        (comb(k+6,6),(k+1)*(k+2)*(k+3)*(3*k+4)//24,comb(k+3,3)))
def union(k,names):
    G,B,E=factors(k)
    def ix(t,i):return int(t[0][i]) if len({x[i] for x in t})==1 else 2
    return G*sum((-1)**(n+1)*B[ix(t,0)]*E[ix(t,1)] for n in range(1,len(names)+1) for t in combinations(names,n))
def optimum(k,r):
    G,(b0,b1,I),(e0,e1,J)=factors(k);B=b0+b1-I;E=e0+e1-J
    return G*(max(b0,b1)*e0 if r==1 else
        b0*e0+b1*e1-I*J if r==2 and k==1 else b0*E if r==2 and k<=3 else B*e0 if r==2 else
        B*E-(min(b0,b1)-I)*(e1-J) if r==3 else B*E)
def ratio(k,t):return F(int('10' in t)) if k is None else F(union(k,t),optimum(k,len(t)))
def expectation(k,r):
    if r==4:return F(1)
    p=PROBS[r-1];a,b=SUPPORTS[r-1]
    return p*ratio(k,a)+(1-p)*ratio(k,b)
def differences(a):
    out=[]
    while a:out.append(a[0]);a=[v-u for u,v in zip(a,a[1:])]
    return out
def pair_gap(k):
    G=factors(k)[0]
    return (237937*union(k,('01','10'))-149732*optimum(k,2))//G
# This is polynomial of degree ten on k>=4, because U2/G=B*e0 there.
def triple_gap(k):
    G=factors(k)[0]
    return (2512451*union(k,('00','01','10'))-2464793*optimum(k,3))//G
# This is polynomial of degree ten on k>=13, because U3/G=D there.
def enc(x):return [x.numerator,x.denominator]
def dec(x):return F(*x)
def certificate(fn,base,finite_start):
    coeff=differences([fn(k) for k in range(base,base+11)])
    assert coeff[0]==0 and all(c>0 for c in coeff[1:])
    for k in range(base,301):assert fn(k)==sum(c*comb(k-base,j) for j,c in enumerate(coeff) if j<=k-base)
    finite=[dict(k=k,gap=fn(k)) for k in range(finite_start,base)]
    assert all(x['gap']>0 for x in finite)
    return dict(base=base,degree=10,coefficients=coeff,finite=finite)
def nested(t):
    a,b,c=PROBS
    return [t,a-t,b+c-1-t,1-c-a+t,1-b]
ORDERS=(('00','10','01','11'),('00','10','11','01'),('10','00','01','11'),('10','00','11','01'),('10','01','00','11'))
def make():
    dual=[]
    for r in range(1,4):
        x,y=ACTIVE[r-1];lam=DUAL[r-1];p=PROBS[r-1];a,b=SUPPORTS[r-1]
        # Solve each 2x2 primal and dual system afresh.
        ax,bx,ay,by=(ratio(k,t) for k,t in [(x,a),(x,b),(y,a),(y,b)])
        assert p==(by-bx)/(ax-bx-ay+by)
        assert lam==(by-ay)/(ax-ay-bx+by)
        rows=[]
        for t in combinations(NAMES,r):
            v=lam*ratio(x,t)+(1-lam)*ratio(y,t);gap=RHO[r-1]-v
            assert gap>=0 and (gap==0)==(t in SUPPORTS[r-1])
            rows.append(dict(names=t,at_first=enc(ratio(x,t)),at_second=enc(ratio(y,t)),score=enc(v),slack=enc(gap)))
        assert expectation(x,r)==expectation(y,r)==RHO[r-1]
        dual.append(dict(r=r,distances=[x,y],first_probability=enc(lam),rows=rows))
    series=[]
    for k in range(1,201):
        unions={','.join(t):union(k,t) for r in range(1,5) for t in combinations(NAMES,r)}
        opts=[optimum(k,r) for r in range(1,5)]
        assert opts==[max(union(k,t) for t in combinations(NAMES,r)) for r in range(1,5)]
        ex=[expectation(k,r) for r in range(1,5)]
        assert all(a>=b for a,b in zip(ex,RHO))
        series.append(dict(k=k,optima=opts,unions=unions,expected_ratios=list(map(enc,ex))))
    a,b,c=PROBS;lo=max(F(0),a+c-1);hi=min(a,b+c-1)
    assert 0<lo<hi==a and a<b+c-1
    allowed=[o for o in permutations(NAMES) if all(tuple(sorted(o[:r])) in SUPPORTS[r-1] for r in range(1,4))]
    assert tuple(allowed)==ORDERS
    ns=[]
    for t in [lo,(lo+hi)/2,hi]:
        mass=nested(t);assert min(mass)>=0 and sum(mass)==1
        marg=[]
        for r in range(1,4):
            d={s:sum(w for o,w in zip(ORDERS,mass) if tuple(sorted(o[:r]))==s) for s in SUPPORTS[r-1]}
            assert list(d.values())==[PROBS[r-1],1-PROBS[r-1]]
            marg.append({','.join(k):enc(v) for k,v in d.items()})
        ns.append(dict(t=enc(t),mass=list(map(enc,mass)),support=sum(v>0 for v in mass),marginals=marg))
    assert [x['support'] for x in ns]==[4,5,4]
    return dict(version='v2.130',doi='10.5281/zenodo.24891524',supports=SUPPORTS,first_probabilities=list(map(enc,PROBS)),
        guarantees=list(map(enc,RHO)),dual=dual,pair_newton=certificate(pair_gap,15,4),triple_newton=certificate(triple_gap,26,13),
        single_finite=[dict(k=k,ratio=enc(ratio(k,('10',)))) for k in range(1,13)],
        pair_initial=[dict(k=k,ratio=enc(expectation(k,2))) for k in range(1,4)],
        triple_initial=[dict(k=k,ratio=enc(ratio(k,('00','10','11')))) for k in range(1,13)],
        nested=dict(orders=ORDERS,lower=enc(lo),upper=enc(hi),examples=ns,minimum_support=4),series=series)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    cap();ap=argparse.ArgumentParser();ap.add_argument('--write',action='store_true');ap.add_argument('--distance',type=int);args=ap.parse_args()
    if args.distance is not None:
        if args.distance<1:raise ValueError('distance must be positive')
        print(json.dumps(dict(k=args.distance,expected_ratios=[enc(expectation(args.distance,r)) for r in range(1,5)]),indent=2))
    else:
        obj=make();data=(json.dumps(obj,indent=2)+'\n').encode();p=ROOT/'data/random130.json'
        if args.write:p.write_bytes(data)
        else:assert p.read_bytes()==data
        print('PASS exact primal/dual certificates, all 14 competing collections, two degree-ten certificates, 3000 unions, nested marginals')
        print('Guarantees',obj['guarantees']);print('First probabilities',obj['first_probabilities']);print('Nested interval',obj['nested']['lower'],obj['nested']['upper'])

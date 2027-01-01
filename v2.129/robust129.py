"""Exact budget-oblivious coverage certificates. Integer arithmetic only."""
from fractions import Fraction as F
from itertools import combinations
from math import comb,prod
from pathlib import Path
import json,argparse
from generate129 import cap
ROOT=Path(__file__).resolve().parent
NAMES=('00','01','10','11')
WINNERS=(('10',),('00','10'),('00','01','10'),NAMES)
RHO=(F(35,54),F(7,8),F(2464793,2512451),F(1))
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
              b0*e0+b1*e1-I*J if r==2 and k==1 else
              b0*E if r==2 and k<=3 else B*e0 if r==2 else
              B*E-(min(b0,b1)-I)*(e1-J) if r==3 else B*E)
def ratio(k,names):return F(union(k,names),optimum(k,len(names)))
def gap(k):
    G,(b0,b1,I),(e0,e1,J)=factors(k);B=b0+b1-I;E=e0+e1-J
    return 2512451*(B*E-(b1-I)*(e1-J))-2464793*(B*E-(b0-I)*(e1-J))
def differences(a):
    out=[]
    while a:out.append(a[0]);a=[v-u for u,v in zip(a,a[1:])]
    return out
def price_counts(H):
    T=comb(H,2);Z=H**16*T*T
    local={'00':Z*H**5*H*T,'01':Z*H**5*H**3*T,'10':Z*T*T*H*T,'11':Z*T*T*H**3*T}
    return [prod(local[n] for n in names) for names in WINNERS]
def encode(x):return [x.numerator,x.denominator]
def make():
    coeff=differences([gap(k) for k in range(26,37)])
    assert coeff[0]==0 and all(c>0 for c in coeff[1:])
    # A degree-ten identity, with additional evaluation checks at distant integers.
    for k in range(26,301):assert gap(k)==sum(c*comb(k-26,j) for j,c in enumerate(coeff) if j<=k-26)
    finite=[dict(k=k,gap=gap(k)) for k in range(13,26)]
    assert all(r['gap']>0 for r in finite)
    records=[]
    for k in range(1,201):
        unions={','.join(t):union(k,t) for r in range(1,5) for t in combinations(NAMES,r)}
        for r in range(1,5):
            assert max(union(k,t) for t in combinations(NAMES,r))==optimum(k,r)
            assert ratio(k,WINNERS[r-1])>=RHO[r-1]
        records.append(dict(k=k,optima=[optimum(k,r) for r in range(1,5)],unions=unions,
            winning_ratios=[encode(ratio(k,t)) for t in WINNERS]))
    worst=[[k for k in range(1,201) if ratio(k,t)==rho] for t,rho in zip(WINNERS,RHO)]
    assert worst[:3]==[[3],[1],[26]] and worst[3]==list(range(1,201))
    exclusions=[(('00',),None),(('01',),None),(('11',),None),
                (('01','10'),4),(('10','11'),1),
                (('00','10','11'),3),(('01','10','11'),1)]
    witnesses=[]
    for names,k in exclusions:
        value=F(0) if k is None else ratio(k,names)
        assert value<RHO[len(names)-1]
        witnesses.append(dict(names=names,k=k,ratio=encode(value),limit=k is None))
    assert price_counts(2)==[2**17,2**39,2**63,2**82]
    return dict(version='v2.129',doi='10.5281/zenodo.24891520',
                winners=WINNERS,guarantees=list(map(encode,RHO)),worst_distances=[3,1,26,'all'],
                finite_single=[dict(k=k,ratio=encode(ratio(k,WINNERS[0]))) for k in range(1,13)],
                finite_pair=[dict(k=k,ratio=encode(ratio(k,WINNERS[1]))) for k in range(1,4)],
                triple_finite_gaps=finite,triple_newton_base=26,triple_newton_coefficients=coeff,
                exclusion_witnesses=witnesses,price_counts=[dict(H=h,counts=price_counts(h)) for h in range(1,21)],series=records)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    cap();ap=argparse.ArgumentParser();ap.add_argument('--write',action='store_true');ap.add_argument('--distance',type=int);a=ap.parse_args()
    if a.distance is not None:
        if a.distance<1:raise ValueError('distance must be positive')
        print(json.dumps({'k':a.distance,'ratios':[encode(ratio(a.distance,t)) for t in WINNERS]},indent=2))
    else:
        obj=make();data=(json.dumps(obj,indent=2)+'\n').encode();p=ROOT/'data/robust129.json'
        if a.write:p.write_bytes(data)
        else:assert p.read_bytes()==data
        print('PASS exact guarantees, finite gaps, degree-ten Newton certificate, all 15 unions at 200 distances, integer-price formulas')
        print('Newton:',obj['triple_newton_coefficients'])
        print('Binary counts:',price_counts(2))
        print('Exclusions:',obj['exclusion_witnesses'])

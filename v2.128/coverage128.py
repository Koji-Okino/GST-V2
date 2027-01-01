"""Exact maximum union sizes and counts of maximizing unordered collections.
GST v2.128, Koji Okino, CC BY 4.0. All quantities use integers.
"""
from itertools import combinations
from math import comb as C, prod
from pathlib import Path
import argparse, json
from generate128 import cap

ROOT = Path(__file__).resolve().parent
NAMES = ('00','01','10','11')
SYSTEMS = {n: sorted({106,113,117 if n[1]=='0' else 120} |
                      ({100,102,104} if n[0]=='1' else set())) for n in NAMES}


def factors(k):
    G = (k+1)**2*C(k+2,2)
    B = [(k+1)**3-C(k+2,3), C(k+4,4), C(k+2,2)]
    E = [C(k+6,6), (k+1)*(k+2)*(k+3)*(3*k+4)//24, C(k+3,3)]
    return G, B, E


def optima(k):
    if k == 1:
        return [[['00'],['01']], [['00','11'],['01','10']],
                [['00','01','10'],['00','01','11']], [list(NAMES)]]
    return [[['00' if k<=12 else '10']],
            [['00','01'] if k<=3 else ['00','10']],
            [['00','01','10'] if k<=12 else ['00','10','11']], [list(NAMES)]]


def union(k, names):
    # Inclusion-exclusion. A mixed index selects the local intersection.
    G, B, E = factors(k)
    def index(t,j):
        vals = set(a[j] for a in t)
        return int(t[0][j]) if len(vals)==1 else 2
    return G*sum((-1)**(r+1)*B[index(t,0)]*E[index(t,1)]
                 for r in range(1,len(names)+1) for t in combinations(names,r))


def price_factors(H):
    T = C(H,2)
    S = C(H+1,2)**2
    z = H**16*T**2
    b0, b1 = H**5, T**2
    # Sum of cubes of triangular numbers, evaluated by finite differences.
    bplus = sum(c*C(H,j) for j,c in enumerate([0,0,1,25,138,294,270,90]) if j<=H)
    e0, e1 = H*T, H**3*T
    paired = (C(H+1,3)**2-C(H,3)**2)*H**2*(H*S+H*T)
    return z,b0,b1,bplus,e0,e1,paired


def prices(k,H):
    z,b0,b1,bp,e0,e1,L = price_factors(H)
    if k==1:
        return [z*b0*(e0+e1),2*z**2*b0*b1*e0*e1,
                z**3*b0**2*bp*L*(e0+e1),z**4*b0**2*bp**2*L**2]
    return [prod(z*(b0,b1)[int(i)]*(e0,e1)[int(j)] for i,j in group[0])
            for group in optima(k)]


def profile(k,H=2):
    if k<1 or H<1:raise ValueError('Require k,H >= 1')
    G,(b0,b1,i),(e0,e1,j) = factors(k)
    b,e=b0+b1-i,e0+e1-j
    R=G*b*e
    U=[G*max(b0,b1)*e0,
       G*((b0*e0+b1*e1-i*j) if k==1 else b0*e if k<=3 else b*e0),
       R-G*(min(b0,b1)-i)*(e1-j),R]
    scores={','.join(t):union(k,t) for r in range(1,5) for t in combinations(NAMES,r)}
    winning=optima(k)
    for r in range(1,5):
        choices=[(list(t),scores[','.join(t)]) for t in combinations(NAMES,r)]
        assert max(s for t,s in choices)==U[r-1]
        assert [t for t,s in choices if s==U[r-1]]==winning[r-1]
    return dict(k=k, H=H, G=G, B=[b0,b1,i], E=[e0,e1,j], maxima=U,
                missed=[R-v for v in U], canonical_winners=winning,
                real_family_collections=[2,2,432,46656] if k==1 else [1]*4,
                binary_family_collections=[2,2,18,81] if k==1 else [1]*4,
                integer_price_collections=prices(k,H), all_canonical_unions=scores)


def differences(seq):
    a=list(seq);out=[]
    while a:
        out.append(a[0])
        a=[v-u for u,v in zip(a,a[1:])]
    return out


def make():
    pairs=list(combinations(NAMES,2))
    best=('00','10')
    cert={}
    for t in pairs:
        if t==best:continue
        coeff=differences([(union(k,best)-union(k,t))//factors(k)[0] for k in range(4,15)])
        assert min(coeff)>=0 and coeff[0]>0
        cert[','.join(t)]=coeff
    for H in range(1,60):
        assert price_factors(H)[3]==sum(C(s+1,2)**3 for s in range(1,H))
    rows=[profile(k) for k in range(1,81)]
    assert rows[0]['maxima']==[588,864,1008,1080]
    assert rows[2]['maxima']==[725760,1114560,1450560,1630560]
    assert rows[0]['integer_price_collections'][-1]==25*2**82
    assert all(r['integer_price_collections'][-1]==2**82 for r in rows[1:])
    return dict(version='v2.128',doi='10.5281/zenodo.24891476',
                double_price_types=SYSTEMS,other_prices=1,
                pair_gap_newton_at_four=cert,series=rows,
                price_table=[dict(H=H,by_k={str(k):prices(k,H) for k in [1,2,4,13]})
                             for H in range(1,21)])


if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    cap()
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--distance',type=int)
    ap.add_argument('--price-bound',type=int,default=2)
    ap.add_argument('--write',action='store_true')
    args=ap.parse_args()
    if args.distance is not None:
        print(json.dumps(profile(args.distance,args.price_bound),indent=2))
    else:
        result=make()
        data=(json.dumps(result,indent=2)+'\n').encode()
        path=ROOT/'data/coverage128.json'
        if args.write:path.write_bytes(data)
        else:assert path.read_bytes()==data
        print('PASS 15 canonical unions at each of 80 distances and five nonnegative Newton certificates with positive constants')
        for k in (1,2,3,4,12,13):
            row=result['series'][k-1]
            print(k,row['maxima'],row['canonical_winners'])
        print('PASS integer-price collection counts and unit-distance exceptions')

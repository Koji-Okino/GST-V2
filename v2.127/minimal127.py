"""GST v2.127: exact counts by length for all irredundant fixed designs.

All counts concern labelled multiplicity vectors, with reading order ignored.
Uses integers only. CC BY 4.0, Koji Okino, 2026.
"""
from pathlib import Path
from itertools import product, combinations
from math import comb
import argparse
import json

ROOT = Path(__file__).resolve().parent
MANDATORY = (86,89,90,91,92,94,97,108,110)
FREE = (82,83,88,95,96,109)
ROWS = [[(85,93)], [(99,100),(101,102),(103,104),(84,98,100,102,104)],
        [(105,106),(106,107)], [(111,113),(112,113,114)],
        [(87,117),(115,116,117,118),(118,120),(81,119,120,121)]]


def binom(n, r):
    return comb(n, r) if 0 <= r <= n else 0


def factors(k):
    b0 = (k+1)**3-binom(k+2,3)
    b1 = binom(k+4,4)
    ib = binom(k+2,2)
    e0 = binom(k+6,6)
    e1 = (k+1)*(k+2)*(k+3)*(3*k+4)//24
    ie = binom(k+3,3)
    g = (k+1)**2*binom(k+2,2)
    return g, b0, b1, ib, e0, e1, ie


def total(k):
    g,b0,b1,ib,e0,e1,ie = factors(k)
    return g*(b0+b1-ib)*(e0+e1-ie)


def coverage(k):
    g,b0,b1,ib,e0,e1,ie = factors(k)
    b = b0+b1-2*ib
    e = e0+e1-2*ie
    return {1:g*b*e, 2:g*(ib*e+b*ie), 4:g*ib*ie}


def convolve(a,b):
    out=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            out[i+j]+=x*y
    return out


def lengths(k):
    if not isinstance(k,int) or isinstance(k,bool) or k<0:
        raise ValueError('k must be a nonnegative integer')
    b0 = (k+1)**3-binom(k+2,3)
    b = [b0]+[(h+1)*binom(k-h+2,2) for h in range(1,k+1)]
    c = [1]*(k+1)
    d = [h+1 for h in range(k+1)]
    e = [binom(h+5,5)+h*binom(h+2,2) for h in range(k+1)]
    values=[k+1]
    for factor in (b,c,d,e):
        values=convolve(values,factor)
    assert sum(values)==total(k)
    assert all(n>0 for n in values)
    return values


def differences(values):
    values=list(values);out=[]
    while values:
        out.append(values[0])
        values=[b-a for a,b in zip(values,values[1:])]
    while len(out)>1 and out[-1]==0:out.pop()
    return out


def unit_covers(rows):
    types=sorted(set().union(*map(set,rows)))
    covers=[]
    for bits in product((0,1),repeat=len(types)):
        selected={q for q,x in zip(types,bits) if x}
        if all(selected.intersection(row) for row in rows) and all(
                any(selected.intersection(row)=={q} for row in rows) for q in selected):
            covers.append(sorted(selected))
    return types,covers


def catalog():
    local=[]
    for label,rows in zip('ABCDE',ROWS):
        types,units=unit_covers(rows)
        local.append(dict(component=label,types=types,rows=rows,units=units))
    systems=[]
    for b,e in product((0,1),repeat=2):
        double={106,113,117 if e==0 else 120}
        if b:double.update((100,102,104))
        families=[]
        for component in local:
            cost=[sum(2 if q in double else 1 for q in s) for s in component['units']]
            families.append([i for i,n in enumerate(cost) if n==min(cost)])
        systems.append(dict(B=b,E=e,double_price_types=sorted(double),other_prices=1,
                            unit_cost=20+b,local_optimum_ids=families))
    # Four incompatible unit designs prove the lower bound for any positive prices.
    witnesses=[]
    for b,e in product((0,1),repeat=2):
        selected=set(MANDATORY)|{85,106,113}
        selected.update((100,102,104) if b==0 else (84,99,101,103))
        selected.update((87,115,120) if e==0 else (117,118,121))
        witnesses.append(dict(B=b,E=e,types=sorted(selected)))
    all_rows=[(q,) for q in MANDATORY]+[row for comp in ROWS for row in comp]
    incompatible=[]
    for i,j in combinations(range(4),2):
        x,y=map(lambda t:set(witnesses[t]['types']),(i,j))
        loose=[q for q in sorted(x|y) if all(
            len(x.intersection(row))+len(y.intersection(row))>2 for row in all_rows if q in row)]
        assert loose
        incompatible.append(dict(pair=[i,j],decreasable_coordinate_in_average=loose[0]))
    series=[]
    for k in range(41):
        n=lengths(k);g,b0,b1,ib,e0,e1,ie=factors(k)
        mult=coverage(k)
        assert sum(mult.values())==sum(n)
        assert sum(a*b for a,b in mult.items())==g*(b0+b1)*(e0+e1)
        assert n[0]==(k+1)*b0
        assert n[-1]==(k+1)**3*(binom(k+5,5)+k*binom(k+2,2))
        series.append(dict(k=k,minimum_length=17*k,counts_by_excess_length=n,
                           total=sum(n),cover_multiplicity_counts=mult,
                           largest_single_optimum_family=g*max(b0,b1)*e0))
    newton=differences([total(k) for k in range(15)])
    assert len(newton)==15
    assert all(sum(c*binom(k,j) for j,c in enumerate(newton))==total(k) for k in range(41))
    return dict(version='v2.127',doi='10.5281/zenodo.24891458',mandatory=MANDATORY,
                free=FREE,local=local,price_systems=systems,incompatible_unit_designs=witnesses,
                incompatibility_certificates=incompatible,total_newton=newton,
                total_degree=14,leading_coefficient='1/34560',series=series)


def main():
    from generate127 import cap
    if not __debug__:raise RuntimeError('Enable assertions')
    cap();ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--write',action='store_true')
    ap.add_argument('--distance',type=int)
    args=ap.parse_args()
    if args.distance is not None:
        k=args.distance;n=lengths(k)
        print(json.dumps(dict(k=k,minimum_length=17*k,counts_by_excess_length=n,
                              total=sum(n)),indent=2));return
    obj=catalog();data=(json.dumps(obj,indent=2)+'\n').encode()
    path=ROOT/'data/minimal127.json'
    if args.write:path.write_bytes(data)
    else:assert path.read_bytes()==data
    print('PASS exact length spectra at k=0,...,40; degree-14 total polynomial')
    print('PASS four binary price systems and six incompatibility witnesses')
    for k in (1,3,12,13,40):
        s=obj['series'][k]
        print('k',k,'total',s['total'],'shortest',s['counts_by_excess_length'][0],
              'longest',s['counts_by_excess_length'][-1],flush=True)


if __name__=='__main__':main()

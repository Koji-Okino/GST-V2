"""Extrema and cumulative counts of first-arrival vectors, GST v2.104."""
import argparse
from pathlib import Path
import csv
import json
from math import gcd
import sys

ROOT = Path(__file__).resolve().parents[1]
import classify as previous
from pc_limit import limit_pc


def inherited(h, p, q, Q):
    # Literal arithmetic from v2.103 Theorem 2, without constructing w.params.
    B = Q-h-1
    if B == 0:
        return Q
    u = max(p-(h-q+1), 0)
    rho = B % q
    star = h-q+1+rho
    if rho == 0:
        eta = 0
    elif B < q:
        eta = rho-1 if star > q else 0
    else:
        eta = h-q if star <= q else q-1
    return Q+h-q+(2*q-h-2 if u else 0)+eta


def shape(h, p, q, Q):
    assert q <= h < Q
    if h == Q-1:
        return Q
    if q == 1:
        return Q+h-1
    a, rem = divmod(Q-p, q)
    assert a >= 1 and rem == 0 and 1 <= p < q
    if a == 1:
        return Q+q-2
    if h <= p+q-2:
        return Q+h-2
    if h <= Q-q-1:
        return Q+h-1-(q-1)*int((h+1-p) % q == 0)
    return 2*Q-q-2


def block_prefix(H, p, q, Q):
    """Sum S(h) for q <= h <= min(H,Q-1), in fixed many integer operations."""
    top = min(H, Q-1)
    if top < q:
        return 0

    def linear(lo, hi, slope, offset):
        hi = min(hi, top)
        if hi < lo:
            return 0
        n = hi-lo+1
        return slope*(lo+hi)*n//2+offset*n

    last = Q if top == Q-1 else 0
    if q == 1:
        return linear(q, Q-2, 1, Q-1)+last
    a = (Q-p)//q
    if a == 1:
        return linear(q, Q-2, 0, Q+q-2)+last
    result = linear(q, q+p-2, 1, Q-2)
    lo, hi = q+p-1, min(top, Q-q-1)
    if hi >= lo:
        result += linear(lo, hi, 1, Q-1)
        residue = p-1
        troughs = (hi-residue)//q-(lo-1-residue)//q
        result -= (q-1)*troughs
    result += linear(Q-q, Q-2, 0, 2*Q-q-2)
    return result+last


def intervals(cv):
    ds = [q for _, q in cv]
    for i in range(len(ds)-1):
        yield (ds[i-1] if i else 1, ds[i], ds[i+1])


def aggregate(H, cv):
    return sum(block_prefix(H, p, q, Q) for p, q, Q in intervals(cv) if q <= H)


def alternate(H,p,q,Q):
    # Start at Q+h-1, then subtract the total deficit on each part.
    r=min(Q-2,H)
    n=max(0,r-q+1)
    value=n*(Q-1)+(q+r)*n//2+Q*int(H>=Q-1)
    if q==1:
        return value
    if Q<2*q:
        return value-n*(n+1)//2
    value-=min(n,p-1)
    value-=(q-1)*min((Q-p)//q-1,max(0,(r+1-p)//q))
    tail=max(0,r-(Q-q)+1)
    return value-tail*(tail+1)//2


def main():
    limit_pc()
    cv = previous.initialize()
    ap = argparse.ArgumentParser(description=__doc__)
    cmd=ap.add_mutually_exclusive_group()
    cmd.add_argument('--at',type=int,metavar='H')
    args=ap.parse_args()
    if args.at is not None:
        H=args.at
        if not 1<=H<=10**12: ap.error('Require 1 <= H <= 10^12')
        p,q,Q=next(tri for tri in intervals(cv) if tri[1]<=H<tri[2])
        print(json.dumps(dict(H=H,p=p,q=q,Q=Q,S=shape(H,p,q,Q),A=aggregate(H,cv))))
        return
    records=list(csv.DictReader((ROOT/'data/classification.tsv').open(), delimiter='\t'))
    assert [int(z['h']) for z in records]==list(range(1,1001))
    n=0
    for row in records:
        h,p,q,Q=(int(row[k]) for k in ('h','p','q','Q'))
        assert previous.constants(h)[:3]==(p,q,Q)
        v=shape(h,p,q,Q)
        assert v==int(row['arrival_vectors'])==previous.support_size(h)==len(previous.closed(h))
        n+=v
    assert n==1425245
    print('Reference support and joint law agree at 1000 lengths with',n,'positive atoms.')

if __name__=='__main__':
    if not __debug__: raise RuntimeError('Run without -O')
    main()

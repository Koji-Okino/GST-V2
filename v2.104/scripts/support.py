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
    cmd.add_argument('--write',action='store_true')
    args=ap.parse_args()
    if args.at is not None:
        H=args.at
        if not 1<=H<=10**12: ap.error('Require 1 <= H <= 10^12')
        p,q,Q=next(tri for tri in intervals(cv) if tri[1]<=H<tri[2])
        print(json.dumps(dict(H=H,p=p,q=q,Q=Q,S=shape(H,p,q,Q),A=aggregate(H,cv))))
        return
    records = list(csv.DictReader((ROOT/'data/classification.tsv').open(), delimiter='\t'))
    assert [int(r['h']) for r in records]==list(range(1,1001))
    for row in records:
        h, p, q, Q = (int(row[k]) for k in ('h','p','q','Q'))
        assert previous.constants(h)[:3]==(p,q,Q)
        value = shape(h,p,q,Q)
        assert value == int(row['arrival_vectors']) == previous.support_size(h)
        assert value == len(previous.closed(h)), h
    print('Stored counts, v2.103 support formula and positive atoms: 1000 lengths agree.', flush=True)

    checked = 0
    for q in range(2,61):
        for p in range(1,q):
            if gcd(p,q) != 1:
                continue
            for a in range(1,7):
                Q = a*q+p
                running = 0
                values = []
                for h in range(q,Q):
                    s = shape(h,p,q,Q)
                    assert s == inherited(h,p,q,Q), (p,q,Q,h)
                    running += s
                    assert block_prefix(h,p,q,Q) == running, (p,q,Q,h)
                    assert alternate(h,p,q,Q)==running and Q<=s<=Q+h-1
                    if p>=2:
                        assert (s*q < (Q+q-2)*h) == (h!=q)
                        assert (s*(Q-1) > Q*h) == (h!=Q-1)
                    values.append(s)
                    checked += 1
                if p >= 2:
                    assert min(values) == Q and values.count(Q) == 1
                    maximum = Q+q-2 if a == 1 else 2*Q-q-2
                    left = q if a == 1 else Q-q
                    assert max(values) == maximum
                    assert [q+i for i,s in enumerate(values) if s == maximum] == list(range(left,Q-1))
    print(f'General integer triples, shape/prefix/extrema: {checked} length cases agree.', flush=True)

    running = 0
    large = []
    targets = [1000,10000,1000000,10**9,10**12]
    for p,q,Q in intervals(cv):
        if q > 10**6:
            break
        for h in range(q,min(Q,10**6+1)):
            s = inherited(h,p,q,Q)
            assert shape(h,p,q,Q) == s
            running += s
            assert aggregate(h,cv) == running
    print('Point formula and cumulative sum: all lengths 1 through 1000000 agree.', flush=True)
    blocks=['H\tp\tq\tQ\tlast_h\tsubtotal\tpartial_sum']
    for H in targets:
        subtotal=0
        for p,q,Q in intervals(cv):
            if H<q: break
            piece=block_prefix(H,p,q,Q)
            assert piece==alternate(H,p,q,Q)
            subtotal+=piece
            blocks.append('\t'.join(map(str,[H,p,q,Q,min(H,Q-1),piece,subtotal])))
        assert subtotal==aggregate(H,cv)

        large.append(dict(H=H, cumulative=aggregate(H,cv), summed_per_length=H<=10**6,
                          all_arrival_vectors_enumerated=False))

    examples = [1,4,5,15,16,20,78,79,99,100,177,178,179,277,278,279,377,378,379,936,937,938,1115,1116,1214,1215,1216]
    direct_cells = direct_gaps = 0
    for h in examples:
        previous.parameterize(h,cv)
        p,q,Q,*_ = previous.constants(h)
        actual,_ = previous.old.direct(h,h-1+q+Q)
        assert actual==previous.closed(h) and len(actual) == shape(h,p,q,Q)
        direct_cells += h+q+Q
        direct_gaps += h*(h+q+Q)
    print(f'Direct binary-word checks: {len(examples)} lengths, {direct_cells} cells, {direct_gaps} gaps.', flush=True)
    report = dict(version='v2.104', edition_date='2026-12-05',
                  author_side=True, independent_validation=False,
                  stored_lengths=1000, positive_atoms_counted=sum(int(r['arrival_vectors']) for r in records),
                  generic_length_cases=checked, scalar_and_cumulative_lengths=10**6,
                  direct_lengths=examples, direct_phase_cells=direct_cells,
                  direct_adjacent_gaps=direct_gaps, mismatches=0,
                  large_cumulative_evaluations=large,
                  example_block=[dict(h=h,S=shape(h,79,100,279)) for h in [100,177,178,179,277,278]],
                  continued_fraction=cv)
    assert (checked,direct_cells,direct_gaps)==(796140,34838,28888765)
    assert [r['cumulative'] for r in large]==[1425245,175299971,4939374920766,1661320266050497270,1537940255565805410277452]
    for name,content in [('support_checks.json',json.dumps(report,indent=2)),('block_sums.tsv','\n'.join(blocks))]:
        path=ROOT/'data'/name
        raw=(content+'\n').encode('ascii')
        if args.write: path.write_bytes(raw)
        else: assert path.read_bytes()==raw,name
    for row in large: print('A(%d) = %d' % (row['H'],row['cumulative']),flush=True)


if __name__=='__main__':
    if not __debug__: raise RuntimeError('Run without -O')
    main()

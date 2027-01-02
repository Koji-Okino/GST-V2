"""Explicit continued-fraction law and support count, GST v2.103."""
from collections import defaultdict
from pathlib import Path
import json
import sys

import process as old
import waiting as w
from pc_limit import limit_pc


def constants(h):
    q, Q, a, b, d, e = w.params[h]
    p = w.params[q-1][0] if q > 1 else 1
    t = h-q+1
    B = Q-h-1
    u = max(p-t, 0)
    rho = B % q
    star = t+rho
    return p, q, Q, t, B, u, rho, star, d, e


def closed(h):
    p, q, Q, t, B, u, rho, star, d, e = constants(h)
    result = defaultdict(lambda: w.ZERO)

    def put(j, x, mass):
        assert 1 <= j <= h and x > 0 and w.positive(mass)
        result[j, x] = w.add(result[j, x], mass)

    result[h+1, 0] = (w.sub(w.ONE, w.mul(Q-1, e)) if B == 0
                      else w.mul(q+1 if rho == 0 else 2, d))
    for x in range(1, B+1):
        put(q, x, d)
    for x in range(B+1, B+q+1):
        put(q, x, e)
    if u:
        put(q, u, d)
        for x in range(1, u+1):
            put(p, x, d)
        for j in range(p+1, q):
            put(j, u, d)
    for j in range(q+1, h+1):
        if B:
            put(j, B, w.sub(d, e))
        put(j, B+q, e)
    if rho:
        if star > q:
            for x in range(1, rho+1):
                put(star, x, d)
        for j in range(max(q, star)+1, h+1):
            put(j, rho, d)
    return dict(result)


def support_size(h):
    p, q, Q, t, B, u, rho, star, d, e = constants(h)
    m = h-q
    if B == 0:
        return Q
    if rho == 0:
        extra = 0
    elif B < q:
        extra = rho-1 if star > q else 0
    else:
        extra = m if star <= q else q-1
    return Q+h-q + (2*q-h-2 if u else 0) + extra


def marginal(h):
    p, q, Q, t, B, u, rho, star, d, e = constants(h)
    result = {h+1: closed(h)[h+1, 0]}
    if u:
        result[p] = w.mul(u, d)
        result.update((j, d) for j in range(p+1, q))
    result[q] = w.add(w.mul(B+int(u > 0), d), w.mul(q, e))
    for j in range(q+1, h+1):
        result[j] = d if B else e
        if rho and j == star:
            result[j] = w.add(result[j], w.mul(rho, d))
        if rho and j > max(q, star):
            result[j] = w.add(result[j], d)
    return result



from fractions import Fraction
import argparse, hashlib
DATA=Path(__file__).resolve().parents[1]/'data'
EXAMPLES=(1,5,10,16,21,79,99,100,101,177,178,278,279,1000)

def convergents_to(x,limit):
    a,b,A,B=0,1,1,0
    out=[]
    while True:
        digit=x.numerator//x.denominator
        a,b,A,B=A,B,digit*A+a,digit*B+b
        out.append((A,B))
        if B>limit: return out
        x=1/(x-digit)

def initialize(limit=10**12):
    assert w.polynomial(Fraction(w.LO,w.DEN))<0<w.polynomial(Fraction(w.HI,w.DEN))
    cv=convergents_to(Fraction(w.LO,w.DEN),limit)
    assert cv==convergents_to(Fraction(w.HI,w.DEN),limit)
    w.params={h:w.parameters(h,cv) for h in range(1,1001)}
    return cv

def parameterize(h,cv):
    w.params[h]=w.parameters(h,cv)
    q=w.params[h][0]
    if q>1: w.params[q-1]=w.parameters(q-1,cv)

def check(write=False):
    cv=initialize()
    digest=hashlib.sha256(old.HEADER.encode('ascii'))
    total=cells=gaps=without=0
    stat=['h\tp\tq\tQ\tu\tB\trho\tj_star\tminimum_J\tarrival_vectors\tno_stall_A\tno_stall_B\n']
    examples=[old.HEADER]
    for h in range(1,1001):
        p,q,Q,t,B,u,rho,star,d,e=constants(h)
        proposed=closed(h)
        assert proposed==old.law(h),('previous law',h)
        actual,n=old.direct(h,h-1+q+Q)
        assert actual==proposed,('direct binary blocks',h)
        assert len(actual)==support_size(h),(h,len(actual),support_size(h))
        positions={j for j,x in actual if x>0}
        assert positions==set(range(p if u else q,h+1)),h
        by_j=defaultdict(lambda:w.ZERO)
        for (j,x),mass in actual.items(): by_j[j]=w.add(by_j[j],mass)
        assert dict(by_j)==marginal(h),h
        assert sum(v[0] for v in actual.values())==1
        assert sum(v[1] for v in actual.values())==0
        # Aggregate the new joint law to the inherited completion CDF.
        excess=defaultdict(lambda:w.ZERO)
        for (j,x),mass in proposed.items(): excess[x]=w.add(excess[x],mass)
        cum=w.ZERO
        for x in range(q+Q-h):
            cum=w.add(cum,excess[x])
            assert cum==w.complete(h,2*h+x),(h,x)
        assert cum==w.ONE
        for (j,x),mass in sorted(actual.items()):
            row=old.line(h,j,x,*mass,w.rounded(mass,100))
            digest.update(row.encode('ascii'))
            if h in EXAMPLES: examples.append(row)
        stat.append(old.line(h,p,q,Q,u,B,rho,star,p if u else q,len(actual),*actual[h+1,0]))
        total+=len(actual);cells+=h+q+Q;gaps+=h*(h+q+Q);without+=n
        if h%100==0: print('Explicit law and binary scan:',h,'lengths complete.',flush=True)
    inherited=json.loads((DATA/'process_checks.json').read_bytes())
    assert digest.hexdigest()==inherited['canonical_joint_sha256']
    assert (cells,gaps,total,without)==(1657730,1037552705,1425245,5666)
    large=[]
    for h in (10**4,10**6,10**9,10**12):
        parameterize(h,cv)
        p,q,Q,*_=constants(h)
        large.append(dict(h=h,p=p,q=q,Q=Q,arrival_vectors=support_size(h)))
    report=dict(lengths=1000,phase_cells=cells,adjacent_arrival_gaps=gaps,
                positive_arrival_vectors=total,cells_without_stall=without,
                formula_mismatches=0,support_mismatches=0,position_mismatches=0,
                marginal_mismatches=0,completion_mismatches=0,
                canonical_joint_sha256=digest.hexdigest(),large_formula_evaluations=large,
                large_values_are_enumerated=False,
                convergents_through_next_over_trillion=cv)
    for name,data in [('classification.tsv',''.join(stat)),('classification_examples.tsv',''.join(examples)),
                      ('classification_checks.json',json.dumps(report,indent=2)+'\n')]:
        raw=data.encode('ascii')
        if write: (DATA/name).write_bytes(raw)
        else: assert (DATA/name).read_bytes()==raw,name
    print(json.dumps(report,indent=2),flush=True)

if __name__=='__main__':
    if not __debug__: raise RuntimeError('Run without -O')
    limit_pc()
    cli=argparse.ArgumentParser(description=__doc__)
    group=cli.add_mutually_exclusive_group()
    group.add_argument('--write',action='store_true')
    group.add_argument('--count',type=int,metavar='H')
    group.add_argument('--distribution',type=int,metavar='H')
    args=cli.parse_args()
    h=args.count if args.count is not None else args.distribution
    if h is None: check(args.write)
    else:
        if not 1<=h<=10**12: cli.error('Require 1 <= H <= 10^12')
        if args.distribution is not None and h>1000:
            cli.error('Distribution output is limited to H <= 1000; use --count for larger H')
        cv=initialize();parameterize(h,cv)
        if args.count is not None:
            p,q,Q,*_=constants(h)
            print(json.dumps(dict(h=h,p=p,q=q,Q=Q,arrival_vectors=support_size(h))))
        else:
            print(old.HEADER,end='')
            for (j,x),mass in sorted(closed(h).items()):
                print(old.line(h,j,x,*mass,w.rounded(mass,100)),end='')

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


from fractions import Fraction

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

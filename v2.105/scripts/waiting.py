"""Same-start final waits. Exact formula, direct binary words and joint law."""
from collections import defaultdict
from fractions import Fraction
from pathlib import Path
import argparse
import csv
import hashlib
from pc_limit import limit_pc

DATA = Path(__file__).resolve().parents[1] / 'data'
DEN = 10**32
LO = 18996686181920429097722420647103
HI = LO + 1
ZERO, ONE = (0,0), (1,0)


def polynomial(a):
    x = 36 + 2*a
    return x**6 - 30*x**5 - 232*x**4 - 2*x**3 - 61*x*x - 24*x - 4


def add(x,y):
    return x[0]+y[0], x[1]+y[1]


def mul(n,x):
    return n*x[0], n*x[1]


def value(x,endpoint):
    return x[0]*DEN + x[1]*endpoint


def positive(x):
    left,right = value(x,LO),value(x,HI)
    assert min(left,right)>0 or max(left,right)<0 or x==ZERO
    return left>0


def parameters(h,cv):
    (p,q),(P,Q) = next((u,v) for u,v in zip(cv,cv[1:]) if u[1]<=h<v[1])
    delta = mul(1 if q*LO>p*DEN else -1,(-p,q))
    eps = mul(1 if Q*LO>P*DEN else -1,(-P,Q))
    assert add(mul(Q,delta),mul(q,eps))==ONE
    assert positive(eps) and positive(add(delta,mul(-1,eps)))
    b = Q-h
    return q,Q,1+(b-1)%q,b,delta,eps

def sub(x,y):
    return add(x,mul(-1,y))

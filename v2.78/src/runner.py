"""Exact discrepancies and the fixed-offset certificate for GST v2.78."""
from functools import cache
from fractions import Fraction
from math import comb, factorial, perm, prod
from pathlib import Path
from gap import newton_terms

ROOT = Path(__file__).resolve().parents[1]
ORDER = 64
DEGREE = 3*ORDER + 6
NUM = (9889536544726185653001696000000, -595032547684619034776172760899994147680000, 606109089532376955549820952439130664880000, -300650055308330452649263585294939967202000, 96223861412237446948003615830910424707200, -22147875805040633498889724254175799950992, 3852930636903972064112198480889480268692, -513874452340828772108140902025469792319, 51048543158153675113870556683392208977, -3235157681080582615055838706097871885, -748527608237406752139950889922923, 33119281134094629627407033944695297, -5274323630574503517304885782177885, 521612690225190449898059477113905, -34820545493938061505571578371565, 1089525031435096008827433442650, 92489838428801324185723757520, -19975574948903546802042451680, 2134895958022128527843654400, -169482188952878986932157440, 10864163933662994551284480, -576689869088745402332160, 25426479915607059095040, -921107840669866736640, 26731337397771202560, -591505868741419008, 8915908914413568, -57566883741696, -936344420352, 28638904320, -302579712, 1179648)

FACTORS = tuple((1, -i) for i in range(1,15)) + tuple((2, 1-2*i) for i in range(1,15))


def poly(cs, m):
    result = 0
    for c in reversed(cs):
        result = m*result + c
    return result

def denominator_factor(m):
    return (2*m+27)**4 * prod(a*m+b for a,b in FACTORS)

def endpoint_error(m):
    if m < 18:
        raise ValueError("the binomial derivation assumes s >= 9")
    return Fraction(poly(NUM,m), 4*m*denominator_factor(m))

def plus(*rows):
    return [sum(v[j] for v in rows if j<len(v)) for j in range(max(map(len,rows)))]

def times(v,c):
    return [c*n for n in v]

def linear(v,a,b):
    return [(a*j+b)*x+(a*j*v[j-1] if j else 0) for j,x in enumerate([*v,0])]

def power(v,a,b,p):
    for _ in range(p):
        v=linear(v,a,b)
    return v

@cache
def rows(s):
    B=[s*(s-1)*(s-2)*comb(j,s-j)*2**(2*j-s) if 0<=s-j<=j else 0
       for j in range(s+1)]
    N=[0]*(s+1)
    for j,v in newton_terms(s-3):
        N[j]=v
    wB=power(B,4,-s,4)
    errors=[times(linear(power(B,4,-s,2),4,0),s**2),
            times(power(B,2,0,3),-48*s),times(power(B,2,0,2),44*s*s),
            times(linear(B,2,0),-6*s**3),times(B,s**4),
            linear(power(N,4,-s,4),-4,0)]
    if s==4: errors.append(times(wB,-2))
    residual = plus(*errors)
    for a, b in FACTORS:
        residual = linear(residual, a, b)
    residual = power(residual, 2, 27, 4)
    bound=times(wB,NUM[-1])
    for c in reversed(NUM[:-1]):
        bound=plus(linear(bound,1,0),times(wB,c))
    out = []
    for sign in (1,-1):
        row = plus(bound, times(residual, sign))
        for offset in range(27):
            row = linear(row, 2, -s-offset)
        out.append(row)
    return tuple(out)

cached_factorial = cache(factorial)

def scaled(a,h,side):
    j,s=a+h,a+2*h
    row=rows(s)[side]
    v=row[j] if j<len(row) else 0
    num=v*2**(2*ORDER)*cached_factorial(h+ORDER)*cached_factorial(a)*perm(j-1,ORDER+3)
    den=2**a*cached_factorial(j)
    q,r=divmod(num,den)
    assert r==0
    return q

def differences(v):
    result=[]
    while v:
        result.append(v[0]);v=[b-a for a,b in zip(v,v[1:])]
    return result

def quadrant(A,H,side):
    along_h=[differences([scaled(A+i,H+j,side) for j in range(DEGREE+1)])
             for i in range(DEGREE+1)]
    return [differences(list(col)) for col in zip(*along_h)]

def shift(s,m0,side):
    row=rows(s)[side]
    shifted = list(row)
    for _ in range(m0):
        shifted = [a+b for a,b in zip(shifted, shifted[1:])] + shifted[-1:]
    return shifted

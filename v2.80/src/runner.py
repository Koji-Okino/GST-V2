"""Exact discrepancies and the fixed-offset certificate for GST v2.80."""
from functools import cache
from fractions import Fraction
from math import comb, factorial, perm, prod
from pathlib import Path
from gap import newton_terms

ROOT = Path(__file__).resolve().parents[1]
ORDER = 68
DEGREE = 3*ORDER + 6
NUM = (5725351194483224613749600160000000, -1476231441542554742234485730844453244000800000, 1540894278879156320867170352079346215191760000, -786875257755252748576565739586184583028950000, 260937533762201376341316124041218214973644000, -62815858761090535135026575726610952147068120, 11599690107264687549726031164556507145266584, -1685862887979754289004901097417556839685711, 192997025083009223446466296793240597792970, -16735405947777206255627989971285213115842, 923274969209363673773815191972514085322, 5664418632217942267332613397064744476, -8863635391973694622599509814093568010, 1282784356968239581388768728152089414, -119311514670109690018001359508766570, 7766726008281969695830642820047635, -277938837042663119824499856903000, -10800428563422569812428817944540, 3019362033664634704757185058880, -327991336121509495345230982080, 25920922188474313793951443200, -1655907273645178249891549440, 88357841952568173585100800, -3971266628783328474263040, 149656627608550700851200, -4656698642597419591680, 116200300136674738176, -2199752345936707584, 27666587799060480, -116840935129088, -3309071368192, 75624546304, -684195840, 2359296)

FACTORS = tuple((1, -i) for i in range(1,16)) + tuple((2, 1-2*i) for i in range(1,16))


def poly(cs, m):
    result = 0
    for c in reversed(cs):
        result = m*result + c
    return result

def denominator_factor(m):
    return (2*m+29)**4 * prod(a*m+b for a,b in FACTORS)

def endpoint_error(m):
    if m < 19:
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
    residual = power(residual, 2, 29, 4)
    bound=times(wB,NUM[-1])
    for c in reversed(NUM[:-1]):
        bound=plus(linear(bound,1,0),times(wB,c))
    out = []
    for sign in (1,-1):
        row = plus(bound, times(residual, sign))
        for offset in range(29):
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

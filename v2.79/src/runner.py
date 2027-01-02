"""Exact discrepancies and the fixed-offset certificate for GST v2.79."""
from functools import cache
from fractions import Fraction
from math import comb, factorial, perm, prod
from pathlib import Path
from gap import newton_terms

ROOT = Path(__file__).resolve().parents[1]
ORDER = 66
DEGREE = 3*ORDER + 6
NUM = (-20731514206024437883651584000000, 2583729282629806238208836191003694046720000, -2665518617857976217861145147807558583040000, 1342446812869752475416233674970289264288000, -437756396842426316032264896737270643340800, 103188452867992428853571081527802360093568, -18536824032232863953387388061177744522176, 2591727291334310432714045026802589291840, -279121123521578429115762721619411268912, 21458171332101037610980835775812357480, -762523119747883611363368781089250092, -83713457026520578729023928527916037, 20069215571432073092985334114729829, -2343947788286632108347777884809845, 187470178488760383423920494414125, -9643579439331663631372452812115, 61197335917658463591374185635, 53268179195956906041295773345, -7445202318417161508366029685, 673599244408268099177217780, -47671088345200755886160340, 2778199488266063661093840, -135372595589427818927760, 5507856665771583789120, -184640148264593985600, 4962395853594047232, -101464802207702784, 1396918415334400, -7427683744768, -157390213120, 4124495872, -40255488, 147456)

FACTORS = tuple((1, -i) for i in range(1,15)) + tuple((2, 1-2*i) for i in range(1,16))


def poly(cs, m):
    result = 0
    for c in reversed(cs):
        result = m*result + c
    return result

def denominator_factor(m):
    return (m+14)**4 * prod(a*m+b for a,b in FACTORS)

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
    residual = power(residual, 1, 14, 4)
    bound=times(wB,NUM[-1])
    for c in reversed(NUM[:-1]):
        bound=plus(linear(bound,1,0),times(wB,c))
    out = []
    for sign in (1,-1):
        row = plus(bound, times(residual, sign))
        for offset in range(28):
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

"""Exact discrepancies and the fixed-offset certificate for GST v2.81."""
from functools import cache
from fractions import Fraction
from math import comb, factorial, perm, prod
from pathlib import Path
from gap import newton_terms

ROOT = Path(__file__).resolve().parents[1]
ORDER = 70
DEGREE = 3*ORDER + 6
NUM = (-12703894252556071247783100000000000, 6769308664361030132495761705839239995500000000, -7142602970263602880431977253682024772550000000, 3693996281438632372068076827197663864606250000, -1243728565463998233086891730570246864726000000, 305062790527910583447318958413528697151925000, -57700762278245358577324510980432068420715000, 8663197494918047265230120904527838637790625, -1040758588341417911171640940126312170894900, 98146165117666390583822821016832429987840, -6665656117239821393912034043224571387818, 199355498468642556788924716786403172405, 24526622529812399429499330788477463510, -5171861729578691657736542299021636260, 562669896229017489658540951613590428, -43054459215943362899299592880669525, 2236367135176970309100520158022200, -37435887515433381335466196348800, -7721759975510852717772205592370, 1169117720531472153989511842175, -106200277807547511624404194650, 7478246186850119874422233500, -435283040459583930889558440, 21388196231057589161857200, -890358760642950355629600, 31179005460890531524800, -902954261075377518720, 20968031416054406400, -368142287030668800, 4228432137999360, -13349446612992, -533479649280, 10779402240, -90685440, 294912)

FACTORS = tuple((1, -i) for i in range(1,16)) + tuple((2, 1-2*i) for i in range(1,17))


def poly(cs, m):
    result = 0
    for c in reversed(cs):
        result = m*result + c
    return result

def denominator_factor(m):
    return (m+15)**4 * prod(a*m+b for a,b in FACTORS)

def endpoint_error(m):
    if m < 20:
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
    residual = power(residual, 1, 15, 4)
    bound=times(wB,NUM[-1])
    for c in reversed(NUM[:-1]):
        bound=plus(linear(bound,1,0),times(wB,c))
    out = []
    for sign in (1,-1):
        row = plus(bound, times(residual, sign))
        for offset in range(30):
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

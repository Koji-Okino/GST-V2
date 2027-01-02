"""Exact discrepancies and the fixed-offset certificate for GST v2.84."""
from functools import cache
from fractions import Fraction
from math import comb, factorial, perm, prod
from pathlib import Path
from gap import newton_terms

ROOT = Path(__file__).resolve().parents[1]
ORDER = 76
DEGREE = 3*ORDER + 6
NUM = (2671224794539233263535680459343360000000, -12487830544105566541197030270379391813727324652800000, 13550195526263782812767160972128751354076117309920000, -7238144491232824912663629772183458213923180493360000, 2531439754755120111620767616658027578963018414970000, -649945423223312974527926484467603695718300481473520, 130086723323868352590732862021596884847010270147848, -21009092742769371413550942677244615894431904738336, 2789348520526181240921455938262240129669724391225, -306026973301162673578163434134077938971513183507, 27397391541754339842571219527031362388833268692, -1902201225885421757654920615577271945411158076, 83776530990860140863979927271966888496732678, 1039663739365809693352050683496600393619806, -682993273681586203401711642371183482509660, 84945227633360083968987287757740534718732, -7116316396026736044409580085821162267223, 440547674234617277892161220162992689341, -18024065803607480547003748068163034760, 49696221167311727738790952970043240, 76102130310717165069510723514162320, -9003800687654942178673857033812400, 712769448770164204399441542597120, -45147738841053004622226100032000, 2408567280912706775755127984640, -110182357372740581156127229440, 4338695509557464336078426112, -146373262748065371038552064, 4180242791098357542789120, -98966009548265987432448, 1873912607367550599168, -26460364720628957184, 229605554470060032, 14160400809984, -33660162539520, 498231410688, -3425697792, 9437184)

FACTORS = tuple((1, -i) for i in range(1,18)) + tuple((2, 1-2*i) for i in range(1,18))


def poly(cs, m):
    result = 0
    for c in reversed(cs):
        result = m*result + c
    return result

def denominator_factor(m):
    return (2*m+33)**4 * prod(a*m+b for a,b in FACTORS)

def endpoint_error(m):
    if m < 21:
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
    B=[0]*(s+1)
    N=[0]*(s+1)
    j0=(s+1)//2
    h=s-j0
    a=2*j0-s
    term=comb(j0,h)*2**a
    for j in range(j0,s+1):
        B[j]=s*(s-1)*(s-2)*term
        if s>=9:
            # C(j-4,h-2-e)/C(j,h) = (h)_(2+e) (a)_(2-e)/(j)_4.
            q=h-2
            three=((a+5*q)*a*(a-1)+8*q*(h-2)*a+(4*q-3)*(h-2)*(h-3))
            numerator=term*(s-2)*h*(h-1)*three
            N[j], rem=divmod(numerator,(j-1)*(j-2)*(j-3))
            assert rem==0
        term=term*4*(j+1)*h//((a+1)*(a+2))
        h-=1
        a+=2
    if s<9:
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
    residual = power(residual, 2, 33, 4)
    bound=times(wB,NUM[-1])
    for c in reversed(NUM[:-1]):
        bound=plus(linear(bound,1,0),times(wB,c))
    out = []
    for sign in (1,-1):
        row = plus(bound, times(residual, sign))
        for offset in range(33):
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
    from translation import translate
    return translate(rows(s)[side],m0)

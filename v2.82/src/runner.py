"""Exact discrepancies and the fixed-offset certificate for GST v2.82."""
from functools import cache
from fractions import Fraction
from math import comb, factorial, perm, prod
from pathlib import Path
from gap import newton_terms

ROOT = Path(__file__).resolve().parents[1]
ORDER = 72
DEGREE = 3*ORDER + 6
NUM = (3707990320676293680931996853760000000, -4078969185431332340548408794826517038526764800000, 4347203617257369063170444089400647510754821920000, -2274623617967216170403445953791841783791182960000, 776495052050164444757534564477187757691773110000, -193683999719416363022606216172654185639951476320, 37415000289517954230959852533669250655401977848, -5775707541936250668477465308541396490745323176, 721677143224033965468300560978246434463054943, -72455877545975622251859169015611865920925698, 5581837002656492607496880862727961622453536, -272921586420714634712553554886361134041672, -2758197613981435664362727439697273219438, 2429032895458248971350141153557885905548, -324035986846263531127517160459029359204, 28527284216343832956255652478867320408, -1810859196015598777946585123547657705, 70365475446658881189233144529203430, 918483494082734647551824472465300, -473441834029640510198154356167800, 53075540441429981431849640763840, -4188542180375456813894970599040, 266414293381940365334519005440, -14232162935944763811405473280, 647055797674268980081144320, -25037549750158514155392000, 817105037506673340291072, -22078498303921122545664, 478108945850147848192, -7796953736446246912, 81710893635272704, -171668581777408, -10839173169152, 195770580992, -1535901696, 4718592)

FACTORS = tuple((1, -i) for i in range(1,17)) + tuple((2, 1-2*i) for i in range(1,17))


def poly(cs, m):
    result = 0
    for c in reversed(cs):
        result = m*result + c
    return result

def denominator_factor(m):
    return (2*m+31)**4 * prod(a*m+b for a,b in FACTORS)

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
    residual = power(residual, 2, 31, 4)
    bound=times(wB,NUM[-1])
    for c in reversed(NUM[:-1]):
        bound=plus(linear(bound,1,0),times(wB,c))
    out = []
    for sign in (1,-1):
        row = plus(bound, times(residual, sign))
        for offset in range(31):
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

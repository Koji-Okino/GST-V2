"""Exact discrepancies and the fixed-offset certificate for GST v2.83."""
from functools import cache
from fractions import Fraction
from math import comb, factorial, perm, prod
from pathlib import Path
from gap import newton_terms

ROOT = Path(__file__).resolve().parents[1]
ORDER = 74
DEGREE = 3*ORDER + 6
NUM = (-8683317618811886495518194401280000000, 19700571528974096224757551169600387646121574400000, -21192222253101530482756541732010757459500072960000, 11208348941915326523762691733596686277631672320000, -3874828369405366140951343590762078511250288640000, 981269727427774646507566964072767961942620968960, -193139299533176660955889313060009849884862164224, 30540912562812677864605163018754951704553546624, -3943333505153997832196804665766666983188313968, 415800534329921370903275317181641949233237824, -34923278122018913103948008902776324224893176, 2128178614394442600970068427202454091998360, -54860779694830941797085065603549054812583, -7233987725382436439308789486996672784224, 1376988230421740333086600312032585770940, -140719115845008420607506867552990822704, 10337412471980597898140680606708046486, -537932989461400856260093391088543840, 12815038616153487150100969771893780, 1103448272601840751676785428920280, -191871573005597023643560556984055, 17641028050477922503276276067520, -1237704838282526837845579568160, 71823817385850766983709466880, -3542074118348970392955585600, 149608973572545102752947200, -5397959023128779122976256, 164601182376253704585216, -4158917441905948396032, 84143447277463289856, -1276179624362696704, 12183876807884800, -12615067779072, -1697974583296, 27659468800, -202899456, 589824)

FACTORS = tuple((1, -i) for i in range(1,17)) + tuple((2, 1-2*i) for i in range(1,18))


def poly(cs, m):
    result = 0
    for c in reversed(cs):
        result = m*result + c
    return result

def denominator_factor(m):
    return (m+16)**4 * prod(a*m+b for a,b in FACTORS)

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
    residual = power(residual, 1, 16, 4)
    bound=times(wB,NUM[-1])
    for c in reversed(NUM[:-1]):
        bound=plus(linear(bound,1,0),times(wB,c))
    out = []
    for sign in (1,-1):
        row = plus(bound, times(residual, sign))
        for offset in range(32):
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

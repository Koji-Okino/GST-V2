"""Build and replay the two-quadrant certificate for the uniform error bound.

One route multiplies binomial-basis rows. A second forms the cleared polynomials
at integer nodes and takes ordinary forward differences. Both use integers.
"""
import argparse
import json
from functools import lru_cache
from math import comb, factorial
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "data"
N = 8
DEGREE = 3*N + 6
BASES = ((0, 32), (64, -8))
LOW = {4:{2:-12, 3:-48}, 5:{3:54}, 6:{3:12, 4:128},
       7:{4:320, 5:600}, 8:{4:120, 5:1800, 6:2304}}


def choose(n, k):
    return comb(n, k) if 0 <= k <= n else 0


def newton(values):
    values = list(values)
    coefficients = []
    while values:
        coefficients.append(values[0])
        values = [b-a for a, b in zip(values, values[1:])]
    return coefficients


@lru_cache(maxsize=None)
def input_rows(s):
    b, z = [0]*(s+N+1), [0]*(s+N+1)
    for j in range((s+1)//2, s+1):
        a, h = 2*j-s, s-j
        q = h-2
        b[j] = s*(s-1)*(s-2)*2**a*comb(j, h)
        if s in LOW:
            z[j] = LOW[s].get(j, 0)
        else:
            weights = (a+5*q, 8*q, 4*q-3)
            z[j] = 2**a*j*(s-2)*sum(w*choose(j-4, q-e) for e,w in enumerate(weights))
    return b, z


def affine(row, scale, shift):
    """Multiply a binomial-basis polynomial by scale*m + shift."""
    return [(scale*j+shift)*c + (scale*j*row[j-1] if j else 0)
            for j,c in enumerate(row)]


def plus(left, right, factor=1):
    return [a+factor*b for a,b in zip(left, right)]


@lru_cache(maxsize=None)
def cleared_rows(s):
    b, z = input_rows(s)

    def power_w(row, degree):
        for _ in range(degree):
            row = affine(row, 4, -s)
        return row

    w4b = power_w(b, 4)
    mid = plus(affine(affine(w4b, 1, 5), 18, 0),
               affine(affine(w4b, 2, -s), 2, -1), -1)
    u = [-48*s*v for v in b]
    for coefficient in (44*s*s, -6*s**3, s**4):
        u = plus(affine(u, 2, 0), b, coefficient)
    u = plus(u, affine(power_w(b, 2), 4*s*s, 0))
    if s == 4:
        u = plus(u, w4b, -2)
    residual = plus(u, affine(power_w(z, 4), 4, 0), -1)
    residual = affine(affine(affine(residual, 2, -1), 2, 0), 1, 5)
    return plus(mid, residual), plus(mid, residual, -1)


def direct_pair(m, s):
    p, w = 2*m-s, 4*m-s
    b = s*(s-1)*(s-2)*choose(2*m, s)
    if s in LOW:
        z = sum(v*choose(m,j) for j,v in LOW[s].items())
    else:
        z = 0
        for j in range((s+1)//2, min(s,m)+1):
            a, h = 2*j-s, s-j
            q = h-2
            mix = ((a+5*q)*choose(j-4,q) + 8*q*choose(j-4,q-1)
                   + (4*q-3)*choose(j-4,q-2))
            z += comb(m,j)*2**a*j*(s-2)*mix
    u = 4*m*s*s*w*w - s*(48*(2*m)**3-44*s*(2*m)**2+6*s*s*2*m-s**3)
    if s == 4:
        u -= 2*w**4
    mid = (18*m*(m+5) - (2*m-1)*p)*w**4*b
    residual = 2*m*(m+5)*(2*m-1)*(u*b-4*m*w**4*z)
    return mid+residual, mid-residual


def quadrant(a0, h0):
    # Grid order in the file: index v, then index u; u+v <= DEGREE.
    grid = [[], []]
    for v in range(DEGREE+1):
        row = [[], []]
        for u in range(DEGREE+1-v):
            a, h = a0+u, h0+v
            j, s = a+h, a+2*h
            numerator = 2**(2*N)*factorial(h+N)*factorial(a)
            denominator = 2**a*j*factorial(j-N-4)
            for sign, coefficients in enumerate(cleared_rows(s)):
                value, remainder = divmod(numerator*coefficients[j], denominator)
                assert remainder == 0
                row[sign].append(value)
        for sign in range(2):
            grid[sign].append(newton(row[sign]))
    result = []
    for table in grid:
        array = [[0]*(DEGREE+1-v) for v in range(DEGREE+1)]
        for u in range(DEGREE+1):
            column = newton([table[v][u] for v in range(DEGREE+1-u)])
            for v,value in enumerate(column):
                array[v][u] = value
        flat = [n for row in array for n in row]
        assert min(flat) >= 0
        result.append({"positive":sum(n>0 for n in flat), "zero":flat.count(0),
                       "coefficients":array})
    return {"base":[a0,h0], "plus":result[0], "minus":result[1]}


def finite_part():
    finite = []
    for s in range(4,126):
        degree = s+N
        original = cleared_rows(s)
        # These nodes determine both fixed-s polynomials by their degree bounds.
        evaluated = list(zip(*(direct_pair(m,s) for m in range(degree+1))))
        assert all(newton(values)==row for values,row in zip(evaluated,original)), s
        shifted = list(zip(*(direct_pair(128+y,s) for y in range(degree+1))))
        for name, values, row in zip(("plus","minus"), shifted, original):
            coef = newton(values)
            vandermonde = [sum(row[j]*choose(128,j-i) for j in range(i,degree+1))
                           for i in range(degree+1)]
            assert coef == vandermonde
            assert min(coef) >= 0 and coef[0] > 0, (s,name)
            finite.append({"s":s, "sign":name, "positive":sum(n>0 for n in coef),
                           "zero":coef.count(0), "constant":str(coef[0])})
    return finite


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    if not __debug__:
        parser.error("Assertions must be enabled.")
    quadrants = [quadrant(*base) for base in BASES]
    records = {"degree":DEGREE, "quadrants":quadrants, "finite":finite_part()}
    path = DATA / "uniform_certificate.json"
    if args.write:
        path.write_bytes((json.dumps(records,indent=2)+"\n").encode("ascii"))
    else:
        assert json.loads(path.read_bytes()) == records
    for quadrant_data in quadrants:
        print("Quadrant",quadrant_data["base"],
              [(quadrant_data[s]["positive"],quadrant_data[s]["zero"]) for s in ("plus","minus")])
    print("All 244 fixed-span sign rows reproduced by evaluation and basis multiplication.")


if __name__=="__main__":
    main()

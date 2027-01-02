"""GST v2.90 Final. Python 3.10+. Run with --help for the two modes."""
import argparse
import csv
import subprocess
import json
from fractions import Fraction
from math import comb
from pathlib import Path

from exact_rows import errors


def fixed_error(m, p):
    """Fixed-p rational formula on 2m-p >= 9 and m >= p+4."""
    s, w = 2*m-p, 2*m+p
    b = s*(s-1)*(s-2)*comb(2*m, p)
    n = 0
    for i in range(p//2+1):
        j, a = m-i, p-2*i
        h = s-j-2
        terms = [(a+5*h, a-2), (8*h, a-1), (4*h-3, a)]
        row = sum(c*comb(j-4, k) for c,k in terms if k >= 0)
        n += comb(m,i)*2**a*j*(s-2)*row
    z = 2*m
    u = 4*m*s*s*w*w-s*(48*z**3-44*s*z*z+6*s*s*z-s**3)
    den = 4*m*w**4*b
    return Fraction(u*b-4*m*w**4*n, den), den


def positive_from(base, degree, evaluate):
    """A nonnegative Newton row and positive constant certify the entire ray."""
    while True:
        row = [evaluate(x) for x in range(base, base+degree+1)]
        if any(x.denominator != 1 for x in row):
            raise ArithmeticError("denominator clearing failed")
        if row[0] > 0:
            while len(row) > 1:
                row = [b-a for a,b in zip(row,row[1:])]
                if row[0] < 0:
                    break
            else:
                return base
        base *= 2


def upper(rank):
    q = rank-1
    stop = 36*q+1
    base = max(128, stop+5)
    # It suffices to order all adjacent signed errors and keep the last positive.
    for p in range(stop-1):
        def adjacent(m):
            a,b = fixed_error(m,p)
            c,d = fixed_error(m,p+1)
            return (a-c)*b*d
        base = positive_from(base, 2*p+17, adjacent)
    last = stop-1
    def positive(m):
        a,b = fixed_error(m,last)
        return a*b
    base = positive_from(base,last+8,positive)
    def tail(m):
        a,b = fixed_error(m,q)
        c,d = fixed_error(m,0)
        f = 8*m*m*(m+5)
        return (Fraction(stop,f)-c+a)*f*b*d
    return positive_from(base,q+19,tail)


def prefix_length(m):
    row = [abs(x) for x in reversed(list(errors(m)))]
    # A position qualifies when it strictly beats every remaining span.
    valid = len(row)
    maximum = -1
    for i in reversed(range(len(row))):
        if row[i] <= maximum:
            valid = i
        maximum = max(maximum,row[i])
    return valid


def thresholds(rank, base):
    # An inadmissible size is a failure, including a size with too few spans.
    last = [1]*rank
    for m in range(2,base):
        n = prefix_length(m)
        for i in range(n,rank):
            last[i] = m
    return [(i+1,m,2*m+3) for i,m in enumerate(last)]


def main():
    from pc_limit import limit_pc
    limit_pc()
    args = argparse.ArgumentParser(description=__doc__)
    args.add_argument('--rank', type=int, default=1)
    args.add_argument('--replay38', action='store_true',
                      help='Use the v2.88 tail theorem above 1401 arms and recover the thresholds below it')
    args.add_argument('--ray40', action='store_true', help='Use the upper bound certified by ray40.mjs')
    args.add_argument('--generic', action='store_true', help='Use the general Newton algorithm at every rank')
    args.add_argument('--out', type=Path)
    opt = args.parse_args()
    if opt.rank < 1:
        args.error("rank must be positive")
    if opt.ray40 and opt.replay38:
        args.error("choose one replay mode")
    if opt.ray40 or (3 <= opt.rank <= 40 and not opt.generic and not opt.replay38):
        scripts = Path(__file__).resolve().parent
        output = subprocess.check_output(['node', str(scripts/'ray40.mjs')], text=True)
        if json.loads(output) != json.loads((scripts.parent/'data/ray40.json').read_text()):
            raise ArithmeticError('ray certificate mismatch')
        rank, base = (40 if opt.ray40 else opt.rank), 750
    elif opt.replay38:
        rank, base = 38, 700
    else:
        rank, base = opt.rank, upper(opt.rank)
    print(f"Certified upper arm count {2*base+1}")
    results = thresholds(rank,base)
    if opt.replay38 and results[-1] != (38,682,1367):
        raise ArithmeticError(results[-1])
    if opt.out:
        with opt.out.open('w',encoding='ascii',newline='') as f:
            writer = csv.writer(f, delimiter='\t',lineterminator='\n')
            writer.writerow(['rank','last_failure_m','K'])
            writer.writerows(results)
    print(results)


if __name__ == '__main__':
    main()

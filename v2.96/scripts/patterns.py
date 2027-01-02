"""Exact circle partitions for the GST increment words."""
import argparse
import csv
import io
from fractions import Fraction as Q
from math import floor
from pathlib import Path

from pc_limit import limit_pc

REFERENCE = Path(__file__).resolve().parents[1] / "data" / "patterns10.tsv"
LAMBDA_BOUNDS = Q("36.3799337236384"), Q("36.3799337236385")


def polynomial(x):
    value = 1
    for coefficient in (-30, -232, -2, -61, -24, -4):
        value = value * x + coefficient
    return value


def bracket(h):
    """Keep every nonzero multiple through h strictly between integer crossings."""
    lower, upper = LAMBDA_BOUNDS
    assert polynomial(lower) < 0 < polynomial(upper)
    while True:
        a, b = (lower - 36) / 2, (upper - 36) / 2
        if all(floor(i*a) < i*a < i*b < floor(i*a)+1 for i in range(1,h+1)):
            return a, b
        mid = (lower + upper) / 2
        if polynomial(mid) < 0:
            lower = mid
        else:
            upper = mid


def partition(h):
    a, b = bracket(h)
    # A pair (c,d) denotes the exact number c+d*alpha.
    cuts = [(0,0)] + [(floor(j*a)+1,-j) for j in range(1,h+1)]
    cuts.sort(key=lambda x: x[0]+x[1]*a)
    cuts.append((1,0))
    intervals = []
    for start, stop in zip(cuts, cuts[1:]):
        c, d = start
        prefix = [c+floor((d+i)*a) for i in range(h+1)]
        word = ''.join(str(v-u) for u,v in zip(prefix,prefix[1:]))
        length = stop[0]-c, stop[1]-d
        assert min(length[0]+length[1]*slope for slope in (a,b)) > 0
        assert set(word) <= {'0','1'} and len(word) == h and prefix[0] == 0
        intervals.append((word, start, stop, length))
    assert len({w for w,*_ in intervals}) == h+1
    assert tuple(sum(row[3][i] for row in intervals) for i in (0,1)) == (1,0)
    return intervals


def as_tsv(rows):
    buf = io.StringIO(newline='')
    writer = csv.writer(buf, delimiter='\t', lineterminator='\n')
    writer.writerow(('word', 'left_constant', 'left_alpha', 'right_constant',
                     'right_alpha', 'length_constant', 'length_alpha'))
    for word, start, stop, length in rows:
        writer.writerow((word,*start,*stop,*length))
    return buf.getvalue()


def farey(h):
    """Find neighbours by maximizing lower bounds and minimizing upper bounds."""
    x, y = bracket(h)
    lo = max(Q(floor(j*x),j) for j in range(1,h+1))
    hi = min(Q(floor(j*y)+1,j) for j in range(1,h+1))
    a,b,c,d = lo.numerator,lo.denominator,hi.numerator,hi.denominator
    assert b*c-a*d == 1 and max(b,d) <= h < b+d and lo < x < y < hi
    return a,b,c,d


def certify(h):
    from collections import Counter
    a,b,c,d = farey(h)
    n = h+1
    predicted = {(-a,b):n-b, (c,-d):n-d, (c-a,b-d):b+d-n}
    rows = partition(h)
    measured = Counter(r[3] for r in rows)
    assert measured == {key:v for key,v in predicted.items() if v}
    assert len(measured) == (2 if b+d == n else 3)
    # Positive rotation. Check each proposed successor, including the wrap.
    x,_ = bracket(h)
    order = sorted(range(n),key=lambda j: (j*x)%1)
    for j,k in zip(order,order[1:]+order[:1]):
        step = b if j < n-b else -d if j >= d else b-d
        assert k == j + step
    lower = floor(h*x)
    assert all(w.count('1') in (lower,lower+1) for w,*_ in rows)
    upper = [z for w,_,_,z in rows if w.count('1') == lower+1]
    assert tuple(sum(v[i] for v in upper) for i in (0,1)) == (-lower,h)
    return (h,a,b,c,d,n-b,n-d,b+d-n,len(measured))


def main():
    if not __debug__:
        raise RuntimeError("Run without -O")
    limit_pc()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write',action='store_true',help='Regenerate both reference tables')
    parser.add_argument('--length',type=int,help='Print the exact partition for this length')
    args = parser.parse_args()
    if args.length is not None:
        if args.length < 1:
            parser.error('length must be a positive integer')
        certify(args.length)
        print(as_tsv(partition(args.length)),end='')
        return
    stats = [certify(h) for h in range(1,65)]
    assert stats[5][5:] == (1,2,4,3) and stats[9][1:] == (1,6,1,5,5,6,0,2)
    buf = io.StringIO(newline='')
    writer = csv.writer(buf, delimiter='\t', lineterminator='\n')
    writer.writerow(('h','a','b','c','d','count_u','count_v','count_u_plus_v','distinct'))
    writer.writerows(stats)
    rows = partition(10)
    def positions(word):
        return tuple(i for i,digit in enumerate(word,1) if digit=='1')
    rare = {(5,), (6,)} | {(i,i+6) for i in range(1,5)}
    common = {(i,i+5) for i in range(1,6)}
    assert {positions(w) for w,_,_,z in rows if z==(1,-5)} == rare
    assert {positions(w) for w,_,_,z in rows if z==(-1,6)} == common
    for (c,d),printed in [((1,-5),'5.0166'),((-1,6),'13.9801')]:
        for slope in bracket(10):
            assert abs(100*(c+d*slope)-Q(printed)) < Q('0.00005')
    for file,table in [(REFERENCE,as_tsv(rows)),(REFERENCE.with_name('frequencies.tsv'),buf.getvalue())]:
        if args.write:
            file.write_bytes(table.encode('ascii'))
        else:
            assert table.encode('ascii') == file.read_bytes()
    print('Verified exact frequencies and multiplicities for h=1..64, including all 11 ten-step words.')
    print('Two-frequency lengths:',[row[0] for row in stats if row[-1]==2])


if __name__ == '__main__':
    main()

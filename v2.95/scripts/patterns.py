"""Exact circle partitions for the GST increment words."""
import argparse
import csv
import io
from fractions import Fraction as Q
from math import floor
from pathlib import Path

from pc_limit import limit_pc

REFERENCE = Path(__file__).resolve().parents[1] / "data" / "patterns6.tsv"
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


def main():
    if not __debug__:
        raise RuntimeError("Run without -O")
    limit_pc()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write', action='store_true', help='Regenerate the six-increment table')
    parser.add_argument('--length', type=int, help='Print the exact partition for this length')
    args = parser.parse_args()
    if args.length is not None:
        if args.length < 1:
            parser.error('length must be a positive integer')
        print(as_tsv(partition(args.length)), end='')
        return
    for h in range(1,13):
        rows = partition(h)
        a, _ = bracket(h)
        k = floor(h*a)
        assert all(row[0].count('1') in (k,k+1) for row in rows)
        upper = [row[3] for row in rows if row[0].count('1') == k+1]
        assert tuple(sum(pair[i] for pair in upper) for i in (0,1)) == (-k,h)
    rows = partition(6)
    expected = {'100000':(1,-5), '000001':(1,-5), '100001':(-1,6)}
    for i in (1,2,3,4):
        expected['0'*i+'1'+'0'*(5-i)] = (0,1)
    assert {w:length for w,_,_,length in rows} == expected
    a,b = bracket(6)
    for (c,d),printed in [((1,-5),'5.0166'),((0,1),'18.9967'),((-1,6),'13.9801')]:
        for slope in (a,b):
            assert abs(100*(c+d*slope)-Q(printed)) < Q('0.00005')
    table = as_tsv(rows)
    if args.write:
        REFERENCE.write_bytes(table.encode('ascii'))
    else:
        assert table.encode('ascii') == REFERENCE.read_bytes()
    print('Certified partitions for h=1..12, seven exact h=6 frequencies and their rounding.')


if __name__ == '__main__':
    main()

"""Two-frequency lengths. Exact walk, run counts and direct rotation partitions."""
import argparse
from collections import Counter
from fractions import Fraction
from pathlib import Path
from pc_limit import limit_pc

DATA = Path(__file__).resolve().parents[1] / 'data'
LIMITS = (64, 100, 1000, 10**4, 10**6, 10**9, 10**12)


def sign_at(p, q):
    """Return q^6 f(36+2p/q); negative iff p/q is below alpha (p >= 0)."""
    x = 36*q + 2*p
    y, den = 1, 1
    for c in (-30, -232, -2, -61, -24, -4):
        den *= q
        y = y*x + c*den
    assert y != 0
    return y


def walk():
    a, b, c, d = 0, 1, 1, 1
    while True:
        p, q = a+c, b+d
        test = sign_at(p, q)
        assert b*c-a*d == 1 and sign_at(a,b) < 0 < sign_at(c,d)
        yield q-1, a, b, c, d, p, q, test
        if test < 0:
            a, b = p, q
        else:
            c, d = p, q


def accelerated(H):
    """Jump over a run with a fixed endpoint by binary search, truncated at H."""
    a,b,c,d = 0,1,1,1
    count = 0
    while b+d <= H+1:
        left = sign_at(a+c, b+d) < 0
        if left:
            r,R,p,Q = a,b,c,d
        else:
            r,R,p,Q = c,d,a,b
        assert R <= Q
        lo, hi = 1, (H+1-R)//Q
        while lo < hi:
            t = (lo+hi+1)//2
            if (sign_at(r+t*p,R+t*Q) < 0) == left:
                lo = t
            else:
                hi = t-1
        count += lo
        if left:
            a,b = r+lo*p,R+lo*Q
        else:
            c,d = r+lo*p,R+lo*Q
        assert b*c-a*d == 1 and sign_at(a,b)<0<sign_at(c,d)
    return count, max(b,d)-1, b+d-1


def partitions(n):
    # A fixed pair of rational bounds, independent of the walk.
    den = 2*10**13
    lo, hi = 3799337236384, 3799337236385
    assert sign_at(lo,den)<0<sign_at(hi,den)
    lower, upper = Fraction(0), Fraction(1)
    cuts = [(0,0),(1,0)]
    for h in range(1, n+1):
        j = (h*lo)//den
        assert j*den < h*lo < h*hi < (j+1)*den
        lower, upper = max(lower,Fraction(j,h)), min(upper,Fraction(j+1,h))
        a,b,c,d = lower.numerator,lower.denominator,upper.numerator,upper.denominator
        assert b*c-a*d == 1 and max(b,d) <= h < b+d
        cuts.append((j+1,-h))
        cuts.sort(key=lambda z:z[0]*den+z[1]*lo)
        gaps = Counter((x-u,y-v) for (u,v),(x,y) in zip(cuts,cuts[1:]))
        assert all(min(x*den+y*t for t in (lo,hi))>0 for x,y in gaps)
        u,v,w = h+1-b,h+1-d,b+d-h-1
        expected = {(-a,b):u,(c,-d):v,(c-a,b-d):w}
        assert gaps == {k:z for k,z in expected.items() if z}
        assert len(gaps) == (2 if w==0 else 3)
        yield h,a,b,c,d,u,v,w,len(gaps)


def record(name, header, rows, write):
    content = ('\t'.join(header.split())+'\n'+''.join(
        '\t'.join(map(str,r))+'\n' for r in rows)).encode('ascii')
    path = DATA / name
    if write:
        path.write_bytes(content)
    else:
        assert path.read_bytes()==content, name


def main():
    if not __debug__:
        raise RuntimeError('Run without -O')
    limit_pc()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write',action='store_true')
    parser.add_argument('--limit',type=int,help='Compute A(H) and the next length')
    args=parser.parse_args()
    if args.limit is not None:
        if args.limit<1:
            parser.error('Use a positive H')
        count,last,nxt=accelerated(args.limit)
        print(f'A({args.limit}) = {count}, last = {last}, next = {nxt}')
        return
    rows=[]
    for row in walk():
        rows.append(row)
        if row[0] > LIMITS[-1]:
            break
    lengths=[r[0] for r in rows]
    assert all(y-x in (row[2],row[4]) for x,y,row in zip(lengths,lengths[1:],rows))
    totals=[]
    for H in LIMITS:
        k,last,nxt=accelerated(H)
        assert k == sum(h<=H for h in lengths) and last==lengths[k-1] and nxt==lengths[k]
        totals.append((H,k,lengths[k-1],nxt))
    assert [t[1] for t in totals] == [10,12,17,22,35,66,90]
    direct=list(partitions(1000))
    assert [r[0] for r in direct if r[-1]==2] == [h for h in lengths if h<=1000]
    record('lengths.tsv','index h a b c d p q scaled_polynomial',
           [(i,*r) for i,r in enumerate(rows,1)],args.write)
    record('counts.tsv','H A last_included first_excluded',totals,args.write)
    record('frequencies.tsv','h a b c d count_u count_v count_u_plus_v distinct',direct,args.write)
    print('PASS: exact mediants and accelerated counts through 10^12, all circle partitions through 1000.')
    print('Last included and first excluded:', lengths[-2:])


if __name__ == '__main__':
    main()

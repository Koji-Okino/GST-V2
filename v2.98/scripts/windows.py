"""Exact rotation cells, first complete windows, missing counts and first returns."""
from collections import Counter, defaultdict
from fractions import Fraction
from pathlib import Path
import sys
from pc_limit import limit_pc

DATA = Path(__file__).resolve().parents[1] / "data"
DEN = 20_000_000_000_000
LO, HI = 3_799_337_236_384, 3_799_337_236_385
ZERO, ONE = (0, 0), (1, 0)


def polynomial(a):
    x = 36 + 2*a
    return x**6 - 30*x**5 - 232*x**4 - 2*x**3 - 61*x*x - 24*x - 4


def add(x,y):
    return x[0]+y[0], x[1]+y[1]


def mul(n,x):
    return n*x[0], n*x[1]


def pct(x):
    fmt = []
    for a in (LO,HI):
        num = (x[0]*DEN+x[1]*a)*1_000_000
        assert num % DEN != DEN//2
        v = (2*num+DEN)//(2*DEN)
        fmt.append(f"{v//10000}.{v%10000:04d}")
    assert fmt[0] == fmt[1]
    return fmt[0]


def convergents(t):
    p0,q0,p1,q1 = 0,1,1,0
    while True:
        a = int(t)
        p0,q0,p1,q1 = p1,q1,a*p1+p0,a*q1+q0
        yield p1,q1
        if q1 > 100:
            return
        t = 1/(t-a)


def cells(n):
    # At phase {-i alpha}, floor(x+j alpha) is ceil(i alpha)+floor((j-i) alpha).
    # This computes the word on the entire right-hand cell, including its left end.
    F = {i:(i*LO)//DEN for i in range(-n,n+1)}
    assert all(F[i] == (i*HI)//DEN and (i==0 or (i*LO%DEN and i*HI%DEN)) for i in F)
    cuts = sorted(range(n+1), key=lambda i: -i*LO % DEN)
    assert cuts == sorted(range(n+1), key=lambda i: -i*HI % DEN)
    points = [(-F[-i], -i) for i in cuts]+[ONE]
    mass, words = ZERO, set()
    for i,left,right in zip(cuts,points,points[1:]):
        size = add(right,mul(-1,left))
        assert all(size[0]*DEN+size[1]*a>0 for a in (LO,HI))
        w = ''.join('01'[F[j-i+1]-F[j-i]] for j in range(n))
        assert w not in words
        words.add(w)
        mass = add(mass,size)
        yield w,size
    assert mass == ONE and len(words) == n+1


def check_windows(h, cv, windows, hist, first):
    (p,q),(P,Q) = next((a,b) for a,b in zip(cv,cv[1:]) if a[1]<=h<b[1])
    eps = mul(1 if Q*LO>P*DEN else -1,(-P,Q))
    R = h-1+q+Q
    A = h-q+1
    dist = [defaultdict(lambda: ZERO) for _ in range(q+1)]
    done = defaultdict(lambda: ZERO)
    words = dict(cells(h))
    # Check the return law of every shortest cell without using the coverage table.
    delta = mul(1 if q*LO>p*DEN else -1,(-p,q))
    rare = {w for w,f in words.items() if f == delta}
    assert len(rare) == A
    joint = defaultdict(lambda: ZERO)
    for w,mass in cells(R+1):
        u = w[:h]
        if u in rare:
            gap = w.find(u,1)
            assert gap in (Q,q+Q)
            joint[u,gap] = add(joint[u,gap],mass)
    for u in rare:
        assert joint[u,Q] == add(delta,mul(-1,eps)) and joint[u,q+Q] == eps
    for w,mass in cells(R):
        seen = set()
        hit = None
        for i in range(q+Q):
            seen.add(w[i:i+h])
            if len(seen) == h+1 and hit is None:
                hit = i+h
            t = q+Q-1-i
            if t <= q:
                miss = h+1-len(seen)
                dist[t][miss] = add(dist[t][miss],mass)
        assert seen == words.keys() and hit is not None
        done[hit] = add(done[hit],mass)
    assert max(done) == R
    cum = ZERO
    for W in range(2*h,R+1):
        cum = add(cum,done[W])
        first.append((h,W,*done[W],*cum,pct(cum)))
    assert cum == ONE
    for t,obs in enumerate(dist):
        fail = mul(A+t-1,eps) if t else ZERO
        expected = {0:add(ONE,mul(-1,fail))}
        if t:
            counts = Counter(min(k+1,A,t,A+t-1-k) for k in range(A+t-1))
            expected.update({k:mul(v,eps) for k,v in counts.items()})
        assert obs == expected, (h,t,obs,expected)
        assert obs[0] == add(ONE,mul(-1,fail))
        windows.append((h,q,Q,R,t,R-t,*fail,pct(fail),pct(obs[0])))
        for j,mass in sorted(obs.items()):
            hist.append((h,t,j,*mass))


def check_returns():
    original = dict(cells(10))
    possible = defaultdict(lambda:defaultdict(lambda:ZERO))
    for w,mass in cells(31):
        word = w[:10]
        gap = next(i for i in range(1,22) if w[i:i+10] == word)
        possible[word][gap] = add(possible[word][gap],mass)
    assert possible.keys() == original.keys()
    assert Counter(original.values()) == {(1,-5):6,(-1,6):5}
    rows = []
    for word,f in sorted(original.items()):
        a,b = (16,21) if f == (1,-5) else (5,11)
        d = possible[word]
        assert set(d) == {a,b} and add(d[a],d[b]) == f
        assert add(mul(a,d[a]),mul(b,d[b])) == ONE
        rows.append((word,*f,pct(f),a,*d[a],b,*d[b]))
    return rows


def main():
    if not __debug__:
        raise RuntimeError('Run without -O')
    limit_pc()
    lo,hi = Fraction(LO,DEN),Fraction(HI,DEN)
    assert polynomial(lo) < 0 < polynomial(hi)
    cv = list(convergents(lo))
    assert cv == list(convergents(hi))
    assert [q for p,q in cv] == [1,5,16,21,79,100,279]
    windows,hist,first = [],[],[]
    for h in range(1,101):
        check_windows(h,cv,windows,hist,first)
    returns = check_returns()
    assert {r[1]:r[-1] for r in first if r[0]==10 and r[1] in (20,23,25,27,28,29,30)} == {
        20:'30.0994',23:'45.1491',25:'60.5302',27:'68.4242',28:'72.3711',29:'76.3181',30:'100.0000'}
    tables = [
        ('windows','h q Q R deficit length fail_A fail_B fail_pct complete_pct',windows),
        ('missing','h deficit missing mass_A mass_B',hist),
        ('coverage','h length first_A first_B complete_A complete_B complete_pct',first),
        ('returns10','word freq_A freq_B freq_pct gap1 joint1_A joint1_B gap2 joint2_A joint2_B',returns)]
    for name,header,rows in tables:
        data = (header.replace(' ','\t')+'\n'+''.join('\t'.join(map(str,r))+'\n' for r in rows)).encode('ascii')
        path = DATA/(name+'.tsv')
        if sys.argv[1:] == ['--write']:
            path.write_bytes(data)
        else:
            assert path.read_bytes() == data, name
    print(f"PASS: h=1..100, {len(windows)} window checks, {len(hist)} missing-count masses, "
          f"{len(first)} coverage rows, all least-frequent returns and 11 length-ten first-return laws.")


if __name__ == '__main__':
    main()

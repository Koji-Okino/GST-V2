"""Count starts over all separating repertoires using conditional counts and a second Boolean expansion."""
from itertools import product,combinations
from collections import Counter
from pathlib import Path
import json,sys
from repertoires123 import bits,members,counter,clauses,ALL,I,polynomial,limit_pc
from classify123 import allowed
D=Path(__file__).resolve().parent/'data'
def main(write=False):
    cs,_=clauses()
    count=counter(cs)
    # A second conditional count fixes present variables, drops hit clauses
    # and uses the deletion-contraction size polynomial on remaining types.
    def C(*on):
        ids=bits(set(on))
        return sum(polynomial(tuple(c for c in cs if not c&ids),ALL^ids))
    def intersection(on,off):
        return sum((-1)**j*sum(C(*on,*subset) for subset in combinations(off,j)) for j in range(len(off)+1))
    def counts(boundary):
        def n(on,off=()):
            on=set(on);off=set(off)|({119,120,121} if boundary else set())
            if on&off:return 0
            v=count(on,off)
            assert v==intersection(on,sorted(off))
            return v
        total=n([])
        first={q:n([q]) for q in I}
        F=sum(first.values())
        a=lambda *s:n(s)
        two96=a(96,104,113)+a(96,104,114)-a(96,104,113,114)
        two99=first[99]-n([99],[104,116,117])
        sums=[F-sum(first[q] for q in (82,83,84,85,87,88,96,99,101,103,105)),
              first[91]+first[107]+first[116]+first[90]-n([90],[102,104]),
              F-sum(first[q] for q in (82,83,96,99))+two96+two99,
              F-sum(first[q] for q in (82,83,96,87,99))+a(87,107)+a(99,116),
              F-sum(first[q] for q in (82,83,87,96,99))]
        check=[]
        for e in range(5):
            z=0
            for q in I:
                extra={(1,90):(102,104),(2,96):(104,113,114),(2,99):(104,116,117),(3,87):(107,),(3,99):(116,)}.get((e,q),())
                for flags in product((0,1),repeat=len(extra)):
                    on={q}|{k for k,f in zip(extra,flags) if f}
                    if q in allowed(on|{90},e):z+=n(on,set(extra)-on)
            check.append(z)
        assert sums==check
        hist=Counter();common=Counter()
        for flags in product((0,1),repeat=4):
            ids=(102,104,107,116)
            on={q for q,f in zip(ids,flags) if f}
            v=n(on,set(ids)-on)
            p=on|{90,91}
            good=allowed(p,1)
            assert all(good<=allowed(p,j) for j in range(5))
            hist[len(good)]+=v
            common[','.join(map(str,sorted(good)))]+=v
        assert sum(hist.values())==total and sum(i*j for i,j in hist.items())==sums[1]
        print('boundary' if boundary else 'all',total,F,sums,'common',sorted(hist.items()))
        return dict(repertoires=total,pairs=F,optimal_pairs=sums,common_histogram=dict(sorted(hist.items())),common_sets=dict(sorted(common.items())))
    a,b=counts(False),counts(True)
    assert (a['repertoires'],a['pairs'])==(302818560,8510739200)
    assert (b['repertoires'],b['pairs'])==(13559040,367991040)
    old=json.loads((D/'starts123.json').read_bytes())
    assert [x-y for x,y in zip(a['optimal_pairs'],b['optimal_pairs'])]==old['optimal_incidences']
    out=json.dumps(dict(all=a,boundary=b),indent=2)+'\n'
    file=D/'counts124.json'
    if write:file.write_text(out,encoding='ascii')
    else:assert file.read_text(encoding='ascii')==out
    print('PASS direct rule, inclusion-exclusion, conditional polynomials, v2.123 difference')
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    limit_pc();main(sys.argv[1:]==['--write'])

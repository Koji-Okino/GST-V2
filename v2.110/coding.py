"""Check binary coding on bounded tails, and audit the actual GST choices."""
from check110 import prefix
from two_digits import *
from rectangles import rect
from support import alternate
from itertools import product
def main():
    stats=Counter()
    for path in product((2,3),repeat=14):
        r,p,W=prefix(path)
        assert p>=MIN
        for b in (2,3):
            q=b*p+r;T=W+alternate(q-1,r,p,q)
            assert band(p,q,T)==(2,2)
            stats['bounded_prefixes']+=1
            for a in (2,3):
                assert bool(rect(p,q,a*q+p,T,a*q+p-1))==(a==2)
                stats['next_digits']+=1
    # Five bounded digits after histories with both small and large ratios.
    for head in [(200000,),(5,40000),(200000,1),(200000,1,1),(200000,1000000)]:
        for tail in product((2,3),repeat=5):
            p,q,T=prefix(head+tail)
            assert p>=MIN and band(p,q,T)==(2,2)
            stats['mixed_prefixes']+=1
    cv,_=cf()
    T=0
    with (DATA/'census.tsv').open(encoding='ascii') as f:
        for (p,q,Q),row in zip(prev.blocks(cv),csv.DictReader(f,delimiter='\t'),strict=True):
            assert int(row['q'])==q
            x=rect(p,q,Q,T,Q-1)
            assert bool(x)==bool(int(row['hit']))
            stats['actual_digits']+=1;stats['actual_hits']+=bool(x)
            T+=alternate(Q-1,p,q,Q)
    stats['mismatches']=0
    print(dict(stats))
    save('coding.json',json.dumps(dict(stats),indent=2)+'\n')
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    limit_pc();main()

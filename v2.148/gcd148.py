"""Finite tests of the prime-power obstruction, including merged and missing factors."""
from budget import ROOT,cap
from math import comb,gcd,lcm
from collections import Counter
import sys,json

def degree(a,b,r,s,p,Q):
    h=Counter()
    h[r%p]+=a;h[s%p]+=b
    return sum(v%Q for u,v in h.items() if u)
def run():
    primes=[p for p in range(2,98) if all(p%d for d in range(2,p))]
    out=[]
    for r,s in [(1,3),(2,5),(3,6),(5,5),(4,9)]:
        pairs=restrictions=large=positive=0
        for a in range(1,41):
            for b in range(1,41):
                v=[0]*(a+b+1)
                for i in range(a+1):
                    z=comb(a,i)*r**i
                    for j in range(b+1):v[i+j]+=z*comb(b,j)*s**j
                L=lcm(*range(1,b+1))
                for y in range(2,a+b+1):
                    g=gcd(v[y],v[y-1]);pairs+=1
                    if r==1 and s==3 and y<=b<=a<2*b:assert (12*L)%g==0
                    for p in primes:
                        if p>y:
                            large+=1
                            good=degree(a,b,r,s,p,p)<=y-2
                            assert good==(g%p==0)
                            positive+=good
                        if g%p==0:
                            Q=p
                            while g%Q==0:
                                assert degree(a,b,r,s,p,Q)<=y-2
                                restrictions+=1;Q*=p
                    if (r,s,a,b,y)==(1,3,25,25,5):
                        assert g==20 and degree(a,b,r,s,5,25)==0
        out.append([r,s,pairs,restrictions,large,positive])
    total=[sum(row[i] for row in out) for i in range(2,6)]
    print('PASS pairs, necessary conditions, large-prime equivalences, positives',total)
    return dict(columns=['r','s','pairs','prime powers dividing gcd','p>y tests','p>y dividing gcd'],
                prime_limit=97,rows=out,totals=total)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    cap();assert sys.argv[1:] in ([],['--write'])
    v=(json.dumps(run(),indent=2)+'\n').encode('ascii');p=ROOT/'data/gcd148.json'
    if sys.argv[1:]:p.write_bytes(v)
    else:assert p.read_bytes()==v

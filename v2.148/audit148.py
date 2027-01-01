"""Revisit height by columns, then check the two sides of prior first jumps."""
from budget import ROOT,cap
from math import comb
from fractions import Fraction
from rational146 import reduced
import json,sys

def run():
    target=json.loads((ROOT/'data/height148.json').read_bytes())
    best={};pairs=0
    # Construct the LCM using maximal prime powers instead of gcd updates.
    L=1
    for b in range(1,2373):
        for p in range(2,b+1):
            if b%p:continue
            u=b
            while u%p==0:u//=p
            if u==1:L*=p
            break
        lo=max(21,(10*b+32)//33);hi=min(719,2*(b-2)//3)
        if lo>hi:continue
        val=3**lo*comb(b,lo)*comb(b+lo,(lo+1)//2)
        for n in range(lo,hi+1):
            if n>lo:
                # Replace n-1 by n. A new lower index enters only for odd n.
                extra=(n+1)//2 if n%2 else b+n-n//2
                val,rem=divmod(val*3*(b-n+1)*(b+n),n*extra)
                assert rem==0
            den=49152*L*n**5
            assert val>den
            if n not in best or val*best[n][1]<den*best[n][0]:
                best[n]=val,den,b
            pairs+=1
    assert pairs==target['pairs']==464345 and len(best)==699
    for n,i,j,b,r in target['rows']:
        u,v,k=best[n];assert k==b and Fraction(u,v)==Fraction(r)
    print('PASS column traversal',pairs,'and 699 row minima')
    prior=json.loads((ROOT/'data/tail146.json').read_bytes())['rows']
    used=0;inside=0
    for d in prior:
        j,x,y=d['j'],d['x'],d['y'];n=x-1
        k=d['changes'][0]
        assert reduced(j,x,k-1)>0>reduced(j,x,k)
        used+=1
        inside+=2*y>=3*n and 10*k<=43*n
    print('PASS earlier first jumps',used,'with both endpoints in the strip',inside)
    return dict(column_pairs=pairs,minima=len(best),previous=used,in_strip=inside)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    cap();assert sys.argv[1:] in ([],['--write'])
    v=(json.dumps(run(),indent=2)+'\n').encode('ascii');p=ROOT/'data/audit148.json'
    if sys.argv[1:]:p.write_bytes(v)
    else:assert p.read_bytes()==v

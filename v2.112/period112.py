"""Large-offset examples for the eventual translation of the endpoints."""
from count_code import *
from two_digits import save
from itertools import product

def main():
    cnt=0;heads=0
    for n in range(4):
        for tail in product(range(1,6),repeat=n):
            h=history((5,200000)+tail);r=h[1];heads+=1
            y,lam=slope(r);a,b=lam.numerator,lam.denominator
            def get(c):return choose(*advance(*h,c),1)
            for u in [0,1,2,b//2,b-1]:
                c=b*r**8+u
                l,v=get(c)
                assert get(c+b)==(l+a,v+3*b)
                cnt+=1
    print('Translation trials',heads,cnt)
    save('period112.json',json.dumps(dict(prefixes=heads,translations=cnt,mismatches=0),indent=2)+'\n')
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    limit_pc();main()

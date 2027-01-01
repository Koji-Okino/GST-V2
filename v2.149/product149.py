"""Check the coefficient-free product formula by removing all small and exceptional primes."""
from coeff149 import coefficients,simplex_product,discriminant,coprime_part
from budget import ROOT,cap
from itertools import product
from math import gcd,factorial
from hashlib import sha256
import json,sys

def run():
    configs=[((1,3),24,16),((2,5),20,14),((1,2,4),7,9),((1,3,7),6,9),((1,2,3,4),4,8)]
    rows=[];stream=sha256()
    for r,limit,ymax in configs:
        q=len(r);count=positive=0
        for a in product(range(1,limit+1),repeat=q):
            C=coefficients(a,r,ymax)
            for y in range(q,len(C)):
                g=gcd(*C[y-q+1:y+1]);P=simplex_product(a,y)
                M=factorial(y)*discriminant(r)
                left,right=coprime_part(g,M),coprime_part(P,M)
                assert left==right,(a,r,y,g,P)
                count+=1;positive+=left>1
                stream.update(f'{a}|{r}|{y}|{g}|{P}|{left}\n'.encode('ascii'))
        row=dict(bases=r,exponent_limit=limit,y_limit=ymax,blocks=count,nontrivial_parts=positive)
        rows.append(row);print('PASS coefficient-free family',row,flush=True)
    return dict(rows=rows,blocks=sum(r['blocks'] for r in rows),nontrivial_parts=sum(r['nontrivial_parts'] for r in rows),sha256=stream.hexdigest())
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    cap();assert sys.argv[1:] in ([],['--write'])
    v=(json.dumps(run(),indent=2)+'\n').encode('ascii');p=ROOT/'data/product149.json'
    if sys.argv[1:]:p.write_bytes(v)
    else:assert p.read_bytes()==v

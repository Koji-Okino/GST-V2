"""Evaluate the original catalogue formula at every certified boundary.

No power-polynomial routine is imported. The coefficient of each product
is computed by an integer binomial convolution. This shares the catalogue
and mathematical definition with the primary calculation.
"""
from budget import ROOT,cap
from math import comb
from functools import lru_cache
from hashlib import sha256
import json,sys
if hasattr(sys,'set_int_max_str_digits'):sys.set_int_max_str_digits(0)
cat={r['code']:r['terms'] for r in json.loads((ROOT/'data/catalog141.json').read_bytes())['groups'][1]}

def difference(j,x,m):
    @lru_cache(None)
    def R(a,b):
        if a<0 or b<0:return 0
        term=comb(m-a,b)*3**b;total=term
        for ell in range(b):
            top=term*(m-ell)*(b-ell);bottom=3*(ell+1)*(m-a-b+ell+1)
            assert top%bottom==0
            term=top//bottom;total+=term
        return (comb(m,a)<<a)*total
    def Q(pos,code):return sum(c*R(pos-i-k,j-pos+k) for i,k,c in cat[code])
    return Q(x-2,'10120')-Q(x,'10420')

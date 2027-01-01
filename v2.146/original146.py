"""Original catalogue evaluator at rational m=M/B, with an integer common scale.

Returns j! B^j (Q_10120(x-2;m)-Q_10420(x;m)). No reduced recurrence
or endpoint-coefficient formula is imported. B must be a positive integer.
"""
from budget import ROOT
from math import comb,factorial
from functools import lru_cache
import json,sys
if hasattr(sys,'set_int_max_str_digits'):sys.set_int_max_str_digits(0)
cat={r['code']:r['terms'] for r in json.loads((ROOT/'data/catalog141.json').read_bytes())['groups'][1]}
def falling(M,k,B):
    r=1
    for h in range(k):r*=M-h*B
    return r
def scaled_difference(j,x,M,B=1):
    assert B>0 and M>j*B
    @lru_cache(None)
    def R(a,b):
        if a<0 or b<0:return 0
        deficit=j-a-b;assert deficit>=0
        term=falling(M-a*B,b,B)*3**b;total=term
        for ell in range(b):
            top=term*(b-ell)*(M-ell*B)
            bottom=3*(ell+1)*(M-(a+b-ell-1)*B)
            assert top%bottom==0
            term=top//bottom;total+=term
        coefficient=comb(j,a)*falling(j-a,deficit,1)
        return (coefficient*B**deficit*falling(M,a,B)*total)<<a
    def Q(pos,code):return sum(w*R(pos-i-k,j-pos+k) for i,k,w in cat[code])
    return Q(x-2,'10120')-Q(x,'10420')
def difference(j,x,m):
    r=scaled_difference(j,x,m);d=factorial(j);assert r%d==0
    return r//d

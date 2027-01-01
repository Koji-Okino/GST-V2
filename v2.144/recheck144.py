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

def run():
    data=json.loads((ROOT/'data/critical144.json').read_bytes())
    rows={}
    for row in data['rows']+data['rays']:
        key=row['j'],row['x']
        if key in rows:assert rows[key]==row
        rows[key]=row
    digest=sha256();n=0
    for index,((j,x),row) in enumerate(sorted(rows.items()),1):
        expected={j+1:1,3*j:-1}
        first=row['changes'][0];expected[first-1]=1;expected[first]=-1
        if len(row['changes'])==2:
            last=row['changes'][1];expected[last-1]=-1;expected[last]=1
        for m,sign in sorted(expected.items()):
            value=difference(j,x,m)
            assert (value>0)-(value<0)==sign,(j,x,m)
            digest.update(f'{j}\t{x}\t{m}\t{value}\n'.encode('ascii'));n+=1
        if index%256==0:print('original-formula pairs',index,'evaluations',n,flush=True)
    ret=dict(pairs=len(rows),evaluations=n,values_sha256=digest.hexdigest(),all_signs_match=True)
    print(ret,flush=True);return ret
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    cap();assert sys.argv[1:] in ([],['--write'])
    raw=(json.dumps(run(),indent=2)+'\n').encode('ascii');dest=ROOT/'data/recheck144.json'
    if sys.argv[1:]:dest.write_bytes(raw)
    else:assert raw==dest.read_bytes()

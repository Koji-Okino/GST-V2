"""Check the equality-list translation using legal moves and the distance table.

The lower-class table selects candidates. Prefix recursion itself obtains all
successors by testing the 24 orders in both directions. Its only numerical
input for shortest paths is the earlier distance oracle. No huge power of 2
is constructed.
"""
from collections import Counter
from functools import lru_cache
from hashlib import sha256
import json
from budget import ROOT, cap
from query138 import ORDERS, profile
from polynomial140 import allocation, templates
from peaks139 import exponent

P, L = (ORDERS.index(o) for o in ('ACBD', 'ACDB'))

def audit(j):
    m = j + 1
    base = 33*m
    seen = set()
    arcs = 0
    @lru_cache(None)
    def paths(x):
        nonlocal arcs
        r = sum(x)-base
        assert 0 <= r <= 33 and x[P] > 0
        if r in (0,33):
            return Counter({(r, x[P]-j, x[L], r): 1})
        d = profile(x)['shortest_steps']
        assert r <= d-base <= 38
        out = Counter()
        for i in range(24):
            for s in (-1,1):
                if s < 0 and not x[i]:
                    continue
                y = x[:i]+(x[i]+s,)+x[i+1:]
                v = profile(y)
                if isinstance(v,dict) and v['shortest_steps'] == d-1:
                    arcs += 1
                    for (end,a,b,peak),n in paths(y).items():
                        out[end,a,b,max(r,peak)] += n
        assert out
        return out
    rows = []
    for r,t,p,l in templates(j,True):
        key = (r,t,p-j,l)
        assert key not in seen
        seen.add(key)
        x = allocation(r,t,p,l,m)
        assert profile(x)['shortest_steps'] >= sum(x)
        v = paths(x)
        assert max(a+b for end,a,b,z in v)==0
        if r<33:
            assert all(end==0 and n%(1<<exponent(z))==0 for (end,a,b,z),n in v.items())
        if r<33 and all(a==b==0 for end,a,b,z in v) and sum(v.values())==1<<exponent(r):
            rows.append(key)
    expected = json.loads((ROOT/'data/sharp140.json').read_bytes())['from_degree2_offsets']
    assert sorted(rows) == sorted(map(tuple,expected)) and len(rows) == 227
    body = ''.join(','.join(map(str,row))+'\n' for row in sorted(rows))
    info = (len(seen),paths.cache_info().currsize,arcs,len(rows),sha256(body.encode('ascii')).hexdigest())
    paths.cache_clear()
    return info

if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    cap()
    ref = None
    for j in (43,44,1000,10**9):
        v = audit(j)
        if ref is None:
            ref = v
        assert v==ref
        print('PASS degree',j,'candidates, states, edges, equalities, offset SHA-256',*v,flush=True)

"""Check stored rational signs with the original catalogue formula.

The original146 evaluator imports neither the reduced recurrence nor the
endpoint formulas. A separate small-degree audit checks the exact scale
identity between the two evaluators, not only their signs.
"""
from budget import ROOT,cap
from fractions import Fraction as F
from math import factorial
from hashlib import sha256
import json,sys
from original146 import scaled_difference,falling
from rational146 import reduced,sign
if hasattr(sys,'set_int_max_str_digits'):sys.set_int_max_str_digits(0)
def run():
    data=json.loads((ROOT/'data/tail146.json').read_text());digest=sha256();count=0
    for r in data['rows']:
        j,x=r['j'],r['x'];block=r['changes'][1]
        points={F(block-1):-1,F(block):1,F(r['Q']):r['sign_at_Q'],F(r['corrected_approximation']):r['sign_at_corrected']}
        if 'root_interval' in r:
            a=r['root_interval'];points[F(a['mu_lower'])]=a['endpoint_signs'][0];points[F(a['mu_upper'])]=a['endpoint_signs'][1]
        for m,s in sorted(points.items()):
            value=scaled_difference(j,x,m.numerator,m.denominator)
            assert sign(value)==s,(j,x,str(m))
            digest.update(f'{j},{x},{m},{value}\n'.encode());count+=1
    identity=sha256();n=0
    for j in range(4,25):
        for x in range(3,j):
            y=j-x
            for offset in [F(2,3),F(5,7)]:
                m=j+1+offset;M,B=m.numerator,m.denominator
                u=scaled_difference(j,x,M,B);v=reduced(j,x,M,B)
                assert u*factorial(x)*factorial(y+2)*(M+B)==(1<<(x-2))*factorial(j)*falling(M+B,x-2,B)*v
                identity.update(f'{j},{x},{m},{u},{v}\n'.encode());n+=1
    assert n==462
    print('PASS original-definition rational signs:',len(data['rows']),'pairs,',count,'values',flush=True)
    print('PASS exact rational reduction identity:',n,'small-degree points',flush=True)
    return dict(pairs=len(data['rows']),evaluations=count,values_sha256=digest.hexdigest(),all_signs_match=True,exact_scale_identity_points=n,exact_scale_identity_sha256=identity.hexdigest())
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    cap();assert sys.argv[1:] in ([],['--write'])
    raw=(json.dumps(run(),indent=2)+'\n').encode();p=ROOT/'data/recheck146.json'
    if sys.argv[1:]:p.write_bytes(raw)
    else:assert p.read_bytes()==raw

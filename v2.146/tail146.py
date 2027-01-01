"""Regenerate 531 root certificates and audit the inverse-degree correction.

Every baseline pair is retained. For 29 preselected pairs, exact rational
bisection encloses j*(mu-Q) in an interval of width at most 2^-20.
No finite calculation supplies a sufficient infinite onset.
"""
from budget import ROOT,cap
from fractions import Fraction as F
from hashlib import sha256
import json,sys
sys.path.insert(0,str(ROOT/'inherited'))
from critical144 import certify
from rational146 import reduced,sign
from algebra146 import quadratic,correction,ceil
if hasattr(sys,'set_int_max_str_digits'):sys.set_int_max_str_digits(0)
def interval(j,x,block,q):
    lo=F(block-1);hi=F(block)
    assert reduced(j,x,lo.numerator,lo.denominator)<0<reduced(j,x,hi.numerator,hi.denominator)
    steps=(j-1).bit_length()+20
    for _ in range(steps):
        mid=(lo+hi)/2;value=reduced(j,x,mid.numerator,mid.denominator)
        if value==0:lo=hi=mid;break
        if value<0:lo=mid
        else:hi=mid
    assert j*(hi-lo)<=F(1,2**20)
    ls=sign(reduced(j,x,lo.numerator,lo.denominator));hs=sign(reduced(j,x,hi.numerator,hi.denominator))
    assert (ls,hs)==((-1,1) if lo<hi else (0,0))
    return dict(mu_lower=str(lo),mu_upper=str(hi),scaled_error_lower=str(j*(lo-q)),scaled_error_upper=str(j*(hi-q)),endpoint_signs=[ls,hs],steps=steps)
def run():
    base=json.loads((ROOT/'data/baseline145.json').read_text());rows=[];dig=sha256();special={9,10,41,42,45,100,512,1000,2000}
    source=base['rows']+base['extra']+base['rays']
    for index,a in enumerate(source,1):
        j,x,c=a['j'],a['x'],a['c'];r=certify(j,x)
        assert all(r[k]==a[k] for k in r),('baseline mismatch',j,x)
        q=quadratic(j,c);e=correction(c);new=q+e/j
        qsign=sign(reduced(j,x,q.numerator,q.denominator));psign=sign(reduced(j,x,new.numerator,new.denominator))
        assert qsign==(-1 if c==3 else 1)
        r.update(Q=str(q),E=str(e),corrected_approximation=str(new),old_prediction=ceil(q),new_prediction=ceil(new),old_error=r['changes'][1]-ceil(q),new_error=r['changes'][1]-ceil(new),sign_at_Q=qsign,sign_at_corrected=psign)
        if c==3:r['n']=j//3
        if c>3 or j//3 in special:r['root_interval']=interval(j,x,r['changes'][1],q)
        for u in [q,new]:
            v=reduced(j,x,u.numerator,u.denominator)
            dig.update(f'{j},{x},{u},{v}\n'.encode())
        rows.append(r)
        if index%64==0:print('certificates through',index,flush=True)
    c3=[r for r in rows if r['c']==3];rays=[r for r in rows if r['c']>3]
    bad3=[r['n'] for r in c3 if r['new_error']]
    assert len(rows)==531 and bad3==[10,41]
    assert all(r['new_error']==1 for r in c3 if r['new_error'])
    badr=[[r['c'],r['x'],r['new_error']] for r in rays if r['new_error']]
    assert len(badr)==12 and min(v[2] for v in badr)==-14 and max(v[2] for v in badr)==-1
    assert sum('root_interval' in r for r in rows)==29
    print('PASS 531 regenerated certificates; c3 corrected errors',bad3,'ray mismatches',len(badr),flush=True)
    print('PASS 1062 rational sign evaluations and 29 real-root enclosures',flush=True)
    return dict(pairs=531,c3_pairs=len(c3),ray_pairs=len(rays),c3_corrected_failures=bad3,ray_corrected_failures=badr,root_enclosures=29,scaled_interval_max_width='1/1048576',rational_sign_evaluations=1062,rational_reduced_values_sha256=dig.hexdigest(),sufficient_infinite_onset='not established',rows=rows)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    cap();assert sys.argv[1:] in ([],['--write'])
    data=(json.dumps(run(),indent=2)+'\n').encode();p=ROOT/'data/tail146.json'
    if sys.argv[1:]:p.write_bytes(data)
    else:assert p.read_bytes()==data

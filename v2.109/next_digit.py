"""Query a stored GST prefix or a finite prefix beginning with 5."""
from digits import band,rows,prev,limit_pc,rect
import argparse,json
def prefix(digits):
    if not digits or digits[0]!=5 or min(digits)<1:raise ValueError('Use positive partial quotients starting with 5.')
    p,q,T=1,5,23
    for a in digits[1:]:
        Q=a*q+p
        p,q,T=q,Q,T+prev.subtotal(p,q,Q)
    return p,q,T
def describe(p,q,T,a=None):
    z=band(p,q,T)
    out=dict(p=p,q=q,T=T,admissible=z,count=(z[1]-z[0]+1 if z else 0))
    if a is not None:
        if a<1:raise ValueError('The next partial quotient must be positive.')
        Q=a*q+p
        window=rect(p,q,Q,T,Q-1)
        assert bool(window)==bool(z and z[0]<=a<=z[1])
        out.update(a=a,Q=Q,rectangle=window)
    return out
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    limit_pc()
    ap=argparse.ArgumentParser(description=__doc__)
    x=ap.add_mutually_exclusive_group(required=True)
    x.add_argument('--q',type=int);x.add_argument('--prefix',type=int,nargs='+')
    ap.add_argument('--digit',type=int)
    arg=ap.parse_args()
    if arg.q is not None:
        row=next((r for r in rows() if r['q']==arg.q and arg.q>1),None)
        if row is None:ap.error('Choose a stored denominator q >= 5.')
        out=describe(row['p'],arg.q,row['T'],row['actual'] if arg.digit is None else arg.digit)
        out['actual']=row['actual']
    else:out=describe(*prefix(arg.prefix),arg.digit)
    print(json.dumps(out,indent=2))

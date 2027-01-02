"""Query an exact two-digit interval, a second digit and its window rectangle."""
import argparse,csv,json
from two_digits import DATA,MIN,selector,choose,limit_pc
from check110 import prefix
from support import alternate
from rectangles import rect

def describe(digits,b=None,a=None):
    if len(digits)<1 or digits[0]!=5 or min(digits)<1:
        raise ValueError('Supply positive partial quotients starting with 5, after the initial zero.')
    if any(v is not None and v<1 for v in (a,b)) or (a is not None and b is None):
        raise ValueError('Use positive digits. A second digit needs a first digit.')
    r,p,W=prefix(digits[1:])
    result=dict(r=r,p=p,W=W)
    if p>=MIN:
        l,h,j=selector(r,p,W)
        result.update(J=[l,h],nearest=j)
    else:
        result['selector']='p below the sufficient cutoff. Specify --b for the single interval.'
    if b is not None:
        q=b*p+r
        band=choose(r,p,W,b)
        result.update(b=b,q=q,I=band,count=band[1]-band[0]+1 if band else 0)
        if a is not None:
            Q=a*q+p
            box=rect(p,q,Q,W+alternate(q-1,r,p,q),Q-1)
            assert bool(box)==bool(band and band[0]<=a<=band[1])
            result.update(a=a,Q=Q,hit=bool(box),rectangle=box)
    return result

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    g=ap.add_mutually_exclusive_group(required=True)
    g.add_argument('--prefix',nargs='+',type=int)
    g.add_argument('--q',type=int,help='GST denominator in the census, at least 16')
    ap.add_argument('--b',type=int)
    ap.add_argument('--a',type=int)
    args=ap.parse_args()
    digits,b,a=args.prefix,args.b,args.a
    if args.q is not None:
        if b is not None:ap.error('--q fixes b')
        history=[]
        with (DATA/'census.tsv').open(encoding='ascii') as f:
            for row in csv.DictReader(f,delimiter='\t'):
                if int(row['q'])==args.q and len(history)>=2:
                    digits,b=history[:-1],history[-1]
                    if a is None:a=int(row['actual_a'])
                    break
                history.append(int(row['actual_a']))
            else:ap.error('Use a GST denominator in the census, at least 16.')
    try:print(json.dumps(describe(digits,b,a),indent=2))
    except ValueError as e:ap.error(str(e))

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    limit_pc();main()

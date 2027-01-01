"""Boundary only, no persistence assertion. Boundary witnesses, exact row equality, per-size counts and signed row digests."""
import sys,json
from hashlib import sha256
from pathlib import Path
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'continuation'))
from rank56 import window,HEADER
from direct_rows import direct
from exact_rows import errors
from budget import cap
def digest(row):
    return sha256(''.join(f'{i}\t{x.numerator}\t{x.denominator}\n' for i,x in enumerate(row,1)).encode('ascii')).hexdigest()
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    cap()
    assert sys.argv[1:] in ([],['--write'])
    rows=[];check=[]
    for m in range(1807,1814):
        d=list(direct(m));e=list(errors(m))
        assert len(d)==2*m-3 and d==e
        z=window(m,100)
        assert z[3:6]==((101,100,99) if m<1810 else (100,101,100))
        assert (z[6]<0 if m<1810 else z[6]>0) and z[7]>0
        rows.append(dict(zip(HEADER,z)))
        check.append(dict(arms=2*m+1,spans=len(d),first_span=1,last_span=len(d),direct_sha256=digest(d),moments_sha256=digest(e)))
        print(z[:6],len(d),flush=True)
    total=sum(r['spans'] for r in check)
    assert total==25319
    print('spans',total)
    for name,obj in [('rank100',rows),('spans100',dict(total=total,mismatches=0,rows=check))]:
        data=(json.dumps(obj,indent=2)+'\n').encode('ascii')
        path=ROOT/'data'/(name+'.json')
        if sys.argv[1:]==['--write']:path.write_bytes(data)
        else:assert path.read_bytes()==data

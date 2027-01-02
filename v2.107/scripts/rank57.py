"""Boundary witnesses for rank 57. No extrapolation to the infinite range."""
import sys,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'baseline106/scripts'))
from rank56 import window, HEADER
from direct_rows import direct
from exact_rows import errors
from pc_limit import limit_pc

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    limit_pc()
    rows=[]
    n=0
    for m in range(1025,1031):
        d=list(direct(m))
        assert d==list(errors(m))
        n+=len(d)
        r=window(m,57)
        print('Rank scan:',r[:6],len(d),'spans match.',flush=True)
        rows.append(r)
    assert all(r[3:6]==(58,57,56) for r in rows[:3])
    assert all(r[3:6]==(57,58,57) for r in rows[3:])
    result=dict(threshold=2057,spans=n,rows=[dict(zip(HEADER,r)) for r in rows],
                ray_certificate='ray57.json',certified_from=2059)
    print('Total spans:',n)
    assert n==12312 and rows[2][-2]<0<rows[3][-2]
    path=ROOT/'data/rank57.json'
    encoded=(json.dumps(result,indent=2)+'\n').encode('ascii')
    if sys.argv[1:]==['--write']:path.write_bytes(encoded)
    else:assert path.read_bytes()==encoded

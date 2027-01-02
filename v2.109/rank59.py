"""Exact rank-59 boundary search only. This finite scan supplies a lower bound."""
import sys,json
from pathlib import Path
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'baseline107/baseline106/scripts'))
from rank56 import window,HEADER
from direct_rows import direct
from exact_rows import errors
from pc_limit import limit_pc
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    limit_pc()
    rows=[]
    for m in range(1061,1067):
        d=list(direct(m))
        assert d==list(errors(m))
        z=window(m,59)
        rows.append(dict(zip(HEADER,z)))
        print(z[:6],len(d),flush=True)
    print('spans',sum(r['arms']-4 for r in rows))
    data=(json.dumps(rows,indent=2)+'\n').encode('ascii')
    path=ROOT/'data/rank59.json'
    if sys.argv[1:]==['--write']:path.write_bytes(data)
    else:assert path.read_bytes()==data

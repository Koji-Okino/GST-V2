"""Binary word and real-reply checks for the additional roots."""
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from play121 import after_cut,play,Q,PALS,limit_pc
from itertools import combinations
from math import comb
def words(e):
    d=3*e+6
    seen=set()
    for target in range(23):
        for j in range(e+1):
            for errors in combinations(range(d),j):
                a=(target<3)^(0 in errors)
                code=int(a)
                gen=after_cut(e,a)
                k=next(gen)
                for t in range(1,d):
                    r=(target<k)^(t in errors)
                    code=2*code+int(r)
                    try:k=gen.send(r)
                    except StopIteration:k=0
                assert code not in seen
                seen.add(code)
    assert len(seen)==23*sum(comb(d,j) for j in range(e+1))
    print('Forced cut 3, errors',e,'depth',d,'disjoint words',len(seen),flush=True)
def real(p,e,first):
    count=0
    for target in range(42):
        todo=[()]
        while todo:
            edits=todo.pop();last=edits[-1][0] if edits else 0;bad=dict(edits);i=0
            def read(q,values):
                nonlocal i
                i+=1;assert q in PALS[p] and (i>1 or q==first)
                truth=Q[q]['answers'][target]
                if i>last and len(edits)<e:
                    for v in values:
                        if v!=truth:todo.append(edits+((i,v),))
                return bad.get(i,truth)
            got,calls=play(p,e,0,first,read)
            assert got==target and calls==i>=last
            count+=1
    print('Registered traces',p,e,first,count,flush=True)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    limit_pc()
    for e in (2,3,4):words(e)
    real(0,2,99)
    real(7,2,85)


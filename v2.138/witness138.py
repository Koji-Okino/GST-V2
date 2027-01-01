"""Small direct proofs using only prefix inequalities, no distance table."""
from itertools import permutations
from collections import deque
from functools import lru_cache
import sys,json
from budget import ROOT,cap
O=[''.join(v) for v in permutations('ABCD')]
def hits(o):
    a,b,c=[set(o[:i]) for i in range(1,4)]
    return (a=={'C'},a=={'A'},b==set('AC'),b==set('AB'),b in (set('AD'),set('BC')),c==set('ABC'),c==set('ACD'))
T=list(map(hits,O))
@lru_cache(None)
def ok(x):
    n=sum(x);a=2*n//3
    b=max(i for i in range(n+1) if i+(i+1)//2+(i+2)//3<=n)
    return min(x)>=0 and all(sum(u*v for u,v in zip(x,col))>=r for col,r in zip(zip(*T),(a,(a+1)//2,b,(b+1)//2,(b+2)//3,a,(a+1)//2)))
def moves(x,s):
    for i,o in enumerate(O):
        if x[i]+s>=0:
            y=x[:i]+(x[i]+s,)+x[i+1:]
            if ok(y):yield ('+' if s>0 else '-')+o,y
def step(states,s):return {y for x in states for op,y in moves(x,s)}
def component(x,H):
    q=deque([x]);seen={x}
    while q:
        v=q.popleft()
        for s in (-1,1):
            if sum(v)+s>H:continue
            for _,y in moves(v,s):
                if y not in seen:q.append(y);seen.add(y)
    assert not any(sum(v)==0 for v in seen)
    return [sum(sum(v)==t for v in seen) for t in range(H+1)]
def run(x,H,budget):
    # R[a,n] receives the final removal from R[a,n+1] or addition from R[a-1,n-1].
    prev={};result=[]
    for a in range(budget+1):
        z={}
        for n in range(H,-1,-1):
            z[n]=step(z.get(n+1,()),-1)|step(prev.get(n-1,()),1)
            if a==0 and n==sum(x):z[n].add(x)
        result.append([len(z[n]) for n in range(H+1)])
        prev=z
    assert [v[0] for v in result]==[0]*budget+[1]
    return result
def main():
    cap();assert sys.argv[1:] in ([],['--write'])
    X,Y,Z=[tuple(z.get(o,0) for o in O) for z in [dict(ABCD=2,CADB=3,CBAD=2),dict(ABCD=4,CABD=2,CADB=4,CBAD=2),dict(ABCD=4,ADCB=1,CABD=2,CADB=4,CBAD=2)]]
    assert [op for s in (-1,1) for op,y in moves(Z,s)]==['-ADCB','+CABD']
    assert not list(moves(Y,-1))
    closed=component(X,10);assert sum(closed)==14
    states={X};sizes=[]
    for s in [1]*4+[-1]*5:
        states=step(states,s);sizes.append(len(states))
    assert sizes==[1,2,4,1,3,2,1,3,0]
    cases=[(X,11,5),(Y,13,3),(Y,14,2),(Z,13,3),(Z,14,1)]
    out=dict(component_by_size=closed,forced_shape=sizes,reachable=[dict(start=sum(x),ceiling=h,counts_by_additions_then_size=run(x,h,a)) for x,h,a in cases])
    raw=(json.dumps(out,indent=2)+'\n').encode()
    if '--write' in sys.argv:(ROOT/'data/witness138.json').write_bytes(raw)
    else:assert (ROOT/'data/witness138.json').read_bytes()==raw
    print('PASS closed component, forced shape and five addition-budget lower bounds')
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    main()

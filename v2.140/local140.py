"""Check the truncated maximum equations on all centers of blocks 1..10."""
from budget import cap,ROOT
from inherited.raw136 import O,CORE,abstract_bases,hit,bounds
from query138 import rows
from solve138 import put
from collections import Counter
import json,sys
D=ROOT/'data'
def main():
    cap()
    K=[O.index(x) for x in CORE]
    bases={r:{} for r in range(34)}
    for r,t,*x in rows('bases138.csv'):bases[r][tuple(x)]=t
    for r in bases:assert sorted(bases[r])==abstract_bases(r)
    F={a[:6]:a[6:] for a in rows('labels138.csv')}
    T={(a['r'],a['t'],a['p_positive'],a['l_positive']):a for a in json.loads((D/'templates140.json').read_bytes())}
    assert len(T)==1208
    shift=tuple(dict(zip(CORE,(9,0,2,0,7,9,6))).get(o,0) for o in O)
    assert hit(shift)==bounds(33)
    seen=set();totals=Counter()
    for m in range(1,11):
        low={};present=set()
        for r in range(34):
            high={};n=m*33+r
            for x,t in bases[r].items():
                ref=tuple(a+m*b for a,b in zip(x,shift))
                s=ref[K[2]]
                for p in range(s+1):
                    for l in range(s-p+1):
                        w=s-p-l
                        v=list(ref)
                        for i,u in zip(K,(0,p,-p-w,w,w-p,p,-w)):v[i]+=u
                        y=tuple(v)
                        assert min(y)>=0 and sum(y)==n and y not in high
                        if not r:
                            high[y]=[n+4*max(0,p-m),min(m,p+l),[],[],None]
                            continue
                        sig=(r,t,int(p>0),min(l,2),int(w>0),max(-1,min(2,p-m)))
                        R,g,c=F[sig];k=(r,t,int(p>0),int(l>0));a=T.get(k)
                        degree=m if a is None else min(m,p+l+a['h'])
                        totals['all']+=1
                        if R<0:
                            assert degree==m
                            totals['isolated']+=1
                            continue
                        dist=n+2*c+4*max(0,p-m)
                        if r==33:assert degree==min(m,p+l)
                        if degree<m:
                            assert a and dist-n==a['excess'] and degree>=0
                            seen.add(k);present.add((r,t,p,l));totals['low']+=1
                        else:totals['high']+=1
                        high[y]=[dist,degree,[],[],a]
            if r:
                for y,B in high.items():
                    for i,q in enumerate(y):
                        if not q:continue
                        x=y[:i]+(q-1,)+y[i+1:]
                        A=low.get(x)
                        if A is None:continue
                        assert abs(A[0]-B[0])==1
                        totals['edges']+=1
                        if B[0]>A[0]:B[2].append(A[1]);B[3].append('-'+O[i])
                        else:A[2].append(B[1]);A[3].append('+'+O[i])
            if r>=2:
                for dist,j,targets,ops,a in low.values():
                    assert targets and j==max(targets)
                    totals['interior_equations']+=1
                    if j<m:
                        assert sorted(ops)==a['moves']
                        assert max(targets)<m
                        totals['low_moves']+=len(ops)
            low=high
        expected=set()
        for (r,t,ip,il),a in T.items():
            for p in range(m+1):
                if int(p>0)!=ip:continue
                for l in range(m-p+1):
                    if int(l>0)==il and p+l+a['h']<m:expected.add((r,t,p,l))
        assert expected==present
    assert seen==set(T)
    assert totals['all']==totals['low']+totals['high']+totals['isolated']
    put('local140.json',dict(totals=totals,templates=len(seen),blocks=10))
    print('PASS all truncated maxima, addresses, distances and signed moves',dict(totals))
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    assert sys.argv[1:] in ([],['--write'])
    main()

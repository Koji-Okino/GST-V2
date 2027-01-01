"""Second author-side check, from raw columns and exact BFS in bounded graphs.
Does not import the builder or its enumerator. Type IDs are joined by core bases.
"""
from budget import ROOT,cap
from inherited.raw136 import layer,O,CORE,abstract_bases,hit,bounds
from collections import deque,Counter
from hashlib import sha256
import json,sys,csv
D=ROOT/'data'
pos=[O.index(k) for k in CORE]
def read(f):return json.loads((D/f).read_bytes())
def rows(f):
    with (D/f).open(newline='') as inp:
        a=csv.reader(inp);next(a)
        return [tuple(map(int,x)) for x in a]
def main():
    assert sys.argv[1:] in ([],['--write'])
    cap()
    labels={r[:6]:r[6:] for r in rows('labels138.csv')};assert len(labels)==28640
    by_type={};seen=set()
    for r,j,*x in rows('bases138.csv'):
        assert tuple(x) not in by_type.setdefault(r,{})
        by_type[r][tuple(x)]=j
    for r in range(34):
        assert sorted(by_type[r])==abstract_bases(r)
        assert sorted(by_type[r].values())==list(range(len(by_type[r])))
    T=tuple(dict(zip(CORE,[9,0,2,0,7,9,6])).get(k,0) for k in O)
    def value(x,n):
        m,r=divmod(n-1,33) if n else (0,-1)
        r+=1
        p,l,w=[x[t] for t in pos[1:4]]
        a=list(x)
        for i,k in zip(pos,[0,-p,p+w,-w,p-w,-p,w]):a[i]+=k
        b=tuple(s-m*t for s,t in zip(a,T));j=by_type[r][b]
        if not m:key=(r,j,p,l,w,9)
        else:key=(r,j,int(p>0),min(l,2),int(w>0),min(2,max(-1,p-m)))
        seen.add(key)
        h,g,z=labels[key]
        if h<0:return [-1]*6
        best=n+2*z+4*max(0,p-m)*int(m>0)
        return [-1]*h+[best+2*g]+[best]*(5-h)
    allx=[];levels=[];adj=[];before={};values=[];nedge=0
    for n in range(137):
        xs=layer(n);begin=len(allx)
        for x in xs:
            i=len(allx);allx.append(x);adj.append([]);values.append(value(x,n))
            for o in range(24):
                if not x[o]:continue
                a=list(x);a[o]-=1;j=before.get(tuple(a))
                if j is None:continue
                adj[i].append(j);adj[j].append(i);nedge+=1
        before={x:begin+i for i,x in enumerate(xs)}
        levels.append(range(begin,len(allx)))
    tot=Counter();witness=[];dig=sha256()
    for h in range(137):
        top=levels[h].stop
        ds=[-1]*top;ds[0]=0;pred={};q=deque([0])
        while q:
            i=q.popleft()
            for j in adj[i]:
                if j<top and ds[j]<0:
                    ds[j]=ds[i]+1;q.append(j);pred[j]=i
        for r in range(max(1,h-4),min(h,132)+1):
            for i in levels[r]:
                assert values[i][h-r]==ds[i],(r,i,h)
                dig.update(f'{h},{r},{i},{ds[i]}\n'.encode())
                if h==r+4:
                    tot['states']+=1;tot['movable']+=ds[i]>=0
                    if ds[i]>=0:
                        gap=next(x for x in values[i] if x>=0)-ds[i]
                        tot['save_'+str(gap)]+=1
                        tot['monotone']+=ds[i]==r
                if (r,h) in [(7,11),(12,13),(12,14),(13,13),(13,14),(33,33)]:
                    x=dict((k,c) for k,c in zip(O,allx[i]) if c)
                    if x=={7:dict(ABCD=2,CADB=3,CBAD=2),12:dict(ABCD=4,CABD=2,CADB=4,CBAD=2),13:dict(ABCD=4,ADCB=1,CABD=2,CADB=4,CBAD=2),33:dict(ABCD=9,ACBD=2,CABD=5,CADB=11,CBAD=6)}[r]:
                        j=i;ops=[];sizes=[r]
                        while j:
                            k=pred[j];delta=[b-a for a,b in zip(allx[j],allx[k])]
                            sign=sum(delta);ops.append(('+' if sign==1 else '-')+O[delta.index(sign)])
                            sizes.append(sizes[-1]+sign);j=k
                        witness.append(dict(start=x,N=r,ceiling=h,length=ds[i],peak=max(sizes),sizes=sizes,operations=ops))
    assert [z['length'] for z in witness]==[17,18,19,16,15,37]
    assert [tot[k] for k in ('states','movable','save_2','save_4','monotone')]==[72363,21124,652,152,11920]
    print('PASS raw multiplicity enumeration and 137 fresh BFS runs:',dict(tot),flush=True)
    print('PASS six shortest paths:',[(z['N'],z['ceiling'],z['length']) for z in witness],flush=True)
    for f,obj in [('second138.json',dict(author_side_only=True,totals=tot,bounded_distances=5*tot['states'],sha256=dig.hexdigest(),raw_vertices=len(allx),edges=nedge,labels_seen=len(seen))),('examples138.json',witness)]:
        raw=(json.dumps(obj,indent=2)+'\n').encode()
        if '--write' in sys.argv:(D/f).write_bytes(raw)
        else:assert (D/f).read_bytes()==raw
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    main()

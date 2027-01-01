"""Second Bellman audit. Build consecutive layers from independent raw core bases.
Join edges by addition, keeping only adjacent layers in memory."""
from budget import ROOT,cap
import csv,json,sys
from inherited.raw136 import abstract_bases, O,CORE,hit,bounds
D=ROOT/'data'
def rows(f):
    with (D/f).open(newline='') as inp:
        a=csv.reader(inp);next(a)
        return [tuple(map(int,x)) for x in a]
K=[O.index(o) for o in CORE]
def main():
    cap();assert sys.argv[1:] in ([],['--write'])
    F={};lookup={};seen=set()
    for r,t,*x in rows('bases138.csv'):lookup.setdefault(r,{})[tuple(x)]=t
    for row in rows('labels138.csv'):
        assert row[:6] not in F
        F[row[:6]]=row[6:]
    for r in range(34):assert sorted(lookup[r])==abstract_bases(r)
    shift=tuple(dict(zip(CORE,[9,0,2,0,7,9,6])).get(o,0) for o in O)
    assert hit(shift)==bounds(33)
    for r in range(34):
        assert tuple(x+y for x,y in zip(bounds(r),bounds(33)))==bounds(r+33)
        assert sorted(tuple(x+y for x,y in zip(base,shift)) for base in lookup[r])==abstract_bases(r+33)
    inf=float('inf');lower={};cnt=edges=isolated=0;tri=set()
    for n in range(365):
        m,r=divmod(n-1,33) if n else (0,-1)
        r+=1;upper={}
        for base,t in lookup[r].items():
            ref=tuple(a+m*b for a,b in zip(base,shift));S=ref[K[2]]
            for w in range(S+1):
                for p in range(S-w+1):
                    l=S-w-p
                    v=list(ref)
                    for i,d in zip(K,(0,p,-p-w,w,w-p,p,-w)):v[i]+=d
                    x=tuple(v)
                    if min(x)<0:continue
                    assert x not in upper and sum(x)==n
                    key=(r,t,p,l,w,9) if not m else (r,t,int(p>0),min(2,l),int(w>0),max(-1,min(p-m,2)))
                    seen.add(key)
                    h,g,c=F[key]
                    if h==-1:
                        assert c==g==0
                        ds=[inf]*6
                    else:
                        assert (h,g) in ((0,0),(0,1),(0,2),(1,0),(1,1),(2,0),(3,0),(4,0))
                        tri.add((h,2*g))
                        a=c+(2*max(p-m,0) if m else 0)
                        assert a>=0
                        ds=[inf]*h+[n+2*(a+g)]+[n+2*a]*(5-h)
                    upper[x]=(ds,[inf]*6)
        for x,(dx,bx) in lower.items():
            for i in range(24):
                y=list(x);y[i]+=1;entry=upper.get(tuple(y))
                if entry is None:continue
                dy,by=entry;edges+=1
                assert dx[5]<inf and dy[5]<inf
                for b in range(6):
                    by[b]=min(by[b],1+dx[min(5,b+1)])
                    if b:bx[b]=min(bx[b],1+dy[b-1])
            if n==1:assert dx==[0]*6
            else:
                assert dx==bx,(x,dx,bx)
                cnt+=1;isolated+=dx[5]==inf
        lower=upper
    assert seen==set(F) and len(tri)==8
    out=dict(checked_nonempty=cnt,checked_isolated=isolated,recurrences=6*cnt,edges_through_364=edges,signatures=len(seen),profiles=sorted(tri))
    assert cnt==1138057 and len(seen)==28640
    raw=(json.dumps(out,indent=2)+'\n').encode()
    if '--write' in sys.argv:(D/'local138.json').write_bytes(raw)
    else:assert raw==(D/'local138.json').read_bytes()
    print('PASS second Bellman audit from raw bases and upward edges',out)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    main()

"""Direct searches in the three capped graphs left outside the earlier BFS review."""
from budget import cap,ROOT
from collections import deque
from hashlib import sha256
import csv,json,sys
from solve138 import items,signature
from array import array
def main():
    cap();assert sys.argv[1:] in ([],['--write'])
    with (ROOT/'data/labels138.csv').open(newline='') as f:
        lines=csv.reader(f);next(lines)
        table={tuple(map(int,r[:6])):tuple(map(int,r[6:])) for r in lines}
    graph={};nxt={};end=[0];edges=0;out=[]
    for n in range(369):
        prev=nxt;nxt={};i=end[-1]
        for x,k in items(n):
            nxt[x]=i
            for j,v in enumerate(x):
                if not v:continue
                u=prev.get(x[:j]+(v-1,)+x[j+1:])
                if u is not None:
                    graph.setdefault(i,[]).append(u)
                    graph.setdefault(u,[]).append(i);edges+=1
            i+=1
        assert i-end[-1]==len(nxt)
        end.append(i)
        if n==367:assert (i,edges)==(1184105,401234)
        if n<366:continue
        d=array('i',[-1])*i;d[0]=0;q=deque([0])
        while q:
            u=q.popleft()
            for v in graph[u]:
                if d[v]<0:d[v]=d[u]+1;q.append(v)
        start=n-5;dig=sha256();finite=0;maxd=0
        for j,(x,k) in enumerate(items(start),end[start]):
            key,linear=signature(start,k);h,g,c=table[key]
            expect=-1 if h<0 else start+2*(linear+c)
            assert expect==d[j],(n,j,k,expect,d[j])
            finite+=expect>=0;maxd=max(maxd,expect)
            dig.update((','.join(map(str,(*x,d[j])))+'\n').encode('ascii'))
        assert j+1==end[start+1]
        out.append(dict(start=start,ceiling=n,vertices=i,edges=edges,comparisons=end[start+1]-end[start],finite=finite,maximum_finite=maxd,sha256=dig.hexdigest()))
    raw=(json.dumps(out,indent=2)+'\n').encode('ascii');f=ROOT/'data/ceiling138.json'
    if '--write' in sys.argv:f.write_bytes(raw)
    else:assert raw==f.read_bytes()
    print('PASS three BFS ceilings 366, 367 and 368, five-spare comparisons:',sum(r['comparisons'] for r in out))
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    main()

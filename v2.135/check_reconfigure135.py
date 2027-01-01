"""Separate full-law graph search; formula code is used only for comparison."""
from budget import ROOT,cap
from inherited.tickets133 import laws,ORDERS,HITS,requirements
from collections import deque,Counter
from heapq import heappush,heappop
from math import comb
import csv,json,sys

def bfs(adj,s):
    d={s:0};count={s:1};queue=deque([s])
    while queue:
        x=queue.popleft()
        for y,c in adj[x]:
            if y not in d:d[y]=d[x]+1;count[y]=0;queue.append(y)
            if d[y]==d[x]+1:count[y]+=count[x]
    return d,count
def weighted(adj,s):
    d={s:0};count={s:1};queue=[(0,s)]
    while queue:
        v,x=heappop(queue)
        if v!=d[x]:continue
        for y,c in adj[x]:
            nd=v+c
            if nd<d.get(y,10**9):d[y]=nd;count[y]=count[x];heappush(queue,(nd,y))
            elif nd==d[y]:count[y]+=count[x]
    return d,count
def cc(adj,allowed):
    todo=set(allowed);sizes=[]
    while todo:
        s=todo.pop();stack=[s];size=1
        while stack:
            for y,c in adj[stack.pop()]:
                if y in todo:todo.remove(y);stack.append(y);size+=1
        sizes.append(size)
    return sorted(sizes)
def main():
    cap();assert sys.argv[1:] in ([],['--write'])
    from reconfigure135 import points,vector,paths2,paths3,path2,path3,distances,CORE
    rows=[];pairs=0
    for m in range(1,13):
        all_laws=list(laws(33*m));vectors=[tuple(d.get(o,0) for o in ORDERS) for d in all_laws]
        assert len(set(vectors))==len(vectors)
        expected={tuple(dict(zip(CORE,vector(m,t))).get(o,0) for o in ORDERS) for t in points(m)}
        assert set(vectors)==expected
        coords=[(x[ORDERS.index('ACBD')],x[ORDERS.index('ADCB')]) for x in vectors]
        adj2=[[] for _ in vectors];adj3=[[] for _ in vectors]
        for i,x in enumerate(vectors):
            for j in range(i):
                y=vectors[j];c=sum(max(0,a-b) for a,b in zip(x,y));assert c>=2
                if c<=2:adj2[i].append((j,c));adj2[j].append((i,c))
                if c<=3:adj3[i].append((j,c));adj3[j].append((i,c))
        for i,s in enumerate(coords):
            d2,c2=bfs(adj2,i);d3,c3=weighted(adj3,i);steps3,_=bfs(adj3,i)
            assert len(d2)==len(d3)==len(vectors)
            for j,t in enumerate(coords):
                b2,e2,b3,e3=distances(s,t)
                assert d2[j]==b2 and 2*d2[j]==e2 and c2[j]==paths2(m,s,t)
                assert d3[j]==e3 and steps3[j]==b3 and c3[j]==paths3(s,t)
                assert len(path2(m,s,t))-1==b2 and len(path3(m,s,t))-1==b3
                pairs+=1
        boundary=[i for i,x in enumerate(vectors) if sum(v>0 for v in x)<=6]
        components2=cc(adj2,boundary);components3=cc(adj3,boundary)
        assert components2==([6] if m==1 else [1]*(2*m-3)+[4*m+3])
        assert components3==[6*m]
        rows.append(dict(m=m,states=len(vectors),ordered_pairs=len(vectors)**2,
                         boundary_components_2=components2,boundary_components_3=components3))
        print('PASS m',m,'states',len(vectors),'ordered pairs',len(vectors)**2,flush=True)
    # Verify the serial schedule using the inherited full 24-column constraints.
    previous={};first={};added=Counter();removed=Counter();peak=Counter();steps=0
    for row in csv.DictReader((ROOT/'data/serial135.csv').read_text().splitlines()):
        tag=row['example'];x=tuple(int(row.get(o,0)) for o in ORDERS);n=sum(x);op=int(row['operation'])
        assert n==int(row['tickets']) and min(x)>=0 and sum(v>0 for v in x)==int(row['support'])
        assert all(sum(v*HITS[o][k] for v,o in zip(x,ORDERS))>=a for k,a in enumerate(requirements(n)))
        if tag in previous:
            diff=tuple(a-b for a,b in zip(x,previous[tag]));expected=[0]*24
            expected[ORDERS.index(CORE[abs(op)-1])]=1 if op>0 else -1
            assert diff==tuple(expected)
        else:assert op==0;first[tag]=x
        base=sum(first[tag]);assert base<=n<=base+2
        peak[tag]=max(peak[tag],n-base)
        added[tag]+=int(op>0);removed[tag]+=int(op<0)
        previous[tag]=x;steps+=1
    for tag,x in first.items():
        y=previous[tag];d=sum(max(0,a-b) for a,b in zip(x,y))
        assert sum(x)==sum(y) and added[tag]==removed[tag]==d and peak[tag]==2
    report=dict(checked_m=list(range(1,13)),ordered_pairs=pairs,rows=rows,
                schedule_rows=steps,full24_laws=True,all_distance_and_path_counts_match=True,
                author_side_only=True)
    raw=json.dumps(report,indent=2)+'\n';p=ROOT/'data/second135.json'
    if sys.argv[1:]:p.write_text(raw)
    else:assert p.read_text()==raw
    print('PASS',pairs,'ordered pairs: two- and three-ticket distances, counts and witness lengths')
    print('PASS boundary components, full 24-order laws and',steps,'serial schedule rows')

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    main()

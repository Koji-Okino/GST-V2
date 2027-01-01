"""Full 24-order graph searches at N, N+1 and N+2; no serial templates used."""
from budget import ROOT,cap
from inherited.tickets133 import laws,ORDERS,HITS,requirements
from collections import deque
import json,sys

def main():
    cap();assert sys.argv[1:] in ([],['--write'])
    reports=[];pairs=0
    for m in range(1,7):
        layers=[]
        for excess in range(3):
            n=33*m+excess
            layer=[tuple(law.get(o,0) for o in ORDERS) for law in laws(n)]
            assert len(layer)==len(set(layer))
            for x in layer:
                assert sum(x)==n and min(x)>=0
                assert all(sum(v*HITS[o][j] for v,o in zip(x,ORDERS))>=r
                           for j,r in enumerate(requirements(n)))
            layers.append(layer)
        vertices=sum(layers,[]);index={x:i for i,x in enumerate(vertices)}
        adj=[[] for x in vertices];edges=0
        for i,x in enumerate(vertices):
            if sum(x)==33*m+2:continue
            for o in range(24):
                y=list(x);y[o]+=1;j=index.get(tuple(y))
                if j is not None:adj[i].append(j);adj[j].append(i);edges+=1
        base=len(layers[0]);limit1=base+len(layers[1]);max_operations=0
        for i,x in enumerate(layers[0]):
            for buffer,limit in [(1,limit1),(2,len(vertices))]:
                dist={i:0};queue=deque([i])
                while queue:
                    z=queue.popleft()
                    for j in adj[z]:
                        if j<limit and j not in dist:
                            dist[j]=dist[z]+1;queue.append(j)
                reachable={j for j in dist if j<base}
                assert reachable==({i} if buffer==1 else set(range(base)))
                if buffer==2:
                    for j,y in enumerate(layers[0]):
                        direct=sum(max(0,b-a) for a,b in zip(x,y))
                        assert dist[j]==2*direct
                        max_operations=max(max_operations,dist[j]);pairs+=1
        reports.append(dict(m=m,layer_sizes=list(map(len,layers)),edges=edges,
                            ordered_endpoint_pairs=base**2,max_operations=max_operations))
        print('PASS serial full24',m,reports[-1],flush=True)
    result=dict(rows=reports,ordered_endpoint_pairs=pairs,
                buffer_one_no_nontrivial_reachability=True,
                buffer_two_distance_equals_twice_direct=True,
                imports_serial_templates=False,author_side_only=True)
    raw=(json.dumps(result,indent=2)+'\n').encode('ascii');p=ROOT/'data/serial_search135.json'
    if sys.argv[1:]:p.write_bytes(raw)
    else:assert p.read_bytes()==raw
    print('PASS',pairs,'ordered endpoint pairs in full24 serial graphs')

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    main()

"""Raw multiplicities and new BFS at each absolute ceiling. Compare unrestricted counts by peak."""
from budget import cap,ROOT
from inherited.raw136 import layer,O
from collections import Counter,deque
from hashlib import sha256
import json,sys
def raw():
    xs=[];edges=[];levels=[];prev={};rawstates={}
    for n in range(137):
        begin=len(xs);here={}
        for x in layer(n):
            i=len(xs);xs.append(x);edges.append([]);here[x]=i
            for j,c in enumerate(x):
                if c:
                    v=prev.get(x[:j]+(c-1,)+x[j+1:])
                    if v is not None:edges[i].append(v);edges[v].append(i)
        levels.append(range(begin,len(xs)));prev=here
    digest=sha256();finite=0;calls=0
    for h in range(137):
        top=levels[h].stop;dist=[-1]*top;ways=[0]*top
        dist[0]=0;ways[0]=1;q=deque([0])
        while q:
            i=q.popleft()
            for j in edges[i]:
                if j>=top:continue
                if dist[j]<0:dist[j]=dist[i]+1;q.append(j)
                if dist[j]==dist[i]+1:ways[j]+=ways[i]
        for n in range(max(1,h-4),min(132,h)+1):
            scale=1<<(6*(n//33)+sum(n%33>=b for b in [2,8,14,17,26,32]))
            for i in levels[n]:
                calls+=1
                assert ways[i]%scale==0 and (ways[i]>0)==(dist[i]>=0)
                digest.update(f'{h},{n},{i},{dist[i]},{ways[i]}\n'.encode('ascii'))
                if ways[i]:finite+=1
                if n==h:rawstates[xs[i]]=[]
                rawstates[xs[i]].append((dist[i],ways[i]))
    assert len(rawstates)==72363 and calls==361815
    return rawstates,dict(vertices=len(xs),edges=sum(map(len,edges))//2,starts=len(rawstates),ceilings=137,comparisons=calls,finite=finite,sha256=digest.hexdigest())
def main():
    cap();assert sys.argv[1:] in ([],['--write'])
    rawstates,out=raw()
    from peaks139 import graph,counts,code,encode,put
    from query138 import rows,db
    masks={v[:6]:v[6] for v in rows('peaks139.csv')}
    lay,adj,nv,d,keys,total=graph(136);F=counts(adj,nv,d)
    support=Counter();extra=Counter();negative=0;examples=[]
    for x,A in rawstates.items():
        n=sum(x);i=lay[n].get(x)
        if i is None:
            assert A==[(-1,0)]*5;negative+=1;continue
        h,g,c=db()[1][keys[i]]
        for b,(dist,cnt) in enumerate(A):
            if b<h:assert dist==-1 and cnt==0
            elif b==h and g:assert dist==d[i]+2*g and cnt>0;extra[2*g]+=1
            else:assert dist==d[i] and cnt==sum(F[i][:b+1])
        assert encode(F[i])==masks[keys[i]]
        support[code(encode(F[i]))]+=1
    assert negative==51239 and sum(support.values())==21124
    for row in json.loads((ROOT/'data/examples138.json').read_bytes()):
        x=tuple(row['start'].get(o,0) for o in O)
        length,cnt=rawstates[x][row['ceiling']-row['N']]
        assert length==row['length']
        examples.append([row['N'],row['ceiling'],length,cnt])
    out.update(isolated=negative,by_support=dict(sorted(support.items())),longer_at_minimum=dict(sorted(extra.items())),earlier_examples=examples)
    put('bfs139.json',out)
    print('PASS raw BFS, all distances and divisible counts, peak totals at unrestricted length:',out)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    main()

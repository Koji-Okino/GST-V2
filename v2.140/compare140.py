"""Compare by peak with the predecessor DAG, then enumerate raw 24-column starts by BFS."""
from collections import Counter,deque
from hashlib import sha256
import sys,json
from budget import cap,ROOT
from peaks139 import graph,counts,exponent,put
from inherited.raw136 import layer
from polynomial140 import T,polynomial,at,coordinates
from math import comb
def formula(m,r,t,p,l):
    v=T.get((r,t,int(p>0),int(l>0)))
    if not v or p+l+v['h']>=m:return None
    a=polynomial(r,t,p,l);by=a['by_exact_spares']
    return a['extra_moves'],tuple(at(by.get(j,[]),m) for j in range(1+max(by)))
def dag():
    lay,adj,N,d,K,total=graph(367);F=counts(adj,N,d)
    low=high=0;digest=sha256();tail=[]
    for m in range(1,11):
        eq=0
        for r in range(1,34):
            n=33*m+r
            for x,i in sorted(lay[n].items()):
                t,p,l=K[i][1],x[2],x[3];q=formula(m,r,t,p,l)
                if q is None:
                    assert sum(F[i])>=1<<(exponent(n)+m);high+=1
                    eq+=sum(F[i])==1<<(exponent(n)+m)
                else:
                    extra,v=q;assert n+extra==d[i]
                    assert tuple(z<<exponent(n) for z in v)==F[i]
                    low+=1;digest.update((','.join(map(str,(m,r,t,p,l,extra,*v)))+'\n').encode())
        tail.append(eq)
    assert (low,high)==(66525,260350)
    return dict(by_peak=low,high_lower_bound=high,high_equalities=tail,digest=digest.hexdigest())
def raw():
    xs=[];adj=[];N=[];last={}
    for n in range(137):
        here={}
        for x in layer(n):
            i=len(xs);here[x]=i;xs.append(x);adj.append([]);N.append(n)
            for k,c in enumerate(x):
                if c:
                    j=last.get(x[:k]+(c-1,)+x[k+1:])
                    if j is not None:adj[i].append(j);adj[j].append(i)
        last=here
    dist=[-1]*len(xs);dist[0]=0
    q=deque([0]);paths=[Counter() for _ in xs];paths[0][0]=1
    while q:
        i=q.popleft()
        for j in adj[i]:
            if dist[j]<0:dist[j]=dist[i]+1;q.append(j)
            if dist[j]==dist[i]+1:
                for h,v in paths[i].items():paths[j][max(h,N[j])]+=v
    A=Counter();B=Counter();digest=sha256();minimum=[];nlow=0;unreachable=0
    for i,x in enumerate(xs):
        n=N[i]
        if n==0 or n>132:continue
        if dist[i]<0:unreachable+=1;continue
        m,r=divmod(n-1,33);r+=1
        scale=1<<exponent(n)
        z,u=divmod(sum(paths[i].values()),scale);assert not u
        _,t,p,l=coordinates(x,r,m)
        v=[paths[i][k] for k in range(n,max(paths[i])+1)]
        digest.update((','.join(map(str,(n,*x,dist[i],*v)))+'\n').encode())
        A[m]+=1
        if z==1:
            assert len([w for w in v if w])==1
            B[m]+=1
            if m<=1:minimum.append((m,r,t,p,l,dist[i]-n,v.index(scale)))
        if m:
            e=formula(m,r,t,p,l)
            if e is not None:
                nlow+=1
                assert (dist[i]-n,tuple(v))==(e[0],tuple(w*scale for w in e[1]))
            else:assert z>=2**m
    recorded=[tuple(map(int,x.split(','))) for x in (ROOT/'data/minima140.csv').read_text().splitlines()[1:]]
    assert sorted(minimum)==sorted(recorded)
    assert list(B.values())==[400,260,260,260] and sum(A.values())==21124 and unreachable==51239
    return dict(graph_states=len(xs),edges=sum(map(len,adj))//2,starts=unreachable+sum(A.values()),movable=list(A.values()),unreachable=unreachable,minima=list(B.values()),by_peak=nlow,digest=digest.hexdigest())
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    cap();assert sys.argv[1:] in ([],['--write'])
    a=dag();print('PASS distance graph',a,flush=True)
    b=raw();print('PASS raw BFS',b)
    put('compare140.json',dict(distance_graph=a,raw=b))

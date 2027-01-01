"""Build the distance labels. Their proof is the local Bellman check and reduction."""
from budget import ROOT,cap
from inherited.tickets133 import ORDERS,CORE,families,parts
from collections import Counter,deque
import sys,json,csv,io
from hashlib import sha256
D=ROOT/'data'
BASE=363
INF=10**8
def items(n):
    for j,(out,y,S,L,J,Q) in enumerate(families(n)):
        ext=[out.count(o) for o in ORDERS]
        for p,l,w in parts(S,3):
            u=(y,p,l,w,L+2*w+l,J+p,Q+p+l)
            if min(u)<0:continue
            for a,b in zip(CIDX,u):ext[a]=b
            yield tuple(ext),(j,p,l,w)
CIDX=[ORDERS.index(o) for o in CORE]
def signature(n,k):
    j,p,l,w=k
    if n<34:return (n,j,p,l,w,9),0
    m,r=divmod(n-1,33);d=p-m
    return (r+1,j,min(1,p),min(2,l),min(1,w),max(-1,min(2,d))),2*max(0,d)
def table(labels):
    out=io.StringIO(newline='');w=csv.writer(out,lineterminator='\n')
    w.writerow(['r','type','p','ell','w','delta','spares','gap_pairs','offset'])
    for key,val in sorted(labels.items()):w.writerow([*key,*val])
    return out.getvalue().encode()
def put(name,raw):
    if not isinstance(raw,bytes):raw=(json.dumps(raw,indent=2)+'\n').encode()
    if '--write' in sys.argv:(D/name).write_bytes(raw)
    else:assert (D/name).read_bytes()==raw,name
def generate():
    adj=[];dist=[];lower=[];sizes=[];keys=[];layers=[];prev={};distances=[];labels={};hist=[];edges=0
    examples={};details={};sumstates=0
    for n in range(BASE+5):
        level={};start=len(adj);q=deque()
        for x,k in items(n):
            i=len(adj);level[x]=i;adj.append([]);sizes.append(n);dist.append(INF);keys.append(k)
            if n==0:dist[i]=0
            for o,c in enumerate(x):
                if c:
                    y=list(x);y[o]-=1;j=prev.get(tuple(y))
                    if j is None:continue
                    adj[i].append(j);adj[j].append(i);edges+=1
                    if dist[j]+1<dist[i]:dist[i]=dist[j]+1
            if dist[i]<INF:q.append(i)
        assert len(level)==len(adj)-start
        layers.append(range(start,len(adj)))
        while q:
            i=q.popleft()
            for j in adj[i]:
                if dist[j]>dist[i]+1:dist[j]=dist[i]+1;q.append(j)
        distances.append([])
        for h in range(min(n,4)+1):
            distances[n-h].append([dist[i] for i in layers[n-h]])
        if n>=4:
            b=n-4;counts=Counter();row=distances[b]
            for i,ds in zip(layers[b],zip(*row)):
                sig,lin=signature(b,keys[i])
                if ds[4]==INF:
                    assert not adj[i];val=(-1,0,0);counts['isolated']+=1
                else:
                    h=next(i0 for i0,d0 in enumerate(ds) if d0<INF)
                    assert (ds[4]-b)%2==0
                    g=(ds[h]-ds[4])//2
                    assert (h,g) in ((0,0),(0,1),(0,2),(1,0),(1,1),(2,0),(3,0),(4,0))
                    assert all(d==ds[4] for d in ds[h+1:])
                    a=(ds[4]-b)//2
                    val=(h,g,a-lin);counts[str(h)+'_'+str(2*g)]+=1
                    counts['movable']+=1;counts['monotone']+=a==0
                    counts['max_add']=max(counts['max_add'],a)
                    counts['max_add_min_spare']=max(counts['max_add_min_spare'],a+g)
                    counts['sum_add']+=a
                assert labels.setdefault(sig,val)==val,(b,sig,val,labels[sig])
            distances[b]=None
            hist.append(dict(N=b,total=len(layers[b]),**counts))
        prev=level
        if n%66==0:print('generated through',n,'states',len(sizes),'labels',len(labels),flush=True)
    print('Finished graph',len(sizes),edges,len(labels),flush=True)
    def vals(i):
        n=sizes[i];sig,lin=signature(n,keys[i]);h,g,c=labels[sig]
        if h<0:return (INF,)*6
        return tuple(INF if b<h else n+2*(lin+c+g*(b==h)) for b in range(6))
    v=[vals(i) for i in range(layers[BASE+1].stop)]
    assert v[0]==(0,)*6
    for i in range(1,layers[BASE].stop):
        n=sizes[i]
        if not adj[i]:assert v[i]==(INF,)*6;continue
        for b in range(6):
            best=INF
            for j in adj[i]:
                t=b+n-sizes[j]
                if t>=0:best=min(best,1+v[j][min(5,t)])
            assert best==v[i][b],(n,keys[i],v[i],b,best)
            assert best==INF or best>=n
    print('PASS local Bellman identities, through',BASE,flush=True)
    put('labels138.csv',table(labels));put('hist138.json',hist)
    put('certificate138.json',dict(base=BASE,layers_built=len(layers),vertices_built=len(adj),edges_built=edges,vertices_checked=layers[BASE].stop,
        checks=6*(layers[BASE].stop-1),labels=len(labels),small_labels=sum(k[-1]==9 for k in labels),movable_labels=sum(x[0]>=0 for x in labels.values()),
        offsets=sorted(set(t[2] for t in labels.values() if t[0]>=0))))
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    cap();assert sys.argv[1:] in ([],['--write']);generate()

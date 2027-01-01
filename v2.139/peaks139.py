"""Generate the exact-peak support table and path counts from the distance certificate."""
import csv,io,json,sys
from collections import Counter
from hashlib import sha256
from budget import cap,ROOT
from solve138 import items,signature,ORDERS,D,put
from query138 import db
CUTS=(2,8,14,17,26,32)
def exponent(n):
    m,r=divmod(n,33)
    return 6*m+sum(a<=r for a in CUTS)
def encode(v):return sum(1<<j for j,t in enumerate(v) if t)
def code(mask):return ''.join(str(j) for j in range(mask.bit_length()) if mask>>j&1)
def graph(N):
    lay=[];adj=[];nv=[];d=[];keys=[];total=0;tab=db()[1]
    for n in range(N+1):
        here={}
        for x,k in items(n):
            total+=1
            key,l=signature(n,k);h,g,c=tab[key]
            if h<0:continue
            i=len(adj);here[x]=i;adj.append([]);nv.append(n);keys.append(key);d.append(n+2*(l+c))
            for a,v in enumerate(x):
                if v==0:continue
                j=lay[-1].get(x[:a]+(v-1,)+x[a+1:])
                if j is not None:adj[j].append(i);adj[i].append(j)
        lay.append(here)
    return lay,adj,nv,d,keys,total
def counts(adj,nv,d):
    out=[() for _ in d];out[0]=(1,)
    for i in sorted(range(1,len(d)),key=d.__getitem__):
        z=Counter()
        for j in adj[i]:
            if d[j]!=d[i]-1:continue
            for k,v in enumerate(out[j]):
                if v:z[max(0,k+nv[j]-nv[i])]+=v
        out[i]=tuple(z[k] for k in range(max(z,default=-1)+1))
    return out
def main():
    cap();assert sys.argv[1:] in ([],['--write'])
    lay,adj,nv,d,keys,total=graph(367);tab=db()[1];F=counts(adj,nv,d)
    hist=[];labels={};examples={};allpairs=Counter();summary=sha256();centers=0
    for n in range(364):
        cnt=Counter();mn=None;mx=0;floor=2**exponent(n)
        for x,i in sorted(lay[n].items()):
            h,g,c=tab[keys[i]];mask=encode(F[i]);a=code(mask)
            assert mask and mask<32 and (mask&-mask).bit_length()-1==h+int(g>0)
            assert labels.setdefault(keys[i],mask)==mask
            assert all(v%floor==0 for v in F[i])
            b=sum(F[i]);mn=b if mn is None else min(mn,b);mx=max(mx,b)
            if n==0:continue
            centers+=1;cnt[a]+=1;allpairs[h,2*g,a]+=1
            record=dict(N=n,start={o:v for o,v in zip(ORDERS,x) if v},distance=d[i],paths_by_peak=list(F[i]),R=h,G=2*g)
            examples.setdefault(a,record)
            summary.update((','.join(map(str,(n,*x,d[i],*F[i])))+'\n').encode('ascii'))
        assert mn==floor
        hist.append(dict(N=n,movable=len(lay[n]),minimum=mn,maximum=mx,supports=dict(sorted(cnt.items()))))
    assert set(labels)=={key for key,v in tab.items() if v[0]>=0}
    assert set(examples)==set('0 01 02 013 1 12 124 2 3 4'.split())
    assert len(allpairs)==13
    buf=io.StringIO(newline='');wr=csv.writer(buf,lineterminator='\n')
    wr.writerow(['r','type','p','ell','w','delta','mask'])
    for k,v in sorted(labels.items()):wr.writerow([*k,v])
    put('peaks139.csv',buf.getvalue().encode());put('layers139.json',hist)
    put('examples139.json',examples)
    put('graph139.json',dict(total_through_367=total,movable_including_empty=len(nv),edges=sum(map(len,adj))//2,centers=centers,keys=len(labels),triples=[[h,g,a,v] for (h,g,a),v in sorted(allpairs.items())],digest=summary.hexdigest()))
    print('PASS',centers,'positive movable centers,',len(labels),'keys,',len(allpairs),'joint classes. Digest',summary.hexdigest())
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    main()

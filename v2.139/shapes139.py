"""Check the power of two separately for each entire size history, including capped optima."""
from budget import cap
from peaks139 import graph,exponent,put,counts
from solve138 import ORDERS
from collections import Counter,deque
from hashlib import sha256
import sys
def main():
    cap();assert sys.argv[1:] in ([],['--write'])
    lay,adj,nv,d,keys,total=graph(367);paths=counts(adj,nv,d)
    poly=Counter({(0,0,0):1});triangle=0;count=0
    for k in range(1,12):
        new=Counter()
        for (p,l,w),c in poly.items():
            for a,b,t,u in [(0,2,0,192),(0,1,1,256),(0,0,2,64),(1,1,0,128),(1,0,1,128)]:
                new[p+a,l+b,w+t]+=c*u
        poly=new
        for x,i in lay[33*k].items():
            p,l,w=(x[ORDERS.index(o)] for o in ['ACBD','ACDB','ADCB'])
            assert p+l+w==2*k
            assert (paths[i]==(poly[p,l,w],)) if p<=k else (poly[p,l,w]==0 and len(paths[i])==3 and paths[i][1]==0 and min(paths[i][::2])>0)
            triangle+=1
        assert sum(poly.values())==768**k
    for i in range(len(d)):
        if nv[i]<=363:
            for b,t in enumerate(paths[i]):
                if t:
                    assert t%(1<<exponent(nv[i]+b))==0
                    count+=1
    dig=sha256();classes=cases=0;largest=0
    for H in range(71):
        top=sum(len(x) for x in lay[:H+1]);L=[-1]*top;F=[Counter() for _ in range(top)]
        L[0]=0;F[0][0]=1;q=deque([0])
        while q:
            u=q.popleft()
            for i in adj[u]:
                if i>=top:continue
                if L[i]<0:L[i]=L[u]+1;q.append(i)
                if L[i]==L[u]+1:
                    for bits,t in F[u].items():F[i][2*bits+int(nv[i]>nv[u])]+=t
        for n in range(max(1,H-4),min(66,H)+1):
            for x,i in sorted(lay[n].items()):
                if L[i]<0:continue
                cases+=1;largest=max(largest,len(F[i]))
                if L[i]==d[i]:assert sum(F[i].values())==sum(paths[i][:H-n+1])
                else:assert L[i]>d[i] and sum(paths[i][:H-n+1])==0
                for bits,t in sorted(F[i].items()):
                    size=peak=0
                    for b in range(L[i]-1,-1,-1):
                        size+=1 if bits>>b&1 else -1
                        peak=max(peak,size)
                    assert size==n and peak<=H and t%(1<<exponent(peak))==0
                    classes+=1
                    dig.update((','.join(map(str,(H,*x,L[i],bits,t)))+'\n').encode('ascii'))
    out=dict(positive_peak_counts_including_zero=count,multiples_checked=triangle,ceilings=71,finite_capped_starts=cases,size_history_classes=classes,largest_history_count=largest,sha256=dig.hexdigest())
    put('shapes139.json',out);print('PASS exact-peak divisibility, monotone polynomial and size histories:',out)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    main()

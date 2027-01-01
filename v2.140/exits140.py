"""First boundary reached by a shortest path, with a finite template certificate."""
from budget import cap,ROOT
from peaks139 import graph,counts,ORDERS,exponent,put
from collections import Counter,defaultdict
import json,sys,csv,io
from hashlib import sha256
from math import comb
from query138 import db
def sparse(x):
    return {o:v for o,v in zip(ORDERS,x) if v}
def op(x,y):
    i=next(i for i,(a,b) in enumerate(zip(x,y)) if a!=b)
    return ('+' if y[i]>x[i] else '-')+ORDERS[i]
def main():
    cap()
    layers,adj,n,d,key,total=graph(367)
    paths=counts(adj,n,d)
    S={};blocks=[];spec=[];first=[];examples={};dig=sha256()
    for m in range(11):
        b=33*m
        X={i:x for level in layers[b:b+34] for x,i in level.items()}
        stop={i:x[2]+x[3] for i,x in X.items() if n[i] in (b,b+33)}
        desc={i:[j for j in adj[i] if d[j]+1==d[i]] for i in X if b<n[i]<b+33}
        for i in sorted(desc,key=d.__getitem__):
            stop[i]=max(stop[j] for j in desc[i])
        cnt=Counter();tr=Counter();profile=[];floors=Counter()
        for r in range(1,34):
            scores=Counter();c0=Counter()
            for x,i in sorted(layers[b+r].items()):
                t,p,l=key[i][1],x[2],x[3]
                e=stop[i];a=min(e,m);cnt[a]+=1
                scale=1<<exponent(b+r);z,rem=divmod(sum(paths[i]),scale)
                assert rem==0 and z>=2**a*comb(m,a)
                dig.update((','.join(map(str,[m,r,t,p,l,e,z]))+'\n').encode())
                scores[z]+=1
                if z==1:
                    first.append([m,r,t,p,l,d[i]-n[i],next(j for j,q in enumerate(paths[i]) if q)])
                    assert sum(q>0 for q in paths[i])==1
                if not m:
                    spec.append(dict(r=r,t=t,p=p,l=l,quotient=z,distance=d[i],start=sparse(x)))
                    continue
                if e>=m:continue
                if z==2**e*comb(m,e):floors[e]+=1
                h=e-p-l
                k=(r,t,int(p>0),int(l>0))
                moves=tuple(sorted(op(x,X[j]) for j in desc.get(i,[])))
                v=(h,d[i]-n[i],moves)
                assert S.setdefault(k,v)==v,(m,k,S[k],v)
                assert -1<=h<=1
                if e==0:
                    c0[z]+=1;tr[z]+=1
                    examples.setdefault(z,dict(m=m,r=r,t=t,p=p,l=l,start=sparse(x),length=d[i],counts=list(paths[i])))
            assert min(scores)==1
            profile.append([r,scores[1],*[c0[i] for i in range(1,5)]])
        if m:
            assert tr=={1:260,2:37,3:1,4:2}
            assert all(cnt[j]==(300 if j==0 else 307*j+286) for j in range(m))
            assert all(floors[j]==(260 if j==0 else 227) for j in range(m))
            assert sum(cnt[j] for j in range(m))==(307*m*m+265*m+28)//2
            if m>1:assert profile==blocks[-1]['residues']
        else:assert sum(t[1] for t in profile)==400
        blocks.append(dict(m=m,movable=sum(cnt.values()),clipped_exit_histogram=[cnt[i] for i in range(m+1)],floor_equalities=[floors[i] for i in range(m)],residues=profile))
    assert len(S)==1208
    tem=[dict(r=r,t=t,p_positive=p,l_positive=l,h=h,excess=c,moves=list(o)) for (r,t,p,l),(h,c,o) in sorted(S.items())]
    assert len({(k[0],k[1]) for k in S})==307
    put('templates140.json',tem)
    put('initial140.json',spec)
    put('exits140.json',dict(total_states_through_367=total,movable_checked=sum(t['movable'] for t in blocks),blocks=blocks,examples=examples,max_excess=max(v[1] for v in S.values()),max_outdegree=max(len(v[2]) for v in S.values()),digest=dig.hexdigest()))
    put('minima140.csv',('m,r,type,p,ell,excess,spares\n'+''.join(','.join(map(str,row))+'\n' for row in first if row[0]<=1)).encode())
    print('PASS',len(S),'templates, 307 types,',sum(t['movable'] for t in blocks),'starts,',len(first),'minimum starts, digest',dig.hexdigest())
    print('maximum excess',max(v[1] for v in S.values()),'maximum fanout',max(len(v[2]) for v in S.values()))
    print('minimum starts in m=0,1 by (excess,spares)',[sorted(Counter(tuple(row[-2:]) for row in first if row[0]==m).items()) for m in (0,1)])
    print(sorted(Counter((k[2],k[3],v[0]) for k,v in S.items()).items()))
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    assert sys.argv[1:] in ([],['--write'])
    main()

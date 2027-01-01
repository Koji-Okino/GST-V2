"""Compare each interior neighborhood in block 11 with its image in block 10."""
from collections import Counter
from budget import cap
from solve138 import items, signature, CIDX, ORDERS
from query138 import db
from polynomial140 import T
from inherited.tickets133 import HITS,requirements
labels=db()[1]

def layer(m,r):
    n=33*m+r
    ans={}
    for x,(t,p,l,w) in items(n):
        if not r:
            ans[x]=(n+4*max(p-m,0),min(m,p+l),None,None,{})
            continue
        sig,extra=signature(n,(t,p,l,w))
        R,g,c=labels[sig]
        if R<0:continue
        row=T.get((r,t,int(p>0),int(l>0)))
        j=m if row is None else min(m,p+l+row['h'])
        if r==33: assert j==min(m,p+l)
        ans[x]=(n+2*(extra+c),j,sig,row,{})
    return ans

def connect(a,b):
    for x,rec in b.items():
        for i,v in enumerate(x):
            if v:
                y=x[:i]+(v-1,)+x[i+1:]
                if y in a:
                    rec[-1]['-'+ORDERS[i]]=a[y][:4]
                    a[y][-1]['+'+ORDERS[i]]=rec[:4]

def rule(p,l,w,m):
    if p-m>=4: return 1,(2,0,0)
    if w<=2: return 5,((1,1,0) if p>=3 else (0,2,0))
    if p>=3:return 2,(1,0,1)
    if l>=4:return 3,(0,1,1)
    return 4,(0,0,2)

def check():
    total=Counter()
    big,small=layer(11,0),layer(10,0)
    for r in range(1,34):
        a,b=layer(11,r),layer(10,r)
        connect(big,a)
        connect(small,b)
        if r>=2:
            for x,(d,j,key,row,adj) in big.items():
                p,l,w=(x[i] for i in CIDX[1:4])
                k,(u,v,z)=rule(p,l,w,11)
                vec=(9,u,v,z,5+2*z+v,9+u,4+u+v)
                assert sum(vec)==33 and tuple(sum(t*HITS[ORDERS[i]][h] for i,t in zip(CIDX,vec)) for h in range(7))==requirements(33)
                y=list(x)
                for i,t in zip(CIDX,vec):y[i]-=t
                ds,js,keys,rows,adj2=small[tuple(y)]
                delta=37 if u==2 else 33
                assert d-ds==delta and key==keys and row==rows and adj.keys()==adj2.keys()
                assert (j==11)==(js==10)
                assert j-js==(1 if u+v else int(j==11))
                drop=[]
                for op,(dn,jn,kn,rn) in adj.items():
                    d2,j2,k2,r2=adj2[op]
                    assert dn-d2==delta and kn==k2 and rn==r2
                    assert jn-j2==(1 if u+v else int(jn==11))
                    if u+v==2:assert jn==11
                    if dn==d-1:drop.append(op)
                assert j==max(adj[o][1] for o in drop)
                assert js==max(adj2[o][1] for o in drop)
                if j<11:assert sorted(drop)==row['moves'] and d-sum(x)==row['excess']
                total[k]+=1
                total['neighbors']+=len(adj)
                total['downhill']+=len(drop)
        big,small=a,b
    assert all(total[k]>0 for k in range(1,6))
    print('PASS blocks 11 to 10, interior movable centers by case',*[total[k] for k in range(1,6)])
    print('PASS centers',sum(total[k] for k in range(1,6)),'incident steps',total['neighbors'],'distance drops',total['downhill'])

if __name__=='__main__':
    if not __debug__: raise RuntimeError('Enable assertions')
    cap()
    check()

"""Build the graph up to 367 tickets without using distance or first-hit labels."""
import json,sys
from hashlib import sha256
from math import comb
from collections import Counter,deque
from budget import cap,ROOT
from solve138 import items,put
def value(m,a,b):
    if min(a,b)<0:return 0
    return (1<<a)*comb(m,a)*sum(comb(m,i)*comb(m-a,b-i)*3**(b-i) for i in range(b+1))
def main():
    cap()
    rows=json.loads((ROOT/'data/addresses141.json').read_bytes())['rows']
    db={tuple(z[:4]):z[4:] for z in rows}
    a=[];level=[];names=[];prev={}
    for n in range(368):
        layer={}
        for x,(t,p,l,w) in items(n):
            i=len(a);a.append([]);level.append(n);names.append((t,p,l))
            layer[x]=i
            for k,c in enumerate(x):
                if c:
                    b=prev.get(x[:k]+(c-1,)+x[k+1:])
                    if b is not None:a[i].append(b);a[b].append(i)
        prev=layer
    D=[-1]*len(a);D[0]=0;F=[None]*len(a);F[0]={0:1};q=deque([0])
    while q:
        i=q.popleft()
        for b in a[i]:
            if D[b]<0:
                D[b]=D[i]+1;q.append(b);F[b]=Counter()
            if D[b]==D[i]+1:
                for h,u in F[i].items():F[b][max(h,level[b])]+=u
    digest=sha256();cnt=Counter();seen=0;reachable=0
    for i,n in enumerate(level):
        if not 1<=n<=363:continue
        seen+=1
        if D[i]>=0:reachable+=1
        m,r=divmod(n-1,33);r+=1
        if not m:continue
        t,p,l=names[i]
        key=(r,t,min(p,3),min(l,3))
        if key not in db:continue
        u,v,terms=db[key];x=p+u;y=l+v;j=x+y
        if j>=m:continue
        assert D[i]>=0 and min(x,y)>=0
        ans=Counter()
        for h,k,c,b in terms:ans[c]+=b*value(m,x-h-k,y+k)
        exponent=6*m+sum(h<=r for h in (2,8,14,17,26,32))
        assert F[i]=={n+c:w<<exponent for c,w in ans.items()}
        digest.update((','.join(map(str,[n,t,p,l,D[i],j,ans[0],ans[1],ans[2]]))+'\n').encode())
        cnt[m,j]+=1
    for m in range(1,11):
        for j in range(m):assert cnt[m,j]==(307*j+286 if j else 300)
    rec=dict(states=len(a),edges=sum(map(len,a))//2,starts=seen,movable=reachable,lower_checked=sum(cnt.values()),digest=digest.hexdigest())
    assert (seen,reachable,sum(cnt.values()))==(1138057,327766,66525)
    put('graph141.json',rec);print('PASS fresh BFS and all lower counts by exact spare use',rec)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    assert sys.argv[1:] in ([],['--write']);main()

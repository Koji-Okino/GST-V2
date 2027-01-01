"""Small witnesses from seven inequalities, without distance labels or peak data."""
import collections, itertools, functools, json, sys
from budget import cap, ROOT

words = tuple(map(''.join, itertools.permutations('ABCD')))
def column(o):
    a, b, c = o[0], ''.join(sorted(o[:2])), ''.join(sorted(o[:3]))
    return (a=='C', a=='A', b=='AC', b=='AB', b in ('AD','BC'), c=='ABC', c=='ACD')
cols = tuple(map(column,words))

@functools.cache
def target(n):
    a = 2*n//3
    t = max(i for i in range(n+1) if i+(i+1)//2+(i+2)//3<=n)
    return (a,(a+1)//2,t,(t+1)//2,(t+2)//3,a,(a+1)//2)

def histories(start, max_additions):
    x = tuple(start.get(o,0) for o in words)
    N = sum(x)
    H = tuple(sum(c*q for c,q in zip(x,col)) for col in zip(*cols))
    assert all(a>=b for a,b in zip(H,target(N)))
    @functools.cache
    def rec(x,n,h,left):
        if n==0:
            return {():1} if left==0 else {}
        z=collections.Counter()
        for sign in ([1,-1] if left else [-1]):
            t=target(n+sign)
            for i,v in enumerate(x):
                if sign<0 and v==0: continue
                u=tuple(a+sign*b for a,b in zip(h,cols[i]))
                if any(a<b for a,b in zip(u,t)): continue
                y=x[:i]+(v+sign,)+x[i+1:]
                for inds,count in rec(y,n+sign,u,left-(sign==1)).items():
                    key=tuple(j+1 for j in inds)
                    if sign==1: key=(1,)+key
                    z[key]+=count
        return z
    for k in range(max_additions+1):
        d=rec(x,N,H,k)
        if d:
            ans=[]
            for inds,count in sorted(d.items()):
                peak=max([0]+[2*i-j for i,j in enumerate(inds,1)])
                ans.append(dict(add_moves=list(inds),spares=peak,paths=count))
            rec.cache_clear()
            return dict(N=N,start=start,length=N+2*k,histories=ans)
    raise AssertionError('No path in test range')

def main():
    cap()
    T=dict(ABCD=5,ACBD=1,CABD=2,CADB=6,CBAD=4)
    U=dict(ABCD=9,ACBD=2,CABD=4,CADB=12,CBAD=7)
    V=dict(U,ABCD=10)
    W=dict(ABCD=9,ACBD=2,CABD=5,CADB=11,CBAD=6)
    results=[]
    for x,k,expected in [(T,2,{0:64,2:64}),(W,2,{0:2560,2:512}),
                         (U,4,{1:12288,2:6144,4:1024}),(V,3,{0:6144,1:6144,3:1024})]:
        r=histories(x,k)
        assert r['length']==r['N']+2*k
        c=collections.Counter()
        for t in r['histories']:c[t['spares']]+=t['paths']
        assert c==expected
        results.append(r)
        print('N', r['N'], 'length',r['length'],'histories',len(r['histories']),'counts',dict(sorted(c.items())))
    assert [t['add_moves'] for t in results[0]['histories']]==[[1,2],[10,11]]
    path=ROOT/'data'/'histories139.json'
    if sys.argv[1:]==['--write']:path.write_text(json.dumps(results,indent=2)+'\n',encoding='ascii')
    else:assert json.loads(path.read_bytes())==results
    print('PASS raw addition-position enumeration for four starts')
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    main()

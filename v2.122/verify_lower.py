"""Check supplied rows without the search routine. Masks are local to G1."""
from game122 import *
from collections import Counter
def check(e,qs):
    r=json.loads((D/f'lower_{e}_0.json').read_bytes())
    # Reconstruct the local partitions from the global bitmasks.
    allp={tuple(sorted((x>>13)&M for x in t['blocks'] if (x>>13)&M)) for t in Q}
    assert allp=={tuple(sorted(partition(i))) for i in range(122)}
    rich=sorted(p for p in allp if not any(p!=z and finer(z,p) for z in allp))
    assert all(any(finer(y,p) for y in rich) for p in allp)
    zones0=zones(rich)
    assert all(sum(bool(x&z) for x in p)<=2 for p in allp for z in zones0)
    weights=[[sum(comb(d,i) for i in range(k+1)) for k in range(e+1)] for d in range(3*e+6)]
    def stop(c,d,lost):
        for z in zones0:
            arr=[i for i in range(e,-1,-1) for _ in range((z&c[i]).bit_count())]
            if len(arr)>=3:
                if sum(arr[:3])+2>d:return 'triple'
                if sum(weights[d][i] for i in arr)>1<<d:return 'volume'
            if len(arr)==2 and lost&z and sum(arr)+1>d:return 'restored'
    cnt=Counter();done=set()
    for d,*a in r:
        assert 0<d<=3*e+5 and len(a)==e+1 and all(0<=x<=M for x in a)
        m=sum(a);assert m<=M and sum(x.bit_count() for x in a)==m.bit_count()>=3
        for p in rich:
            if any(b&m==m for b in p):
                cnt['constant']+=1;continue
            for b in p:
                if not b&m:continue
                c=tuple((x&b)|((a[i+1] if i<e else 0)&(m^ (b&m))) for i,x in enumerate(a))
                reason=stop(c,d-1,a[0]&~b)
                if reason or (d-1,*c) in done:
                    cnt[reason or 'earlier']+=1;break
            else:raise ValueError((d,a,p))
        assert (d,*a) not in done
        done.add((d,*a))
    for q in qs:
        large=max(partition(q),key=int.bit_count)
        assert (3*e+5,*([0]*(e-1)),M^large,large) in done
    assert sum(cnt.values())==len(r)*len(rich)
    print('PASS',e,qs,'partitions',len(allp),'maximal',len(rich),'zones',len(zones0),'rows',len(r),'checks',sum(cnt.values()),dict(cnt),flush=True)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    limit_pc();check(3,[96]);check(4,[99,87])

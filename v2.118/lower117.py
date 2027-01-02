"""Liftable adversarial certificates on the central 23 classes."""
from mix116 import *
from math import comb
from collections import Counter
zones=[(1<<j)-(1<<i) for i,j in [(13,29),(14,30),(17,31),(19,33),(21,35),(22,36)]]
core=(1<<36)-(1<<13)
def generate(e):
    from lift117 import trial,suc
    d=3*e+4+int(e>=2)
    a,lose,term=trial(e,core,d)
    assert lose(a,d)
    from search117 import parts
    seen=set()
    def visit(a,d):
        if (d,a) in seen:return
        assert d>=1 and lose(a,d)
        seen.add((d,a))
        for q,P in parts.items():
            opts=[(suc(a,b),a[0]&~b) for b in P if b&sum(a)]
            if len(opts)<=1:continue
            if any(term(c,d-1,lost) for c,lost in opts):continue
            opts.sort(key=lambda z:((d-1,z[0]) in seen,sum(x.bit_count()*(d+1)**i for i,x in enumerate(z[0]))),reverse=True)
            child=next(c for c,lost in opts if lose(c,d-1))
            visit(child,d-1)
    visit(a,d)
    return [[d,*a] for d,a in sorted(seen)]

def lower(cert,e):
    # Rebuild the maximal partitions from equality of the actual answer labels.
    masks=set()
    for q in Q:
        a=q['answers']
        masks.add(tuple(sorted(sum(1<<i for i,v in enumerate(a) if v==x) for x in set(a))))
    def finer(p,r):return all(any((b&c)==b for c in r) for b in p)
    rich=sorted(p for p in masks if not any(r!=p and finer(r,p) for r in masks))
    assert len(rich)==36 and len(masks)==117
    assert all(any(finer(r,p) for r in rich) for p in masks)
    assert all(sum(bool(p&b) for b in P)<=2 for p in zones for P in masks)
    def stop(u,d,lost):
        for zone in zones:
            credits=sorted((k for k,x in enumerate(u) for _ in range((x&zone).bit_count())),reverse=True)
            if len(credits)>=3:
                if sum(credits[:3])+2>d:return 'triple'
                if sum(sum(comb(d,i) for i in range(k+1)) for k in credits)>1<<d:return 'volume'
            if len(credits)==2 and lost&zone and sum(credits)+1>d:return 'pair-plus-one'
        return ''
    stats=Counter();proved=set()
    for d,*a in cert:
        assert 1<=d<=11 and len(a)==e+1 and all(0<=x and x&~core==0 for x in a)
        assert sum(x.bit_count() for x in a)==sum(a).bit_count()>=3
        m=sum(a)
        for P in rich:
            if any((m&b)==m for b in P):
                stats['constant']+=1;continue
            for b in P:
                if not m&b:continue
                v=tuple((x&b)|((a[k+1] if k<e else 0)&(m & ~b)) for k,x in enumerate(a))
                # bits outside the active set are immaterial
                reason=stop(v,d-1,a[0]&~b)
                if reason or (d-1,*v) in proved:
                    stats[reason or 'earlier']+=1;break
            else:raise AssertionError((d,a,P))
        assert (d,*a) not in proved
        proved.add((d,*a))
    assert (3*e+4+int(e>=2),*([0]*e),core) in proved
    assert sum(stats.values())==len(proved)*36
    print('e',e,'excluded',3*e+4+int(e>=2),'states',len(proved),'checks',sum(stats.values()),dict(stats))
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    limit_pc()
    p=DATA/'lower117.json'
    if sys.argv[1:]==['--write']:p.write_bytes((json.dumps([generate(e) for e in range(3)],separators=(',',':'))+'\n').encode())
    rows=read('lower117')
    assert len(rows)==3
    for e,cert in enumerate(rows):lower(cert,e)

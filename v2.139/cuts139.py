"""Certificates for the six disjoint segments and the sharp minimum."""
from collections import Counter
from math import comb
from budget import cap,ROOT
from solve138 import items,signature,ORDERS,CORE,families,put
from query138 import db,rows
from inherited.tickets133 import HITS,requirements
from peaks139 import CUTS,exponent
import json,sys
def segments():
    cases={}
    for r in CUTS:
        length=5 if r==26 else 2
        a=r-length;records=[]
        for j,(outside,y,S,L,J,Q) in enumerate(families(a)):
            x=Counter(outside)
            x.update(dict(zip(CORE,[y,0,S,0,L+S,J,Q+S])))
            h=tuple(sum(HITS[o][i]*t for o,t in x.items()) for i in range(7))
            cur=Counter({((),h):1})
            for n in range(a+1,r+1):
                nxt=Counter()
                for (v,b),t in cur.items():
                    for o in ORDERS:
                        u=tuple(i+k for i,k in zip(b,HITS[o]))
                        if all(c>=d for c,d in zip(u,requirements(n))):
                            nxt[tuple(sorted(v+(o,))),u]+=t
                cur=nxt
            for (v,b),t in sorted(cur.items()):
                assert t in (2,4,6)
                records.append(dict(lower_type=j,added=v,orders=t))
        cases[r]=records
    assert [len(cases[r]) for r in CUTS]==[8,2,3,1,3,1]
    assert sorted(z['orders'] for z in cases[26])==[2,4,6]
    return cases
def strip():
    tab=db()[1]
    assert all(h==g==0 for (r,*_), (h,g,c) in tab.items() if r==26 and h>=0)
    out=[]
    for m in range(20):
        top=33*m+26
        def level(n):
            z={}
            for x,k in items(n):
                key,t=signature(n,k);h,g,c=tab[key]
                if h>=0:z[x]=n+2*(t+c)
            return z
        lay={n:level(n) for n in range(top-5,top+1)}
        def targets(x,n,step):
            for i,v in enumerate(x):
                if step<0 and not v:continue
                y=x[:i]+(v+step,)+x[i+1:]
                if lay[n+step].get(y)==lay[n][x]-1:yield y
        current=set(lay[top])
        assert len(current)==comb(2*m+4,2)
        rec=dict(m=m,starts=len(current),down_counts=[],up_counts=[])
        for depth in range(1,5):
            n=top-depth
            current={y for x in current for y in targets(x,n+1,-1)}
            ups={y for x in current for y in targets(x,n,1)}
            rec['down_counts'].append(len(current));rec['up_counts'].append(len(ups))
            if depth!=2:assert not ups
            else:
                for y in ups:
                    assert not list(targets(y,n+1,-1))
                    assert list(targets(y,n+1,1))
        out.append(rec)
    return out
def witnesses():
    prev={(0,)*24:1};witness=[];monotone=[]
    for n in range(1,34):
        here={}
        for x,k in items(n):
            cnt=sum(prev.get(x[:i]+(c-1,)+x[i+1:],0) for i,c in enumerate(x) if c)
            if cnt:here[x]=cnt
        floor=1<<exponent(n);assert min(here.values())==floor
        z=next(x for x,t in here.items() if x[ORDERS.index('ACBD')]==x[ORDERS.index('ACDB')]==0 and t==floor)
        witness.append(dict(r=n,start={o:c for o,c in zip(ORDERS,z) if c},paths=floor))
        prev=here
    for x,t in here.items():monotone.append([*[x[ORDERS.index(o)] for o in CORE[1:4]],t])
    assert sorted(monotone)==[[0,0,2,64],[0,1,1,256],[0,2,0,192],[1,0,1,128],[1,1,0,128]]
    return witness,monotone
def main():
    cap();assert sys.argv[1:] in ([],['--write'])
    c=segments();s=strip();w,a=witnesses()
    put('cuts139.json',dict(segments=c,last_26=s,minimum_witnesses=w,monotone33=a))
    print('PASS six cuts, 18 local multisets,',sum(r['starts'] for r in s),'starts at 33m+26, 33 sharpness witnesses, five monotone 33-blocks')
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    main()

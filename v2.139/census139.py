"""Exact per-residue and block polynomials, including all hole types."""
from budget import cap
from peaks139 import D,put,code,signature,items
from query138 import db,rows,ORDERS,CORE
import json,sys
from collections import Counter
from itertools import product
from math import comb
P={a[:6]:code(a[6]) for a in rows('peaks139.csv')}
S=sorted(set(P.values()))
hole={(1,6):'124',(2,1):'013',(3,0):'02',(18,0):'02',(18,2):'02',(21,0):'02',(24,1):'02',(24,4):'02',(33,0):'02'}
def census(m):
    cnt=[Counter() for _ in range(34)];size=0
    for (r,x),j in db()[0].items():
        if not r:continue
        s=x[ORDERS.index('ACDB')]+2*m
        for ell,w in product(range(3),range(2)):
            U=s-ell-w;free=(ell==2)+(w==1)
            assert U>m+2
            ranges=[(0,0),(1,m-1),(m,m),(m+1,m+1),(m+2,U)] if free else [(U,U)]
            for lo,hi in ranges:
                k=(r,j,int(lo>0),ell,w,max(-1,min(2,lo-m)))
                assert k in db()[1];size+=1
                if k not in P:continue
                v=P[k];pop=hi-lo+1
                if free==2:pop=pop*(2*U+2-lo-hi)//2
                cnt[r][v]+=pop
    assert size==23782
    return cnt
def direct(m):
    a=[Counter() for _ in range(34)]
    for r in range(1,34):
        n=33*m+r
        for x,k in items(n):
            key,_=signature(n,k)
            if key in P:a[r][P[key]]+=1
    return a
def poly(a,b,c):
    A=c-2*b+a;B=2*(b-a)-25*A
    return [2*a-144*A-12*B,B,A]
def value(p,m):
    q=p[0]+m*(p[1]+m*p[2]);assert q%2==0
    return q//2
def main():
    cap();assert sys.argv[1:] in ([],['--write'])
    for key,(h,g,c) in db()[1].items():
        r,j,p,l,w,delta=key
        high=p>(r==33) if delta==9 else delta>(r==33)
        target=hole.get((r,j)) if high else None
        got=P.get(key)
        assert (got if got in ('02','013','124') else None)==target
    samples=[census(m) for m in (12,13,14)]
    per=[{}]+[{s:poly(*(v[r][s] for v in samples)) for s in S} for r in range(1,34)]
    total={s:[sum(per[r][s][j] for r in range(1,34)) for j in range(3)] for s in S}
    hist=json.loads((D/'layers139.json').read_bytes());exc={};blocks=[]
    for m in range(15):
        if m<11:a=[Counter()]+[Counter(v['supports']) for v in hist[33*m+1:33*m+34]]
        else:a=direct(m)
        if m>=12:assert a==samples[m-12]
        for r in range(1,34):
            for s in S:
                if value(per[r][s],m)!=a[r][s]:exc.setdefault(33*m+r,{})[s]=a[r][s]
        z=sum(a,Counter());blocks.append({s:z[s] for s in S})
        assert sum(z.values())==614*m*m+1477*m+925-34*(m==0)
        assert sum(z[s] for s in S if len(s)>1)==46*m*m+88*m+46-2*(m==0)
        assert z['02']+z['013']+z['124']==3*(m+1)*(3*m+4)//2
        assert z['013']==z['124']==comb(m+1,2)
        for s in S:assert z[s]+({'0':13,'01':1,'1':18,'12':1,'4':1}.get(s,0) if not m else 0)==value(total[s],m)
    put('census139.json',dict(twice_coefficients_constant_first=total,per_residue=per[1:],actual_exceptions=exc,blocks=blocks,hole_types=[[r,j,s] for (r,j),s in hole.items()]))
    print('PASS ten support classes, 15 blocks, nine hole types, 23782 stable cells. Exceptions',sorted(exc))
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    main()

"""Sum the stable cells exactly, compare with finite histograms and audit example paths."""
from budget import ROOT,cap
from query138 import db,profile,distance,ORDERS,CORE,HITS,requirements
from collections import Counter
import sys,json
from itertools import product
D=ROOT/'data'
groups=['0_0','0_2','0_4','1_0','1_2','2_0','3_0','4_0']
fields=groups+['isolated','monotone']
def get(f):return json.loads((D/f).read_bytes())
def cells(m):
    assert m>=12
    bases,labels=db()
    cnt=[Counter() for i in range(34)]
    best=[set(),set()];seen=set()
    for (r,x),j in bases.items():
        if not r:continue
        S=x[ORDERS.index('ACDB')]
        for l,w in product(range(3),range(2)):
            U=2*m+S-l-w
            assert U>m+2
            free=(l==2)+(w==1)
            pieces=[(0,0),(1,m-1),(m,m),(m+1,m+1),(m+2,U)] if free else [(U,U)]
            for lo,hi in pieces:
                key=(r,j,int(lo>0),l,w,min(2,max(-1,lo-m)))
                seen.add(key)
                h,g,c=labels[key]
                width=hi-lo+1
                pop=width if free<2 else width*(2*U+2-lo-hi)//2
                assert pop>0
                if h<0:cnt[r]['isolated']+=pop;continue
                cnt[r][f'{h}_{2*g}']+=pop
                a=2*max(0,lo-m)+c
                assert a>=0 and -4<=c<=5
                if a==0:
                    cnt[r]['monotone']+=pop if hi<=m+1 else (U-lo+1 if free==2 else 1)
                for k in (0,1):
                    b=2*max(0,hi-m)+c+k*g
                    assert b<=2*m+5
                    if b==2*m+5:best[k].add(r)
    assert best==[{7},{7}]
    return cnt,len(seen)
def coeff(x,y,z):
    # Twice the polynomial, constant first.
    a=z-2*y+x
    B=2*(y-x)-25*a
    return [2*x-12*B-144*a,B,a]
def ev(v,m):
    n=v[0]+v[1]*m+v[2]*m*m
    assert n%2==0
    return n//2
def main():
    cap()
    assert sys.argv[1:] in ([],['--write'])
    hist=get('hist138.json');blocks=get('counts138.json')['blocks']
    def direct(m):
        out=[Counter() for i in range(34)]
        assert m>=1
        for (r,x),j in db()[0].items():
            if not r:continue
            s=x[ORDERS.index('ACDB')]+2*m
            for p in range(s+1):
                for w in range(s-p+1):
                    l=s-p-w
                    h,g,c=db()[1][r,j,int(p>0),min(l,2),int(w>0),min(2,max(-1,p-m))]
                    out[r]['isolated' if h<0 else f'{h}_{2*g}']+=1
                    if h>=0 and 2*max(0,p-m)+c==0:out[r]['monotone']+=1
        return out
    samples=[cells(m) for m in (12,13,14)]
    co=[{}]+[{k:coeff(*(z[r][k] for z,n in samples)) for k in fields} for r in range(1,34)]
    totals={k:[sum(co[r][k][i] for r in range(1,34)) for i in range(3)] for k in fields}
    assert [totals[k] for k in groups]==[[1610,2623,1105],[56,89,31],[12,24,8],[152,209,81],[4,9,3],[6,0,0],[2,0,0],[8,0,0]]
    assert totals['monotone']==[1064,1668,684]
    exc={}
    for m in range(15):
        if m<11:
            counts=[Counter()]+[Counter(hist[33*m+r]) for r in range(1,34)]
        elif m==11:counts=direct(m)
        else:
            counts=samples[m-12][0]
            assert counts==direct(m)
        t=sum(counts,Counter())
        for k in ('monotone','0_2','0_4','1_2'):assert t[k]==blocks[m][k]
        assert sum(t[k] for k in groups)==blocks[m]['movable']
        assert t['isolated']+blocks[m]['movable']==blocks[m]['total']
        trade=[r for r,z in enumerate(counts) if z['0_2']+z['0_4']+z['1_2']]
        assert trade==([12,13,19,22,25,27,28] if m==0 else [1,4,9,10,12,13,19,22,25,27,28])
        for r in range(1,34):
            for k in fields:
                if counts[r][k]!=ev(co[r][k],m):exc.setdefault(33*m+r,{})[k]=counts[r][k]
        for k in groups:
            assert t[k]==ev(totals[k],m)-({ '0_0':14,'1_0':19,'4_0':1 }.get(k,0) if m==0 else 0)
    for row in get('examples138.json'):
        x=[row['start'].get(o,0) for o in ORDERS];H=row['ceiling'];n=row['length']
        assert row['N']==sum(x) and n==len(row['operations']) and len(row['sizes'])==n+1
        assert max(row['sizes'])==row['peak']<=H
        for i in range(n+1):
            assert sum(x)==row['sizes'][i] and distance(x,H)==n-i
            if i<n:
                t=row['operations'][i];assert t[0] in '+-'
                x[ORDERS.index(t[1:])]+=1 if t[0]=='+' else -1
        assert x==[0]*24
    for n in (7,12):
        x=next(v['start'] for v in get('examples138.json') if v['N']==n)
        assert distance([x.get(o,0) for o in ORDERS],10 if n==7 else 12) is None
    shifts=[]
    for u in range(3):
        for v in range(3-u):
            z=2-u-v;t=[9,u,v,z,5+2*z+v,9+u,4+u+v]
            assert sum(t)==33 and tuple(sum(HITS[o][i]*a for o,a in zip(CORE,t)) for i in range(7))==requirements(33)
            shifts.append(t)
    out=dict(twice_coefficients_constant_first=totals,per_residue=co[1:],actual_exceptions=exc,stable_cells=[n for z,n in samples],translations=shifts)
    raw=(json.dumps(out,indent=2)+'\n').encode()
    if '--write' in sys.argv:(D/'cells138.json').write_bytes(raw)
    else:assert raw==(D/'cells138.json').read_bytes()
    print('PASS exact cell sums, joint counts, six translations and six paths. Exceptional layers:',sorted(exc))
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    main()

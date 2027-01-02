"""Discrete checks of the interval formula against the v2.108 rectangle algorithm."""
from digits import *
from support import inherited,alternate
from collections import Counter
import csv
def direct(p,q,T,a):
    Q=a*q+p
    return rect(p,q,Q,T,Q-1)
def brute(p,q,T,a):
    Q=a*q+p;z={}
    box=direct(p,q,T,a)
    for h in range(q,Q):
        T+=inherited(h,p,q,Q);z[h]=T
    hits=0
    for l in range(q,Q-1):
        hi=low=l;last=up=down=0
        for r in range(l+1,Q):
            kind=0
            if z[r]*hi*hi>z[hi]*r*r:hi=r;kind=1;up+=last!=1
            elif z[r]*low*low<z[low]*r*r:low=r;kind=-1;down+=last!=-1
            last=kind
            expected=bool(box and box['L_min']<=l<=box['L_max'] and box['R_min']<=r<=box['R_max'])
            assert (up==down==2)==expected,(p,q,T,a,l,r,box)
        hits+=up==down==2
    return hits

def histories(cut):
    def rec(p,q,T):
        yield p,q,T
        for a in range(1,(cut-p)//q+1):
            Q=a*q+p
            yield from rec(q,Q,T+alternate(Q-1,p,q,Q))
    yield from rec(1,5,23)

def test():
    stats=Counter()
    old=list(csv.DictReader((ROOT/'baseline108_blocks.tsv').read_text().splitlines(),delimiter='\t'))
    contained=list(csv.DictReader((ROOT/'baseline108_rectangles.tsv').read_text().splitlines(),delimiter='\t'))
    assert len(old)==223 and len(contained)==33
    candidates=[]
    for r,b in zip(rows(),old,strict=True):
        p,q,T,a,l,h,w,hit=r.values()
        assert (p,q,T)==tuple(int(b[k]) for k in ('p','q','T'))
        assert hit==(b['decision']=='qualifies')
        stats['actual_blocks']+=1
        if q<=5:continue
        # Every a not excluded by the first inequality, plus one beyond it.
        n=q+p-2
        def passes(a):
            Q=a*q+p
            return (T+alternate(n-1,p,q,Q))*(n+1)**2>(T+alternate(n+1,p,q,Q))*(n-1)**2
        i=2;last=None
        while True:
            z=direct(p,q,T,i)
            good=l<=i<=h
            assert bool(z)==good,(p,q,T,i,l,h,z)
            if good:
                if last is not None:assert z['L_min']>=last
                last=z['L_min']
                stats['valid_digits']+=1
                candidates.append((q,i,z['L_min'],z['L_max'],z['R_min'],z['R_max'],z['starts']))
            stats['actual_digit_checks']+=1
            if not passes(i):break
            i+=1
        if hit:
            x=next(t for t in contained if int(t['q'])==q)
            z=direct(p,q,T,a)
            assert all(int(x[k])==z[k] for k in z if k not in ('R_max','windows','ends'))
    assert len(candidates)==842
    save('candidate_windows.tsv','q\ta\tL_min\tL_max\tR_min\tR_max\tstarts\n'+''.join('\t'.join(map(str,r))+'\n' for r in candidates))
    for p,q,T in histories(400):
        stats['test_prefixes']+=1
        if p==1:continue
        lo,hi=band(p,q,T) or (0,0)
        for a in range(1,max(12,hi+2)+1):
            z=direct(p,q,T,a)
            assert bool(z)==(lo<=a<=hi),(p,q,T,a,z,lo,hi)
            stats['test_digits']+=1;stats['test_valid']+=bool(z)
            if q<=65 and a<=8:
                m=brute(p,q,T,a)
                assert m==(z['starts'] if z else 0)
                stats['brute_blocks']+=1;stats['brute_starts']+=m
                length=(a-1)*q+p;stats['brute_pairs']+=length*(length-1)//2
    # The greatest limiting width among d<=215 and the first-digit-5 subclass.
    limits=[]
    for d in range(2,216):
        low,y=min((F(4*(k+1),k*(2*d-k)),k) for k in range(2,d+2))
        width=max(F(0),F(3,d)-low)
        limits.append((d,y,low,width))
    assert max(limits,key=lambda z:z[-1])==(25,6,F(7,66),F(23,1650))
    assert max((z for z in limits if z[0]!=25),key=lambda z:z[-1])==(26,6,F(7,69),F(25,1794))
    assert max(z[-1] for z in limits if z[0] not in (25,26))==F(1,72)
    assert all((z[-1]>0)==(z[0]>12) for z in limits)
    save('limits.tsv','d\ty_min\tlower_slope\twidth_slope\n'+''.join('\t'.join(map(str,r))+'\n' for r in limits))
    for k in (1,2,5,10,100,1000,10**6,10**12,10**50):
        p,q,T=family(k)
        l,h=band(p,q,T)
        for a in {l-1,l,h,h+1}:
            assert bool(direct(p,q,T,a))==(l<=a<=h)
            stats['family_checks']+=1
    stats['mismatches']=0
    print(dict(stats))
    save('tests.json',json.dumps(dict(stats),indent=2)+'\n')
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    limit_pc();test()

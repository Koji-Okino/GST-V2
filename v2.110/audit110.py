"""Extended cross-checks using block sums and actual record runs. Adapted from GST v2.109."""
from two_digits import DATA, limit_pc, choose, selector, save
from check110 import prefix
from rectangles import rect
from support import alternate, inherited
from collections import Counter
import csv,json

def all_trials():
    # Use an alternate sum at each comparison. Maximize B itself on the second piece.
    T=0
    stats=Counter()
    with (DATA/'census.tsv').open(encoding='ascii') as f:
        for row in csv.DictReader(f,delimiter='\t'):
            q,actual,l,h,hit=map(int,(row[k] for k in ['q','actual_a','a_low','a_high','hit']))
            if q==1:
                assert actual==5 and l==h==hit==0
                p,T=1,23
                continue
            if p>=3:
                n=q+p-2
                a=2
                while True:
                    Q=a*q+p
                    def A(k):return T+alternate(k,p,q,Q)
                    valley=A(n-1)*(n+1)**2>A(n+1)*(n-1)**2
                    good=False
                    if valley:
                        # 2A(k)=c*k^2+v*k+w on [n+1,2q-1].
                        t=n+1
                        c,v=(0,2*(2*Q-q-2)) if a==2 else (1,2*Q-1)
                        w=2*A(t)-c*t*t-v*t
                        j=(-2*w)//v
                        best={max(t+1,min(2*q-1,i)) for i in (j,j+1)}
                        M=A(n)
                        good=any(A(k)*n*n>M*k*k for k in best)
                        if good:
                            assert A(Q-1)*t*t<A(t)*(Q-1)**2
                    assert good==(l<=a<=h),(row['index'],a)
                    stats['digit_tests']+=1
                    stats['accepted']+=good
                    if not valley:break
                    a+=1
                stats['histories']+=1
            else:assert l==h==0
            Q=actual*q+p
            T+=alternate(Q-1,p,q,Q)
            p=q
    return stats

def short():
    def rec(p,q,T):
        yield p,q,T
        for a in range(1,(65-p)//q+1):
            Q=a*q+p
            yield from rec(q,Q,T+alternate(Q-1,p,q,Q))
    stats=Counter()
    for p,q,T in rec(1,5,23):
        if p==1:continue
        for a in range(1,9):
            Q=a*q+p
            box=rect(p,q,Q,T,Q-1)
            sums={};v=T
            for h in range(q,Q):
                v+=inherited(h,p,q,Q)
                sums[h]=v
            assert v==T+alternate(Q-1,p,q,Q)
            any_hit=False
            for l in range(q,Q-1):
                hi=lo=l
                last=up=down=0
                for k in range(l+1,Q):
                    side=0
                    if sums[k]*hi*hi>sums[hi]*k*k:hi=k;side=1;up+=last!=side
                    elif sums[k]*lo*lo<sums[lo]*k*k:lo=k;side=-1;down+=last!=side
                    last=side
                    ok=bool(box and box['L_min']<=l<=box['L_max'] and box['R_min']<=k<=box['R_max'])
                    assert (up==down==2)==ok
                    any_hit|=ok
            assert any_hit==bool(box)
            stats['small_blocks']+=1
            stats['windows']+=(Q-q)*(Q-q-1)//2
    return stats

def main():
    stats=all_trials()
    assert stats['accepted']==23758 and stats['histories']==1974
    print(dict(stats),flush=True)
    stats.update(short())
    for path in [(200000,),(5,40000),(1,166666),(2,90909),(3,62500)]:
        r,p,W=prefix(path)
        lo,hi,j=selector(r,p,W)
        for b in range(1,j+3):
            assert bool(choose(r,p,W,b))==(lo<=b<=hi)
        stats['dense_b_tests']+=j+2
    stats['mismatches']=0
    print(dict(stats),flush=True)
    save('audit110.json',json.dumps(dict(stats),indent=2)+'\n')
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    limit_pc();main()

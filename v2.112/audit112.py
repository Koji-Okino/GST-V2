"""Verify actual digits by the rectangle algorithm and test the boundaries directly."""
from phase import DATA,limit_pc,prev
from two_digits import save
from rectangles import rect
from support import alternate
from collections import Counter
import csv,json,sys

def run():
    p=1;T=0;z=Counter()
    with (DATA/'census112.tsv').open(encoding='ascii') as f:
        for row in csv.DictReader(f,delimiter='\t'):
            idx,q,a,l,h,w,hit,c,b,ok=map(int,list(row.values())[:10])
            Q=5 if q==1 else a*q+p
            assert bool(rect(p,q,Q,T,Q-1))==bool(hit)
            z['actual']+=1;z['hits']+=hit
            if ok and b==1:
                z['unit_blocks']+=1
                n=q+p-2
                for k in [l-1,l,h,h+1]:
                    good=False;end=k*q+p
                    if k>=2:
                        def A(i):return T+alternate(i,p,q,end)
                        if A(n-1)*(n+1)**2>A(n+1)*(n-1)**2:
                            t=n+1
                            coef,v=(0,2*(2*end-q-2)) if k==2 else (1,2*end-1)
                            const=2*A(t)-coef*t*t-v*t
                            j=(-2*const)//v
                            best={max(t+1,min(2*q-1,i)) for i in (j,j+1)}
                            peak=A(n)
                            good=any(A(i)*n*n>peak*i*i for i in best)
                            if good:assert A(end-1)*t*t<A(t)*(end-1)**2
                    assert good==(l<=k<=h),(idx,k)
                    z['boundary_trials']+=1
            T+=prev.subtotal(p,q,Q)
            p=q
    assert (z['actual'],z['hits'],z['unit_blocks'],z['boundary_trials'])==(7738,1153,3306,13224)
    z['mismatches']=0
    print(dict(z));save('audit112.json',json.dumps(z,indent=2)+'\n')
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    limit_pc();run()

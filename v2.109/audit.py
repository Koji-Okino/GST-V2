"""Check the cutoff, digit categories, endpoints, and rational optimization certificate."""
from digits import prev, ROOT, DATA, limit_pc, band, family
from fractions import Fraction as F
from collections import Counter
from math import gcd
import csv,json
def read(name):
    with (DATA/name).open(encoding='ascii') as f:
        return [{k:int(v) for k,v in row.items()} for row in csv.DictReader(f,delimiter='\t')]
def main():
    low,high,den,cv=prev.bracket()
    z=json.loads((DATA/'prefix.json').read_bytes())
    assert [low,high,den,cv]==[z['lower'],z['upper'],z['denominator'],list(map(tuple,z['partial_quotient_and_denominator']))]
    assert cv[-2][1]<=10**100<cv[-1][1] and len(cv)==224
    rows=read('digits.tsv')
    assert len(rows)==223 and [t['actual'] for t in rows]==[a for a,q in cv[1:]]
    assert rows[0]==dict(p=1,q=1,T=0,actual=5,low=0,high=0,count=0,hit=0)
    cats=Counter();sizes=Counter();pairs=[]
    for r in rows:
        p,q,T,a,l,h,w,hit=r.values()
        assert (w==0 and l==h==0) or 2<=l<=h and w==h-l+1
        cats['empty' if not w else 'below' if a<l else 'above' if a>h else 'inside']+=1
        sizes[min(w,2)]+=1
        assert hit==int(l<=a<=h)
        if w:pairs.extend((q,i) for i in range(l,h+1))
    assert cats==dict(empty=5,below=124,inside=33,above=61)
    assert sizes=={0:5,1:109,2:109}
    assert [i for i,r in enumerate(rows,1) if r['count']==max(t['count'] for t in rows)]==[214]
    assert list(rows[213].values())[3:]==[50,285,428,144,0]
    windows=read('candidate_windows.tsv')
    assert len(pairs)==842 and pairs==[(r['q'],r['a']) for r in windows]
    # Recheck all four boundary inequalities by the alternate summation law.
    from support import alternate
    hist={r['q']:(r['p'],r['T']) for r in rows}
    for r in windows:
        q,a,l,u,b,e,m=r.values()
        p,T=hist[q];Q=a*q+p;n=q+p-2;t=n+1
        def B(x):return F(T+alternate(x,p,q,Q),x*x)
        assert q<=l<=u==n-1 and u-l+1==m and t<b<=e==Q-1
        assert B(l)>B(t) and (l==q or B(l-1)<=B(t))
        assert B(b-1)>=B(t)>B(b) and B(e)<B(t) and B(n)>B(n-1)
    # Test the optimization by discriminants, independently of the minimizer loop.
    def h2(y):return F((y*y+144*y-288)**2,y**3)
    assert max(h2(i) for i in (5,7,216))<1728
    assert all((h2(i)>1728)==(i==6) for i in range(2,217))
    assert [d for d in range(2,216) if (d-24)*(d-27)<0]==[25,26]
    assert [n for n in range(1,26) if 25<=6*n and 5*n<=25 and gcd(n,25)==1]==[]
    assert gcd(5,26)==1 and F(3,26)-F(7,69)==F(25,1794)>F(1,72)
    for k in (10,100,1000,10**6,10**12,10**50):
        p,q,T=family(k)
        assert T==1014*k*k+950*k+988 and q==26*k+31 and p==26*k+5
    print('PASS: bracket, 223 decisions, 842 pairs and crossings, extremal gaps and family.')
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    limit_pc();main()

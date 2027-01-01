"""GST v2.110. Project two successive digits onto the first digit."""
from digits import ROOT,DATA,prev,limit_pc,band
from fractions import Fraction as F
from collections import Counter
from math import isqrt
from pathlib import Path
import json,csv,sys
MIN=10**6
def choose(r,p,W,b):
    q=b*p+r
    return band(p,q,W+prev.subtotal(r,p,q))
def selector(r,p,W):
    # Contract: a genuine prefix beginning with 5, ending in r,p.
    if p<MIN or not 1<=r<p:raise ValueError('Requires p >= 10^6 and 1 <= r < p')
    assert (p-1)*(p+2)<=2*W<=(p-1)*(3*p-2)
    j=(p**3+17*p*p-24*W-6*p*r)//(6*p*p)
    q=j*p+r
    # Test only a=2 for the one undecided integer.
    n=q+p-2
    A=W+prev.subtotal(r,p,q)+(p-1)*(2*(2*q+p)+q+n-4)//2
    B=n*(3*q+2*p-2)-2*A
    v=n*B//(2*A)
    assert 2<=v<v+1<=q-p+1
    succeeds=any(-A*y*y+n*B*y-(q-1)*n*n>0 for y in (v,v+1))
    return 1+int(r<13),j-1+int(succeeds),j
def cf(cut=1000):
    D=10**(2*cut+64)
    def f(z):
        x=36*D+2*z
        return x**6-30*x**5*D-232*x**4*D**2-2*x**3*D**3-61*x**2*D**4-24*x*D**5-4*D**6
    l,h=0,D//2
    while h-l>1:
        m=(l+h)//2
        if f(m)<0:l=m
        else:h=m
    assert f(l)<0<f(h)
    def digits(x):
        u,v=x,D;prev,q=1,0;t=[]
        while q<=10**cut:
            a,k=divmod(u,v);u,v=v,k;prev,q=q,prev+a*q
            t.append((a,q))
        return t
    z=digits(l)
    assert z==digits(h) and z[-2][1]<=10**cut<z[-1][1]
    return z,dict(power=cut,denominator=D,lower=l,upper=h)
def save(name,s):
    path=DATA/name
    if sys.argv[1:]==['--write']:path.write_bytes(s.encode('ascii'))
    else:assert path.read_bytes()==s.encode('ascii'),name
def result(cv,cut):
    # Row i is a block with left denominator q. The new theorem uses the
    # preceding two denominators r,p to predict existence at q=bp+r.
    T=0;oldp=None;hist=[];table=['index\tq\tactual_a\ta_low\ta_high\tcount\thit\tb\tb_low\tb_high\tnearest']
    counts=Counter();empty=[];mx=(0,0);cases=0
    for i,(p,q,Q) in enumerate(prev.blocks(cv),1):
        if q>10**cut:break
        a=5 if q==1 else (Q-p)//q
        z=band(p,q,T);l,h=z or (0,0);w=h-l+1 if z else 0;hit=int(l<=a<=h)
        b=bl=bh=j=0
        if p>=MIN:
            r=oldp;b=(q-r)//p
            assert b*p+r==q
            bl,bh,j=selector(r,p,W)
            assert (bl<=b<=bh)==bool(z)
            assert choose(r,p,W,bh) and not choose(r,p,W,bh+1)
            assert bool(choose(r,p,W,1))==(bl==1)
            cases+=1;counts['nearest_in' if j==bh else 'nearest_out']+=1
        hist.append((p,q,T,a,l,h,w,hit))
        table.append('\t'.join(map(str,(i,q,a,l,h,w,hit,b,bl,bh,j))))
        if not z:empty.append(q)
        counts['empty' if not z else 'one' if w==1 else 'multiple']+=1
        counts['hits']+=hit;counts['pairs']+=w
        counts['below' if a<l else 'above' if z and a>h else 'other']+=1
        if w>mx[0]:mx=(w,i)
        oldp,W=p,T
        T+=prev.subtotal(p,q,Q)
    if cut==100:
        with (ROOT/'baseline109_digits.tsv').open(encoding='ascii') as f:
            assert hist==[tuple(map(int,row)) for row in list(csv.reader(f,delimiter='\t'))[1:]]
    if cut==1000:save('census.tsv','\n'.join(table)+'\n')
    return dict(power=cut,blocks=len(hist),applicable=cases,empty_q=empty,largest_count=mx[0],largest_index=mx[1],**counts)
def main():
    cv,bounds=cf()
    save('bracket.json',json.dumps(bounds,indent=2)+'\n')
    reports=[result(cv,e) for e in [100,200,500,1000]]
    save('census.json',json.dumps(reports,indent=2)+'\n')
    for obj in reports:print(obj)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    limit_pc();main()

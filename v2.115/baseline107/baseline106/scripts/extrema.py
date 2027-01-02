"""Exact normalized extrema on a denominator interval. No floating-point comparisons."""
from pathlib import Path
from decimal import Decimal,localcontext
from math import gcd
from fractions import Fraction
import csv,sys,json
ROOT=Path(__file__).resolve().parents[1]/'data'
import support as old
from pc_limit import limit_pc

def bracket():
    # Integer evaluation of 10^(6*256) f(36+2 t/10^256)
    D=10**256
    def f(t):
        u=36*D+2*t
        return u**6-30*u**5*D-232*u**4*D**2-2*u**3*D**3-61*u**2*D**4-24*u*D**5-4*D**6
    lo,hi=0,D//2
    while hi-lo>1:
        m=(lo+hi)//2
        if f(m)<0:lo=m
        else:hi=m
    assert f(lo)<0<f(hi)
    def terms(u,v):
        a,b=1,0
        terms=[]
        while b<=10**100:
            k,w=divmod(u,v)
            u,v=v,w
            a,b=b,a+k*b
            terms.append((k,b))
        return terms
    cv=terms(lo,D)
    assert cv==terms(hi,D)
    return lo,hi,D,cv

def blocks(cv):
    den=[q for _,q in cv]
    for i,(a,Q) in enumerate(cv[1:]):
        p=den[i-1] if i else 1
        q=den[i]
        assert q==1 or Q==a*q+p
        yield p,q,Q

def subtotal(p,q,Q):
    if q==1:return 23
    if Q<2*q:return Q*Q-q*q-q-2*p+2
    a=(Q-p)//q
    return (3*Q*Q-2*Q*q-2*q*q-7*Q+6*q+2*a+4)//2

def pick(p,q,Q,T,left,right):
    """At most four maximum candidates and four minimum candidates for q>1."""
    assert q<=left<=right<Q
    if q==1:return set(range(left,right+1)),set(range(left,right+1))
    mx,mn=set(),set()
    def clip(z,a,b):return min(b,max(a,z))
    def arc(a,b,s,d):
        # S(H) = s H + d from a+1 to b. Only the initial value at a is needed.
        a,b=max(left,a),min(right,b)
        if a>b:return
        mn.update([a,b])
        v=s+2*d
        w=2*(T+old.block_prefix(a,p,q,Q))-s*a*a-v*a
        assert v>0
        k=(-2*w)//v
        mx.add(clip(k,a,b))
        mx.add(clip(k+int((-2*w)%v!=0),a,b))
    if Q<2*q:
        arc(q,Q-2,0,Q+q-2)
        if right==Q-1:
            mn.add(right)
            if left==right:mx.add(right)
    else:
        t=q+p-1
        arc(q,t-1,1,Q-2)
        if Q<3*q:arc(t,2*q-1,0,2*Q-q-2)
        else:arc(t,2*q-1,1,Q-1)
        if right>2*q-1:
            if left>2*q-1:mx.add(left)
            mn.discard(2*q-1)
            if left<=2*q-1:mn.add(max(left,t))
            mn.add(right)
    assert 0<len(mx)<=4 and 0<len(mn)<=4
    return mx,mn

def extrema(p,q,Q,T,l,r):
    mx,mn=pick(p,q,Q,T,l,r)
    val={h:Fraction(T+old.block_prefix(h,p,q,Q),h*h) for h in mx|mn}
    high=max(val[h] for h in mx)
    low=min(val[h] for h in mn)
    return sorted(h for h in mx if val[h]==high), sorted(h for h in mn if val[h]==low), mx,mn

def fmt(a,h):
    with localcontext() as c:
        c.prec=50
        return format(Decimal(a)/(h*h),'.15f')

def run(cv,L,R):
    big,small={},{}
    T=N=count1=count2=unique=0
    for p,q,Q in blocks(cv):
        if q>R:break
        if Q>L:
            left,right=max(q,L),min(Q-1,R)
            hi,lo,x,y=extrema(p,q,Q,T,left,right)
            N+=1
            count1+=len(x);count2+=len(y);unique+=len(x|y)
            for target,points in ((big,hi),(small,lo)):
                for h in points:target[h]=T+old.block_prefix(h,p,q,Q)
        T+=subtotal(p,q,Q)
    result=dict(lower=L,upper=R,blocks=N,max_candidates=count1,min_candidates=count2,distinct_candidates=unique)
    for label,values,op in (('maximum',big,max),('minimum',small,min)):
        b=op(Fraction(a,h*h) for h,a in values.items())
        result[label]=[dict(H=h,A=a,ratio=fmt(a,h)) for h,a in values.items() if a*b.denominator==h*h*b.numerator]
    return result

def save(name,txt):
    data=txt.encode('ascii')
    if sys.argv[1:]==['--write']:(ROOT/name).write_bytes(data)
    else:assert (ROOT/name).read_bytes()==data,name

def main():
    if not __debug__:raise RuntimeError('Enable assertions')
    limit_pc()
    l,h,D,cv=bracket()
    if sys.argv[1:] and sys.argv[1:]!=['--write']:
        if len(sys.argv)!=3:raise SystemExit('Use extrema.py L R, or no arguments for replay')
        L,R=map(int,sys.argv[1:])
        if not 1<=L<=R<=10**100:raise SystemExit('Require 1 <= L <= R <= 10^100')
        print(json.dumps(run(cv,L,R),indent=2))
        return
    table=['p\tq\tQ\tpartial_quotient\tA_before_q\tend_tested\tmax_H\tmin_H\tmax_candidates\tmin_candidates\tA_at_first_max\tmax_ratio\tA_at_first_min\tmin_ratio']
    T=0
    oldrows=list(csv.DictReader((ROOT/'blocks105.tsv').open(),delimiter='\t'))
    for i,(p,q,Q) in enumerate(blocks(cv)):
        last=min(Q-1,10**100)
        hi,lo,x,y=extrema(p,q,Q,T,q,last)
        u,v=hi[0],lo[0]
        A=T+old.block_prefix(u,p,q,Q)
        B=T+old.block_prefix(v,p,q,Q)
        def show(seq):return ','.join(map(str,sorted(seq)))
        table.append('\t'.join(map(str,(p,q,Q,cv[i+1][0],T,last,show(hi),show(lo),show(x),show(y),A,fmt(A,u),B,fmt(B,v)))))
        W=subtotal(p,q,Q)
        assert W==old.block_prefix(Q-1,p,q,Q)==old.alternate(Q-1,p,q,Q)
        if i<len(oldrows):
            assert [p,q,Q,T,T+W]==[int(oldrows[i][k]) for k in ('p','q','Q','A_before_q','A_before_Q')]
        T+=W
    assert len(oldrows)==23
    reports=[run(cv,1000,x) for x in (10154449,10**12,10**20,10**30,10**50,10**100)]
    for r in reports:print('R =',r['upper'],'blocks and candidate counts:',r['blocks'],r['max_candidates'],r['min_candidates'],flush=True)
    assert reports[0]['maximum'][0]['H']==1125630 and len(reports[0]['maximum'])==1
    save('interval_extrema.tsv','\n'.join(table)+'\n')
    save('ranges.json',json.dumps(dict(alpha_numerators=[l,h],denominator=D,cf=cv,reports=reports),indent=2)+'\n')
if __name__=='__main__':main()

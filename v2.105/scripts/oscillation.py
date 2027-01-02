"""GST v2.105 integer verification. Integer checks of block estimates and examples."""
from pathlib import Path
from math import gcd
import csv, json, sys
from decimal import Decimal, localcontext
ROOT=Path(__file__).resolve().parents[1]
import support as s
from pc_limit import limit_pc

def compare(name,data):
    path=ROOT/'data'/name
    if sys.argv[1:]==['--write']: path.write_bytes(data)
    else: assert path.read_bytes()==data, name

def rem(u,v):
    """Polynomial remainder over F_29. Coefficients in increasing order."""
    u=[z%29 for z in u]
    while u and not u[-1]: u.pop()
    while len(u)>=len(v):
        z=u[-1]*pow(v[-1],-1,29)%29
        b=len(u)-len(v)
        for i,c in enumerate(v): u[b+i]=(u[b+i]-z*c)%29
        while u and not u[-1]: u.pop()
    return u

def obstruction():
    f=[x%29 for x in [-4,-24,-61,-2,-232,-30,1]]
    r=rem([0,-1]+[0]*839+[1],f)
    chain=[f,r]
    while chain[-1]:
        chain.append(rem(chain[-2],chain[-1]))
    assert len(chain[-2])==1 and chain[-2][0]
    print('Euclidean chain for f and X^841-X reduced modulo f over F29:',chain,flush=True)
    return chain

def whole(p,q,Q):
    if q==1:
        assert (p,Q)==(1,5)
        return 23
    a=(Q-p)//q
    if a==1: return Q*Q-q*q-2*p-q+2
    twice=3*Q*Q-2*Q*q-2*q*q-7*Q+6*q+2*a+4
    assert twice%2==0
    return twice//2

def area2(N,p,q,Q):
    """Twice the integral from q to N of the upper envelope G."""
    if Q<2*q:
        return 2*(N-q)*(Q+q)
    return 2*Q*(N-q)+N*N-q*q-max(0,N-(Q-q))**2

def prefix_checks(N,p,q,Q,W):
    assert s.block_prefix(N-1,p,q,Q)==W==s.alternate(N-1,p,q,Q)
    if q==1: return
    I=area2(N,p,q,Q)
    assert 0<=I-2*W<=10*N
    assert I>=2*(N*N-q*q)
    # The integral after subtracting a quadratic with coefficient 1/2
    # lies above the chord joining the two endpoints.
    assert (I-N*N+q*q)*(Q-q)>=(N-q)*(area2(Q,p,q,Q)-Q*Q+q*q)

def fmt(A,H):
    with localcontext() as ctx:
        ctx.prec=65
        return format(Decimal(A)/Decimal(H*H),'.12f')

def main():
    if not __debug__: raise RuntimeError('Enable Python assertions')
    limit_pc()
    chain=obstruction()
    cv=s.previous.initialize()
    tri=list(s.intervals(cv))
    assert len(tri)==23 and tri[-1][-1]==1121419311431
    checks=blocks=0
    for q in range(2,61):
        for p in range(1,q):
            if gcd(p,q)!=1: continue
            for a in range(1,7):
                Q=a*q+p
                W=0
                for h in range(q,Q):
                    assert s.shape(h,p,q,Q)==s.inherited(h,p,q,Q)
                    W+=s.inherited(h,p,q,Q)
                    prefix_checks(h+1,p,q,Q,W)
                    checks+=1
                assert W==whole(p,q,Q)
                blocks+=1
    assert checks==796140
    print('Generic blocks and lengths:',blocks,checks,flush=True)
    direct_cells=direct_gaps=direct_total=0
    for h in range(1,201):
        p,q,Q,*_=s.previous.constants(h)
        actual,_=s.previous.old.direct(h,h-1+q+Q)
        assert actual==s.previous.closed(h)
        assert len(actual)==s.inherited(h,p,q,Q)
        direct_total+=len(actual)
        direct_cells+=h+q+Q
        direct_gaps+=h*(h+q+Q)
        assert direct_total==s.aggregate(h,cv)
    assert (direct_cells,direct_gaps,direct_total)==(68378,9055901,53918)
    print('Direct binary scans H=1..200, cells, gaps, A(200):',direct_cells,direct_gaps,direct_total,flush=True)
    running=0
    samples={1,4,5,15,16,99,100,177,178,179,278,279,1000,10000,10**6,10**9,10**12}
    picked={}
    for p,q,Q in tri:
        if q>10**6: break
        base=running
        for h in range(q,min(Q,10**6+1)):
            assert s.shape(h,p,q,Q)==s.inherited(h,p,q,Q)
            running+=s.inherited(h,p,q,Q)
            prefix_checks(h+1,p,q,Q,running-base)
            assert running >= (h+1)**2-26*(h+1)
            if h in samples:picked[h]=running
    assert running==4939374920766
    print('Every H from 1 through 1000000 matched both v2.104 prefix methods and the envelope estimates.',flush=True)
    data=list(csv.DictReader((ROOT/'data/block_sums.tsv').open(encoding='ascii'),delimiter='\t'))
    assert len(data)==76
    for r in data:
        H,p,q,Q,last,W,A=map(int,r.values())
        prefix_checks(last+1,p,q,Q,W)
        assert A==s.aggregate(last,cv)
    print('All 76 archived subtotal and cumulative rows matched.',flush=True)
    tab=['p\tq\tQ\ta\twhole_sum\tA_before_q\tA_before_Q\tV_q\tV_Q']
    prev=0
    for p,q,Q in tri:
        W=whole(p,q,Q)
        prefix_checks(Q,p,q,Q,W)
        assert prev==s.aggregate(q-1,cv)
        assert prev+W==s.aggregate(Q-1,cv)
        tab.append('\t'.join(map(str,[p,q,Q,(Q-p)//q if q>1 else 'initial',W,prev,prev+W,fmt(prev,q),fmt(prev+W,Q)])))
        for N in (q,(3*q)//2,2*q,2*Q//3,Q):
            if q<=N<=Q and 2<=N<=10**12+1:
                samples.add(N-1)
        prev+=W
    rows=['H\tA_H\tA_H_over_H_squared\tA_H_over_next_square']
    for H in sorted(samples):
        A=s.aggregate(H,cv)
        if H in picked:assert picked[H]==A
        rows.append('\t'.join(map(str,[H,A,fmt(A,H),fmt(A,H+1)])))
    assert s.aggregate(10**12,cv)==1537940255565805410277452
    for name,lines in [('denominator_blocks.tsv',tab),('examples.tsv',rows)]:
        compare(name,('\n'.join(lines)+'\n').encode('ascii'))
    result=dict(version='v2.105',edition_date='2026-12-05',modulus=29,euclidean_chain_low_to_high=chain,
                generic_blocks=blocks,generic_lengths=checks,sequential_H=10**6,prior_rows=len(data),certified_blocks=len(tri),
                direct_lengths=200,direct_cells=direct_cells,direct_gaps=direct_gaps,direct_total=direct_total,
                samples=len(rows)-1,prefix_comparison_limit=10**6,mismatches=0,independent_verification=False)
    compare('oscillation_checks.json',(json.dumps(result,indent=2)+'\n').encode('ascii'))
    print('Complete denominator blocks:',len(tri),'Sample rows:',len(rows)-1,'Mismatches: 0',flush=True)
if __name__=='__main__': main()

"""Check exact extrema against pointwise sums and an alternate search over all residue breaks."""
from extrema import *

class Best:
    def __init__(self):
        self.hi=[];self.lo=[]
    def add(self,h,N):
        D=h*h
        if not self.hi or N*self.Dmax>self.Nmax*D:
            self.hi=[h];self.Nmax=N;self.Dmax=D
        elif N*self.Dmax==self.Nmax*D:self.hi.append(h)
        if not self.lo or N*self.Dmin<self.Nmin*D:
            self.lo=[h];self.Nmin=N;self.Dmin=D
        elif N*self.Dmin==self.Nmin*D:self.lo.append(h)

def small():
    n=cases=sub=tail=ties=0
    for q in range(2,61):
        low=(q-1)*(q+2)//2
        for p in range(1,q):
            if gcd(p,q)>1:continue
            for a in range(1,7):
                Q=a*q+p
                T=low+((p*q+37*a)%(q*q+1))
                cases+=1
                for start in (range(q,Q) if q<=12 else [q]):
                    best=Best()
                    S=T+old.alternate(start-1,p,q,Q)
                    for h in range(start,Q):
                        S+=old.inherited(h,p,q,Q)
                        if start==q:
                            n+=1
                            if a>=2 and h>=2*q:
                                assert 2*(S-T+low-old.inherited(h,p,q,Q))>=(h-1)*old.inherited(h,p,q,Q)
                                tail+=1
                        if q<=12:sub+=1
                        best.add(h,S)
                        mx,mn=pick(p,q,Q,T,start,h)
                        assert set(best.hi)<=mx and set(best.lo)<=mn,(p,q,Q,start,h,best.hi,best.lo,mx,mn)
                        ties+=int(len(best.hi)>1 or len(best.lo)>1)
                        if h==Q-1:
                            hi,lo,_,_=extrema(p,q,Q,T,start,h)
                            assert (hi,lo)==(best.hi,best.lo)
    assert (cases,n,sub,tail,ties)==(6606,796140,127427,552875,434)
    print('Generic blocks, prefixes, q<=12 subintervals, decreasing steps, tied tests:',cases,n,sub,tail,ties,flush=True)
    return dict(blocks=cases,prefixes=n,all_subintervals_q_le_12=sub,decreasing_steps=tail,tests_with_ties=ties)

def actual(cv):
    T=direct=0
    for p,q,Q in blocks(cv):
        if q>=10154450:break
        best=Best()
        for h in range(q,Q):
            s=old.inherited(h,p,q,Q)
            if h>=2*q and q>1:
                assert 2*direct>=(h-1)*s
            direct+=s
            best.add(h,direct)
        hi,lo,_,_=extrema(p,q,Q,T,q,Q-1)
        assert (hi,lo)==(best.hi,best.lo)
        T+=subtotal(p,q,Q)
        assert T==direct
    assert direct==148779427848164
    print('GST 1..10154449: pointwise extrema agree on each full interval.',flush=True)
    return direct

def many(p,q,Q,T,l,r):
    # Partition at ALL discontinuities of the slope law. Use binary search
    # on the discrete change rather than the stationary point formula.
    def A(h):return T+old.alternate(h,p,q,Q)
    breaks={l,r+1,Q-1}
    if q==1:breaks.update(range(l,r+1))
    elif Q>2*q:
        breaks.add(Q-q)
        for z in range(q+p-1,Q-q,q):breaks.update((z,z+1))
    cuts=sorted(h for h in breaks if l<=h<=r+1)
    points=set()
    for u,v in zip(cuts,cuts[1:]):
        a,b=u,v-1
        points.update((a,b))
        while a<b:
            m=(a+b)//2
            if A(m+1)*m*m>A(m)*(m+1)**2:a=m+1
            else:b=m
        points.add(a)
        if a+1<v:points.add(a+1)
    out=Best()
    for i in sorted(points):out.add(i,A(i))
    return out.hi,out.lo,len(cuts)-1

def check_large(cv):
    T=total=blocks_checked=0
    pp,p0,qq,q0=0,1,1,0
    for a,q in cv:
        pp,p0=p0,pp+a*p0
        qq,q0=q0,qq+a*q0
        assert q0==q and abs(p0*qq-pp*q0)==1
        def f(u,v):
            x=36*v+2*u
            return x**6-30*x**5*v-232*x**4*v**2-2*x**3*v**3-61*x**2*v**4-24*x*v**5-4*v**6
        assert f(p0,q0)*f(p0+pp,q0+qq)<0
    reports=json.loads((ROOT/'ranges.json').read_bytes())['reports']
    check=peaks=0
    audits=[Best() for r in reports]
    earlier=Best()
    stop=18702832007847
    for p,q,Q in blocks(cv):
        end=min(10**100,Q-1)
        windows={(q,end)}
        for row in reports:
            l,r=max(q,row['lower']),min(Q-1,row['upper'])
            if l<=r:windows.add((l,r))
        for ix,report in enumerate(reports):
            u,v=max(q,report['lower']),min(Q-1,report['upper'])
            if u<=v:
                hi,lo,_=many(p,q,Q,T,u,v)
                for h in sorted(set(hi+lo)):audits[ix].add(h,T+old.alternate(h,p,q,Q))
        if q<=stop and Q>1000:
            hi,_,_=many(p,q,Q,T,max(1000,q),min(stop,Q-1))
            for h in hi:earlier.add(h,T+old.alternate(h,p,q,Q))
        for l,r in sorted(windows):
            hi,lo,_,_=extrema(p,q,Q,T,l,r)
            H,L,c=many(p,q,Q,T,l,r)
            assert hi==H and lo==L,(p,q,Q,l,r,hi,lo,H,L)
            total+=c;check+=1
        if q>1 and Q>=3*q:
            peaks+=1
            # Rational envelope comparison on every observed long interval.
            hi=extrema(p,q,Q,T,q,Q-1)[0]
            x=Fraction(Q,q); b=Fraction(T,q*q); c=x+Fraction(1,2)-b
            ystar=2*c/x
            assert 1<=ystar<=2
            peak=Fraction(1,2)+x*x/(4*c)
            for h in hi:
                actual=Fraction(T+old.alternate(h,p,q,Q),h*h)
                assert peak-x/(q*q)<=actual<=peak+(x+1)/q
                assert (Fraction(h,q)-ystar)**2<=Fraction(48,q)
        T+=old.alternate(Q-1,p,q,Q)
        blocks_checked+=1
    assert earlier.hi==[1125630] and earlier.Nmax==6348599859901
    for a,row in zip(audits,reports):
        assert a.hi==[x['H'] for x in row['maximum']] and a.lo==[x['H'] for x in row['minimum']]
        assert (a.Nmax,a.Nmin)==(row['maximum'][0]['A'],row['minimum'][0]['A'])
    assert peaks==81
    print('All-break search matches the six global extrema pairs and the entire pre-crossing maximum.')
    print('Certified blocks, distinct windows, pieces with all breaks:',blocks_checked,check,total)
    return dict(certified_blocks=blocks_checked,windows=check,segments=total,peak_bounds=peaks,global_queries=len(audits),prior_unique_maximum=earlier.hi)

def crossing(cv):
    h0=1125630; n=6348599859901
    R=10**20
    # Skip whole blocks, then bisect only the first block that beats the target.
    T=0
    for p,q,Q in blocks(cv):
        u,v=max(h0+1,q),min(Q-1,R)
        def exceeds(r):
            h=extrema(p,q,Q,T,u,r)[0][0]
            return (T+old.block_prefix(h,p,q,Q))*h0**2>n*h*h
        if u<=v and exceeds(v):
            l,r=u-1,v
            while r-l>1:
                m=(l+r)//2
                if exceeds(m):r=m
                else:l=m
            assert (l<u or not exceeds(l)) and exceeds(r)
            break
        T+=subtotal(p,q,Q)
    else: raise AssertionError('No crossing in range')
    T=0
    for p,q,Q in blocks(cv):
        if q<=r<Q:
            mx=run(cv,1000,r-1)['maximum']
            assert len(mx)==1 and mx[0]['H']==h0
            data=[]
            for h in (r-1,r):
                A=T+old.alternate(h,p,q,Q)
                data.append(dict(H=h,A=A,cross=A*h0**2-n*h*h))
            assert data[0]['cross']<0<data[1]['cross']
            # Verify the complete truncated final block through r-1 by a
            # search split at ALL congruence exceptions, including its boundaries.
            earlier=many(p,q,Q,T,q,r-1)[0]
            assert all((T+old.alternate(h,p,q,Q))*h0**2<n*h**2 for h in earlier)
            print('First strict record after 1125630:',r,'in block:',p,q,Q)
            return dict(previous_H=h0,previous_A=n,first_strict_record=r,block=[p,q,Q],witnesses=data)
        T+=subtotal(p,q,Q)
    raise AssertionError

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    limit_pc()
    cv=bracket()[-1]
    data=dict(large=check_large(cv),crossing=crossing(cv),generic=small(),direct_total=actual(cv),
              mismatches=0,independent_verification=False)
    save('checks.json',json.dumps(data,indent=2)+'\n')

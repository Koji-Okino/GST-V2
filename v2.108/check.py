"""Alternate sums and bisection, exhaustive interval decisions, and all-window counts."""
from rectangles import ROOT,prev,F,rect,audit,limit_pc
from support import alternate,inherited
import json,sys,math
def first(a,b,f):
    if a>b or not f(b):return None
    while a<b:
        c=(a+b)//2
        if f(c):b=c
        else:a=c+1
    return a
def other(p,q,Q,T,H):
    t=q+p-1;n=t-1
    if q==1 or Q<2*q or n<=q or H<=t:return None
    def B(h):return F(T+alternate(h,p,q,Q),h*h)
    M=B(n);V=B(t)
    assert M>1
    if B(n-1)>=M or B(n-1)<=V:return None
    peak=first(t,H,lambda i:i==H or B(i)>=B(i+1))
    if B(peak)<=M or B(H)>=V:return None
    l=first(q,n-1,lambda i:B(i)>V)
    r=first(peak,H,lambda i:B(i)<V)
    u=first(t,peak,lambda i:B(i)>M)
    assert B(q-1)<=V and l is not None and r is not None and u is not None
    m=n-l
    assert m<=u-t-1
    # m < (2-sqrt(2))*sqrt(q-2), using the smaller root in m^2.
    assert m*m<6*(q-2) and (6*(q-2)-m*m)**2>32*(q-2)**2
    return dict(p=p,q=q,Q=Q,T=T,a=(Q-p)//q,L_min=l,L_max=n-1,R_min=r,R_max=H,
                starts=m,ends=H-r+1,windows=m*(H-r+1),first_peak=n,junction=t,
                second_high_from=u,second_high_to=peak,valley_at=t)

def brute(p,q,Q,T):
    a=T;z={q-1:F(a,(q-1)**2)}
    for h in range(q,Q):
        a+=inherited(h,p,q,Q);z[h]=F(a,h*h)
    box=rect(p,q,Q,T,Q-1,q-1)
    count=hits=0
    for l in range(q-1,Q-1):
        top=bottom=z[l];up=down=last=0
        for r in range(l+1,Q):
            x=z[r];s=0
            if x>top:top=x;s=1;up+=last!=1
            elif x<bottom:bottom=x;s=-1;down+=last!=-1
            last=s;count+=1
            expect=bool(box and box['L_min']<=l<=box['L_max'] and r>=box['R_min'])
            assert (up==down==2)==expect,(p,q,Q,T,l,r,box)
            hits+=expect
    return count,hits

def full(N,cv):
    # Literal record tests, including L and R in different denominator blocks.
    z=[0];labels=[0];A=0
    for p,q,Q in prev.blocks(cv):
        if q>N:break
        for h in range(q,min(Q,N+1)):
            A+=inherited(h,p,q,Q);z.append(A);labels.append(q)
    obj,rows=audit(N,cv)
    bounds={l:x['R_min'] for x in rows for l in range(x['L_min'],x['L_max']+1)}
    hits=0
    for l in range(1,N):
        high=low=z[l];hd=ld=l*l;ok=False;up=down=last=0
        for h in range(l+1,N+1):
            if labels[h]!=labels[h-1]:up=down=last=0
            s=0;y=h*h
            if z[h]*hd>high*y:high=z[h];hd=y;s=1;up+=last!=1
            elif z[h]*ld<low*y:low=z[h];ld=y;s=-1;down+=last!=-1
            last=s
            if up==down==2:
                assert labels[h]==labels[l]
                ok=True
            assert ok==(l in bounds and h>=bounds[l])
            hits+=ok
    return dict(N=N,pairs=N*(N-1)//2,qualifying=hits)
def main():
    if not __debug__:raise RuntimeError('Enable assertions')
    limit_pc();cv=prev.bracket()[-1]
    total=hits=cases=0
    for q in range(5,24):
        for p in range(1,q):
            if math.gcd(p,q)>1:continue
            for a in range(1,7):
                Q=a*q+p
                for T in sorted({(q-p)*q+(p-1)*(p+2)//2,(3*q-2)*(q-1)//2, (q-1)**2+q*q//4}):
                    cnt,good=brute(p,q,Q,T);total+=cnt;hits+=good;cases+=1
    print('Generic',cases,total,hits,flush=True)
    summaries=[]
    for N in (2710,10154449,10**12,10**20,10**30,10**50,10**100):
        obj,rows=audit(N,cv);T=0;second=[]
        assert obj['preceding_start_blocks']==[]
        for p,q,Q in prev.blocks(cv):
            if q>N:break
            h=min(Q-1,N)
            item=other(p,q,Q,T,h)
            if item:second.append(item)
            T+=alternate(Q-1,p,q,Q)
        assert rows==second
        count=sum(z['starts']*(N-z['R_min']+1) for z in rows)
        weight=sum(z['starts']*(z['R_min']-1) for z in rows)
        assert count==N*obj['starts']-weight and obj['starts']**2<4*N
        stats=dict(N=N,boxes=len(rows),start_count=obj['starts'],inside=obj['windows'],all_windows=count)
        print(stats,flush=True);summaries.append(stats)
    firsts=full(3000,cv)
    print('Direct',firsts,flush=True)
    result=dict(generic_cases=cases,generic_pairs=total,generic_hits=hits,direct=firsts,limits=summaries,mismatches=0)
    out=ROOT/'data/checks.json';encoded=(json.dumps(result,indent=2)+'\n').encode('ascii')
    if sys.argv[1:]==['--write']:out.write_bytes(encoded)
    else:assert out.read_bytes()==encoded
if __name__=='__main__':main()

"""GST v2.108. All windows within one denominator block attaining both two-run bounds."""
from pathlib import Path
import json,sys
ROOT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'baseline107/scripts'))
from records import prev,block_prefix,F,first_positive,block,limit_pc

def rect(p,q,Q,T,end,lo=None):
    # lo=q for internal windows. The optional q-1 permits testing a preceding start.
    lo=q if lo is None else lo
    if q==1 or Q<2*q:return None
    t=q+p-1
    if end<=t or t-1<=lo:return None
    def A(h):return T+block_prefix(h,p,q,Q)
    def B(h):return F(A(h),h*h)
    v=2*Q-3
    w=2*A(lo)-lo**2-v*lo
    k=(-2*w)//v
    c=max(lo,min(k,t-1)); d=max(lo,min(k+1,t-1))
    if B(d)>B(c):c=d
    if c<=lo:return None
    peak=B(c);valley=min(B(t-1),B(t))
    if B(c-1)<=valley:return None
    n,m=valley.numerator,valley.denominator
    l=first_positive(m-2*n,m*v,m*w,lo,c-1)
    assert l is not None
    # Feed the valley and first peak as incoming records. The unobserved valley
    # cannot be beaten before the second rise if that rise clears the peak.
    U,V,_,_=block(p,q,Q,T,t,end,peak,valley)
    if not U or not V:return None
    assert len(U)==len(V)==1 and V[0][0]>U[0][1] and V[0][1]==end
    r=V[0][0]
    return dict(L_min=l,L_max=c-1,R_min=r,R_max=end,starts=c-l,ends=end-r+1,windows=(c-l)*(end-r+1),
                first_peak=c,junction=t,second_high_from=U[0][0],second_high_to=U[0][1],valley_at=t if B(t)<B(t-1) else t-1)

def audit(N,cv):
    T=0;rows=[];total=0;blocks=0;earlier=[]
    for p,q,Q in prev.blocks(cv):
        if q>N:break
        H=min(N,Q-1);blocks+=1
        z=rect(p,q,Q,T,H)
        if z:
            total+=z['windows']
            rows.append(dict(p=p,q=q,Q=Q,T=T,a=(Q-p)//q,**z))
        a=rect(p,q,Q,T,H,q-1)
        if a and a['L_min']==q-1:earlier.append(q)
        T+=prev.subtotal(p,q,Q)
    return dict(N=N,blocks=blocks,qualifying=len(rows),starts=sum(z['starts'] for z in rows),windows=total,
                max_starts=max((r['starts'] for r in rows),default=0),preceding_start_blocks=earlier),rows

def main():
    if not __debug__:raise RuntimeError('Enable assertions')
    limit_pc();cv=prev.bracket()[-1]
    summaries=[]
    for N in (2710,10154449,10**12,10**20,10**30,10**50,10**100):
        obj,rows=audit(N,cv);summaries.append(obj);print(obj)
    for r in rows[:6]:print(r)
    names=list(rows[0])
    out='\t'.join(names)+'\n'+''.join('\t'.join(str(r[k]) for k in names)+'\n' for r in rows)
    for name,value in [('rectangles.tsv',out),('summary.json',json.dumps(summaries,indent=2)+'\n')]:
        f=ROOT/'data'/name
        if sys.argv[1:]==['--write']:f.write_bytes(value.encode('ascii'))
        else:assert f.read_bytes()==value.encode('ascii')
if __name__=='__main__':main()

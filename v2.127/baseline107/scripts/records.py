"""Strict record runs of A(H)/H^2. The first observation sets both initial levels."""
import sys,csv,json
from math import isqrt
from fractions import Fraction as F
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'baseline106/scripts'))
import extrema as prev
from support import block_prefix
from pc_limit import limit_pc
def first_positive(a,b,c,l,r):
    # The sign test is false then true (either part may be empty).
    def ok(n): return (a*n+b)*n+c>0
    if l>r or not ok(r):return None
    if ok(l):return l
    if a:
        disc=b*b-4*a*c
        assert disc>=0
        s=isqrt(disc)
        seeds=[(-b+s)//(2*a),(-b-s)//(2*a)]
    else:
        assert b
        seeds=[(-c)//b]
    for base in seeds:
        for h in (base,base+1,base+2):
            if l<h<=r and ok(h) and not ok(h-1):return h
    raise ArithmeticError('Missing root')
def append_run(out,l,r):
    if l is None or l>r:return
    if out and out[-1][1]+1==l:out[-1][1]=r
    else:out.append([l,r])
def block(p,q,Q,T,left,right,top,bottom):
    # level inputs are Fractions. left is the first index to test.
    assert q<=left<=right<Q
    up=[];down=[]
    def A(h):return T+block_prefix(h,p,q,Q)
    def B(h):return F(A(h),h*h)
    def point(h):
        nonlocal top,bottom
        value=B(h)
        if value>top:
            append_run(up,h,h);top=value
        if value<bottom:
            append_run(down,h,h);bottom=value
    def part(l,r,s,d):
        nonlocal top,bottom
        l=max(l,left);r=min(r,right)
        if r<l:return
        point(l)
        if l==r:return
        v=s+2*d
        w=2*A(l)-s*l*l-v*l
        z=(-2*w)//v
        u=min(r,max(l,z));k=min(r,max(l,z+1))
        x,y=B(u),B(k)
        first=u if x>=y else k
        last=k if y>=x else u
        if first>l and max(x,y)>top:
            n,m=top.numerator,top.denominator
            start=first_positive(m*s-2*n,m*v,m*w,l+1,first)
            assert start is not None
            append_run(up,start,first);top=max(x,y)
        if last<r and B(r)<bottom:
            n,m=bottom.numerator,bottom.denominator
            start=first_positive(2*n-m*s,-m*v,-m*w,last+1,r)
            assert start is not None
            append_run(down,start,r);bottom=B(r)
    if q==1:
        for h in range(left,right+1):point(h)
    elif Q<2*q:
        part(q,Q-2,0,Q+q-2)
        if right==Q-1:point(right)
    else:
        t=q+p-1
        part(q,t-1,1,Q-2)
        if Q<3*q:part(t,2*q-1,0,2*Q-q-2)
        else:part(t,2*q-1,1,Q-1)
        # A single quadratic in the cell number locates the first successful
        # complete right endpoint. Only one cell then needs a point search.
        l=max(2*q,left);r=min(right,Q-q-1)
        if l<=r:
            point(l)
            if B(r)<bottom:
                n,m=bottom.numerator,bottom.denominator
                u=2*n-m;v=-m*(2*Q-1)
                w=-m*(2*T+(1-q)*(2*Q+q-2)-2*(p-1))
                rho=2*m*(q-1)
                c=q+p-2
                i=(l+1-p)//q;j=(r-c)//q
                k=first_positive(u*q*q,(2*u*c+v)*q+rho,(u*c+v)*c+w,i,j)
                if k is None:k=j+1
                a=max(l,k*q+p-1);b=min(r,k*q+c)
                assert a<=b and ((u*b+v)*b+w+rho*k)>0
                start=first_positive(u,v,w+rho*k,a,b)
                assert start is not None
                append_run(down,start,r);bottom=B(r)
        part(max(Q-q,2*q),Q-2,0,2*Q-q-2)
        if right==Q-1:point(right)
    assert len(up)<=2 and len(down)<=2,(p,q,Q,left,right,up,down)
    return up,down,top,bottom

def scan(L,R,cv):
    assert 1<=L<=R<=10**100
    T=0;high=[];low=[];rows=[]
    for p,q,Q in prev.blocks(cv):
        if q>R:break
        if q<=L<Q:top=bottom=F(T+block_prefix(L,p,q,Q),L*L)
        l=max(q,L+1);r=min(Q-1,R)
        if l<=r:
            u,d,top,bottom=block(p,q,Q,T,l,r,top,bottom)
            for name,runs,allruns in [('high',u,high),('low',d,low)]:
                for a,b in runs:
                    append_run(allruns,a,b)
                    rows.append([q,Q,name,a,b,b-a+1])
        T+=prev.subtotal(p,q,Q)
    def report(runs):
        return dict(count=sum(b-a+1 for a,b in runs),run_count=len(runs),runs=runs)
    return dict(L=L,R=R,high=report(high),low=report(low)),rows
def main():
    limit_pc()
    cv=prev.bracket()[-1]
    if len(sys.argv)==3:
        print(json.dumps(scan(*map(int,sys.argv[1:]),cv)[0],indent=2));return
    data=[]
    for u in (10154449,10**12,10**20,10**30,10**50,10**100):
        obj,rows=scan(1000,u,cv);data.append(obj)
        print(u,*(obj[k][a] for k in ['high','low'] for a in ['run_count','count']))
    table='q\tQ\tdirection\tfirst\tlast\tcount\n'+''.join('\t'.join(map(str,r))+'\n' for r in rows)
    for name,s in [('records.json',json.dumps(data,indent=2)+'\n'),('runs.tsv',table)]:
        path=ROOT/'data'/name
        if sys.argv[1:]==['--write']:path.write_bytes(s.encode('ascii'))
        else:assert path.read_bytes()==s.encode('ascii')
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions.')
    main()

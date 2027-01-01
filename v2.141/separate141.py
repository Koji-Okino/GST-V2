"""Eliminate possible coincidences of the two highest Newton coefficients."""
from catalog141 import *
from math import prod,comb
from itertools import combinations,product
def linear(q,x,y):
    a,b,c,d,e=q
    return a*(y+1)+2*b*x
def extra(q,x,y):
    a,b,c,d,e=q
    return (4*x+2*y-4)*2*b*x+4*c*y*(y+1)+8*d*x*(y+1)+16*e*x*(x-1)
def eq(q,r,s,x,y):
    u,v=x-s,y+s
    A,B=linear(q,x,y),linear(r,u,v)
    return (A*prod(range(y+2,y+s+2))-(1<<s)*prod(range(u+1,x+1))*B,
            extra(q,x,y)*B-(extra(r,u,v)+s*(4*x+2*y-3-s)*B)*A)
def diff(v):
    out=[]
    while v:
        out.append(v[0])
        v=[b-a for a,b in zip(v,v[1:])]
    while out and not out[-1]:out.pop()
    return out
def advance(v):
    return [a+b for a,b in zip(v,v[1:])]+v[-1:]
def roots(v):
    assert v
    k=0;out=[]
    while min(v)<=0<=max(v):
        if v[0]==0:out.append(k)
        k+=1
        assert k<100000
        v=advance(v)
    return out
def matdet(M):
    den=1;sgn=1;n=len(M)
    for i in range(n-1):
        if not M[i][i]:
            h=next((h for h in range(i+1,n) if M[h][i]),None)
            if h is None:return 0
            M[h],M[i]=M[i],M[h];sgn=-sgn
        p=M[i][i]
        for k in range(i+1,n):
            b=M[k][i]
            for h in range(i+1,n):
                M[k][h]=(p*M[k][h]-b*M[i][h])//den
        den=p
    return sgn*M[-1][-1]
@lru_cache(None)
def conv(n):
    rows=[[1]]
    for i in range(1,n+1):
        v=rows[-1]
        rows.append([a-(i-1)*b for a,b in zip([0]+v,v+[0])])
    return rows
def power(v):
    # Return len(v)-1 factorial times the coefficient vector in ordinary powers.
    n=len(v)-1;w=diff(v);a=[0]*(n+1);mul=1
    for i in range(n,-1,-1):
        if i<len(w):
            for k,t in enumerate(conv(n)[i]):a[k]+=w[i]*mul*t
        mul*=i
    return a
def res(u,v,m,n):
    if m==n==0:raise ValueError()
    return matdet([[0]*i+u[:m+1]+[0]*(n-1-i) for i in range(n)]+[[0]*i+v[:n+1]+[0]*(m-1-i) for i in range(m)])
def cross(q,r,s):
    D=s+1
    rows=[]
    for y in range(1,3*D+3):
        a,b=zip(*(eq(q,r,s,x,y) for x in range(max(D,3)+1)))
        rows.append((power(a[:D+1]),power(b[:4])))
    m,n=[max((i for row in rows for i,c in enumerate(row[k]) if c),default=-1) for k in range(2)]
    if min(m,n)<0:return None
    v=diff([res(a,b,m,n) for a,b in rows])
    assert len(v)<=3*D+1
    if not v:return None
    return [t+1 for t in roots(v)]

def common(vals):
    a,b=map(diff,zip(*vals))
    assert a or b
    return [t for t in roots(a or b) if all(sum(z*comb(t,i) for i,z in enumerate(v))==0 for v in (a,b))]
def report():
    out=[];same=[];stats=Counter()
    for h in range(3):
        for q,r in combinations(codes(h),2):
            stats['same_'+str(h)]+=1
            if h!=1:
                # On the axes take j >= 2.
                assert not common([eq(q,r,0,*( (k,0) if h==0 else (0,k))) for k in range(2,6)])
                continue
            if q[:2]==r[:2]:
                d=[a-b for a,b in zip(q[2:],r[2:])]
                if min(d)<0<max(d):
                    same.append([q,r,d]);continue
                assert d[0] or d[1]
            else:
                # 2(b-b')x = (a'-a)(y+1). Test the ray in primitive coordinates.
                from math import gcd
                A=r[0]-q[0];B=2*(q[1]-r[1])
                if A*B<=0:continue
                g=gcd(A,B);A=abs(A)//g;B=abs(B)//g
                t0=1 if B>=2 else 2
                stats['same_ray']+=1
                assert not common([eq(q,r,0,A*t,B*t-1) for t in range(t0,t0+4)])
    assert same==[[(1,0,1,2,0),(1,0,2,0,0),[-1,2,0]]]
    for s in range(1,12):
        cand=[]
        for q,r in product(codes(1),repeat=2):
            v=cross(q,r,s)
            assert v is not None
            for y in v:
                roots_x=roots(diff([eq(q,r,s,s+1+i,y)[0] for i in range(s+2)]))
                assert all(eq(q,r,s,s+1+i,y)[1]!=0 for i in roots_x)
                cand.append([q,r,y,[s+1+i for i in roots_x]])
            stats['interior_resultants']+=1
        for h,k in [(0,1),(1,2),(0,2)]:
            for q,r in product(codes(h),codes(k)):
                stats['edge_'+str(h)+str(k)]+=1
                if (h,k)==(0,2):
                    if s>=2:assert eq(q,r,s,s,0)!=(0,0)
                else:
                    assert not common([eq(q,r,s,s+i if not h else s,0 if not h else i) for i in range(1,max(3,s+1)+2)]),(s,h,k,q,r)
        out.append(dict(shift=s,possible_resultant_roots=cand))
        print('PASS shift',s,'positive resultant roots with multiplicity by pair',len(cand),flush=True)
    print('PASS all pairs',dict(stats),'exception',same)
    return dict(tests=stats,same_y_exception=same,cross=out)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    cap();assert sys.argv[1:] in ([],['--write'])
    put('separate141.json',report())

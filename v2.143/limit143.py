"""Exact polynomial certificates for the limiting comparisons."""
from budget import cap,ROOT
from math import comb
import sys,json
from collections import Counter
from fractions import Fraction as F
cat=json.loads((ROOT/'data/catalog141.json').read_bytes())['groups'][1]
def add(*terms):
    c=Counter()
    for t in terms:c.update(t)
    return {k:x for k,x in c.items() if x}
def mul(*terms):
    r={(0,0):1}
    for a in terms:
        if isinstance(a,int):r={k:x*a for k,x in r.items()};continue
        c=Counter()
        for (i,j),v in r.items():
            for (k,l),w in a.items():c[i+k,j+l]+=v*w
        r={k:x for k,x in c.items() if x}
    return r
def power(a,n):return mul(*([a]*n))
def array(r):
    a=max(i for i,j in r);b=max(j for i,j in r)
    return [tuple(r.get((i,j),0) for j in range(b+1)) for i in range(a+1)]
def signs(r):
    low,high=min(r),max(r)
    return 3 if low<0<high else 1 if low<0 else 2 if high>0 else 0
def bound(v):
    # DP for (initial multiplicity + sign variations). Mixed permits both signs or zero.
    states={0:0}
    for mask in v:
        choices=([0],[-1],[1],[-1,0,1])[mask]
        nxt={}
        for prev,total in states.items():
            for sign in choices:
                k=sign or prev
                score=total+int((not k) or (prev and sign and prev!=sign))
                nxt[k]=max(nxt.get(k,-1),score)
        states=nxt
    return 1000 if 0 in states else max(states.values())
def sides(r):
    # Projective substitution h -> h+1 and its reversal.
    x=list(r);y=list(r[::-1])
    for j in range(1,len(r)):
        for i in range(len(r)-1,j-1,-1):
            x[i-1]+=x[i];y[i-1]+=y[i]
    return tuple((c<<k) for k,c in enumerate(y))[::-1],tuple((c<<k) for k,c in enumerate(x))
def check(rows,depth=0):
    v=[signs(r) for r in rows]
    if bound(v)<=2 and any(s in (1,2) for s in v):return 1,depth
    if depth>=36 or 3 not in v:raise ValueError((depth,v))
    left,right=zip(*(sides(r) for r in rows))
    mid=[(sum(r)>0)+1 if sum(r) else 0 for r in rows]
    if not any(mid) or bound(mid)>2:raise ValueError(('mid',depth,mid))
    a,b=check(left,depth+1);c,d=check(right,depth+1)
    return a+c,max(b,d)

def setup(steps):
    h={(0,1):1};u={(1,0):1};one={(0,0):1}
    A=mul(3,h);B=add(mul(3,one),mul(8,h))
    for _ in range(steps):
        R=add(B,mul(2,A))
        A,B=mul(h,R),add(R,mul(h,add(mul(4,B),mul(2,A))))
    D=mul(B,add(one,u));X=mul(A,u)
    W=add(D,mul(-1,X));Z=add(mul(2,D),X);Y=add(mul(h,D),mul(-1,X))
    S=[add(*(mul(c,power(X,i),power(W,3-i),power(Z,i+k),power(Y,2-i-k)) for i,k,c in row['terms'])) for row in cat]
    return S,Z,Y
def deriv(p,k):
    return {(i-(k==0),j-(k==1)):c*(i if k==0 else j) for (i,j),c in p.items() if (i if k==0 else j)}
def elasticity(row,d):
    v={(1,0):1};z={(0,1):1};one={(0,0):1}
    W=add(one,mul(-1,v));U=add(mul(2,one),v);L=add(one,z)
    g=add(*(mul(c,power(v,i),power(W,3-i),power(z,i+k)) for i,k,c in row['terms']))
    p=add(mul(d,L,W,g),mul(-1,W,U,deriv(g,0)),mul(-1,W,z,L,deriv(g,1)),mul(-3,U,g))
    a=max(i for i,j in p);b=max(j for i,j in p)
    c=add(*(mul(w*3**i*8**(a-i)*2**j,power(v,i),power(z,j),power(add(one,v),a-i),power(L,b-j)) for (i,j),w in p.items()))
    assert min(c.values())>0
    # original z degree at most two, t <= 3/5
    assert sum(w*F(3,5)**i*2**(i+k) for i,k,w in row['terms']) < 2**8
    return len(c)
def examples():
    ret=[]
    for a in (F(334,1000),F(337,1000)):
        vals=[]
        for v in (F(0),F(2,25),F(1,4)):
            t=v/(1-v);z=(2+v)/(1/a-1-v)
            rho=(v+3*v/(1+2*v))/(1-a+a*3*v/(1+2*v))
            f=(z*z-1)*(1+2*z*t)-3*t
            assert 0<=rho<1 and z>1 and (f<0 if v==F(2,25) else f>0)
            vals.append([str(v),str(rho),str(f)])
        ret.append([str(a),vals])
    return ret
def test():
    S,Z,Y=setup(0);T,M,N=setup(2)
    lim=[1,1,4,4,11,15,4,4,7,8,11,11,1,1,4,4,11,6]
    bounds=[[r['code'],d,elasticity(r,d)] for r,d in zip(cat,lim,strict=True)]
    exceptions={(4,1),(5,3),(10,0),(16,12)}
    records=[]
    for d in range(15):
        a=[mul(s,power(Y,d)) for s in S];b=[mul(s,power(Z,d)) for s in S]
        leaves=depth=pairs=0
        for i,f in enumerate(a):
            if d>=max(8,lim[i]):continue
            for k,g in enumerate(b):
                if not d and i>=k:continue
                if d==5 and (i,k) in exceptions:
                    p=add(mul(T[k],power(M,d)),mul(-1,T[i],power(N,d)))
                else:p=add(g,mul(-1,f))
                l,q=check(array(p));leaves+=l;depth=max(depth,q);pairs+=1
        print(d,pairs,leaves,depth,flush=True)
        records.append([d,pairs,leaves,depth])
    return dict(bounds=bounds,refined=sorted(exceptions),trees=records,witnesses=examples())
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    cap();assert sys.argv[1:] in ([],['--write'])
    v=test();dest=ROOT/'data/limit143.json'
    raw=(json.dumps(v,indent=2)+'\n').encode('ascii')
    if sys.argv[1:]:dest.write_bytes(raw)
    else:assert raw==dest.read_bytes()

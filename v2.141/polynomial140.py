"""Exact binomial-basis counts on every family of degree j < m."""
from budget import cap,ROOT
from query138 import db,ORDERS,CORE,profile
from solve138 import put
from peaks139 import exponent
from math import comb
from collections import Counter,defaultdict
from functools import lru_cache
import json,sys,argparse
T={(a['r'],a['t'],a['p_positive'],a['l_positive']):a for a in json.loads((ROOT/'data/templates140.json').read_bytes())}
bases=db()[0];rows={(r,t):x for (r,x),t in bases.items()}
KI=[ORDERS.index(o) for o in CORE]
def get(r,t,p,l):return T[r,t,int(p>0),int(l>0)]
def allocation(r,t,p,l,m):
    x=list(rows[r,t]);w=x[KI[2]]+2*m-p-l
    for i,a,b in zip(KI,(9,0,2,0,7,9,6),(0,p,-p-w,w,w-p,p,-w)):x[i]+=m*a+b
    return tuple(x)
def coordinates(x,r,m=0):
    p,l,w=[x[i] for i in KI[1:4]];v=list(x)
    for i,a,b in zip(KI,(9,0,2,0,7,9,6),(0,p,-p-w,w,w-p,p,-w)):v[i]-=m*a+b
    return (r,bases[r,tuple(v)],p,l)
@lru_cache(None)
def prefix(r,t,p,l):
    # Entries are (endpoint ACBD, endpoint ACDB, maximum relative height).
    if r==0:return {(p,l,0):1}
    a=get(r,t,p,l);assert 1<=r<33 and a['moves']
    x=allocation(r,t,p,l,0);ans=Counter()
    for move in a['moves']:
        s=1 if move[0]=='+' else -1
        v=list(x);v[ORDERS.index(move[1:])]+=s
        rr,tt,pp,ll=coordinates(v,r+s)
        assert 0<=rr<33 and pp>=0 and ll>=0
        assert rr+(get(rr,tt,pp,ll)['excess'] if rr else 0)==r+a['excess']-1
        for (i,j,z),n in prefix(rr,tt,pp,ll).items():ans[i,j,max(r,z)]+=n
    return ans
def terms(r,t,p,l):
    if r==33:return [(1,p,l,0,1)]
    result=[]
    for (a,b,z),c in sorted(prefix(r,t,p,l).items()):
        assert c%(1<<exponent(z))==0
        result.append((0,a,b,z-r,c>>exponent(r)))
    return result
def R(m,p,l):
    if p>m:return 0
    return (1<<p)*comb(m,p)*sum(comb(m,i)*comb(m-p,l-i)*3**(l-i) for i in range(max(0,l-m+p),min(l,m)+1))
@lru_cache(None)
def coeff(shift,p,l):
    v=[R(m+shift,p,l) for m in range(p+l+1)];out=[]
    while v:
        out.append(v[0]);v=[b-a for a,b in zip(v,v[1:])]
    assert min(out)>=0 and out[-1]==comb(p+l,p)*2**p*4**l
    return tuple(out)
def polynomial(r,t,p,l):
    a=get(r,t,p,l);j=p+l+a['h']
    by=defaultdict(lambda:[0]*(j+1));z=terms(r,t,p,l)
    for s,u,v,h,w in z:
        for k,c in enumerate(coeff(s,u,v)):by[h][k]+=c*w
    total=[sum(q) for q in zip(*by.values())]
    assert total[-1]>0 and max(u+v for s,u,v,h,w in z)==j
    return dict(r=r,type=t,p=p,ell=l,degree=j,from_block=j+1,extra_moves=a['excess'],newton=total,by_exact_spares=dict(sorted(by.items())),terms=z)
def at(v,m):return sum(c*comb(m,i) for i,c in enumerate(v))
def templates(j,only_candidates=False):
    for (r,t,ip,il),a in T.items():
        s=j-a['h']
        for p in range(max(0,j-3) if only_candidates else 0,s+1):
            l=s-p
            if (int(p>0),int(l>0))==(ip,il):yield r,t,p,l
def query(r,t,p,l,m):
    if not (1<=r<=33 and min(p,l,m)>=0 and (r,t,int(p>0),int(l>0)) in T):raise ValueError('Unknown template')
    j=p+l+get(r,t,p,l)['h']
    if j>=m:raise ValueError('Need m >= degree + 1 for this family')
    z=terms(r,t,p,l);ans=Counter()
    for s,u,v,h,c in z:ans[h]+=c*R(m+s,u,v)
    x=allocation(r,t,p,l,m);a=profile(x)
    assert min(x)>=0 and a['shortest_steps']==sum(x)+get(r,t,p,l)['excess']
    out=dict(block=m,r=r,type=t,p=p,ell=l,degree=j,N=sum(x),distance=a['shortest_steps'],start={o:b for o,b in zip(ORDERS,x) if b},B_exponent=exponent(sum(x)),quotient=sum(ans.values()),by_exact_spares_divided_by_B=dict(sorted(ans.items())),terms=z)
    if j<=64:out['newton']=polynomial(r,t,p,l)['newton']
    return out
def main():
    cap()
    layers=[];floor=[];lines=[];small=[];examples={}
    for j in range(44):
        cnt=Counter();eq=[]
        for r,t,p,l in templates(j,j>10):
            tr=terms(r,t,p,l)
            if tr==[(0,j,0,0,1)] or (len(tr)==1 and tr[0][0:3]==(0,j,0) and tr[0][-1]==1):eq.append([r,t,p,l])
            if j<=10:
                v=polynomial(r,t,p,l);key=tuple(v['newton']);cnt[key]+=1
                if j<=2:small.append(v)
                if j==1:examples.setdefault(key,v)
        if j:
            assert len(eq)==227,(j,len(eq))
            floor.append(eq)
        if j<=10:
            assert sum(cnt.values())==(300 if j==0 else 307*j+286)
            assert cnt[(0,)*j+(1<<j,)]==(260 if j==0 else 227)
            if j==0:assert dict(cnt)=={(1,):260,(2,):37,(3,):1,(4,):2}
            if j==1:lines=[[a,b,v] for (a,b),v in sorted(cnt.items(),key=lambda q:q[0][::-1])]
            layers.append(dict(j=j,starts=sum(cnt.values()),polynomials=len(cnt),minimum_multiplicity=cnt[(0,)*j+(1<<j,)]))
    assert all(sorted((r,t,p-j,l) for r,t,p,l in a)==sorted((r,t,p-43,l) for r,t,p,l in floor[-1]) for j,a in enumerate(floor[1:],2))
    huge=query(3,0,5,0,10**9)
    assert huge['quotient']==32*comb(10**9,5)
    put('polynomials140.json',dict(layers=layers,linear=lines,first_examples=list(examples.values()),billion=huge))
    put('families140.json',small)
    put('sharp140.json',dict(degree1=floor[0],from_degree2_offsets=[[r,t,p-43,l] for r,t,p,l in floor[-1]],verified_through=43))
    print('PASS levels 0..10',layers)
    print('PASS equality lists 1..43, linear formulas',lines)
    print('PASS billion-block query',huge)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    if sys.argv[1:] in ([],['--write']):main()
    else:
        cap();ap=argparse.ArgumentParser(description=__doc__)
        for name in ['r','type','p','ell','m']:ap.add_argument(name,type=int)
        a=ap.parse_args()
        if hasattr(sys,'set_int_max_str_digits'):sys.set_int_max_str_digits(0)
        print(json.dumps(query(a.r,a.type,a.p,a.ell,a.m),indent=2))

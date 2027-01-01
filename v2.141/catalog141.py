"""Normalized first-stop expansions and multiplicities. No third-party modules."""
import sys,json
from collections import Counter,defaultdict
from functools import lru_cache
from budget import cap,ROOT
from solve138 import put
from polynomial140 import templates,terms,get
@lru_cache(None)
def form(r,t,p,l):
    j=p+l+get(r,t,p,l)['h']
    d=Counter()
    for s,a,b,c,n in terms(r,t,p,l):
        for i,k,z in ([(0,0,1),(1,0,2),(0,1,4),(1,1,2),(0,2,3)] if s else [(0,0,1)]):
            if a>=i and b>=k:d[a-i,b-k,c]+=n*z
    y=min(b for a,b,c in d if a+b==j)
    return y,tuple(sorted((j-u-v,v-y,c,n) for (u,v,c),n in d.items()))
def total(z):
    d=Counter()
    for i,k,c,n in z:d[i,k]+=n
    return tuple((i,k,n) for (i,k),n in sorted(d.items()))
def clip(z,x,y):
    return tuple(q for q in z if x>=q[0]+q[1] and y>=-q[1])
def code(z):
    return tuple(sum(n for i,k,n in z if (i,k)==pair) for pair in [(0,0),(0,1),(1,-1),(1,0),(1,1)])
def sample(x,y):
    return Counter(z for a in templates(x+y) for b,z in [form(*a)] if b==y)
@lru_cache(None)
def classes():
    a=[]
    for x,y in [(5,0),(5,5),(0,5)]:
        d=defaultdict(dict)
        for z,n in sample(x,y).items():d[total(z)][z]=n
        a.append(dict(sorted(d.items())))
    return a
def codes(i):return sorted(code(z) for z in classes()[i])

def counts(m,by_peak=False):
    assert m>=0
    return (8 if by_peak else 4) if m==0 else (33 if by_peak else 21) if m==1 else (25*m+12 if by_peak else 18*m+7)
def address(r,t,p,l):
    assert min(p,l)>=0
    a,b=min(p,3),min(l,3)
    y,z=form(r,t,a,b)
    return y+l-b,z
def build():
    from polynomial140 import T,allocation,coordinates,ORDERS,polynomial,exponent
    records=[];moves=0;tails=0
    for (r,t,ip,il),row in sorted(T.items()):
        for p in (range(1,5) if ip else [0]):
            for l in (range(1,5) if il else [0]):
                j=p+l+row['h']
                y,z=form(r,t,p,l)
                assert (y,z)==address(r,t,p,l)
                x=j-y
                assert min(x,y)>=0 and abs(x-p)<=1 and abs(y-l)<=1
                assert all(i<=3 and -3<=k<=1 and 0<=i+k<=2 and (c in (0,1) or (c==2 and j==0)) and n>0 for i,k,c,n in z)
                if max(p,l)<4:records.append([r,t,p,l,x-p,y-l,z])
                if r==33:
                    assert row['moves']==[] and row['excess']==0 and j==p+l
                    tails+=1;continue
                assert row['moves']
                for move in row['moves']:
                    s=1 if move.startswith('+') else -1
                    idx=ORDERS.index(move[1:])
                    xx=list(allocation(r,t,p,l,0));xx[idx]+=s
                    rr,tt,pp,ll=coordinates(xx,r+s)
                    assert 0<=rr<33 and pp==p+s*int(idx==2) and ll==l+s*int(idx==3)
                    if rr:
                        child=get(rr,tt,pp,ll)
                        assert rr+child['excess']==r+row['excess']-1 and pp+ll+child['h']<=j
                    else:assert r+row['excess']==1
                    moves+=1
    print('PASS clipped rows, checked addresses, moves, upper starts',len(records),form.cache_info().currsize,moves,tails)
    # All coordinates beyond four give the same relative address multiset.
    groups=[];test=0
    for h,d in enumerate(classes()):
        group=[]
        for z,split in d.items():
            for w,v in combinations_local(split):
                a=Counter({(i,k):n for i,k,c,n in w if c})
                b=Counter({(i,k):n for i,k,c,n in v if c})
                if b<=a:a,b=b,a
                assert a<=b and any(i<=1 and k>=(0 if h==0 else -1) and i+k<=(0 if h==2 else 1) for i,k in b-a)
            group.append(dict(code=''.join(map(str,code(z))),terms=z,multiplicity=sum(split.values()),profiles=[[n,w] for w,n in sorted(split.items())]))
        assert len(group)==len(set(codes(h)))==[15,18,10][h]
        assert sum(len(v) for v in d.values())==[23,25,14][h]
        assert sum(sum(v.values()) for v in d.values())==[314,307,279][h]
        groups.append(group)
    for x in range(5):
        for y in range(5):
            if x+y<1:continue
            h=0 if y==0 else 2 if x==0 else 1
            pred=Counter()
            for z,d in classes()[h].items():
                for w,n in d.items():pred[clip(w,x,y)]+=n
            actual=sample(x,y)
            assert pred==actual and len(actual)==[23,25,14][h]
            assert len(set(total(w) for w in actual))==[15,18,10][h]
            test+=1
    print('PASS',test,'catalogue cells; totals 15,18,10; profiles 23,25,14')
    small=[]
    for j in (0,1):
        d=defaultdict(Counter)
        for a in templates(j):
            f=polynomial(*a)
            d[tuple(f['newton'])][tuple((k,tuple(v)) for k,v in sorted(f['by_exact_spares'].items()))]+=1
        assert len(d)==counts(j) and sum(map(len,d.values()))==counts(j,True)
        small.append([dict(newton=t,profiles=[[n,z] for z,n in sorted(c.items())]) for t,c in sorted(d.items())])
    put('addresses141.json',dict(columns=['r','type','min_p_3','min_ell_3','x_minus_p','y_minus_ell','terms'],rows=records))
    put('catalog141.json',dict(classes=['y=0','xy>0','x=0'],total_term=['i','k','weight'],profile_term=['i','k','spares','weight'],groups=groups,small_degrees=small))
def combinations_local(s):
    from itertools import combinations
    return combinations(s,2)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    cap();assert sys.argv[1:] in ([],['--write'])
    build()

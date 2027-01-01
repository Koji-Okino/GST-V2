"""All optimal integer ticket laws on the 24 permutations, GST v2.133."""
from collections import Counter
from functools import lru_cache
from itertools import combinations_with_replacement, permutations, product
from math import comb
from pathlib import Path
import argparse,json
from budget import cap

ROOT=Path(__file__).resolve().parent
ORDERS=[''.join(o) for o in permutations('ABCD')]
LABELS=['C','A','AC','AB','AD or BC','ABC','ACD']
def signature(o):
    pair=''.join(sorted(o[:2]))
    triple=''.join(sorted(o[:3]))
    return tuple(map(int,(o[0]=='C',o[0]=='A',pair=='AC',pair=='AB',pair in ('AD','BC'),triple=='ABC',triple=='ACD')))
HITS={o:signature(o) for o in ORDERS}
CORE=[o for o in ORDERS if sum(HITS[o])==3]
OTHER=[o for o in ORDERS if o not in CORE]
assert CORE==['ABCD','ACBD','ACDB','ADCB','CABD','CADB','CBAD']
def numerators(n):
    a=2*n//3
    b=6*n//11
    while b+(b+1)//2+(b+2)//3>n:b-=1
    return a,b
def requirements(n):
    a,b=numerators(n)
    return a,(a+1)//2,b,(b+1)//2,(b+2)//3,a,(a+1)//2
def slack(n):
    t=requirements(n)
    return n-sum(t[:2]),n-sum(t[2:5])
def parts(n,k):
    if k==1:
        yield (n,)
        return
    for i in range(n+1):
        for rest in parts(n-i,k-1):yield (i,)+rest
@lru_cache(None)
def templates(v,w):
    out=[]
    for size in range(2*v+w+1):
        for outside in combinations_with_replacement(OTHER,size):
            hits=[sum(HITS[o][i] for o in outside) for i in range(7)]
            loss=[size-sum(hits[i:j]) for i,j in [(0,2),(2,5),(5,7)]]
            left=[x-y for x,y in zip((v,w,v),loss)]
            if min(left)<0:continue
            for u1,u2,u3 in product(*(parts(s,k) for s,k in zip(left,(2,3,2)))):
                shift=tuple(x-y for x,y in zip(u1+u2+u3,hits))
                out.append((outside,shift))
    return out
def families(n):
    target=requirements(n)
    for outside,shift in templates(*slack(n)):
        c,s,z,y,d,r,t=[i+j for i,j in zip(target,shift)]
        assert c+s==z+y+d==r+t==n-len(outside)
        S=s-y
        yield outside,y,S,z-t-S,t-S,d-S
def laws(n):
    for outside,y,S,L,M,R in families(n):
        for p,l,w in parts(S,3):
            x=(y,p,l,w,L+2*w+l,M+p,R+p+l)
            if min(x)<0:continue
            counts=Counter(outside)
            counts.update({o:m for o,m in zip(CORE,x) if m})
            yield dict(sorted(counts.items()))
def poly_histogram(n):
    # Evaluate the polynomial continuation, even when n precedes its proved range.
    out=[0]*11
    for outside,y,S,L,M,R in families(n):
        h=len(set(outside))
        assert h<=3
        out[5+h]+=3
        out[6+h]+=3*(S-1)
        out[7+h]+=(S-1)*(S-2)//2
    return out
def coefficients(r):
    # These are exactly quadratic by the proven +33 increments.
    a,b,c=(poly_histogram(r+33*i) for i in range(3))
    def triple(x,y,z):
        assert (z-2*y+x)%2==0
        q=(z-2*y+x)//2
        return [x,y-x-q,q]
    return [triple(*v) for v in zip(a,b,c)]
def evaluate(co,m):return co[0]+m*(co[1]+m*co[2])
def check_law(n,x):
    assert sum(x.values())==n and min(x.values())>0
    totals=[sum(m*HITS[o][i] for o,m in x.items()) for i in range(7)]
    assert all(i>=j for i,j in zip(totals,requirements(n)))
    a,b=numerators(n)
    assert (min(totals[0],2*totals[1]),min(totals[2],2*totals[3],3*totals[4]),min(totals[5],2*totals[6]))==(a,b,a)
def exact(n):
    h=[0]*11;best={};seen=set()
    for x in laws(n):
        check_law(n,x)
        key=tuple(x.items());assert key not in seen
        seen.add(key);h[len(x)]+=1
        if not best or len(x)<len(best):best=x
    assert best
    return h,best
UNIVERSAL=['ABCD','ACBD','CABD','CADB','CBAD']
def ticket_rule(n):
    if n<1:raise ValueError('N must be positive')
    a,b=numerators(n);q=(a+1)//2;d=(b+2)//3
    if n==7:q=3
    y=min(q,n-b-d)
    if n==4:return [1,0,0,2,1]
    return [y,q-y,n-d-2*q,q,d]
def summary(n):
    if n<1:raise ValueError('N must be positive')
    m,r=divmod(n-1,33);r+=1
    h=exact(n)[0] if n<47 else [evaluate(co,m) for co in coefficients(r)]
    a,b=numerators(n)
    v=ticket_rule(n)
    assert min(v)>=0 and sum(v)==n
    law={o:w for o,w in zip(UNIVERSAL,v) if w}
    check_law(n,law)
    assert len(law)==next(i for i,z in enumerate(h) if z)
    return dict(N=n,universal_allocation=dict(zip(UNIVERSAL,v)),numerators=[a,b,a,n],denominator=n,total=sum(h),support_counts={str(i):z for i,z in enumerate(h) if z},minimum_support=next(i for i,z in enumerate(h) if z))
def audit():
    b0=[numerators(i)[1] for i in range(11)]
    assert b0==[0,0,0,1,2,2,3,3,4,4,5]
    assert len([o for o in OTHER if HITS[o][0]+HITS[o][1] and HITS[o][5]+HITS[o][6]])==1
    residue=[]
    for r in range(1,34):
        v,w=slack(r);assert 0<=v<=1 and 0<=w<=2
        first=list(families(r));second=list(families(r+33))
        assert len(first)==len(second)
        for x,y in zip(first,second):
            assert x[0]==y[0] and [b-a for a,b in zip(x[1:],y[1:])]==[9,2,5,9,4]
        mins=[min(v) for v in zip(*(o[1:] for o in first))]
        start=r if r>=14 else r+33
        for _,y,S,L,M,R in families(start):
            assert min(y,L,M,R)>=0 and S>=-1
        for _,y,S,L,M,R in families(start+33):
            assert min(y,S,L,M,R)>0
        co=coefficients(r)
        residue.append(dict(r=r,slack=[v,w],templates=len(first),minimum_y_S_L_J_R0=mins,
            total_coefficients=[sum(z) for z in zip(*co)],support_coefficients=co))
    assert [x['r'] for x in residue if x['total_coefficients'][2]==682]==[13]
    four=[x for x in laws(8) if len(x)<=4]
    five=[x for x in laws(33) if len(x)<=5]
    assert len(four)==1 and len(five)==3 and set(four[0])==set(UNIVERSAL)-{'CABD'}
    assert [set(x) for x in five if set(four[0])<=set(x)]==[set(UNIVERSAL)]
    for n in range(25,58):
        a,b=numerators(n);assert n-b-(b+2)//3<(a+1)//2
        assert min(ticket_rule(n))>0
        assert [y-x for x,y in zip(ticket_rule(n),ticket_rule(n+33))]==[9,2,5,11,6]
    exceptions=[];bad_h=[];small=[];num=0
    for n in range(1,133):
        h,x=exact(n);num+=sum(h);p=poly_histogram(n)
        if sum(h)!=sum(p):exceptions.append(n)
        if h!=p:bad_h.append(n)
        assert (n<14 or sum(h)==sum(p)) and (n<47 or h==p)
        assert len(x)==5 or n<=24
        fixed={o:v for o,v in zip(UNIVERSAL,ticket_rule(n)) if v}
        check_law(n,fixed)
        assert len(x)==len(fixed)
        if n<=46:
            small.append(dict(N=n,total=sum(h),support_counts=h,minimum_support=len(x),one_minimum_law=x))
    assert exceptions==[1,2,4,5,7,13] and max(bad_h)==46
    assert [x['N'] for x in small if x['minimum_support']==4]==[6,8,9,10,12,13,16,18,24]
    assert small[12]['total']==922 and sum(poly_histogram(13))==936
    assert small[-1]['support_counts'][5]==73 and poly_histogram(46)[5]==72
    assert all(x['support_coefficients'][5][0]>0 for x in residue)
    assert num==72363 and [[len(templates(v,w)) for w in range(3)] for v in range(2)]==[[1,4,10],[28,127,341]]
    return dict(version='v2.133',doi='10.5281/zenodo.24938456',date='2026-12-09',
        source_zip_sha256='85a357c4fc03c1e63aa776ccf1c343a8e744c1c6916d65c0b7e1358568d65fb7',
        map=dict(A='00',B='01',C='10',D='11'),columns=LABELS,signature=HITS,core=CORE,b_mod_11=b0,
        universal_orders=UNIVERSAL,unique_four_at_eight=four[0],three_fives_at_33=five,
        base_rule_1_to_57=[ticket_rule(n) for n in range(1,58)],
        template_counts=[[len(templates(v,w)) for w in range(3)] for v in range(2)],
        convention='N=33m+r, r=1..33. Coefficients are constant, linear, quadratic in m. Support array index is the support size.',
        total_start=14,support_start=47,total_exceptions=exceptions,support_exceptions=bad_h,
        residues=residue,small=small,checked_through=132,laws_enumerated=num,
        examples=[summary(n) for n in [3,11,13,24,25,32,33,46,47,64,66,128,256,1024,2**32]])
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    cap();ap=argparse.ArgumentParser();ap.add_argument('--write',action='store_true');ap.add_argument('--tickets',type=int);args=ap.parse_args()
    if args.tickets is not None:
        print(json.dumps(summary(args.tickets),indent=2));raise SystemExit
    report=audit();raw=(json.dumps(report,indent=2)+'\n').encode('ascii')
    file=ROOT/'data/tickets133.json'
    if args.write:file.write_bytes(raw)
    else:assert file.read_bytes()==raw
    print('PASS 24 orders, 7 core orders, template counts',report['template_counts'])
    print('PASS exact enumeration for N=1..132, laws',report['laws_enumerated'])
    print('PASS universal catalogue, uniqueness at 8 and 33, +33 allocation rule from 25')
    print('PASS total and support thresholds, 33 residue certificates, minimum supports')

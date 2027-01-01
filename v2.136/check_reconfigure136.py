"""Second implementation: raw columns, independent bounds and certificate checking.

The recursive multiplicity search adapts check_growth134.py from the v2.134
distribution. It imports neither tickets133 nor either v2.136 construction module.
This is another author-side computation, not independent external verification.
"""
from budget import ROOT,cap
from itertools import permutations,combinations_with_replacement,product
from functools import lru_cache
from collections import Counter
from hashlib import sha256
import csv,json,sys

O=sorted(map(''.join,permutations('ABCD')))
def column(o):
    p=set(o[:2]);t=set(o[:3])
    return tuple(map(int,(o[0]=='C',o[0]=='A',p==set('AC'),p==set('AB'),
                         p in (set('AD'),set('BC')),t==set('ABC'),t==set('ACD'))))
C=[column(o) for o in O]
SEARCH=sorted(range(24),key=lambda i:(sum(C[i]),O[i]))
SC=[C[i] for i in SEARCH]
LAST=[max(i for i in range(24) if SC[i][j]) for j in range(7)]
CORE=[o for o,c in zip(O,C) if sum(c)==3]
OUT=[o for o in O if o not in CORE]
@lru_cache(None)
def bounds(n):
    a=max(min(i,2*(n-i)) for i in range(n+1))
    b=max(min(i,2*j,3*(n-i-j)) for i in range(n+1) for j in range(n-i+1))
    return a,(a+1)//2,b,(b+1)//2,(b+2)//3,a,(a+1)//2
def hit(x):return tuple(sum(v*c[j] for v,c in zip(x,C)) for j in range(7))
def valid(x,n):return sum(x)==n and min(x)>=0 and all(a>=b for a,b in zip(hit(x),bounds(n)))
def layer(n):
    def visit(i,left,deficit):
        if not left:
            if not any(deficit):yield (0,)*(24-i)
            return
        if i==24 or any(last<i and z for last,z in zip(LAST,deficit)):return
        top=left
        for lo,hi in [(0,2),(2,5),(5,7)]:
            total=sum(deficit[lo:hi])
            if total>left:return
            if not any(SC[i][lo:hi]):top=min(top,left-total)
        for a,b in zip(SC[i],deficit):
            if not a:top=min(top,left-b)
        start=max([0]+[z for z,last in zip(deficit,LAST) if last==i])
        for v in range(start,top+1):
            for s in visit(i+1,left-v,tuple(max(0,b-a*v) for a,b in zip(SC[i],deficit))):
                yield (v,)+s
    inverse=[SEARCH.index(i) for i in range(24)]
    return sorted(tuple(x[i] for i in inverse) for x in visit(0,n,bounds(n)))
def compositions(n,k):
    if k==1:yield (n,);return
    for i in range(n+1):
        for x in compositions(n-i,k-1):yield (i,)+x
def abstract_bases(n):
    req=bounds(n);v=n-sum(req[:2]);w=n-sum(req[2:5]);out=[]
    for size in range(2*v+w+1):
        for outside in combinations_with_replacement(OUT,size):
            hh=hit(tuple(outside.count(o) for o in O))
            left=[sl-(size-sum(hh[a:b])) for sl,(a,b) in zip((v,w,v),((0,2),(2,5),(5,7)))]
            if min(left)<0:continue
            for e1,e2,e3 in product(*(compositions(q,k) for q,k in zip(left,(2,3,2)))):
                rhs=tuple(a+b-c for a,b,c in zip(req,e1+e2+e3,hh))
                cc,aa,zz,yy,dd,rr,tt=rhs
                ell=aa-yy;cadb=tt-ell;cbad=dd;cabd=cc-cadb-cbad
                core=dict(zip(CORE,(yy,0,ell,0,cabd,cadb,cbad)))
                x=tuple(core.get(o,outside.count(o)) for o in O)
                assert hit(x)==tuple(a+b for a,b in zip(req,e1+e2+e3)) and sum(x)==n
                out.append(x)
    assert len(out)==len(set(out))
    return sorted(out)
class Union:
    def __init__(self,n):self.p=list(range(n))
    def root(self,i):
        while self.p[i]!=i:self.p[i]=self.p[self.p[i]];i=self.p[i]
        return i
    def join(self,i,j):self.p[self.root(i)]=self.root(j)
def read(name):return json.loads((ROOT/'data'/name).read_bytes())
def csvrows(name):
    with (ROOT/'data'/name).open(newline='') as f:return [tuple(map(int,r.values())) for r in csv.DictReader(f)]

def main():
    cap();assert sys.argv[1:] in ([],['--write'])
    report=read('reconfigure136.json');ind=read('induction136.json');invariants=read('invariants136.json')
    layers={}
    for n in range(1,139):
        xs=layer(n);layers[n]=xs;assert len(xs)==len(set(xs))
        if n<=132:
            row=report['rows'][n-1]
            assert row['n']==n and row['states']==len(xs)
            assert sha256(''.join(','.join(map(str,x))+'\n' for x in xs).encode('ascii')).hexdigest()==row['states_sha256']
    print('PASS raw 24-column enumeration: 72363 identical laws at 1..132',flush=True)
    rw=csvrows('rewrite_trees136.csv');ss=csvrows('serial_trees136.csv')
    finite={3:2,6:5,8:5,11:3,12:2,14:6,15:5,17:3,21:2,26:3,30:5,32:3,33:2}
    assert len(report['rows'])==132
    assert all(1<=e[0]<=82 for e in rw+ss)
    assert all((e[0]-1)%33+1 in finite for e in ss)
    for n in range(1,83):
        xs=layers[n];d=Union(len(xs));limit=0 if n in (3,6) else 1 if n%3==1 else 2
        edges=[e for e in rw if e[0]==n];assert len(edges)==len(xs)-1
        for _,i,j,c in edges:
            assert sum(abs(a-b) for a,b in zip(xs[i],xs[j]))==2*c and 1<=c<=limit
            d.join(i,j)
        assert len({d.root(i) for i in range(len(xs))})==1
        b=0 if n in (3,6) else finite.get((n-1)%33+1)
        if b is None:continue
        vs=sum((layers[k] for k in range(n,n+b+1)),[]);d=Union(len(vs))
        for nn,i,j in ss:
            if nn!=n:continue
            assert sum(abs(a-c) for a,c in zip(vs[i],vs[j]))==1
            d.join(i,j)
        assert len({d.root(i) for i in range(len(xs))})==1
    print('PASS rewrite and serial spanning certificates through N=82',flush=True)
    translations=[tuple(z[CORE.index(o)] if o in CORE else 0 for o in O) for z in ind['translation_core_vectors']]
    assert all(valid(x,33) and hit(x)==bounds(33) for x in translations)
    tl=translations[0]
    assert [row['n'] for row in ind['rows']]==list(range(83,116))
    for row in ind['rows']:
        n=row['n'];bs=abstract_bases(n);old=abstract_bases(n-33)
        assert bs==sorted(tuple(a+b for a,b in zip(x,tl)) for x in old)
        params=[]
        for x in bs:
            y,p,l,w,a,b,c=(x[O.index(o)] for o in CORE)
            assert p==w==0;params.append((y,l,a-l,b,c-l))
        mins=list(map(min,zip(*params)))
        assert mins==row['minimum_y_S_L_M_R'] and all(a>=b for a,b in zip(mins,[9,4,5,9,4]))
    for r in range(1,34):assert tuple(a+b for a,b in zip(bounds(r),bounds(33)))==bounds(r+33)
    assert {z['residue'] for z in ind['rewrite_lower']}=={r for r in range(1,34) if r%3!=1}
    for z in ind['rewrite_lower']:
        n=z['start'];x,y=z['x'],z['y'];assert valid(x,n) and valid(y,n)
        assert n==z['residue']+(33 if z['residue'] in (3,6) else 0)
        hh=lambda x:sum(v for o,v in zip(O,x) if o[0]=='A' and o[-1]=='D')
        assert hh(x)!=hh(y) and n-sum(bounds(n)[:2])==0 and n-sum(bounds(n)[5:])==0
    assert {z['residue'] for z in ind['dead_witnesses']}==set(range(1,34))-set(finite)-{23}
    for z in ind['dead_witnesses']:
        r=z['residue'];x=z['x'];assert valid(x,r)
        for o in range(24):assert not valid([v+int(i==o) for i,v in enumerate(x)],r+1)
    cd=O.index('CDAB');x,y=ind['trap23']['x'],ind['trap23']['y']
    assert valid(x,23) and valid(y,23) and x[cd]==1 and y[cd]==0
    assert sum(bounds(25)[2:5])==25 and sum(C[cd][2:5])==0
    assert [O[i] for i,c in enumerate(C) if c[0]==1 and c[5]==1]==['CABD','CBAD']
    assert [bounds(24)[i]-bounds(23)[i] for i in [0,1,5,6]]==[1,0,1,0]
    print('PASS independent affine templates, induction bounds and all impossibility witnesses',flush=True)
    U=tuple(dict(zip(CORE,(0,1,-1,0,-1,1,0))).get(o,0) for o in O)
    V=tuple(dict(zip(CORE,(0,0,-1,1,1,0,-1))).get(o,0) for o in O)
    ip=O.index('ACBD');iw=O.index('ADCB');edge_count=0
    for z in invariants:
        r=z['residue'];b=z['forbidden_buffer'];bases=z['layer_bases'];off=[];nn=0
        assert b==finite[r]-1 and len(bases)==b+1
        assert z['coordinate']==int(r==8)
        assert z['witness_start']==r+(33 if r in (3,6) else 0)
        for k,bs in enumerate(bases):
            assert sorted(map(tuple,bs))==abstract_bases(r+k)
            off.append(nn);nn+=len(bs)
        actual=[]
        for k in range(b):
            for i,x in enumerate(bases[k]):
                for j,y in enumerate(bases[k+1]):
                    for o in range(24):
                        d=[int(t==o)+x[t]-y[t] for t in range(24)];a,c=d[ip],d[iw]
                        if all(d[t]==a*U[t]+c*V[t] for t in range(24)):actual.append([off[k]+i,off[k+1]+j,a,c,o])
        assert actual==z['edges'];edge_count+=len(actual)
        members=set(z['component']);phi={int(i):v for i,v in z['potential'].items()};axis=z['coordinate']
        assert set(phi)==members and 0 in members
        for i,j,a,c,o in actual:
            assert (i in members)==(j in members)
            if i in members:assert phi[j]-phi[i]==(a,c)[axis]
        n=z['witness_start'];x,y=z['x'],z['y'];m=(n-r)//33
        assert x==[a+m*c for a,c in zip(bases[0][0],tl)]
        assert valid(x,n) and valid(y,n) and tuple(c-a for a,c in zip(x,y))==(V if axis else U)
    assert {z['residue'] for z in invariants}==set(finite)
    print('PASS all',edge_count,'abstract edges and 13 serial lower-bound invariants',flush=True)
    path=csvrows('serial_example136.csv')
    for i,row in enumerate(path):
        step,n,*x=row;assert step==i and 14<=n<=20 and valid(x,n)
        if i:assert sum(abs(a-b) for a,b in zip(x,path[i-1][2:]))==1
    assert max(r[1] for r in path)==20 and path[0][1]==path[-1][1]==14
    out=dict(raw_layers=138,matched_layers=132,matched_laws=72363,
             rewrite_certificate_edges=len(rw),serial_certificate_edges=len(ss),
             abstract_edges=edge_count,affine_invariants=13,induction_residues=33,
             example_rows=len(path),imports_construction_code=False,author_side_only=True)
    raw=(json.dumps(out,indent=2)+'\n').encode('ascii');p=ROOT/'data/second136.json'
    if '--write' in sys.argv:p.write_bytes(raw)
    else:assert p.read_bytes()==raw
    print('PASS example and second calculation',flush=True)

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    main()

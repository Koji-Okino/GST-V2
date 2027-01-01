"""Recompute per-family counts and compare all profile entries with the timing formulas."""
from budget import ROOT,limit_pc
from decode209 import vector
from math import factorial
from fractions import Fraction
import csv,json,sys,argparse
from collections import defaultdict
from functools import lru_cache

D=ROOT/'data'
fac=[factorial(i) for i in range(209)]
C=fac[208]>>104
@lru_cache(None)
def f(n,r):
    return fac[n]//fac[n-r] if 0<=r<=n else 0

def formula(family,d):
    # Undivided counts for a fixed i, in order of increasing j.
    def L(t):return 210-2*t
    for i in range(1,105):
        partial=0
        if family=='interior' and i>1:
            a=L(i)-1
            base=4*(f(205,d)-f(a,d))+8*a*(f(205,d)-f(a-1,d))
        for j in range(i+1,106):
            x=0;t=j-1
            if family=='incident':
                k=2*(j-2)
                if i==1 and k<=d-2:x=2*fac[206-k]*f(d-2,k)
            elif family=='forward':
                k=2*(j-3)
                if i>1:x=(16*(105-i)-4)*fac[205]
                else:
                    if 0<=k<=d-2:partial+=4*f(d-2,k)*fac[205-k]
                    x=partial
            elif family=='double':
                if i==1:x=4*fac[207]
            elif family=='single':
                u=f(L(j),d-1)
                if i==1:
                    if t>=2:partial+=f(L(t),d)+2*(t-2)*(d-1)*f(L(t)-1,d-2)
                    x=2*d*fac[206-d]*((207-d)*u+2*partial)
                else:x=4*d*fac[206-d]*u
            elif family=='interior':
                if i>1:
                    if t>i:partial+=8*d*(2*f(L(t),d)+(d-1)*(4*(t-i)-3)*f(L(t)-1,d-2))
                    x=fac[205-d]*(base+8*d*(206-d)*f(L(j),d-1)+partial)
            else:raise ValueError(family)
            assert x>=0 and x%(1<<104)==0
            yield x>>104

def profile(row):
    def vec(name,n):return vector(row[name],n,int(row['gcd']))
    yield from vec('first_row',104)
    start,change,step=vec('diagonal',103),vec('changes_at_i2',102),vec('slope_by_i',102)
    for i,v in enumerate(start,2):
        yield v
        for j in range(i+1,105):
            v+=change[j-3]+(i-2)*step[j-3]
            yield v

def label(u,v):
    if u*v==0:return 'incident',(v-u)%209
    if v>u:return 'forward',v-u
    return ('interior','single','double')[(u==208)+(v==1)],u-v

def make(write=False):
    db=json.loads((D/'pool209.json').read_bytes());data=db['summary']
    values={};tot=0
    for row in csv.DictReader((D/'timing209_profiles.tsv').read_text().splitlines(),delimiter='\t'):
        key=row['family'],int(row['span'])
        a=list(profile(row));assert len(a)==5460 and a==list(formula(*key)) and key not in values,key
        values[key]=sum(a),sum(x>0 for x in a);tot+=len(a)
    assert tot==4504500 and len(values)==825
    groups=defaultdict(lambda:[0,set(),0,0,0]);weights={}
    out=['tail\thead\tfamily\tspan\tweight']
    for u in range(209):
        for v in range(209):
            if v in (u,(u+1)%209):continue
            k,d=label(u,v);w,nz=values[k,d];weights[u,v]=w
            g=groups[k];g[0]+=1;g[1].add(d);g[2]+=nz;g[3]+=5460-nz;g[4]+=w
            out.append(f'{u}\t{v}\t{k}\t{d}\t{w}')
    assert len(weights)==43263 and len(set(map(lambda e:label(*e),weights)))==len(values)
    assert weights[0,2]*21528==C
    total=3*C+sum(weights.values());ratio=Fraction(total,C)
    assert [C,3*C,total]==[int(data[k]) for k in ('C','empty','full')]
    assert list(map(int,data['ratio']))==[ratio.numerator,ratio.denominator]
    assert (sum(g[2] for g in groups.values()),sum(g[3] for g in groups.values()))==(data['nonzero'],db['zero'])
    lines=['family\tarcs\tprofiles\tpositive\tzero']
    for k in ('incident','forward','interior','single','double'):
        n,sp,pos,zero,w=groups[k]
        assert data['groups'][k]==dict(arcs=n,sum=str(w))
        lines.append(f'{k}\t{n}\t{len(sp)}\t{pos}\t{zero}')
    for name,table in [('arcs.tsv',out),('families.tsv',lines)]:
        value=('\n'.join(table)+'\n').encode('ascii')
        if write:(D/name).write_bytes(value)
        else:assert value==(D/name).read_bytes(),name
    print(f'PASS: {tot:,} timing integers, {len(weights):,} weights, five family subtotals, singleton and reduced ratio.')
    print('\n'.join(lines))

def query(path,b):
    weights={(int(r['tail']),int(r['head'])):int(r['weight']) for r in
             csv.DictReader((D/'arcs.tsv').read_text().splitlines(),delimiter='\t')}
    with open(path,encoding='utf-8-sig',newline='') as fobj:
        inp=csv.DictReader(fobj,delimiter='\t')
        if not {'tail','head'}<=set(inp.fieldnames or []):raise ValueError('Missing tail or head')
        edges={(int(r['tail']),int(r['head'])) for r in inp}
    if not edges<=weights.keys():raise ValueError('Invalid optional arc')
    return 3*C+sum(weights[(u-b)%209,(v-b)%209] for u,v in edges)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    limit_pc()
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--write',action='store_true');ap.add_argument('--pool')
    ap.add_argument('--start',default=0,type=int,choices=range(209),metavar='0..208')
    args=ap.parse_args()
    if args.pool:print(query(args.pool,args.start))
    else:make(args.write)

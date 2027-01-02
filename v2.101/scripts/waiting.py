"""Same-start final waits. Exact formula, direct binary words and joint law."""
from collections import defaultdict
from fractions import Fraction
from pathlib import Path
import argparse
import csv
import hashlib
from pc_limit import limit_pc

DATA = Path(__file__).resolve().parents[1] / 'data'
DEN = 10**32
LO = 18996686181920429097722420647103
HI = LO + 1
ZERO, ONE = (0,0), (1,0)


def polynomial(a):
    x = 36 + 2*a
    return x**6 - 30*x**5 - 232*x**4 - 2*x**3 - 61*x*x - 24*x - 4


def add(x,y):
    return x[0]+y[0], x[1]+y[1]


def mul(n,x):
    return n*x[0], n*x[1]


def value(x,endpoint):
    return x[0]*DEN + x[1]*endpoint


def positive(x):
    left,right = value(x,LO),value(x,HI)
    assert min(left,right)>0 or max(left,right)<0 or x==ZERO
    return left>0


def rounded(x,scale=1):
    def at(t):
        n = scale*10000*value(x,t)
        assert 2*(n % DEN) != DEN
        v = (2*n+DEN)//(2*DEN)
        return f'{v//10000}.{v%10000:04d}'
    v = at(LO)
    assert v==at(HI)
    return v


def convergents(t):
    p,q,P,Q = 0,1,1,0
    while True:
        c = int(t)
        p,q,P,Q = P,Q,c*P+p,c*Q+q
        yield P,Q
        if Q>1000:
            return
        t = 1/(t-c)


def parameters(h,cv):
    (p,q),(P,Q) = next((u,v) for u,v in zip(cv,cv[1:]) if u[1]<=h<v[1])
    delta = mul(1 if q*LO>p*DEN else -1,(-p,q))
    eps = mul(1 if Q*LO>P*DEN else -1,(-P,Q))
    assert add(mul(Q,delta),mul(q,eps))==ONE
    assert positive(eps) and positive(add(delta,mul(-1,eps)))
    b = Q-h
    return q,Q,1+(b-1)%q,b,delta,eps


def cdf(s,q,Q,a,b,delta,eps):
    if s<=0: return ZERO
    if s<a: return mul(2*s,delta)
    if s<b: return mul(q+s,delta)
    if s<b+q: return add(ONE,mul(s-Q,eps))
    return ONE


from collections import OrderedDict
import sys

def sub(x,y):
    return add(x,mul(-1,y))

def complete(h,W):
    return ONE if not h else cdf(W-2*h+1,*params[h])

def tail(h,g):
    if g<=1: return ONE
    return sub(complete(h-1,2*h+g-3),complete(h,2*h+g-2))

def atoms(h):
    # Closed mass formula away from g=1. Overlapping contributions add.
    q,Q,a,b,d,e=params[h]
    M=q+b
    out=defaultdict(lambda: ZERO)
    def put(g,x):
        if g>=2: out[g]=add(out[g],x)
    if h==q:
        p=params[h-1][0] if h>1 else 1
        for g in range(2,b+1): put(g,d)
        put(p,d)
        for g in range(b+1,Q+1): put(g,e)
    else:
        if a==q:
            for g in range(2,q+1): put(g,d)
        else: put(a,d)
        put(b,sub(d,e))
        put(M,e)
    out[1]=ONE
    for g,x in list(out.items()):
        if g>1: out[1]=sub(out[1],x)
    return dict(out)


def direct(h,R):
    # Use a separate bracket for all word decisions. Cuts are indexed by -R,...,0.
    d=2*10**13
    n=363799337236384-36*10**13
    assert polynomial(Fraction(n,d))<0<polynomial(Fraction(n+1,d))
    f=[i*n//d for i in range(-R,R+1)]
    assert f==[i*(n+1)//d for i in range(-R,R+1)]
    tape=bytes(b-a for a,b in zip(f,f[1:]))
    cuts=sorted(range(R+1),key=lambda i:(i-R)*n%d)
    assert cuts==sorted(cuts,key=lambda i:(i-R)*(n+1)%d)
    lengths=[None]*(R+1)
    for i,j in zip(cuts,cuts[1:]+[R]):
        lengths[i]=(f[i]-f[j]+int(j==R),j-i)
        assert positive(lengths[i])
    # At index i, keys are distinct h-bit strings in order of first occurrence.
    # Moving a string to the front preserves the order of all other strings.
    first=OrderedDict()
    dist=defaultdict(lambda:ZERO)
    joint=defaultdict(lambda:ZERO)
    distinct=set()
    long_cells=0
    for i in range(2*R-h,-1,-1):
        block=tape[i:i+h]
        first[block]=i
        first.move_to_end(block,last=False)
        if i>R: continue
        distinct.add(tape[i:i+R])
        assert len(first)==h+1
        rev=reversed(first.values())
        B=next(rev)-i+h
        A=next(rev)-i+h
        assert 2*h-1<=A<B<=R
        L=B-A
        if L>1:
            long_cells+=1
            assert A==2*h-1
        dist[L]=add(dist[L],lengths[i])
        joint[A,L]=add(joint[A,L],lengths[i])
    assert len(distinct)==R+1
    return dist,joint,long_cells

def line(*fields):
    return '\t'.join(map(str,fields))

def save(name,rows):
    raw=('\n'.join(rows)+'\n').encode('ascii')
    if args.write: (DATA/name).write_bytes(raw)
    else: assert (DATA/name).read_bytes()==raw,name

def check():
    mass=[line('h','wait','mass_A','mass_B','mass_pct','tail_A','tail_B','tail_pct')]
    info=[line('h','q','Q','R','R1','guarantee_gap','maximum','mean_A','mean_B','mean','median','p90','p95','one_pct','over_gap_pct','max_pct','support','cells','cells_over_one','joint_support')]
    examples=[line('h','penultimate','complete','wait','mass_A','mass_B','mass_pct')]
    jump=[line('h','q','Q','R','R1','delta','is_denominator')]
    checks=cells=support=long_cells=joint_total=0
    coverage=hashlib.sha256(b'h\tlength\tfirst_A\tfirst_B\tcomplete_A\tcomplete_B\tcomplete_pct\n')
    for h in range(1,1001):
        q,Q,a,b,delta,eps=params[h]
        M=q+Q-h
        R=2*h-1+M
        floor=2*h-1
        R1=max(floor,h-2+sum(params[h-1][:2]) if h>1 else 0)
        jump.append(line(h,q,Q,R,R1,R-R1,int(q==h)))
        dist,joint,n=direct(h,R)
        long_cells+=n
        cells+=R+1
        assert atoms(h)==dict(dist),h
        assert min(dist)==1 and max(dist)==M and dist[M]==eps
        assert max(A for A,L in joint)==R1
        assert max(A+L for A,L in joint)==R
        qs=[]
        mean=total=ZERO
        prev=ZERO
        predicted={}
        for g in range(1,M+1):
            t=tail(h,g)
            x=sub(t,tail(h,g+1))
            assert x==dist.get(g,ZERO),(h,g,x)
            checks+=1
            if x!=ZERO:
                assert positive(x)
                mass.append(line(h,g,*x,rounded(x,100),*t,rounded(t,100)))
                if g>=2: predicted[floor,g]=x
            total=add(total,x)
            mean=add(mean,mul(g,x))
            while len(qs)<3 and not positive(sub(((50,90,95)[len(qs)],0),mul(100,total))):
                qs.append(g)
            W=floor+g
            z=complete(h,W)
            coverage.update((line(h,W,*sub(z,prev),*z,rounded(z,100))+'\n').encode('ascii'))
            prev=z
        assert total==ONE and prev==ONE and tail(h,M+1)==ZERO
        predicted[floor,1]=complete(h,2*h)
        last=complete(h-1,floor)
        for A in range(floor+1,R1+1):
            z=complete(h-1,A)
            if z!=last: predicted[A,1]=sub(z,last)
            last=z
        assert last==ONE and predicted==dict(joint)
        if h in (1,5,10,16,21,79,99,100,101,279,1000):
            for (A,L),x in sorted(joint.items()):
                examples.append(line(h,A,A+L,L,*x,rounded(x,100)))
        support+=len(dist)
        joint_total+=len(joint)
        info.append(line(h,q,Q,R,R1,R-R1,M,*mean,rounded(mean),*qs,rounded(dist[1],100),
                         rounded(tail(h,R-R1+1),100),rounded(eps,100),len(dist),R+1,n,len(joint)))
    assert (cells,checks,support)==(1657730,656730,6431)
    assert coverage.hexdigest()=='1a466973219cbaa7a19be5521e3a1b3c5ba7ec1b6d4d91cc250a8cb4269e7d29'
    assert hashlib.sha256(('\n'.join(jump)+'\n').encode('ascii')).hexdigest()=='070131eed19ac88b85790af2b226bd7aa2fcba495ad718d80d9e8e8a4525ee4b'
    print('v2.99 coverage.tsv and v2.100 jumps.tsv regenerated, both SHA-256 matched.')
    print('h=1..1000. Cells, waits tested, positive masses:',cells,checks,support)
    print('Cells with wait > 1, all at earliest penultimate time:',long_cells)
    print('Closed mass law matched for all 1000 lengths. Positive joint masses verified:',joint_total)
    save('waits.tsv',mass)
    save('statistics.tsv',info)
    save('joint_examples.tsv',examples)

if __name__=='__main__':
    if not __debug__: raise RuntimeError('Run without -O')
    limit_pc()
    cli=argparse.ArgumentParser(description=__doc__)
    group=cli.add_mutually_exclusive_group()
    group.add_argument('--write',action='store_true')
    group.add_argument('--distribution',type=int,metavar='H')
    group.add_argument('--tail',type=int,nargs=2,metavar=('H','G'))
    args=cli.parse_args()
    lo,hi=Fraction(LO,DEN),Fraction(HI,DEN)
    assert polynomial(lo)<0<polynomial(hi)
    cv=list(convergents(lo))
    assert cv==list(convergents(hi))
    params={h:parameters(h,cv) for h in range(1,1001)}
    if args.tail or args.distribution is not None:
        h=args.tail[0] if args.tail else args.distribution
        if h not in params: cli.error('Require 1 <= H <= 1000')
        if args.tail:
            x=tail(*args.tail)
            print('tail_A, tail_B, percent:',*x,rounded(x,100))
        else:
            print(line('wait','mass_A','mass_B','mass_pct'))
            for g in range(1,1+sum(params[h][:2])-h):
                x=sub(tail(h,g),tail(h,g+1))
                if x!=ZERO: print(line(g,*x,rounded(x,100)))
    else: check()

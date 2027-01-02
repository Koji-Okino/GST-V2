"""Exact partial collection laws, direct binary counts and regression checks."""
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


def quantile(h,params,prob):
    # Exact comparison even when the requested rational lies inside the enclosure.
    def reached(pair):
        a,b = pair
        if b==0: return a>=prob
        root = (prob-a)/b
        if root<=0: return b>0
        if root>=1: return b<0
        return (polynomial(root)<0)==(b>0)
    low,high = 2*h,h-1+sum(params[:2])
    while low<high:
        mid = (low+high)//2
        if reached(cdf(mid-2*h+1,*params)):
            high = mid
        else:
            low = mid+1
    return low


def F(h,W,k):
    if k<0: return ZERO
    if k>=h+1: return ONE
    if W<2*h-k: return ZERO
    d=h-k
    return ONE if d==0 else cdf(W-2*d+1,*params[d])


def T(h,k,prob):
    d=h-k
    return max(h+d,quantile(d,params[d],prob) if d else 0)


def exact_words(h,R):
    # Each R-cell is used for every prefix W. No CDF inputs enter the count.
    # A separate root bracket in lambda coordinates suffices for the binary words.
    den=2*10**13
    num=363799337236384-36*10**13
    assert polynomial(Fraction(num,den))<0<polynomial(Fraction(num+1,den))
    floors={i:i*num//den for i in range(-R,R+1)}
    assert all(v==i*(num+1)//den for i,v in floors.items())
    tape=bytes(floors[j+1]-floors[j] for j in range(-R,R))
    cuts=sorted(range(-R,1),key=lambda i:i*num%den)
    assert cuts==sorted(cuts,key=lambda i:i*(num+1)%den)
    dist=[defaultdict(lambda:ZERO) for _ in range(R+1)]
    words=set()
    count=0
    for i,j in zip(cuts,cuts[1:]+[0]):
        length=(floors[i]-floors[j]+int(j==0),j-i)
        assert positive(length)
        word=tape[R+i:2*R+i]
        words.add(word)
        seen=set()
        for W in range(h,R+1):
            seen.add(word[W-h:W])
            k=h+1-len(seen)
            assert 0<=k<=h
            dist[W][k]=add(dist[W][k],length)
            count+=1
        assert len(seen)==h+1
    assert len(words)==R+1
    return dist,count


def archive(name,digest):
    raw=(DATA/name).read_bytes()
    assert hashlib.sha256(raw).hexdigest()==digest
    return list(csv.reader(raw.decode('ascii').splitlines(),delimiter='\t'))[1:]


def check(write):
    def save(name,lines):
        data=('\n'.join(lines)+'\n').encode('ascii')
        if write: (DATA/name).write_bytes(data)
        else: assert data==(DATA/name).read_bytes(),name
    def line(*xs): return '\t'.join(map(str,xs))
    prev=archive('statistics_v299.tsv','a0d0340f8881b9bcf1facb56d9227ef58f44e6b6d3b73bf1728147c30d9d520b')
    assert len(prev)==1000
    saved=[(0,0,0,0)]+[tuple(map(int,r[-4:])) for r in prev]
    # Recreate the v2.99 file in memory. No archived probabilities enter the word count.
    digest=hashlib.sha256(b'h\tlength\tfirst_A\tfirst_B\tcomplete_A\tcomplete_B\tcomplete_pct\n')
    rows=0
    for d in range(1,1001):
        cum=ZERO
        for W in range(2*d,saved[d][-1]+1):
            x=F(d,W,0)
            diff=add(x,mul(-1,cum))
            assert positive(diff)
            digest.update((line(d,W,*diff,*x,rounded(x,100))+'\n').encode('ascii'))
            cum=x
            rows+=1
        assert cum==ONE
    assert rows==656730 and digest.hexdigest()=='1a466973219cbaa7a19be5521e3a1b3c5ba7ec1b6d4d91cc250a8cb4269e7d29'
    print('Reconstructed v2.99 complete coverage: 656730 rows, SHA-256 matched.')
    peaks=[]
    jump=[line('h','q','Q','R','R1','delta','is_denominator')]
    for h in range(1,1001):
        q,Q,*_=params[h]
        R,R1=T(h,0,1),T(h,1,1)
        assert R==saved[h][-1]==h-1+q+Q
        assert R1==max(2*h-1,saved[h-1][-1])
        if h==1: assert R-R1==5
        elif h==q:
            assert R-R1==Q-params[h-1][0]+1>1
            peaks.append(h)
        else: assert R-R1==1
        jump.append(line(h,q,Q,R,R1,R-R1,int(q==h)))
    assert peaks==[5,16,21,79,100,279]
    save('jumps.tsv',jump)
    print('Guarantees for h=1..1000 verified. Exceptional h>=2:',*peaks)
    mass=[line('h','W','missing','mass_A','mass_B','mass_pct')]
    targets=[line('h','k','target','floor','median','p90','p95','guarantee')]
    audit=[line('h','R','cells','windows','cell_prefixes','cdf_tests','positive_masses')]
    counts=[0]*5
    legacy=[]
    cumulative=0
    for h in range(1,101):
        q,Q,*_=params[h]
        R=h-1+q+Q
        dist,n=exact_words(h,R)
        assert n==(R+1)*(R-h+1)
        tests=nonzero=0
        quant=[[] for _ in range(h+1)]
        for W in range(h,R+1):
            cum=ZERO
            for k in range(h+1):
                x=dist[W].get(k,ZERO)
                cum=add(cum,x)
                assert cum==F(h,W,k),(h,W,k,cum)
                tests+=1
                if x!=ZERO:
                    assert positive(x)
                    mass.append(line(h,W,k,*x,rounded(x,100)))
                    nonzero+=1
                while len(quant[k])<4:
                    pct=(50,90,95,100)[len(quant[k])]
                    if positive(add((pct,0),mul(-100,cum))): break
                    quant[k].append(W)
            assert cum==ONE
        for k in range(h+1):
            qs=[T(h,k,Fraction(p,100)) for p in (50,90,95,100)]
            assert qs==quant[k]==[max(2*h-k,u) for u in saved[h-k]]
            targets.append(line(h,k,h+1-k,2*h-k,*qs))
        for t in range(q+1):
            W=R-t
            for k,x in sorted(dist[W].items()):
                if x!=ZERO: legacy.append((h,t,k,*x))
            cumulative+=h+1
        vals=(R+1,R-h+1,n,tests,nonzero)
        audit.append(line(h,R,*vals))
        counts=[a+b for a,b in zip(counts,vals)]
    assert counts[:4]==[15428,10378,2073593,675629],counts
    print('R-cells, (h,W), cell-prefixes, CDF comparisons, nonzero masses:',*counts)
    print('All 5150 targets checked at four probabilities against words and v2.99.')
    old=archive('missing_v298.tsv','89e742e2733fd162884a04d461f42babbccdb99188e1eaec2fe91cb891dbc8d3')
    assert len(legacy)==32252 and legacy==[tuple(map(int,r)) for r in old]
    assert len({row[:2] for row in legacy})==3216 and cumulative==228208
    print('All 32252 v2.98 mass rows agree across 3216 windows (228208 CDF checks included above).')
    save('missing.tsv',mass)
    save('targets.tsv',targets)
    save('word_checks.tsv',audit)


if __name__=='__main__':
    if not __debug__: raise RuntimeError('Run without -O')
    limit_pc()
    cli=argparse.ArgumentParser(description=__doc__)
    g=cli.add_mutually_exclusive_group()
    g.add_argument('--write',action='store_true')
    g.add_argument('--quantile',nargs=3,metavar=('H','K','P'))
    g.add_argument('--distribution',nargs=2,metavar=('H','W'),type=int)
    args=cli.parse_args()
    lo,hi=Fraction(LO,DEN),Fraction(HI,DEN)
    assert polynomial(lo)<0<polynomial(hi)
    cv=list(convergents(lo))
    assert cv==list(convergents(hi))
    params={d:parameters(d,cv) for d in range(1,1001)}
    if args.quantile:
        h,k,p=args.quantile
        h,k,p=int(h),int(k),Fraction(p)
        if not (1<=h<=1000 and 0<=k<=h and 0<p<=1): cli.error('Require 1<=H<=1000, 0<=K<=H, 0<P<=1.')
        print(T(h,k,p))
    elif args.distribution:
        h,W=args.distribution
        if not (1<=h<=1000 and W>=0): cli.error('Require 1<=H<=1000, W>=0.')
        print('missing\tmass_A\tmass_B\tmass_pct')
        for k in range(h+2):
            x=add(F(h,W,k),mul(-1,F(h,W,k-1)))
            if x!=ZERO: print(k,*x,rounded(x,100),sep='\t')
    else:
        check(args.write)

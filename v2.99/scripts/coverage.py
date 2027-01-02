"""Exact distribution from a circle sweep, compared with the closed form."""
from bisect import bisect_right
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


def sweep(h,R):
    # Each index i in [-R,0] is a whole R-cell with phase {i alpha}.
    # Label the shared orbit once. Slide the shortest complete segment to the right.
    samples = R-h+1
    inds = range(-R,samples)
    F = {i:i*LO//DEN for i in inds}
    assert all(F[i]==i*HI//DEN and (i==0 or (i*LO%DEN and i*HI%DEN)) for i in inds)
    cuts = sorted(range(-R,1),key=lambda i:i*LO%DEN)
    assert cuts==sorted(range(-R,1),key=lambda i:i*HI%DEN)
    masses = {}
    for i,j in zip(cuts,cuts[1:]+[0]):
        mass = (F[i]-F[j]+int(j==0),j-i)
        assert positive(mass)
        masses[i] = mass
    starts = [i for i in cuts if i>=-h]
    kinds = len(set((F[i]-F[j]+int(j==0),j-i) for i,j in zip(starts,starts[1:]+[0])))
    keys = [i*LO%DEN for i in starts]
    assert keys[0]==0 and len(keys)==h+1
    # Floors for all index differences of an orbit point and a cut are certified.
    labels = [bisect_right(keys,i*LO%DEN)-1 for i in inds]
    count = [0]*(h+1)
    missing,right = h+1,0
    dist = defaultdict(lambda:ZERO)
    for left in range(R+1):
        while missing:
            label = labels[right]
            if count[label]==0: missing -= 1
            count[label] += 1
            right += 1
        W = h-1+right-left
        assert 2*h<=W<=R
        dist[W] = add(dist[W],masses[left-R])
        label = labels[left]
        count[label] -= 1
        missing += int(count[label]==0)
    assert min(dist)==2*h and max(dist)==R
    return dist,kinds


def mean_closed(h,q,Q,a,b,delta,eps):
    # Sum the survival function over the three nonconstant ranges.
    m = b-a
    D = a*(a-1) + m*q + m*(a+b-1)//2
    E = q*h-q*(q-1)//2
    return add((2*h+b-1,0),add(mul(-D,delta),mul(E,eps)))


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


def main():
    if not __debug__: raise RuntimeError('Run without -O')
    limit_pc()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write',action='store_true')
    parser.add_argument('--quantile',nargs=2,metavar=('H','RATIONAL'))
    args = parser.parse_args()
    lo,hi = Fraction(LO,DEN),Fraction(HI,DEN)
    assert polynomial(lo)<0<polynomial(hi)
    cv = list(convergents(lo))
    assert cv==list(convergents(hi))
    if args.quantile:
        h,prob = int(args.quantile[0]),Fraction(args.quantile[1])
        if not (1<=h<=1000 and 0<prob<=1): parser.error('Use 1 <= H <= 1000 and 0 < probability <= 1.')
        print(quantile(h,parameters(h,cv),prob))
        return
    prior = (DATA/'coverage_v298.tsv').read_bytes()
    assert hashlib.sha256(prior).hexdigest()=='76ea252de1e6c097e335cd4c2ee5e7f299c4eb8352102027753677f61ed1ad2f'
    lengths = (DATA/'lengths_v297.tsv').read_bytes()
    assert hashlib.sha256(lengths).hexdigest()=='37306cb9c308128e57a553fea10d07ed61706b4b7b12e2836d3aaff01bae1b56'
    old = [int(x['h']) for x in csv.DictReader(lengths.decode().splitlines(),delimiter='\t') if int(x['h'])<=1000]
    special,rows,cellcount = [],0,0
    full = bytearray(b'h\tlength\tfirst_A\tfirst_B\tcomplete_A\tcomplete_B\tcomplete_pct\n')
    stats = ['h q Q a b frequencies shortest_pct mean_A mean_B mean median p90 p95 R'.replace(' ','\t')]
    for h in range(1,1001):
        params = parameters(h,cv)
        q,Q,a,b,delta,eps = params
        R = h-1+q+Q
        dist,kinds = sweep(h,R)
        cellcount += R+1
        assert kinds==(2 if a==1 else 3)
        if kinds==2: special.append(h)
        if h>=5: assert positive(add(dist[2*h],mul(-2,delta)))==(kinds==2)
        cum,mean,found = ZERO,ZERO,{}
        for W in range(2*h,R+1):
            mass = dist[W]
            assert positive(mass)
            cum = add(cum,mass)
            mean = add(mean,mul(W,mass))
            assert cum==cdf(W-2*h+1,*params),(h,W,cum)
            for pct in (50,90,95):
                if pct not in found and not positive(add((pct,0),mul(-100,cum))): found[pct]=W
            full.extend(('\t'.join(map(str,(h,W,*mass,*cum,rounded(cum,100))))+'\n').encode())
            rows += 1
        assert cum==ONE and mean==mean_closed(h,*params)
        assert list(found.values())==[quantile(h,params,Fraction(p,100)) for p in (50,90,95)]
        stats.append('\t'.join(map(str,(h,q,Q,a,b,kinds,rounded(dist[2*h],100),*mean,rounded(mean),*found.values(),R))))
        if h==100: assert full==prior and rows==5328
    assert special==old and len(old)==17 and rows==656730
    for name,data in [('coverage.tsv',full),('statistics.tsv',('\n'.join(stats)+'\n').encode())]:
        path = DATA/name
        if args.write: path.write_bytes(data)
        else: assert path.read_bytes()==data,name
    print(f'PASS: {cellcount} phase cells, {rows} CDF and mass pairs, 1000 means and 3000 quantiles.')
    print('PASS: all 5328 v2.98 rows and all 17 v2.97 lengths through 1000. Enhanced lengths:',*special[4:])


if __name__=='__main__':
    main()

"""Every discovery time from actual binary blocks, and its exact joint law."""
import argparse
from collections import defaultdict, OrderedDict
from fractions import Fraction
import hashlib
import json
from pathlib import Path
import waiting as w
from pc_limit import limit_pc

DATA=Path(__file__).resolve().parents[1]/'data'
EXAMPLES=(1,5,10,16,21,79,99,100,101,279,1000)
HEADER='h\tJ\tE\tmass_A\tmass_B\tmass_pct\n'

def initialize():
    lo,hi=Fraction(w.LO,w.DEN),Fraction(w.HI,w.DEN)
    assert w.polynomial(lo)<0<w.polynomial(hi)
    cv=list(w.convergents(lo))
    assert cv==list(w.convergents(hi))
    w.params={h:w.parameters(h,cv) for h in range(1,1001)}

def law(h):
    result={}
    remainder=w.ONE
    for j in range(1,h+1):
        for g,p in w.atoms(j).items():
            if g>h-j+1:
                result[j,g-(h-j)-1]=p
                remainder=w.sub(remainder,p)
    assert w.positive(remainder)
    result[h+1,0]=remainder
    return result

def direct(h,R):
    # This bracket is separate from the bracket used to round probabilities.
    den=2*10**13
    low=3799337236384
    assert w.polynomial(Fraction(low,den))<0<w.polynomial(Fraction(low+1,den))
    floors=[i*low//den for i in range(-R,R+1)]
    assert floors==[i*(low+1)//den for i in range(-R,R+1)]
    tape=bytes(b-a for a,b in zip(floors,floors[1:]))
    cuts=sorted(range(R+1),key=lambda i:(i-R)*low%den)
    assert cuts==sorted(cuts,key=lambda i:(i-R)*(low+1)%den)
    lengths=[None]*(R+1)
    for i,k in zip(cuts,cuts[1:]+[R]):
        lengths[i]=(floors[i]-floors[k]+int(k==R),k-i)
        assert w.positive(lengths[i])
    first=OrderedDict()
    out=defaultdict(lambda:w.ZERO)
    cells_without=0
    distinct=set()
    for i in range(2*R-h,-1,-1):
        block=tape[i:i+h]
        first[block]=i
        first.move_to_end(block,last=False)
        if i>R: continue
        assert len(first)==h+1
        distinct.add(tape[i:i+R])
        J,E=h+1,0
        previous=i
        # Inspect all h adjacent first-arrival differences, not only the last.
        for j,pos in enumerate(first.values()):
            if j:
                gap=pos-previous
                assert gap>=1
                if gap>1:
                    assert E==0,('second stall',h,i,j)
                    assert previous-i==j-1,('late stall',h,i,j)
                    J,E=j,gap-1
            previous=pos
        assert previous-i+h==2*h+E<=R
        cells_without+=int(E==0)
        out[J,E]=w.add(out[J,E],lengths[i])
    assert len(distinct)==R+1
    return dict(out),cells_without

def line(*x): return '\t'.join(map(str,x))+'\n'

def save(name,raw,write):
    if isinstance(raw,str): raw=raw.encode('ascii')
    if write: (DATA/name).write_bytes(raw)
    else: assert (DATA/name).read_bytes()==raw,name

def check(write=False):
    full=hashlib.sha256(HEADER.encode())
    examples=[HEADER]
    stats=[line('h','q','Q','cells','arrival_vectors','no_stall_A','no_stall_B','no_stall_pct',
                'last_stall_A','last_stall_B','last_stall_pct','earlier_stall_pct',
                'mean_E_A','mean_E_B','mean_E','maximum_E','maximum_wait',
                'minimum_completion','maximum_completion','cells_without_stall')]
    cells=gaps=support=without=0
    for h in range(1,1001):
        q,Q,*_=w.params[h]
        R=h-1+q+Q
        actual,n=direct(h,R)
        predicted=law(h)
        assert actual==predicted,('joint law',h)
        mean=last=w.ZERO
        for (J,E),p in sorted(actual.items()):
            assert w.positive(p)
            row=line(h,J,E,*p,w.rounded(p,100))
            full.update(row.encode())
            if h in EXAMPLES: examples.append(row)
            mean=w.add(mean,w.mul(E,p))
            if J==h: last=w.add(last,p)
        rem=actual[h+1,0]
        assert rem==w.complete(h,2*h)
        # Completion is 2h+E. Independently compare the complete-collection CDF.
        excess=defaultdict(lambda:w.ZERO)
        for (J,E),p in actual.items(): excess[E]=w.add(excess[E],p)
        cumulative=w.ZERO
        for E in range(R-2*h+1):
            cumulative=w.add(cumulative,excess[E])
            assert cumulative==w.complete(h,2*h+E),(h,E)
        assert cumulative==w.ONE
        largest=max(E for J,E in actual)
        assert largest==R-2*h
        stats.append(line(h,q,Q,R+1,len(actual),*rem,w.rounded(rem,100),
                          *last,w.rounded(last,100),w.rounded(w.sub(w.sub(w.ONE,rem),last),100),
                          *mean,w.rounded(mean),largest,largest+1,2*h,R,n))
        cells+=R+1
        gaps+=h*(R+1)
        support+=len(actual)
        without+=n
        if h%100==0: print('Direct discovery scan:',h,'lengths complete.',flush=True)
    assert (cells,gaps,support)==(1657730,1037552705,1425245)
    report={'lengths':1000,'phase_cells':cells,'adjacent_arrival_gaps':gaps,
            'positive_arrival_vectors':support,'cells_without_stall':without,
            'cells_with_two_stalls':0,'joint_law_mismatches':0,
            'canonical_joint_header':HEADER.rstrip('\n'),
            'canonical_joint_sha256':full.hexdigest()}
    save('process_examples.tsv',''.join(examples),write)
    save('process_statistics.tsv',''.join(stats),write)
    save('process_checks.json',json.dumps(report,indent=2)+'\n',write)
    print(json.dumps(report,indent=2))

if __name__=='__main__':
    if not __debug__: raise RuntimeError('Run without -O')
    limit_pc()
    cli=argparse.ArgumentParser(description=__doc__)
    group=cli.add_mutually_exclusive_group()
    group.add_argument('--write',action='store_true')
    group.add_argument('--distribution',type=int,metavar='H')
    args=cli.parse_args()
    initialize()
    if args.distribution is not None:
        h=args.distribution
        if not 1<=h<=1000: cli.error('Require 1 <= H <= 1000')
        print(HEADER,end='')
        for (J,E),p in sorted(law(h).items()):
            print(line(h,J,E,*p,w.rounded(p,100)),end='')
    else: check(args.write)

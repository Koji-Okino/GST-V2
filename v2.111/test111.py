"""Independent routes for testing the new cutoffs, coding and actual choices."""
from phase import *
from two_digits import choose,save
from rectangles import rect
from support import alternate
from fractions import Fraction as F
from collections import Counter
from itertools import product
import csv

def via_book(h,c):
    return choose(*advance(*h,c),2)
def given(h,b,a):
    s,r,V=h
    p=b*r+s;Q=a*p+r
    return bool(rect(r,p,Q,V+alternate(p-1,s,r,p),Q-1))
def audit():
    stats=Counter()
    for depth in range(5):
        for d in product(range(1,7),repeat=depth):
            head=(5,)+d
            t0,s0,_=history(head)
            for inc in (0,11):
                m=(MIN-t0+s0-1)//s0+inc
                for tail in [(),(1,),(2,),(3,)]:
                    h=history(head+(m,)+tail)
                    s,r,V=h
                    l,u,j=thresholds(*h)
                    assert j==(F(3*r,32)+F(9,8)-F(4*V,3*r*r)-F(s,r)+F(1,2))//1
                    stats['prefixes']+=1;stats['first_'+str(l)]+=1;stats['keep_j']+=int(j==u)
                    for c in (1,2,3,4,5,r//32,j-2,j-1,j,j+1,j+2,2*j,r,r*r):
                        t=interval(l,u,c)
                        assert via_book(h,c)==t
                        stats['phase_checks']+=1
                    for c in (3,j):
                        t=interval(l,u,c)
                        f=advance(*h,c)
                        for a in (2,3,4):
                            assert given(f,2,a)==(t[0]<=a<=t[1])
                            stats['rectangle_checks']+=1
                    if r//s==2:
                        v=five(*h)
                        for left,right,status,choices in v:
                            for c in sorted({left,right} if right is not None else {left,r*r}):
                                assert given(h,c,2)==bool(status)
                                assert via_book(h,c)==(choices[0],choices[-1])
                                stats['joint_checks']+=1
    print(dict(stats),flush=True)
    cases=[(5,200000),(5,200000,1),(5,5,40000),(5,2,90909),(5,3,62500),(5,200000,2)]
    lines=['prefix\ts\tr\tV\tfirst_3\tlast_2\tnearest\tupper110']
    for digits in cases:
        h=history(digits)
        s,r,V=h
        l,u,j=thresholds(*h)
        H=selector(*h)[1]
        lines.append('\t'.join(map(str,(','.join(map(str,digits)),s,r,V,l,u,j,H))))
        for c in range(1,j+3):
            assert via_book(h,c)==interval(l,u,c)
        stats['dense_checks']+=j+2
    save('examples111.tsv','\n'.join(lines)+'\n')
    # The two final digits alone do not determine the answer.
    for k in (200000,200001,10**8,10**20,10**50):
        assert via_book(history([5,k,1]),3)==(2,3)
        assert via_book(history([5,k,2]),3)==(2,2)
        stats['contrasting_pairs']+=1
    # Exhaust all five-symbol words of length 5 by sharing the initial segments.
    def descend(h,n):
        if n==0:
            stats['five_words']+=1
            return
        for left,right,status,choices in five(*h):
            c=left
            assert given(h,c,2)==bool(status) and via_book(h,c)==(choices[0],choices[-1])
            stats['five_nodes']+=1
            descend(advance(*advance(*h,c),2),n-1)
    descend(history([5,200000,2]),5)
    for bits in product((0,1),repeat=8):
        h=history([5,200000,2])
        for v in bits:
            s,r,V=h
            j=thresholds(*h)[2]
            c=j-1 if v else j+1
            assert via_book(h,c)==((2,3) if v else (3,3))
            p=c*r+s
            assert abs(32*p-3*r*r)<96*r
            stats['critical_positions']+=1
            h=advance(*advance(*h,c),2)
        stats['critical_words']+=1
    print(dict(stats),flush=True)
    # Independent rectangle route for every actual next digit and the candidate 2/3 at b=2.
    p=1;T=0
    with (DATA/'census111.tsv').open(encoding='ascii') as f:
        for z in csv.DictReader(f,delimiter='\t'):
            q,a,l,u,hit,b,lo=[int(z[k]) for k in ('q','actual_a','low','high','hit','b','first_3')]
            Q=5 if q==1 else a*q+p
            assert bool(rect(p,q,Q,T,Q-1))==bool(hit)
            stats['actual']+=1;stats['actual_hit']+=hit
            if lo:
                assert b==2
                for aa in (2,3):
                    QQ=aa*q+p
                    assert bool(rect(p,q,QQ,T,QQ-1))==(l<=aa<=u)
                    stats['actual_b2_trials']+=1
            T+=prev.subtotal(p,q,Q)
            p=q
    stats['mismatches']=0
    print(dict(stats),flush=True)
    save('tests111.json',json.dumps(dict(stats),indent=2)+'\n')
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    limit_pc();audit()

"""Boundary comparisons with the previous two interval methods, and binary schedules."""
from two_digits import *
from rectangles import rect
from support import alternate
from itertools import product
def prefix(path):
    r,p,W=1,5,23
    for a in path:
        q=a*p+r
        W+=alternate(q-1,r,p,q)
        r,p=p,q
    return r,p,W
def rectangle(r,p,W,b,a):
    q=b*p+r;Q=a*q+p
    return bool(rect(p,q,Q,W+alternate(q-1,r,p,q),Q-1))
def tests():
    stats=Counter();seen=set()
    # Start with two basic families and short words, then append a large digit.
    cases=[]
    for depth in range(5):
        for path in product(range(1,7),repeat=depth):
            r0,p0,_=prefix(path)
            for shift in [0,7]:
                k=(MIN-r0+p0-1)//p0+shift
                cases.append(path+(k,))
    for path in cases:
        r,p,W=prefix(path)
        assert (r,p) not in seen;seen.add((r,p))
        l,h,j=selector(r,p,W)
        x=F(p,6)+F(7,3)-F(4*W,p*p)-F(r,p)
        assert j==(x+F(1,2))//1
        stats['prefixes']+=1;stats['lower_one' if l==1 else 'lower_two']+=1
        stats['near_accept' if h==j else 'near_reject']+=1
        for b in sorted({1,2,3,4,10,99,100,101,p//12,j-2,j-1,j,j+1,j+2,2*j,p,p*p}):
            z=choose(r,p,W,b)
            assert bool(z)==(l<=b<=h),(path,b,l,h,z)
            stats['choices']+=1
            if b in [j-1,j,j+1]:
                assert z in (None,(2,2)) and rectangle(r,p,W,b,2)==bool(z)
                assert not rectangle(r,p,W,b,3)
                stats['rectangle_tests']+=2
            if b==1 and z:
                assert rectangle(r,p,W,b,z[0])
                stats['rectangle_tests']+=1
    # All eight-bit schedules, including both constant schedules.
    for bits in product([0,1],repeat=8):
        r,p,W=prefix((5,40000))
        for bit in bits:
            l,h,j=selector(r,p,W)
            b=j-1 if bit else j+1
            q=b*p+r
            assert 6*abs(q*6-p*p)<=216*p
            assert choose(r,p,W,b)==((2,2) if bit else None)
            r,p,W=p,q,W+alternate(q-1,r,p,q)
            stats['schedule_positions']+=1
        stats['schedules']+=1
    rows=['prefix_after_0\tr\tp\tW\tb_min\tb_max\tnearest\tb\tq\ta_min\ta_max']
    for path in [(200000,),(5,40000),(1,166666),(2,90909),(3,62500)]:
        r,p,W=prefix(path);l,h,j=selector(r,p,W)
        for b in [1,2,j-1,j,j+1]:
            a,u=choose(r,p,W,b) or (0,0)
            rows.append('\t'.join(map(str,(','.join(map(str,(5,)+path)),r,p,W,l,h,j,b,b*p+r,a,u))))
    save('examples.tsv','\n'.join(rows)+'\n')
    assert stats['prefixes']==3110 and stats['schedules']==256
    stats['mismatches']=0
    save('tests110.json',json.dumps(dict(stats),indent=2)+'\n')
    print(dict(stats))
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    limit_pc();tests()

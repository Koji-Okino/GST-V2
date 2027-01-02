"""Second local check by explicit budget updates and small all-error-position replays."""
from pathlib import Path
from itertools import combinations,product
from collections import Counter
from math import comb
import sys,json
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT))
D=ROOT/'data'

def alternate(n):
    table={}
    for line in (D/f'rules{n}.tsv').read_bytes().splitlines():
        h,q,*v=map(int,line.split())
        key=h,tuple(v)
        assert key not in table and len(v)==n
        table[key]=q
    root=(12,(-6,)*n) if n==23 else (2,(-5,)*n)
    assert root in table
    visits=Counter();bound=200**18*151**8
    lookup={z:200**(18+z)*151**(8-z) for z in range(-18,9)}
    for (h,v),q in table.items():
        assert h>=0 and all((h+x)%3==0 for x in v)
        if h==0:assert sum(x>=0 for x in v)<2
        if q<n:
            assert 1<=q
            transcripts=[[(q,True)],[(q,False)]]
        else:
            p=(q-n)//2;side=(q-n)%2
            assert h<3 and 0<=p<n
            assert max(v[:p]+v[p+1:])<=-2
            # Each pair (a,b) defines the comparison i<a, with answer b.
            first=(p+side,not side);opposite=(p+1-side,bool(side))
            transcripts=[[first],[(first[0],not first[1]),opposite]]
        for path in transcripts:
            # A row is affine in (d-h)/3. Verify at the least eligible
            # d for this path. Adding three calls raises each budget by one.
            d=h if h>=len(path) else h+3
            c=[(x+d)//3 for x in v]
            for cut,reply in path:
                c=[x-int((i<cut)!=reply) for i,x in enumerate(c)]
                d-=1
            raw=[3*x-d for x in c]
            raised=tuple(max(x,3*((-18+d+2)//3)-d) for x in raw)
            assert all(y>=x and (y-x)%3==0 for x,y in zip(raw,raised))
            if (d,raised) in table or (d,raised[::-1]) in table:visits['stored']+=1
            else:
                assert 4*sum(lookup[x] for x in raised)<7*bound
                visits['weighted']+=1
    assert sum(visits.values())==2*len(table)
    print(n,'budget replay:',dict(visits),flush=True)

def episodes():
    # Exhaust every reply pattern up to length 18 until the first crossing.
    # Count the mismatch charges on first side, pivot, other side from scratch.
    states=[(0,0,0,0,0,0)];modes=Counter()
    for t in range(1,19):
        nxt=[]
        for k,j,f,a,b,c in states:
            for outward in (False,True):
                left=k%2==0
                x=a+(left!=outward);y=b+outward;z=c+(left==outward)
                u=k+(not outward);w=j+outward;r=f+(outward and left)
                if u>2*w:
                    assert min(x,z)*3>=t-1
                    nxt.append((u,w,r,x,y,z));modes['unfinished']+=1
                elif u==0:
                    assert t==1 and (x,y,z)==(0,1,1)
                    modes['out']+=1
                elif u==2*w:
                    assert min(x,y,z)>=w and t==3*w
                    modes['even']+=1
                elif r:
                    assert u==2*w-1 and min(x,y,z)>=w and t==3*w-1
                    modes['odd_restart']+=1
                else:
                    assert u==2*w-1 and (x,y,z)==(2*w,w,w-1) and t==3*w-1
                    modes['odd_transfer']+=1
        states=nxt
    assert len(modes)==5
    print('Pivot prefixes to length 18:',dict(modes),flush=True)

def all_paths():
    from play120 import ordered
    for n,e in [(13,0),(13,1),(13,2),(13,3),(23,2),(23,3),(23,4)]:
        d=3*e+(5 if n==13 else 6);total=0;words=set()
        for i in range(n):
            initial=len(words)
            for k in range(e+1):
                for bad in combinations(range(d),k):
                    gen=ordered(n,e,n==23);q=next(gen);code=0
                    for t in range(d):
                        assert 0<=q<=n
                        a=(i<q)^(t in bad)
                        code=(code<<1)+int(a)
                        try:q=gen.send(a)
                        except StopIteration:
                            # Complete an early stop by the constant comparison i<0.
                            q=0
                    assert code not in words
                    words.add(code);total+=1
            assert len(words)-initial==sum(comb(d,k) for k in range(e+1))
        print(n,e,d,total,'disjoint target/error-position words',flush=True)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    from rectangles import limit_pc
    limit_pc()
    for n in (13,23):alternate(n)
    episodes()
    if '--paths' in sys.argv:all_paths()

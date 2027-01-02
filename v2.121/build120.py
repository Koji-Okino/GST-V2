"""Construct candidate comparison strategies. Correctness is checked by certify120.py."""
from pathlib import Path
from math import comb
from functools import lru_cache
from fractions import Fraction
import sys
from rectangles import limit_pc
ROOT=Path(__file__).resolve().parent
def normalize(t):
    floor=-18+(t[0]+18)%3
    s=tuple(max(floor,x) for x in t)
    return min(s,s[::-1])
@lru_cache(None)
def weight(c):
    v=Fraction(200,151)**c * (200*151)**30
    assert v.denominator==1
    return int(v)
def mass(s):return sum(map(weight,s))
V=[[sum(comb(d,k) for k in range(b+1)) for b in range(21)] for d in range(15)]
@lru_cache(50000)
def plausible(a,l):
    if sum(a[:3])>-6:return False
    for d in range(l,15,3):
        if a[1]+d<0:continue
        if (a[0]+d)//3+(a[1]+d)//3+1>d:return False
        if sum(V[d][(v+d)//3] for v in a if v+d>=0)>2**d:return False
    return True
def candidates(s,l):
    n=len(s)
    def moves():
        for j in range(1,n):
            yield j,tuple(x+(1 if i<j else -2) for i,x in enumerate(s)),tuple(x+(1 if i>=j else -2) for i,x in enumerate(s))
        if l<3:
            for j in range(n):
                if max(s[:j]+s[j+1:])>-2:continue
                for side in (0,1):
                    mask=[i>j if side else i<j for i in range(n)]
                    yield n+2*j+side,tuple(x+(1 if mask[i] else -2) for i,x in enumerate(s)),tuple(x+(-1 if i==j else -4 if mask[i] else 2) for i,x in enumerate(s))
    for q,a,b in moves():
        da=l-1;db=l-1-int(q>=n)
        if da<0:da+=3
        if db<0:db+=3
        if not plausible(tuple(sorted(a,reverse=True)),da) or not plausible(tuple(sorted(b,reverse=True)),db):continue
        ma=mass(a);mb=mass(b)
        yield 10*max(ma,mb)+min(ma,mb),q,da,a,db,b
def build(n,C,l):
    queue=[(l,(-C,)*n)];seen=set(queue);lines=[]
    for lo,s in queue:
        if 4*mass(s)<7*weight(0):continue
        _,q,la,a,lb,b=min(candidates(s,lo))
        lines.append([lo,q,*s])
        for k in [(la,normalize(a)),(lb,normalize(b))]:
            if k not in seen:seen.add(k);queue.append(k)
        if len(queue)>150000:raise RuntimeError('search limit')
    print(n,'rows',len(lines),'frontier included',len(queue),'first action',lines[0][1],flush=True)
    return ''.join('\t'.join(map(str,row))+'\n' for row in lines)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Assertions required')
    limit_pc();assert sys.argv[1:] in ([],['--write'])
    for params in [(13,5,2),(23,6,12)]:
        name=ROOT/'data'/('rules%d.tsv'%params[0])
        data=build(*params).encode('ascii')
        if sys.argv[1:]:name.write_bytes(data)
        else:assert name.read_bytes()==data

"""Local proof checker. No search heuristics, external packages or floating point."""
from pathlib import Path
from collections import Counter, deque
from fractions import Fraction
from functools import lru_cache
import sys,json
from rectangles import limit_pc
D=Path(__file__).resolve().parent/'data'
X=Fraction(151,200); B=X**3; R=1/(1+X+X**2)
def constants():
    assert R<Fraction(1,2) and 1-R*(1-B)==X and B+R*(1-B)<=X
    assert 1+R*(1-B)**2/B<=1/X and X**2+X**3>1
    assert Fraction(7,4)<2 and Fraction(7,4)*R<X

def load(n):
    rows={}
    for line in (D/f'rules{n}.tsv').read_text(encoding='ascii').splitlines():
        l,q,*s=map(int,line.split('\t'))
        assert len(s)==n and (l,tuple(s)) not in rows
        rows[l,tuple(s)]=q
    return rows

@lru_cache(30000)
def exact_mass(sorted_s):return sum((X**(-z) for z in sorted_s),Fraction())
def normalized(l,c):
    # Smallest integer at least -18 in the proper residue class, or c_i if larger.
    lower=-18+((-l)%3)
    z=tuple(max(lower,v) for v in c)
    return (l,min(z,z[::-1]))
def children(s,q):
    n=len(s)
    if 1<=q<n:
        yes=tuple(1 if i<q else 0 for i in range(n))
        return [(1,tuple(z+1-3*int(v!=reply) for v,z in zip(yes,s))) for reply in (1,0)]
    assert n<=q<3*n
    j,side=divmod(q-n,2)
    assert all(s[i]<=-2 for i in range(n) if i!=j)
    # Directly charge the actual replies OUT and IN,OUT.
    L=[int(i>j if side else i<j) for i in range(n)]
    other=[int(i!=j and not L[i]) for i in range(n)]
    return [(1,tuple(z+1-3*(1-a) for z,a in zip(s,L))),
            (2,tuple(z+2-3*(a+1-b) for z,a,b in zip(s,L,other)))]
def verify(n,rows):
    constants()
    root={13:(2,(-5,)*13),23:(12,(-6,)*23)}[n]
    assert root in rows
    if n==23:assert rows[root]==11
    seen=set();front=set();todo=deque([root]);stats=Counter()
    while todo:
        key=todo.popleft()
        if key in seen:continue
        seen.add(key)
        l,s=key
        assert 0<=l<=12 and len(s)==n and all((l+z)%3==0 and -18<=z<=40 for z in s)
        assert s<=s[::-1]
        if l==0:assert sum(z>=0 for z in s)<=1
        q=rows[key]
        if q>=n:
            assert l<=2
            stats['pivot']+=1
        else:stats['cut']+=1
        for t,v in children(s,q):
            k=l-t
            while k<0:k+=3
            child=normalized(k,v)
            assert all((w+k)%3==0 for w in v)
            assert any(all(a<=b for a,b in zip(v,z)) for z in (child[1],child[1][::-1]))
            if child in rows:
                stats['row_edges']+=1
                todo.append(child)
            else:
                assert exact_mass(tuple(sorted(child[1])))<Fraction(7,4),(n,child)
                stats['tail_edges']+=1;front.add(child)
    assert set(rows)==seen
    assert stats['cut']+stats['pivot']==len(rows)
    assert stats['row_edges']+stats['tail_edges']==2*len(rows)
    return dict(n=n,rows=len(rows),distinct_weighted_tails=len(front),**stats)

def negative(n):
    base=load(n);i=0
    def reject(rows):
        nonlocal i
        try:verify(n,rows)
        except (AssertionError,KeyError):i+=1;return
        raise AssertionError('mutant accepted')
    head=next(iter(base))
    for key in (head,next(k for k in base if k!=head)):
        m=base.copy();del m[key];reject(m)
    m=base.copy();m[head]=0;reject(m)
    m=base.copy();m[head]=3*n;reject(m)
    m=base.copy();m[0,(0,)*n]=1;reject(m)
    return i
def main():
    ans=[verify(n,load(n)) for n in (13,23)]
    print(json.dumps(ans,indent=2))
    print('Rejected corrupted certificates:',sum(negative(n) for n in (13,23)))
    out=D/'certificate120.json'
    if sys.argv[1:]==['--write']:out.write_text(json.dumps(ans,indent=2)+'\n',encoding='ascii')
    else:assert ans==json.loads(out.read_bytes())
    print('PASS: all explicit successor bounds, depth-zero cases and exact weighted tails.')
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Run without -O')
    limit_pc();main()

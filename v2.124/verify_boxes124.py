"""Check simultaneous induction on 36 labels by exact arithmetic, without the search."""
import gzip,sys
from collections import Counter,deque
from fractions import Fraction
from verify_joint124 import partition36,blocks,refines,DATA,AB,limit_pc,json
boxes=[(0,22),(13,33),(16,36)]
def root(lo,hi):
    return (11,tuple(-5 if lo<=i<hi else -8 for i in range(36)))
def init():
    x=Fraction(151,200);beta=x**3;r=1/(1+x+x*x)
    assert r<Fraction(1,2) and 1-r*(1-beta)==x and beta+r*(1-beta)<=x
    assert 1+r*(1-beta)**2/beta<=1/x and Fraction(7,4)*r<x and Fraction(7,4)<2
    assert x**3+x**2>1 and 6*x**5<Fraction(7,4)
    menus=[set(w) for w in json.loads((DATA/'repertoires123.json').read_bytes())['minimal_sets'] if 81 in w]
    assert len(menus)==216
    fixed=(86,89,90,91,92,94,97,108,110,118)
    moves={k:blocks(k) for k in [*range(-12,0),*range(1,23)]}
    moves.update({q:partition36(q) for q in fixed})
    for p in menus:
        assert set(fixed)<=p
        for b in list(moves.values())+[[2**k-1,2**36-2**k] for k in range(1,36)]:
            assert any(refines(partition36(q),b) for q in p)
    starts=set(range(81,119))-{82,83,87,96,99}
    rootsets=[sum(1<<i for i,c in enumerate(v) if c==-5) for l,v in [root(lo,hi) for lo,hi in boxes]]
    for q in starts:
        for r0 in partition36(q):assert any(r0&m==r0 for m in rootsets)
    actual={r0 for q in starts for r0 in partition36(q)}
    assert {u for u in actual if not any(v!=u and u&v==u for v in actual)}==set(rootsets)
    assert [[q for q in sorted(starts) if r in partition36(q)] for r in rootsets]==[[81],[85],[101]]
    print('PASS physical actions, all 35 ordered cuts,',len(starts),'first types, maximal blocks from 81,85,101',flush=True)
    return moves
def replay(moves,lo,hi,floor=-21):
    path=DATA/f'box124_{lo}_{hi}.tsv.gz'
    if lo==-1:
        path=DATA/'start91.tsv.gz'
        initial=[(2,tuple(-5 if m>>i&1 else -8 for i in range(36))) for m in partition36(91)]
    else:initial=[root(lo,hi)]
    rows={}
    with gzip.open(path,'rt',encoding='ascii') as src:
        for line in src:
            l,k,*s=map(int,line.split())
            assert len(s)==36 and 0<=l<=11 and all(floor<=v<=40 and (l+v)%3==0 for v in s)
            key=(l,tuple(s))
            assert key not in rows and (l!=0 or sum(v>=0 for v in s)<=1)
            assert k in moves or 200<=k<272
            rows[key]=k
    print('Read',len(rows),'rows',flush=True)
    scale=200**(-floor)*151**40
    weights={c:200**(c-floor)*151**(40-c) for c in range(floor,41)}
    assert all(Fraction(w,scale)==Fraction(200,151)**c for c,w in weights.items())
    todo=deque(initial);seen=set(todo);counts=Counter()
    while todo:
        key=todo.popleft()
        l,s=key;k=rows[key]
        if k<200:
            counts['ordinary']+=1
            if k==9:counts['mandatory81']+=1
            edges=[(1,tuple(v+(1 if m>>i&1 else -2) for i,v in enumerate(s))) for m in moves[k]]
        else:
            counts['pivot']+=1
            j,side=divmod(k-200,2)
            assert l<=2 and all(i==j or v<=-2 for i,v in enumerate(s))
            first=sum(1<<i for i in range(36) if (i>j if side else i<j))
            other=AB-first-(1<<j)
            edges=[]
            for replies in [(first,),(AB-first,other)]:
                v=s
                for m in replies:v=tuple(w+(1 if m>>i&1 else -2) for i,w in enumerate(v))
                edges.append((len(replies),v))
        for t,v in edges:
            n=l-t if l>=t else l-t+3
            lower=floor+((-n-floor)%3)
            z=tuple(max(lower,b) for b in v)
            dest=(n,z)
            if dest in rows:
                counts['row_edges']+=1
                if dest not in seen:seen.add(dest);todo.append(dest)
            else:
                assert 4*sum(weights[i] for i in z)<7*scale,(key,k,dest)
                counts['weighted_exits']+=1
    assert len(seen)==len(rows)
    print('PASS all reachable',len(seen),dict(counts),flush=True)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    limit_pc();moves=init()
    for lo,hi in boxes:replay(moves,lo,hi)
    print("Additional check for start 91",flush=True)
    replay(moves,-1,-1)

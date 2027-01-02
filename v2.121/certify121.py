"""Root at the worst admissible binary cut. Exact replay using integer budgets."""
from certify120 import load,constants,children,normalized,exact_mass,D
from rectangles import limit_pc
from collections import Counter,deque
from fractions import Fraction
from functools import lru_cache
import json,sys
ROOT=(11,(-8,)*3+(-5,)*20)

@lru_cache(None)
def extra():
    out={}
    for line in (D/'extra23.tsv').read_text(encoding='ascii').splitlines():
        h,q,*v=map(int,line.split('\t'))
        k=h,tuple(v)
        assert k not in out and len(v)==23
        out[k]=q
    return out

def verify(rows):
    constants()
    old=load(23)
    assert not rows.keys()&old.keys()
    todo=deque([ROOT]);seen=set();stats=Counter();tails=set();old_entries=set()
    while todo:
        key=todo.popleft()
        if key in seen:continue
        seen.add(key)
        l,s=key;q=rows[key]
        assert 0<=l<=11 and len(s)==23 and s<=s[::-1]
        assert all((z+l)%3==0 and -18<=z<=40 for z in s)
        if not l:assert sum(z>=0 for z in s)<=1
        if 1<=q<23:
            paths=(((q,True),),((q,False),))
            stats['cuts']+=1
        else:
            assert l<=2 and 23<=q<69
            j,side=divmod(q-23,2)
            assert max(s[:j]+s[j+1:])<=-2
            k=j+side
            paths=(((k,not side),),((k,bool(side)),(j+1-side,bool(side))))
            stats['pivots']+=1
        for path,(cost,v) in zip(paths,children(s,q),strict=True):
            assert cost==len(path)
            d=l if l>=cost else l+3
            b=[(x+d)//3 for x in s]
            for cut,left in path:
                b=[x-int((i<cut)!=left) for i,x in enumerate(b)]
                d-=1
            raw=tuple(3*x-d for x in b)
            assert v==raw
            raised=tuple(3*max(x,(d-18+2)//3)-d for x in b)
            assert all(y>=x and (y-x)%3==0 for x,y in zip(raw,raised))
            child=(d,min(raised,raised[::-1]))
            assert child==normalized(d,v)
            if child in rows:
                stats['new_edge']+=1;todo.append(child)
            elif child in old:
                stats['old_edge']+=1;old_entries.add(child)
            else:
                # Integer rescaling of sum (200/151)^z with z>=-18.
                hi=max(0,max(raised))
                assert 4*sum(200**(z+18)*151**(hi-z) for z in raised)<7*200**18*151**hi
                stats['weighted_edge']+=1;tails.add(child)
    assert seen==rows.keys()
    assert sum(stats[x] for x in ('new_edge','old_edge','weighted_edge'))==2*len(rows)
    return dict(rows=len(rows),edges=2*len(rows),**stats,distinct_weighted=len(tails),distinct_old=len(old_entries))
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    limit_pc()
    obj=verify(extra())
    print(obj,flush=True)
    fn=D/'certificate121.json'
    if sys.argv[1:]==['--write']:fn.write_text(json.dumps(obj,indent=2)+'\n',encoding='ascii')
    else:assert json.loads(fn.read_bytes())==obj
    for q in (0,69,23,1):
        edit=dict(extra());edit[ROOT]=q
        try:verify(edit)
        except (AssertionError,KeyError):pass
        else:raise AssertionError('corrupted root accepted')
    print('PASS: two forms of each transition and four corrupted-root controls.')


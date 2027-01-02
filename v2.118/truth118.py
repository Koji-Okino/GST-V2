"""Recompute representative observations from all 70 continued-fraction histories."""
from mix116 import *
from count_code import history,advance,choose
from recover114 import prefix
import gzip
@lru_cache(None)
def actual(s,t,c):
    a=history(prefix(s,1003944))
    l,u=choose(*advance(*a,c),1)
    if t=='I':return f'{l},{u}'
    if t=='w':return str(u-l+1)
    assert t=='D'
    x,y=choose(*advance(*a,c+1),1)
    return str(y-x-u+l)
def labels():
    for q in Q:
        words=[]
        for g in classes:
            z={actual(s,q['kind'],q['c']) for s in g}
            assert len(z)==1
            words.append(z.pop())
        assert words==q['answers']
        blocks=sorted(sum(1<<i for i,a in enumerate(words) if a==x) for x in set(words))
        assert tuple(blocks)==q['blocks']

"""Verify the winning graphs without the minimax search. Negative children encode leaves."""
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
def load(e):
    return json.loads(gzip.decompress((DATA/f'plan{e}.json.gz').read_bytes()))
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
def verify(e):
    plan=load(e)
    cap=3*e+5+int(e>=2)
    reach={len(plan)-1:((0,)*e+(ALL,),0,1)}
    hist=Counter();kinds=Counter();arcs=0
    for index in range(len(plan)-1,-1,-1):
        z,depth,ways=reach.pop(index)
        assert depth<cap
        m=sum(z)
        assert m.bit_count()>=2
        q,*nexts=plan[index]
        assert 0<=q<len(Q)
        P=Q[q];kinds[P['kind']]+=1
        blocks=[x for x in P['blocks'] if x&m]
        assert len(nexts)==len(blocks)>=2
        for mask,nxt in zip(blocks,nexts):
            arcs+=1
            v=tuple((x&mask)|(y&~mask) for x,y in zip(z,z[1:]+(0,)))
            if nxt<0:
                i=-1-nxt
                assert 0<=i<n and sum(v)==1<<i
                hist[depth+1]+=ways*len(classes[i])
            else:
                assert nxt<index
                if nxt in reach:
                    vv,dp,ct=reach[nxt];assert vv==v and dp==depth+1
                else:ct=0
                reach[nxt]=v,depth+1,ct+ways
    assert not reach and max(hist)==cap
    return dict(e=e,depth=max(hist),nodes=len(plan),edges=arcs,types=dict(kinds),paths=sum(hist.values()),depths={str(k):v for k,v in sorted(hist.items())})
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    limit_pc();labels()
    rows=[]
    for e in range(7):
        row=verify(e);rows.append(row);print(row,flush=True)
    if sys.argv[1:]==['--write']:(DATA/'plans117.json').write_bytes((json.dumps(rows,indent=2)+'\n').encode())
    else:assert rows==read('plans117')

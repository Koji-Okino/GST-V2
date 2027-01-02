"""Check all simultaneous induction rows for the crossing interval at c=1."""
from certify120 import *
def check():
    assert load(13)[(2,(-5,)*13)]==24
    print('13 labels',verify(13,load(13)))
    roots=[normalized(10,tuple(-4-3*(i>=9)-3*((i<15)!=v) for i in range(23))) for v in (True,False)]
    rows={}
    for line in (D/'after81.tsv').read_text().splitlines():
        l,q,*a=map(int,line.split());key=l,tuple(a)
        assert key not in rows and len(a)==23
        rows[key]=q
    todo=deque(roots);seen=set();cnt=Counter()
    while todo:
        key=todo.popleft()
        if key in seen:continue
        seen.add(key);l,s=key;q=rows[key]
        assert 0<=l<=10 and all(-18<=x<=40 and (x+l)%3==0 for x in s) and s<=s[::-1]
        if l==0:assert sum(x>=0 for x in s)<=1
        if q>=23:
            assert l<=2 and q<69
            cnt['pivot']+=1;j,v=divmod(q-23,2)
            paths=[[(j+v,not v)],[(j+v,bool(v)),(j+1-v,bool(v))]]
        else:
            assert q>=1
            cnt['cut']+=1;paths=[[(q,True)],[(q,False)]]
        for path,(t,result) in zip(paths,children(s,q),strict=True):
            d=l if l>=t else l+3
            budgets=[(d+x)//3 for x in s]
            for k,left in path:
                budgets=[u-((i<k)!=left) for i,u in enumerate(budgets)];d-=1
            assert len(path)==t and tuple(3*u-d for u in budgets)==result
            dest=normalized(d,result)
            if dest in rows:
                cnt['table']+=1;todo.append(dest)
            else:
                cnt['weighted']+=1;assert exact_mass(tuple(sorted(dest[1])))<Fraction(7,4)
    assert seen==rows.keys() and len(seen)==15313
    print('PASS after 81 then 94',len(seen),'rows',2*len(seen),'edges',dict(cnt))
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    limit_pc();check()

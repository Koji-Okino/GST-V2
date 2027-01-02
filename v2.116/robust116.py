"""Construct and check minimax query trees with at most one substitution."""
from adapt116 import *
from count_code import history,advance,choose
from recover114 import prefix
def indices(j,k):
    x=[]
    for a,b in Q[j]['runs']:
        x.extend(range(a,min(a+k-len(x),(b+1) if b is not None else a+k)))
        if len(x)==k:break
    return x
@lru_cache(None)
def actual(s,kind,c):
    h=history(prefix(s,1003944))
    l,u=choose(*advance(*h,c),1)
    if kind=='I':return f'{l},{u}'
    if kind=='w':return str(u-l+1)
    a,b=choose(*advance(*h,c+1),1)
    return str(b-a-u+l)
def design(tags,err,er,limit,oracle,unique=True):
    ids=list(labs(tags,dedup=False))
    caps={j:len(indices(j,limit)) for j in ids}
    @lru_cache(None)
    def test(s,t,d,r,used):
        if (s|t).bit_count()<=1:return -1
        if d<=r or oracle(s,t,d-r)==-2:return -2
        options=[];seen=set()
        for j in ids:
            if unique and used.count(j)>=caps[j]:continue
            L=tuple(sorted((s&b,t&b) for b in Q[j]['blocks'] if (s|t)&b))
            if len(L)<2 or L in seen:continue
            seen.add(L)
            branches=[(a,b|(s^a)) for a,b in L]
            def score(x):return x[0].bit_count()*(d-r)+x[1].bit_count()
            branches.sort(key=score,reverse=True)
            options.append((score(branches[0]),-len(branches),j,branches))
        for _,_,j,branches in sorted(options):
            nxt=tuple(sorted(used+(j,))) if unique else ()
            if r and test(s,t,d-1,r-1,nxt)==-2:continue
            if all(test(a,b,d-1,r,nxt)>=-1 for a,b in branches):return j
        return -2
    start=(ALL,0) if err else (0,ALL)
    j=test(*start,limit,er,())
    print('minimax',tags,err,er,limit,j,test.cache_info(),flush=True)
    if j<0:return None
    def tree(s,t,d,r,used):
        if (s|t).bit_count()<=1:return first(s|t)
        q=test(s,t,d,r,used);kind=Q[q]['kind']
        c=indices(q,used.count(q)+1)[-1]
        nt=tuple(sorted(used+(q,))) if unique else ()
        ans={}
        for B in Q[q]['blocks']:
            if (s|t)&B:
                i=first(B&(s|t))
                a=actual(classes[i][0],kind,c)
                assert a not in ans
                ans[a]=tree(s&B,(t&B)|(s&~B),d-1,r,nt)
        if r:ans['?']=tree(s,t,d-1,r-1,nt)
        return [kind,c,ans]
    tr=tree(*start,limit,er,());test.cache_clear();return tr

def validate(tr,err,er,unique=True):
    depths=Counter();sizes=Counter()
    def traverse(t,seen):
        if type(t)==int:return
        k,c,b=t;assert not unique or (k,c) not in seen
        sizes[k]+=1
        for u in b.values():traverse(u,seen|{(k,c)})
    traverse(tr,set())
    def walk(t,i,s,l,r,depth):
        if type(t)==int:
            assert i==t;depths[depth]+=1;return
        k,c,b=t
        x=actual(s,k,c)
        fallback=next(iter(b))
        assert x in b and fallback!='?'
        walk(b[x],i,s,l,r,depth+1)
        if r:walk(b['?'],i,s,l,r-1,depth+1)
        if l:
            for a,v in b.items():
                if a!=x and a!='?':walk(v,i,s,l-1,r,depth+1)
            walk(b[fallback],i,s,l-1,r,depth+1)
    for i,L in enumerate(classes):
        for s in L:walk(tr,i,s,err,er,0)
    return dict(max_depth=max(depths),expanded_paths=sum(depths.values()),depths=dict(sorted(depths.items())),nodes=dict(sizes))
def run():
    result={}
    for e in [0,1]:
        _,base,oracle=adaptive('DwI',e,limit=8)
        assert base==(8 if e else 5)
        for r in range(4-2*e):
            t=design('DwI',e,r,base+r,oracle)
            assert t
            checks=validate(t,e,r)
            print(checks,flush=True)
            result[f'{e},{r}']=dict(info=checks,tree=t)
        if e:
            t=design('DI',1,0,8,oracle)
            result['DI']=dict(info=validate(t,1,0),tree=t)
        oracle.cache_clear()
    return result
if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    limit_pc();v=run()
    b=(json.dumps(v,separators=(',',':'))+'\n').encode('ascii')
    p=DATA/'trees116.json'
    if sys.argv[1:]==['--write']:p.write_bytes(b)
    else:assert b==p.read_bytes()

from mix116 import *
def strong(tags):
    main=columns(tags)
    return [q for q in main if not any(q!=r and all(any(a&b==a for b in Q[q]['blocks']) for a in Q[r]['blocks']) for r in main)]
def adaptive(tags,err,unique=False,limit=14):
    ids=strong(tags) if not unique else list(labs(tags,dedup=False))
    cap={q:min(limit,sum((b or 10**9)-a+1 for a,b in Q[q]['runs'])) for q in ids}
    M=max(len(Q[q]['blocks']) for q in ids)
    @lru_cache(None)
    def solve(s,t,d,used=()):
        if (s|t).bit_count()<=1:return -1
        if d<1 or s.bit_count()*(1+d)+t.bit_count()>M**d:return -2
        if s and (d<=1 or (d<=2 and s.bit_count()>1)):return -2
        options=[];seen=set()
        for j in ids:
            if unique and used.count(j)>=cap[j]:continue
            L=tuple(sorted((s&b,t&b) for b in Q[j]['blocks'] if (s|t)&b))
            if len(L)<2 or (not unique and L in seen):continue
            seen.add(L)
            branches=[(a,b|(s^a)) for a,b in L]
            def score(x):return x[0].bit_count()*d+x[1].bit_count()
            branches.sort(key=score,reverse=True)
            if score(branches[0])>M**(d-1):continue
            options.append((score(branches[0]),-len(branches),j,branches))
        for _,_,j,branches in sorted(options):
            nxt=tuple(sorted(used+(j,))) if unique else ()
            if all(solve(a,b,d-1,nxt)>=-1 for a,b in branches):return j
        return -2
    start=(ALL,0) if err else (0,ALL)
    for d in range(1,limit+1):
        q=solve(*start,d)
        print(tags,err,unique,d,q,solve.cache_info(),flush=True)
        if q>=0:break
    return q,d,solve
if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    limit_pc()
    for e in [0,1]:
        q,d,oracle=adaptive('DwI',e,limit=8)
        assert q>=0 and d==5+3*e
        oracle.cache_clear()

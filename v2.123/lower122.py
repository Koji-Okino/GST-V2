"""Search and verify liftable lower certificates on 23 labels."""
from game122 import *
from collections import Counter
import sys
def maximal(banned):
    by={}
    for q in range(122):
        if q!=banned:by.setdefault(tuple(sorted(partition(q))),q)
    return {q:p for p,q in by.items() if not any(p!=r and finer(r,p) for r in by)}
def base(q,e):
    return max(start(q,e),key=lambda a:a[-1].bit_count())
def generate(e,banned,roots):
    ps=maximal(banned);Z=zones(ps.values())
    V=[[sum(comb(d,j) for j in range(i+1)) for i in range(e+1)] for d in range(3*e+6)]
    def terminal(a,d,lost):
        m=sum(a)
        for z in Z:
            n=(m&z).bit_count()
            if n<2 or (n==2 and not lost&z):continue
            if n>=3 and sum((x&z).bit_count()*w for x,w in zip(a,V[d]))>2**d:return True
            count=3;t=0
            for i in range(e,-1,-1):
                u=min(count,(a[i]&z).bit_count());count-=u;t+=u*i
                if not count:break
            if t+2-count>d:return True
        return False
    memo={}
    def lose(a,d):
        if sum(a).bit_count()<3 or not d:return False
        if (d,a) in memo:return memo[d,a] is not None
        pending=[];seen=set()
        for p in ps.values():
            b=tuple(sorted(x&sum(a) for x in p if x&sum(a)))
            if len(b)<2 or b in seen:continue
            seen.add(b);opts=[]
            for r in b:
                c=child(a,r)
                if terminal(c,d-1,a[0]&~r):break
                opts.append((sum((d+1)**i*x.bit_count() for i,x in enumerate(c)),c))
            else:pending.append((max(opts)[0],-len(b),sorted(opts,reverse=True)))
        linked=[]
        for _,_,opts in sorted(pending):
            for w,c in opts:
                if lose(c,d-1):linked.append((d-1,c));break
            else:
                memo[d,a]=None;return False
        memo[d,a]=linked;return True
    used=set()
    def visit(row):
        if row in used:return
        used.add(row)
        for j in memo[row]:visit(j)
    for q in roots:
        a=base(q,e);d=3*e+5
        verdict=lose(a,d)
        print('root',q,e,'banned',banned,'loses',verdict,'tested',len(memo),flush=True)
        assert verdict;visit((d,a))
    return [[d,*a] for d,a in sorted(used)]
CASES=[(3,None,[96]),(4,None,[99,87])]
if __name__=='__main__':
    limit_pc()
    for e,b,qs in CASES:
        rows=generate(e,b,qs)
        print('rows',len(rows),flush=True)
        (D/f'lower_{e}_{b or 0}.json').write_text(json.dumps(rows,separators=(',',':'))+'\n')

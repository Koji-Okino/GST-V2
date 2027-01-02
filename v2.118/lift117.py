from search117 import *
R=((1<<35)-(1<<13))
zones=[(1<<j)-(1<<i) for i,j in [(13,29),(14,30),(17,31),(19,33),(21,35),(22,36)]]
def suc(a,b):return tuple((x&b)|(y&~b) for x,y in zip(a,a[1:]+(0,)))
def span(k,d):return sum(comb(d,x) for x in range(k+1))
def trial(e,root,depth):
 zones2=zones
 print('zones',len(zones2),flush=True)
 w=[[span(i,d) for i in range(e+1)] for d in range(depth+1)]
 def term(a,d,lost=0):
    m=sum(a)
    for p in zones2:
        n=(p&m).bit_count()
        if n<2 or (n==2 and not p&lost):continue
        if sum((x&p).bit_count()*v for x,v in zip(a,w[d]))>1<<d:return True
        z=3;t=0
        for k in range(e,-1,-1):
            h=min((a[k]&p).bit_count(),z);t+=k*h;z-=h
            if not z:break
        if t+2-z>d:return True
    return False
 @lru_cache(None)
 def lose(a,d):
    m=sum(a)
    if m.bit_count()<3 or d==0:return False
    opts=[];seen=set()
    for q,P in parts.items():
        blocks=tuple(sorted(b&m for b in P if b&m))
        if len(blocks)<=1 or blocks in seen:continue
        seen.add(blocks)
        br=[]
        for b in blocks:
            c=suc(a,b)
            if term(c,d-1,a[0]&~b):break
            score=sum(x.bit_count()*v for x,v in zip(c,w[d-1]))
            br.append((score,c))
        else:
            br.sort(reverse=True)
            opts.append((br[0][0],-len(br),q,br))
    for _,_,q,br in sorted(opts):
        if not any(lose(c,d-1) for _,c in br):return False
    return True
 start=(0,)*e+(root,)
 now=time.time()
 print('lift',e,depth,root,lose(start,depth),lose.cache_info(),time.time()-now,flush=True)
 return start,lose,term

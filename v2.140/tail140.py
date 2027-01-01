"""First-hit prefix counts for the two extremal lower boundary endpoints."""
from budget import cap,ROOT
from peaks139 import graph,counts,put,exponent
from collections import Counter
import sys,json
def main():
    cap()
    layers,adj,N,d,K,total=graph(367);F=counts(adj,N,d)
    out=[];old=None;sets=[];ntest=0
    for m in range(1,11):
        base=33*m
        band={i:x for level in layers[base:base+34] for x,i in level.items()}
        sub={i:[j for j in adj[i] if d[j]+1==d[i]] for i in band if base<N[i]<base+33}
        E={i:x[2]+x[3] for i,x in band.items() if N[i] in (base,base+33)}
        order=sorted(sub,key=d.__getitem__)
        for i in order:E[i]=max(E[j] for j in sub[i])
        rows=[];match=set();tally=[]
        for color,coord in [('A',3),('B',5)]:
            c={i:int(N[i]==base and x[2]==m and x[coord]==0) for i,x in band.items() if N[i] in (base,base+33)}
            for i in order:
                a=[c[j] for j in sub[i]]
                c[i]=sum(a) if all(a) else 0
            good=0;such=[]
            for i,v in c.items():
                if not v or N[i]==base:continue
                x=band[i];r=N[i]-base;assert E[i]>=m
                row=(color,r,K[i][1],x[2]-m,x[coord],v)
                rows.append(row);such.append(row)
                if v==1<<exponent(r):
                    assert i not in match
                    good+=1;match.add(i)
            tally.append([color,len(such),good,min(t[3] for t in such),max(t[3] for t in such),max(t[4] for t in such),max(t[5] for t in such)])
        actual={i for i in band if N[i]>base and E[i]>=m and sum(F[i])==1<<(m+exponent(N[i]))}
        assert match==actual and len(match)==460
        assert len(rows)==len(set(rows))==634
        if old is not None:assert old==sorted(rows)
        old=sorted(rows);out.append(tally);ntest+=len(sub)
    assert all(t==out[0] for t in out)
    put('tail140.json',dict(columns=['color','r','type','p_minus_m','ell_for_A_or_w_for_B','prefixes'],rows=[list(z) for z in old],summary=out[0],checked_interior_centers=ntest))
    print('PASS all 10 blocks, two extremal endpoint tables,',ntest,'interior centers',out[0])
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    assert sys.argv[1:] in ([],['--write'])
    main()

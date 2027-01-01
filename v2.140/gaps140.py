"""Check two block gaps and the first four values at exactly 33m+3 tickets."""
from budget import cap
from peaks139 import graph,counts,exponent,ORDERS,put
from collections import Counter
import sys

def main():
    cap()
    layers,adj,N,D,_,_=graph(367)
    F=counts(adj,N,D)
    whole=[];single=[];witness=[]
    for m in range(1,11):
        H=Counter();T=Counter();rows={}
        for n in range(33*m+1,33*m+34):
            for x,i in layers[n].items():
                q,rem=divmod(sum(F[i]),1<<exponent(n))
                assert not rem and q>0
                H[q]+=1
                if n==33*m+3:
                    T[q]+=1
                    if m==10 and q<=180:
                        rows[q]=dict(p=x[2],ell=x[3],start={o:t for o,t in zip(ORDERS,x) if t},
                                     D=D[i],B_exponent=exponent(n),Q=q,counts=list(F[i]))
        first=sorted(H.items())[:5]
        if m>=3:assert first==[(1,260),(2,37),(3,1),(4,2),(2*m,227)]
        four=sorted(T.items())[:4]
        if m>=6:assert four==[(1,1),(2*m,1),(4*m,1),(2*m*(m-1),1)]
        whole.append(dict(m=m,movable=sum(H.values()),first_five=first))
        single.append(dict(N=33*m+3,movable=sum(T.values()),first_four=four))
        if m==10:
            witness=[rows[q] for q in sorted(rows)]
            assert [(u['p'],u['ell']) for u in witness]==[(0,0),(1,0),(0,1),(2,0)]
            assert all(u['D']==333 and u['counts']==[u['Q']<<61] for u in witness)
            assert sum(n for q,n in H.items() if q<=162)==893 and H[162]==1
            assert min(q for q in H if q>162)==180 and H[180]==227
            band=[[q,n] for q,n in sorted(H.items()) if q<=180]
    put('gaps140.json',dict(blocks=whole,layers=single,block10_through_180=band,examples333=witness))
    print('PASS block minima and gaps, 331..363 through 180',band)
    print('PASS single layers',single)
    print('PASS 333-ticket witnesses',witness)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    assert sys.argv[1:] in ([],['--write'])
    main()

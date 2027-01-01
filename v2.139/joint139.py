"""Check the joint (R,G,P) formulas on fifteen blocks and the first radius-five reduction."""
from collections import Counter
import sys
from budget import cap
from query138 import db,rows
from solve138 import items,signature,put,CORE,ORDERS
from peaks139 import code

def counts(m):
    t=m*(m+1)//2
    return {(0,0,'0'):507*m*m+1225*m+761-13*(m==0),
            (0,0,'01'):(83*m*m+153*m+76)//2-(m==0),
            (0,0,'013'):t,(0,0,'02'):(7*m*m+19*m+12)//2,
            (0,2,'1'):(31*m*m+89*m+56)//2,(0,4,'1'):4*m*m+12*m+6,
            (1,0,'1'):40*m*m+103*m+74-18*(m==0),
            (1,0,'12'):m+2-(m==0),(1,0,'124'):t,(1,2,'2'):(3*m*m+9*m+4)//2,
            (2,0,'2'):3,(3,0,'3'):1,(4,0,'4'):4-(m==0)}

def boundary():
    # Traverse all legal signed steps to depth five at m=20 on both sides.
    labels=db()[1]
    def build(m):
        layers={}
        for n in range(33*m+21,33*m+32):
            layer={}
            for x,k in items(n):
                key,lin=signature(n,k)
                h,g,c=labels[key]
                if h>=0:layer[x]=(key,n+2*(lin+c))
            layers[n]=layer
        return layers
    big,small=build(20),build(19)
    cid=[ORDERS.index(o) for o in CORE]
    n=33*20+26
    cases=Counter()
    total=edges=0
    for x in big[n]:
        p,l,w=(x[i] for i in cid[1:4])
        d=p-20
        u=2 if d>=8 else 0 if d<=-7 else 1
        cases[u]+=1
        v=min(2-u,max(0,l-7));z=2-u-v
        assert z<=max(0,w-6)
        y=list(x)
        for i,t in zip(cid,(9,u,v,z,5+2*z+v,9+u,4+u+v)):y[i]-=t
        todo={(x,tuple(y))}
        seen=set()
        for depth in range(6):
            nxt=set()
            for a,b in todo-seen:
                seen.add((a,b));total+=1
                h=sum(a);assert sum(b)==h-33
                k1,d1=big[h][a];k2,d2=small[h-33][b]
                assert k1==k2 and d1-d2==(37 if u==2 else 33)
                if depth==5:continue
                for step in (-1,1):
                    A=big[h+step];B=small[h-33+step]
                    for i in range(24):
                        l1=a[:i]+(a[i]+step,)+a[i+1:]
                        l2=b[:i]+(b[i]+step,)+b[i+1:]
                        assert (l1 in A)==(l2 in B)
                        if l1 in A:
                            edges+=1;nxt.add((l1,l2))
            todo=nxt
    return dict(m=20,starts=len(big[n]),starts_by_u=list(sorted(cases.items())),paired_states_by_start=total,directed_legal_steps_by_start=edges)

def main():
    cap()
    labels=db()[1];P={a[:6]:code(a[6]) for a in rows('peaks139.csv')}
    blocks=[]
    for m in range(15):
        c=Counter()
        for n in range(m*33+1,m*33+34):
            for x,t in items(n):
                k,_=signature(n,t)
                if k in P:
                    h,g,_=labels[k];c[h,2*g,P[k]]+=1
        expected=counts(m)
        assert set(c)<=set(expected) and all(c[k]==v for k,v in expected.items())
        blocks.append([[*k,c[k]] for k in sorted(expected)])
    r=boundary()
    put('joint139.json',dict(blocks=blocks,radius_five=r))
    print('PASS 195 joint counts and first radius-five translation',r)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    assert sys.argv[1:] in ([],['--write'])
    main()

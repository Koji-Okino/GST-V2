"""Integer certificates for every distance, with and without repeated queries."""
from fractions import Fraction as F
from robust116 import *
from itertools import chain
from math import comb
pairs=list(combinations(range(n),2))
fixed_data=read('fixed116')
sizes={'D':[24,41],'w':[18],'I':[17],'Dw':[18,34,55],'DI':[17,33,52],
       'wI':[17,34],'DwI':[17,32,49,68]}
def repeat_cost(tag,k):
    p,h=divmod(k,2)
    return dict(D=41*p+24*h,w=18*k,I=17*k,Dw=17*k+h,DI=16*k+h,wI=17*k,DwI=16*k+h)[tag]
def plan(tag,k,repeat=False):
    if k<1:raise ValueError('positive distance required')
    if repeat:
        root='I' if tag=='wI' else 'DI' if tag=='DwI' else tag
        once=fixed_data[root+'1']['plan']
        if root in 'wI':return [(Q[j]['kind'],Q[j]['c']) for j in once]*k
        twice=fixed_data[root+'2']['plan'] if root!='DI' else [next(i for i in labs('DI',dedup=False) if all(any(a&b==a for b in Q[q]['blocks']) for a in Q[i]['blocks'])) for q in fixed_data['DwI2']['plan']]
        return [(Q[j]['kind'],Q[j]['c']) for j in twice]*(k//2)+[(Q[j]['kind'],Q[j]['c']) for j in once]*(k%2)
    if k>len(sizes[tag]):raise ValueError('impossible without repetition')
    c=Counter(fixed_data[tag+str(k)]['plan'])
    return [(Q[j]['kind'],i) for j,count in c.items() for i in indices(j,count)]
def distance(L):
    v=[]
    for z in classes:
        a=tuple(actual(z[0],t,c) for t,c in L)
        assert all(tuple(actual(s,t,c) for t,c in L)==a for s in z)
        v.append(a)
    return min(sum(x!=y for x,y in zip(v[i],v[j])) for i,j in pairs)
def capacity(j,k):return len(indices(j,k))
def dual(tag,k):
    # Each queried column costs one. Charge excess dual load to its capacity.
    y=[(a,b,F(w)) for a,b,w in fixed_data[tag+str(k)]['dual']]
    assert all(0<=i<j<n and w>0 for i,j,w in y)
    price=k*sum(w for i,j,w in y)
    penalty=0
    for j in labs(tag,dedup=False):
        load=sum(w for a,b,w in y if separates(j,a,b))
        penalty+=max(0,load-1)*capacity(j,k)
    assert price-penalty==sizes[tag][k-1],(tag,k,price,penalty)
    return str(price),str(penalty)
def edges(tag):
    return {frozenset(q for q in strong_ids if separates(q,i,j)):(i,j)
            for strong_ids in [strong(tag)] for i,j in pairs}
def packing(tag,groups,extra):
    E=edges(tag)
    seen=set();w=[]
    for block in groups:
        assert not seen.intersection(block) and block
        seen.update(block);w.append(E[frozenset(block)])
    assert not seen.intersection(chain.from_iterable(extra))
    for block in extra:w.append(E[frozenset(block)])
    return w
def certificates():
    w={}
    for tag,k in [('w',18),('I',17)]:
        G=fixed_data[tag+'1']['packing'];assert len(G)==k
        w[tag]=packing(tag,G,[])
    G=[[i] for i in [7,10,11,12,13,15,18,25,27,29,30,35]]+[[0,1],[6,14],[8,34],[4,5,19,21]]
    A=[17,20,22,23,24,26];B=[31,33,36]
    assert len(set(A+B+[9]))==10 and len(G)==16
    w['D']=packing('D',G,list(combinations(A,2))+list(combinations(B,2))+[[i,9,j] for i in A for j in B])
    for tag in ['Dw','DI']:
        if tag=='Dw':
            G=[[7,44],[10,47],[11,48],[12,49],[13,50],[15,52],[18,55],[27,67],[29,69],[25,64,66],[30,70,72],[35,77,79],[0,4,39,42],[6,14,43,51],[8,34,45,76]]
            A=[20,57,58];C=[24,61,62];Z=[59,60]
        else:
            G=[[i] for i in [86,89,90,91,92,94,97,108,110]]+[[85,93],[106,107],[87,117],[118,120],[31,33,113,114]]
            A=[20,100];C=[24,104];Z=[102]
        B=[22];D=[23]
        assert len(set(A+B+C+D+Z))==len(A+B+C+D+Z) and len(G)==(15 if tag=='Dw' else 14)
        w[tag]=packing(tag,G,[A+B,D+C,B+D+Z,A+C+Z,A+D+Z,B+C+Z])
    return w
def run():
    cert=certificates()
    assert [len(strong(t)) for t in ('D','w','I','Dw','DI','DwI')]==[36,40,27,71,36,36]
    assert strong('DwI')==strong('DI') and strong('wI')==strong('I')
    # The only w and I offsets distinguishing 485 from 719 occur at 2123.
    H=[(Q[j]['kind'],Q[j]['runs']) for j in labs('DwI',dedup=False) if separates(j,0,1)]
    assert [(t,c) for t,L in H for a,b in L for c in range(a,b+1)]==[('D',2122),('D',2123),('w',2123),('I',2123)]
    print('packing witnesses', {k:len(v) for k,v in cert.items()})
    for tag,v in sizes.items():
        assert sum(sum(b-a+1 for a,b in L) for t,L in H if t in tag)==len(v)
        for k,z in enumerate(v,1):
            L=plan(tag,k);assert len(set(L))==len(L)==z and distance(L)==k
            assert all(t in tag for t,c in L)
            print(tag,k,z,dual(tag,k) if k>=2 else 'packing with parity')
        for k in (1,2):
            L=plan(tag,k,True)
            assert len(L)==repeat_cost(tag,k) and all(t in tag for t,c in L) and distance(L)>=k
    return cert
if __name__=='__main__':
    if not __debug__:raise RuntimeError('enable assertions')
    limit_pc();cert=run()
    out=dict(witness_class_pairs=cert,queries=Q,classes=classes,
             distinct={tag+str(k):plan(tag,k) for tag,v in sizes.items() for k in range(1,len(v)+1)},
             repeatable={tag+str(k):plan(tag,k,True) for tag in sizes for k in (1,2)})
    p=DATA/'witness116.json';b=(json.dumps(out,separators=(',',':'))+'\n').encode('ascii')
    if sys.argv[1:]==['--write']:p.write_bytes(b)
    else:assert b==p.read_bytes()

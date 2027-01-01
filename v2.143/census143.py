"""Reconstruct translated coefficient vectors. Test all pairs by integer bit sets."""
from budget import cap,ROOT
from collections import Counter
from math import comb
import json,sys
from hashlib import sha256
def read(s):return json.loads((ROOT/'data'/s).read_bytes())
cat=read('catalog141.json')['groups']
def table(m,j):
    d=Counter()
    for a in range(min(m,j)+1):
        d[a,0]=comb(m,a)<<a
        for b in range(j-a):
            t=(4*m-3*a-4*b)*d[a,b]+(6*m-3*a-3*b+3)*d[a,b-1]
            assert t>=0 and t%(b+1)==0
            d[a,b+1]=t//(b+1)
    return d
def labels(j):
    for y in range(j+1):
        for r in cat[0 if y==0 else 2 if y==j else 1]:
            yield (y,r['code']),[(j-y-i-k,y+k,c) for i,k,c in r['terms']]
def newton(v):
    v=list(v);a=[]
    while v:
        a.append(v[0]);v=[y-x for x,y in zip(v,v[1:])]
    return tuple(a)
def columns(j,tables):
    f={}
    for lab,terms in labels(j):
        r=newton(sum(c*d[a,b] for a,b,c in terms) for d in tables[j+1:2*j+2])
        f.setdefault(r,[]).append(lab)
    A=sorted(f,key=lambda x:x[::-1]);assert len(A)==(21 if j==1 else 18*j+7)
    return A,[f[v][0] for v in A]
def masks(A):
    n=len(A);one=[0]*n;two=[0]*n;three=[0]*n
    for col in reversed(list(zip(*A))):
        group={}
        for i,x in enumerate(col):group[x]=group.get(x,0)|(1<<i)
        lower={};mask=0
        for x in sorted(group):lower[x]=mask;mask|=group[x]
        for i,x in enumerate(col):
            less=lower[x] & (-2<<i)
            more=~(lower[x]|group[x]) & (-2<<i)
            three[i]|=less&two[i]
            two[i]|=more&one[i]
            one[i]|=less
    return one,two,three
def analyse(j,tables):
    A,F=columns(j,tables);n=len(A);one,two,three=masks(A)
    hist=[comb(n,2)]+[sum(x.bit_count() for x in z) for z in (one,two,three)]
    events=[];counts=[hist[0]-hist[1],hist[1]-hist[2],0,0]
    for i,bits in enumerate(two):
        while bits:
            bit=bits&-bits; bits-=bit;k=bit.bit_length()-1
            d=[y-x for x,y in zip(A[i],A[k])]
            m=j+1;last=0;changes=[];ties=[]
            seq=[1 if x>0 else -1 for x in d if x]
            v=sum(x!=y for x,y in zip(seq,seq[1:]))
            assert (v>=3)==bool(three[i]&bit)
            while True:
                s=(d[0]>0)-(d[0]<0)
                if not s:ties.append(m)
                else:
                    if last and last!=s:changes.append(m)
                    last=s
                if d[0]>0 and min(d)>=0:break
                d=[a+b for a,b in zip(d,d[1:])]+[d[-1]];m+=1
            assert len(changes)<=v
            while len(counts)<=len(changes):counts.append(0)
            counts[len(changes)]+=1
            events.append([i,k,*F[i],*F[k],v,changes,ties,m])
    assert sum(counts)==comb(n,2)
    return dict(j=j,forms=n,at_least=hist,reversals=counts,events=events,translated_sha256=sha256(''.join(','.join(map(str,v))+'\n' for v in A).encode('ascii')).hexdigest())
def run(lo,hi):
    old=read('order142.json');tables=[table(m,hi) for m in range(2*hi+2)]
    out=[]
    for j in range(lo,hi+1):
        r=analyse(j,tables);out.append(r)
        if j<=64:
            row=old[j-1]
            assert r['reversals']==row['reversals']+[0]
            assert r['at_least']==[sum(row['variations'][i:]) for i in range(4)]
            assert [[a,b,c[0],c[1]-1] for a,b,*_,c,t,m in r['events'] if len(c)==2]==row['two_reversals']
        print(j,r['at_least'],r['reversals'],flush=True)
    return out
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    cap();assert sys.argv[1:] in ([],['--write'])
    dest=ROOT/'data/census143.json';v=run(1,128)
    raw=(json.dumps(v,separators=(',',':'))+'\n').encode()
    if sys.argv[1:]:dest.write_bytes(raw)
    else:assert raw==dest.read_bytes()

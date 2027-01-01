"""Rebuild the entire base from formal raw columns. Check the set recursion, not path counts."""
from budget import ROOT,cap
from inherited.raw136 import abstract_bases,O,CORE,hit,bounds
import csv,json,sys
from collections import Counter
D=ROOT/'data'
def rows(f):
    with (D/f).open(newline='') as inp:
        a=csv.reader(inp);next(a)
        return [tuple(map(int,x)) for x in a]
K=[O.index(o) for o in CORE]
def main():
    cap();assert sys.argv[1:] in ([],['--write'])
    F={};lookup={};seen=set()
    for r,t,*x in rows('bases138.csv'):lookup.setdefault(r,{})[tuple(x)]=t
    for row in rows('labels138.csv'):
        assert row[:6] not in F
        F[row[:6]]=row[6:]
    P={}
    for row in rows('peaks139.csv'):
        assert row[:6] not in P and 1<=row[6]<32
        P[row[:6]]=row[6]
    assert P.keys()=={k for k,t in F.items() if t[0]>=0}
    for r in range(34):assert sorted(lookup[r])==abstract_bases(r)
    shift=tuple(dict(zip(CORE,[9,0,2,0,7,9,6])).get(o,0) for o in O)
    assert hit(shift)==bounds(33)
    lower={};cnt=edges=isolated=oriented=ties=0;triples=set();per=Counter()
    for n in range(365):
        m,r=divmod(n-1,33) if n else (0,-1)
        r+=1;upper={}
        for base,t in lookup[r].items():
            ref=tuple(a+m*b for a,b in zip(base,shift));S=ref[K[2]]
            for w in range(S+1):
                for p in range(S-w+1):
                    l=S-w-p;v=list(ref)
                    for i,d in zip(K,(0,p,-p-w,w,w-p,p,-w)):v[i]+=d
                    x=tuple(v)
                    if min(x)<0:continue
                    assert x not in upper and sum(x)==n
                    key=(r,t,p,l,w,9) if not m else (r,t,int(p>0),min(2,l),int(w>0),max(-1,min(p-m,2)))
                    h,g,c=F[key];mask=P.get(key,0)
                    if n<=363:seen.add(key)
                    if h<0:assert mask==0
                    else:
                        assert (mask&-mask).bit_length()-1==h+int(g>0)
                        triples.add((h,2*g,mask))
                    distance=n+2*c+(4*max(0,p-m) if m else 0)
                    upper[x]=[distance,mask,0]
        for x,a in lower.items():
            for i in range(24):
                y=x[:i]+(x[i]+1,)+x[i+1:]
                b=upper.get(y)
                if b is None:continue
                edges+=1
                assert a[1] and b[1] and abs(a[0]-b[0])==1
                if a[0]==b[0]+1:
                    a[2]|=b[1]<<1
                    oriented+=1
                else:
                    b[2]|=(a[1]>>1)|(a[1]&1)
            if n==1:assert a==[0,1,0]
            else:
                assert a[1]==a[2] and (not a[1] or a[0]>=n-1),(x,a)
                cnt+=1;isolated+=a[1]==0;per[a[1]]+=1
        lower=upper
    assert seen==set(F) and len(triples)==13
    assert cnt==1138057 and isolated==810291 and edges==390550 and len(P)==7982
    out=dict(checked_positive=cnt,isolated=isolated,movable=cnt-isolated,edges=edges,upward_toward_zero=oriented,all_keys=len(seen),movable_keys=len(P),mask_counts=dict(sorted(per.items())))
    raw=(json.dumps(out,indent=2)+'\n').encode()
    if '--write' in sys.argv:(D/'local139.json').write_bytes(raw)
    else:assert raw==(D/'local139.json').read_bytes()
    print('PASS exact set equation, including all neighbors through 364:',out)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    main()

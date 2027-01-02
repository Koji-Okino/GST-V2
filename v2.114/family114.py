"""Construct genuinely different histories whose complete observations agree."""
from recover114 import *
from count_code import DATA,choose,advance
from itertools import chain
from cutoff112 import nd
import csv,io
def common(b,c):
    if c<1 or b<10000:raise ValueError()
    if c<10:return [(3,3),(3,5),(5,7),(7,10),(8,13),(10,16),(12,19),(14,22),(16,25)][c-1]
    v=2*c+c//b-2
    v+=int(any(i*b-n<=c<i*b for i,n in enumerate((4,2,1,1),1)))
    v-=int(c>=21*b and c%b==0)
    return v,3*c-3
def write(name,obj):
    raw=obj if isinstance(obj,str) else json.dumps(obj,indent=2)+'\n'
    path=DATA/name
    if sys.argv[1:]==['--write']:path.write_bytes(raw.encode('ascii'))
    else:assert path.read_bytes()==raw.encode('ascii'),name
def run():
    runs=[];allrows=io.StringIO()
    allrows.write('B\tr\ts\tV\tprefix\n')
    for b in (20000,50000,1000003,10000019,100000007):
        r=8*b*b+4*b
        H,G,B=intercept(r);assert B==b
        vs=set();N=0;tests=0;first=last=None
        for s in range(100,b//100+1):
            digits=prefix(s,r)
            a=pow(r,-1,s) if gcd(s,r)==1 else 0
            v=min(a,s-a)
            assert bool(digits)==(5*v<s<6*v)
            if not digits:continue
            h=history(digits)
            assert h[:2]==(s,r)
            V=h[2];assert -10*r<=2*V-3*r*r+2*r*s<=0
            assert (H+G*s)//1==-3*b-1
            vs.add(V);N+=1
            if first is None:first=s
            last=s
            allrows.write(f'{b}\t{r}\t{s}\t{V}\t'+','.join(map(str,digits))+'\n')
            indices=(1,2,5,10,b-5,b-4,b,2*b-2,3*b-1,4*b-1,5*b-1,20*b,21*b-1,21*b,21*b+1,b*10**30)
            if N==1:indices=sorted(set(indices)|set(range(1,50))|{b*i+j for i in range(1,31) for j in range(-8,4)})
            for c in indices:
                assert choose(*advance(*h,c),1)==common(b,c),(s,b,c)
                tests+=1
        row=dict(B=b,r=r,first_s=first,last_s=last,histories=N,distinct_V=len(vs),sample_pairs=tests)
        assert N==len(vs)
        print(row,flush=True);runs.append(row)
    write('families114.tsv',allrows.getvalue());write('families114.json',runs)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    limit_pc();run()

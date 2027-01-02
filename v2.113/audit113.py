"""Finite checks for period separation, density, examples and exact phases."""
from periods113 import *
from count_code import choose,advance,DATA
from math import comb
from collections import Counter
from itertools import product
from io import StringIO
import csv,sys

def save(name,obj):
    if not isinstance(obj,str):obj=json.dumps(obj,indent=2)+'\n'
    path=DATA/name
    if sys.argv[1:]==['--write']:path.write_bytes(obj.encode('ascii'))
    else:assert path.read_bytes()==obj.encode('ascii'),name
def tab(rows):
    s=StringIO();w=csv.DictWriter(s,fieldnames=list(rows[0]),delimiter='\t',lineterminator='\n')
    w.writeheader();w.writerows(rows);return s.getvalue()
def phases():
    total=positions=0;out=[]
    for n in range(4):
        for tail in product(range(1,6),repeat=n):
            prefix=(5,200000)+tail;h=history(prefix);z=phase(h)
            a,B,P,C=z['a'],z['B'],z['phase'],z['safe_from']
            first=(a*C+P)//B+1
            def direct(c):
                l,u=choose(*advance(*h,c),1)
                assert u==3*c+z['upper_const'] and l==2*c+(a*c+P)//B+1
                return u-l+1
            for c in (C,C+1,C+B-1,C+B,10**80+C):
                assert direct(c)==width(z,c)
                total+=1
            for j in range(first,first+20):
                c=zero(z,j)
                assert c>=C and direct(c)==direct(c+1) and (zero(z,j+1)-c) in (B//a,B//a+1)
                total+=2;positions+=1
            out.append(dict(prefix=','.join(map(str,prefix)),**z))
    assert len(out)==156 and total==7020
    save('phases113.tsv',tab(out))
    h=history([5,200000]);z=phase(h)
    C=22765084407
    for c in (C-1,C,C+1,C+z['B']-1,C+z['B']):
        l,u=choose(*advance(*h,c),1)
        assert u-l+1-width(z,c)==-int(c==C-1)
    return dict(prefixes=len(out),endpoint_pairs=total,zero_positions=positions,previous_cutoff_checks=5)
def finite():
    sharp_rows=[sharp(l) for l in list(range(4,2004,2))+[10**j for j in (4,6,10,20,50)]]
    save('sharp113.tsv',tab(sharp_rows))
    nloc=0
    for p,bound in [(2,9),(3,6),(5,4),(7,3),(11,2),(13,2)]:
        for k in range(1,bound+1):
            n=p**k
            t=sum((4*r*(y+1))%n==0 and y*(2*r-y)%n==0 for y in range(n) for r in range(n))
            assert F(t,n*n)==local(p,k)
            nloc+=n*n
    for y in range(1415,15000):
        if y%2 and y%3!=2:
            z=arithmetic((y*y+3*y-2)//2)
            assert z['y']==y and z['G']==1 and z['B']==y*(y*y+2*y-2)
    return dict(sharp=len(sharp_rows),residue_pairs=nloc,prime_powers=26)
def census():
    cnt=Counter();central=0;maximum=0;smallest=10**100
    rows=[];records=[];n=0;y=1413
    for r in range(10**6,10**7+1):
        if 2*r>y*y+3*y:y+=1
        assert y*y+y<=2*r<=y*y+3*y
        H=y*(2*r-y);G=gcd(H,4*r*(y+1));B=H//G
        a=4*r*(y+1)//G-2*B
        d=y*a-4*B
        assert abs(d)*2<a and d%2==0 and (d*d*(a-d))%(a*y+d)==0
        yr=(8*B+a)//(2*a)
        M,rem=divmod(2*d*yr*(yr+1),a*yr+d)
        assert yr==y and rem==0 and yr*(yr+2)-M==2*r
        assert B<=y*(y*y+2*y-2)
        assert (B==y*(y*y+2*y-2))==(y%2==1 and y%3!=2 and 2*r==y*y+3*y-2)
        assert (B==y//gcd(y,4))==(2*r==y*(y+2))
        if 2*r==y*(y+2):
            assert B==y//gcd(y,4) and d==0
            central+=1
        else:
            assert 6*B*B>y**3 and d
            if B<smallest:smallest=B;smallest_r=r
        if B>maximum:maximum=B;max_r=r
        assert G%4!=2
        cnt[G]+=1;n+=1
        if r in (1100000,2000000,5000000,10000000):
            rows.append(dict(limit=r,n=n,central=central,full=cnt[1],G3=cnt[3],G4=cnt[4],G5=cnt[5],G8=cnt[8],max_B=maximum,max_r=max_r,min_other_B=smallest,min_other_r=smallest_r))
    assert n==9000001 and central==sum(10**6<=2*u*(u+1)<=10**7 for u in range(1,3000))
    save('census113.tsv',tab(rows))
    save('gcd113.tsv','G\tcount\n'+''.join(f'{g}\t{cnt[g]}\n' for g in sorted(cnt)))
    print("Exact inverse and both equality criteria:",n,"integer denominators")
    return rows[-1]
def bounds():
    n=10**6;scale=10**24
    sieve=bytearray([1])*(n+1)
    lo=hi=scale//2
    for p in range(2,n+1):
        if not sieve[p]:continue
        if p*p<=n:sieve[p*p::p]=bytes(1+(n-p*p)//p)
        if p==2:continue
        a=p*p-2;b=p*p;lo=lo*a//b;hi=(hi*a+b-1)//b
    return dict(scale=scale,limit=n,low=lo*(n-2)//n,high=hi)
def main():
    if not __debug__:raise RuntimeError('Enable assertions')
    assert sys.argv[1:] in ([],['--write'])
    limit_pc()
    r={**phases(),**finite(),'density_G1':bounds(),'census':census(),'mismatches':0}
    print(r);save('audit113.json',r)
if __name__=='__main__':main()

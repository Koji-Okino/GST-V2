"""Recover a denominator from period length and zero count, with consistency tests."""
from periods113 import arithmetic,phase,zero,width,history,limit_pc
from count_code import choose,advance,DATA
from math import gcd
from collections import Counter
import json,sys

def recover(B,a):
    if not 0<a<B or gcd(B,a)!=1:raise ValueError('Need a primitive binary period')
    y=(8*B+a)//(2*a)
    d=y*a-4*B
    if y<2 or 2*abs(d)>=a:raise ValueError('Impossible nearest integer')
    M,res=divmod(2*d*y*(y+1),a*y+d)
    if res or abs(M)>y or (y-M)%2:raise ValueError('Impossible integer residual')
    r=(y*(y+2)-M)//2
    z=arithmetic(r)
    if (z['B'],z['a'])!=(B,a):raise ValueError('Rejected by forward map')
    return r

def prefix(r):
    v=r//6+1
    while gcd(v,r)>1:v+=1
    assert 5*v<r<6*v
    a,b=r,v;P=[]
    while b:
        k,l=divmod(a,b);P.append(k);a,b=b,l
    assert history(P)[1]==r and P[0]==5
    return P

def audit():
    selected=[1000000,1000001,1001112,1003944,1279011,2187075,10000000]
    out=[]
    for r in selected:
        digits=prefix(r)
        h=history(digits);z=phase(h)
        B,a,P,C=z['B'],z['a'],z['phase'],z['safe_from']
        assert recover(B,a)==r
        tests=0
        for c in list(range(C,C+min(B,800)))+[C+B,C+2*B,C+10**60]:
            l,v=choose(*advance(*h,c),1)
            assert width(z,c)==v-l+1
            tests+=1
        if B<800:
            seq=[width(z,c+1)-width(z,c) for c in range(C,C+B)]
            assert seq.count(0)==a and seq.count(1)==B-a
            assert all(seq[i:]+seq[:i]!=seq for i in range(1,B))
        out.append(dict(prefix=digits,tests=tests,**z))
    h=history([5,200000]);z=phase(h);C=22765084407
    j=(z['a']*C+z['phase'])//z['B']+1
    positions=[zero(z,j+i) for i in range(7)]
    zeros=[]
    for c in range(C,C+2500):
        l,v=choose(*advance(*h,c),1)
        assert width(z,c)==v-l+1
        if c>C and v-l+1==prev:zeros.append(c-1)
        prev=v-l+1
    assert zeros==positions
    obj=dict(examples=out,original_first_seven=zeros,original_widths=2500,total_example_checks=sum(x['tests'] for x in out))
    file=DATA/'inverse113.json'
    raw=(json.dumps(obj,indent=2)+'\n').encode('ascii')
    if sys.argv[1:]==['--write']:file.write_bytes(raw)
    else:assert file.read_bytes()==raw
    print(len(out),'round trips,',obj['total_example_checks'],'widths plus',2500,'previous-prefix widths')
    print(zeros)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    limit_pc()
    if len(sys.argv)==3:print(recover(*map(int,sys.argv[1:])))
    else:audit()

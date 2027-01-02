"""Finite cross-checks for the width theorem, periodic example and coding."""
from count_code import *
from two_digits import save
from collections import Counter
from itertools import product
from rectangles import rect
from support import alternate
import csv

def width(I):return I[1]-I[0]+1 if I else 0
def audit():
    st=Counter()
    for depth in range(5):
        for tail in product(range(1,7),repeat=depth):
            t,s,_=history((5,)+tail)
            m=(MIN-t+s-1)//s
            for end in [(),(1,),(2,),(3,)]:
                h=history((5,)+tail+(m,)+end);s,r,V=h
                st['prefixes']+=1
                cut=isqrt(r//1024)-1
                for c in [1,2,3,4,5,8,10,cut,cut+1,isqrt(r),r,r**2]:
                    p,q,T,n,R,U=unit_data(h,c)
                    x=F(p,r)
                    assert R>1 and (c==1 or R>2)
                    assert 0<R+x+F(1,2)-U<F(6,r)
                    l,u=choose(*advance(*h,c),1)
                    assert R<l<=R+1+8*x/isqrt(r) and u<U<=u+1
                    assert c+2>=u-l+1>=int(x+F(1,2)-F(6,r)-8*x/isqrt(r))
                    st['bounds']+=1
                    if r>=1024*(c+1)**2:
                        assert narrow(h,c)==(l,u)
                        st['one_test']+=1
                for m in [0,1,2,3,4,5,6,7,8,9,10,11,100,10**5,10**25]:
                    code,I=encode(h,m)
                    assert width(I)==m and choose(*append(h,code[:2]),code[2])==I
                    st['individual']+=1
                code,I=encode(h,1,True)
                assert choose(*append(h,code[:2]),1)==I==(3,3)
                st['one_unit']+=1
    print(dict(st),flush=True)
    def walk(h,depth):
        if not depth:
            st['words']+=1;return
        for m in range(11):
            code,I=encode(h,m);z=append(h,code[:2]);b=code[2]
            assert choose(*z,b)==I and width(I)==m
            H=advance(*z,b)
            p,q,T=H
            for a in ([I[0]-1,I[0],I[1],I[1]+1] if I else [1,2,3]):
                Q=a*q+p
                assert bool(rect(p,q,Q,T,Q-1))==bool(I and I[0]<=a<=I[1])
                st['tree_trials']+=1
            st['nodes']+=1
            walk(H,depth-1)
    walk(history([5,200000]),4)
    print(dict(st),flush=True)
    h=history([5,200000])
    for i in range(40):
        for digits,c,target in [([1000000],10,0),([3],3,1),([1000,1],5,2)]:
            h=append(h,digits)
            assert width(narrow(h,c))==c+target
            h=append(h,[c,1]);st['periodic']+=1
    rows=['prefix\tr\ty\tlower_slope\twidth_slope\tc\tlo\thi\twidth']
    for digits in [[5,200000],[5,200000,1],[5,200000,2],[5,5,40000]]:
        h=history(digits);r=h[1];y,lm=slope(r)
        for i in [y-1,y+1]:assert F(4*r*(i+1),i*(2*r-i))>lm
        for c in [1,2,3,4,5,10,1000,r,r**2,r**8]:
            l,u=choose(*advance(*h,c),1)
            rows.append('\t'.join(map(str,(','.join(map(str,digits)),r,y,lm,3-lm,c,l,u,u-l+1))))
            if c>=r*r:assert abs(l-c*lm)<10 and abs(u-3*c)<5
            st['examples']+=1
        for c in [r**4,r**6,r**10]:
            new=append(h,(c,1))
            for k in range(1,41):
                w=width(choose(*advance(*new,k),1))
                assert w!=5
                if k==3:assert w==4
                if k==4:assert w==6
                st['obstruction']+=1
    save('examples112.tsv','\n'.join(rows)+'\n')
    ss,rr,V=1,1,0
    h=None;st['gst_checked']=0
    with (DATA/'census112.tsv').open(encoding='ascii') as f:
        hh=[]
        for t in csv.DictReader(f,delimiter='\t'):
            q,a,b,c,l,u,ok=[int(t[k]) for k in ('q','actual_a','b','c','low','high','eligible')]
            if ok and b==1:
                assert narrow(hh[-2],c)==(l,u)
                st['gst_checked']+=1
            if q==1:h=(1,5,23);hh.append(None)
            else:
                assert h[1]==q;hh.append(h);h=advance(*h,a)
    assert st['gst_checked']==3306 and st['words']==14641 and st['prefixes']==6220
    st['mismatches']=0
    print(dict(st),flush=True)
    save('tests112.json',json.dumps(st,indent=2)+'\n')
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    limit_pc();audit()

"""Exact eventual translation certificates. Standard library only."""
from count_code import history, slope, choose, advance, limit_pc, DATA
from fractions import Fraction as F
from math import lcm
import sys,json

def nd(h,c,y):
    s,r,V=h
    p=c*r+s
    q=p+r
    n=q+p-2
    W2=2*V+3*p*p-2*p*r-2*r*r-7*p+6*r+2*c+4
    T2=W2+2*(q*q-p*p-p-2*r+2)
    S=p+n-2
    A2=T2+(p-1)*(2*p+q+n-4)
    if y is None:
        return 2*n*(A2-2*S)-(n-1)**2*(2*S+3-q),2*q*(n*r+1)
    return ((A2-n*n)*y*y-(2*(n*S-A2)+3*n)*n*y+2*(q-1)*n*n,
            2*q*y*(n*r-(p-1)*y))

def diffs(vals):
    a=[]
    while vals:
        a.append(vals[0])
        vals=[y-x for x,y in zip(vals,vals[1:])]
    return a

def line(h,y,k):
    # N has degree at most 3, D degree 2. N-k*c*D has degree at most 2.
    a=[nd(h,c,y) for c in range(2,7)]
    D=diffs([d for n,d in a])
    E=diffs([n-k*c*d for c,(n,d) in enumerate(a,2)])
    assert D[2]>0 and D[3:]==E[3:]==[0,0]
    beta=F(E[2],D[2])
    g=lcm(k.denominator,beta.denominator)
    stride=g//k.denominator
    residue=int(g*beta)%stride
    r0,r1=[g*(E[i]-beta*D[i]) for i in range(2)]
    assert r0.denominator==r1.denominator==1
    def residual(c):
        return int(r0)+(c-2)*int(r1)
    return dict(slope=str(k),intercept=str(beta),grid=g,down=residue or stride,up=stride-residue,scaled_remainder_at_2=int(r0),
                scaled_remainder_step=int(r1)),residual

def certificate(h):
    s,r,V=h
    y,k=slope(r)
    parts=[line(h,y,k),line(h,None,F(3))]
    def values(c):
        n,d=nd(h,c,y)
        v=[]
        for z in (y-1,y+1):
            a,b=nd(h,c,z)
            v.append(a*d-b*n)
        for z,(desc,f) in zip((y,None),parts):
            rem=f(c)
            D=nd(h,c,z)[1]
            v.extend([desc['up']*D-rem,desc['down']*D+rem])
            t=desc['scaled_remainder_step'] or desc['scaled_remainder_at_2']
            if t:v.append(rem if t>0 else -rem)
        return v
    C=2
    while True:
        rows=[diffs(list(a)) for a in zip(*(values(C+i) for i in range(6)))]
        if all(a[0]>0 and min(a)>=0 for a in rows):break
        C*=2
    for c in [C,C+1,C+k.denominator-1,C+10**40]:
        answers=[]
        for z in [y,None]:
            a,b=nd(h,c,z)
            answers.append(a//b+1 if z is not None else (a-1)//b)
        assert tuple(answers)==choose(*advance(*h,c),1)
        assert (answers[0]+k.numerator,answers[1]+3*k.denominator)==choose(*advance(*h,c+k.denominator),1)
    return dict(history=h,y=y,lower=parts[0][0],upper=parts[1][0],sufficient_c=C,
                period=k.denominator,shift=3*k.denominator-k.numerator,forward_differences=rows)

def main():
    if not __debug__:raise RuntimeError('Enable assertions')
    limit_pc()
    if sys.argv[1:2]==['--prefix']:
        print(json.dumps(certificate(history(list(map(int,sys.argv[2:])))),indent=2));return
    assert sys.argv[1:] in ([],['--write'])
    out=[]
    for p in [[5,200000],[5,200000,1],[5,200000,2],[5,5,40000]]:
        a=certificate(history(p))
        print('Prefix',p,'sufficient c',a['sufficient_c'],'period',a['period'],'shift',a['shift'])
        out.append(dict(prefix=p,**a))
    file=DATA/'cutoff112.json'
    raw=(json.dumps(out,indent=2)+'\n').encode('ascii')
    if sys.argv[1:]:file.write_bytes(raw)
    else:assert file.read_bytes()==raw
if __name__=='__main__':main()

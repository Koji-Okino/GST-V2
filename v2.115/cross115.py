"""Check every saved interval with integer quadratic minima and upper margins."""
from phase import DATA,limit_pc
from math import gcd
import json

def covering():
    p=601
    assert all(p%i for i in range(2,25))
    R={pow(x,-1,p) for i in range(p) if (x:=(8*i*i+4*i)%p)}
    gaps=[]
    for j in range(1,p):
        a=sorted(j*x%p for x in R)
        gaps.append(max(y-x for x,y in zip(a,a[1:]+[a[0]+p])))
    assert (len(R),max(gaps),gaps[2])==(300,16,16)
    print('Covering modulo 601: 300 residues, 600 multipliers, maximum circular gap 16.')

def check(s,r,V,c,l,u):
    p=c*r+s
    q=p+r
    n=p+q-2
    W2=2*V+(2*(p*p-r*r-r-2*s+2) if c==1 else 3*p*p-2*p*r-2*r*r-7*p+6*r+2*c+4)
    T2=W2+2*(q*q-p*p-p-2*r+2)
    A2=T2+(p-1)*(2*p+q+n-4)
    S=p+n-2
    num=2*n*(A2-2*S)-(n-1)**2*(2*S+3-q)
    den=2*q*(n*r+1)
    assert 3<=l<=u and u*den<num<=(u+1)*den
    def fits(v):
        a=A2-(n*n if v>=3 else 0)+2*q*(p-1)*v
        b=-(2*(n*S-A2)+(3 if v>=3 else 4)*n)*n-2*q*n*r*v
        k=2*(q-1)*n*n
        assert a>0
        y=min(r+1,max(2,(-b+a)//(2*a)))
        return (a*y+b)*y+k<0
    assert fits(l) and not fits(l-1),(s,c,l,u)
    # For v>=3 the recovery polynomial decreases in v on the test domain.
    # The upper endpoint passes by monotonicity and its successor fails by U.

def main():
    if not __debug__:raise RuntimeError('Enable assertions')
    limit_pc();covering()
    histories=json.loads((DATA/'full115.json').read_bytes())['rows']
    rows=json.loads((DATA/'changes115.json').read_bytes())['rows']
    assert len(rows)==len(histories)==70
    checks=0
    for h,row in zip(histories,rows):
        s=h['s'];r=1003944
        assert s==row['s'] and h['safe_from']==row['safe_from']
        offsets=dict((c,(a,b)) for c,a,b in row['offsets'])
        for c in range(1,row['safe_from']+1):
            if c in offsets:dl,du=offsets[c]
            if c==1:l=u=3
            else:
                l=2*c+c//354-2+int(349<=c<=353 or c in (2,3,4,706,707,1061,1415,1769))
                u=3*c-3+(2 if c==2 else int(c<=9))
            check(s,r,h['V'],c,l+dl,u+du)
            checks+=1
    assert checks==1331200
    print('Quadratic and upper-bound checks:',checks,'intervals across 70 histories.')
if __name__=='__main__':main()

"""Small strip: catalogue convolution, two adjacent coefficients and recurrence."""
from budget import ROOT,cap
from math import comb,factorial,gcd
from original146 import difference
from rational146 import reduced
import json,sys
def test(n,y,m):
    x=n+1;j=x+y;a=m+1;b=m-n;N=a+b
    def coeff(h):
        return sum(comb(a,h-i)*comb(b,i)*3**i for i in range(h+1))
    def A(l):return a+3*b-4*l
    K=x*(x-1)*((m+1)*A(y+1)+3*(y+2)*(m+x-1))
    G=K*A(y)+x*(x-1)*((m+1)*3*(y+1)*(N-y)+9*(x-2)*(y+1)*(y+2))-4*(y+1)*(y+2)*(m+1)*(m+3-x)*(m+2-x)
    J=3*K*(N-y+1)
    assert 0<J<4096*n**5
    c,d=coeff(y),coeff(y-1)
    W=G*c+J*d
    assert W*factorial(y)==reduced(j,x,m)
    D=difference(j,x,m)
    assert D and D*(m+1)*x*(x-1)*(y+1)*(y+2)==(1<<(x-2))*comb(m+1,x-2)*W
    return [n,y,m,D,c//gcd(c,d),J]
def run():
    rows=[];counts=[]
    for n in range(2,21):
        group=[test(n,y,m) for m in range(1+((3*n+1)//2+n+1),43*n//10+1)
               for y in range((3*n+1)//2,m-n-1)]
        counts.append([n,len(group),sum(r[3]>0 for r in group)])
        rows.extend(group)
    print('PASS exact small cases',len(rows),'positive',sum(r[2] for r in counts),'negative',sum(r[1]-r[2] for r in counts))
    return dict(columns=['n','y','m','B-A','C_y/g','J'],counts_n_total_positive=counts,rows=rows)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    cap();assert sys.argv[1:] in ([],['--write'])
    v=(json.dumps(run(),indent=2)+'\n').encode('ascii');p=ROOT/'data/strip148.json'
    if sys.argv[1:]:p.write_bytes(v)
    else:assert p.read_bytes()==v

"""Integer certificates for coefficient height on the admissible block range."""
from budget import ROOT,cap
from math import comb,lcm
from fractions import Fraction as F
from hashlib import sha256
import sys,json
def run():
    # Tenth power of the exponential base in the proof.
    D=F(3**10*43**43*33**33,4**33*5**5*38**38*10**10*23**23)
    assert D**3>16 and F(38*23,43*33)>F(1,2)
    # The odd-n floor loses sqrt(5/38), which is strictly greater than 1/3.
    assert F(5,38)>F(1,9)
    assert (F(43,10)+F(1,720))*(F(33,10)+F(1,720))<20
    assert 2**96>2**23*720**7 and F(721,720)**105<4
    assert 12*4096*120<2**23
    L=[1]
    for b in range(1,33*719//10+1):L.append(lcm(b,L[-1]))
    rows=[];h=sha256();closest=None;count=0
    for n in range(21,720):
        k=(n+1)//2; first=n+k+2;last=33*n//10
        val=3**n*comb(first+n,k)*comb(first,n)
        low=None
        for b in range(first,last+1):
            denom=12*4096*n**5*L[b]
            assert val>denom,(n,b)
            if low is None or val*low[1]<low[0]*denom:low=val,denom,b
            if closest is None or val*closest[1]<closest[0]*denom:closest=val,denom,n,b
            h.update(f'{n}\t{b}\t{val}\t{denom}\n'.encode('ascii'));count+=1
            if b<last:
                val,r=divmod(val*(b+n+1)*(b+1),(b+n+1-k)*(b+1-n))
                assert r==0
        assert val==3**n*comb(last+n,k)*comb(last,n)
        rows.append([n,first,last,low[2],str(F(low[0],low[1]))])
    ratio=F(*closest[:2])
    print('PASS height',count,'pairs,',len(rows),'rows, minimum at',closest[2:],str(ratio))
    print('PASS exponential tail from 720 with floor loss > 1/3 and denominator 120*n^2')
    return dict(base_tenth=str(D),pairs=count,sha256=h.hexdigest(),minimum=[*closest[2:],str(ratio)],
                columns=['n','first b','last b','first minimizing b','least ratio'],rows=rows)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    cap();assert sys.argv[1:] in ([],['--write'])
    v=(json.dumps(run(),indent=2)+'\n').encode('ascii');p=ROOT/'data/height148.json'
    if sys.argv[1:]:p.write_bytes(v)
    else:assert p.read_bytes()==v

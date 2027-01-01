"""Author-side check at original catalogue level. Re-evaluate the c=3 data."""
from budget import ROOT,cap
from fractions import Fraction as F
from hashlib import sha256
from original146 import scaled_difference
from rational146 import reduced,sign
from math import ceil
import sys,json
def main():
    base=json.loads((ROOT/'data/tail146.json').read_bytes())
    prior={r['n']:r for r in base['rows'] if r['c']==3}
    assert sorted(prior)==list(range(9,517))+[1000,1024,2000]
    digest=sha256();count=0;rows=[]
    for n in list(range(2,517))+[1000,1024,2000]:
        j=3*n;x=n+1
        q=F(16*n*n+12*n-13,16)
        t=q+F(81,32*n)+F(2463,256*n*n)
        k=ceil(t+F(128,n**3)) if n>=4 else {2:10,3:15}[n]
        if n in prior:assert k==prior[n]['changes'][-1]
        tests=[(F(k-1),-1),(F(k),1)]
        if n>=16:
            b=t+F(18291,512*n**3)+F(264447,2048*n**4)
            tests.extend([(b+F(440,n**5),-1),(b+F(560,n**5),1)])
        for point,s in tests:
            a,d=point.numerator,point.denominator
            v=scaled_difference(j,x,a,d)
            r=reduced(j,x,a,d)
            assert sign(v)==sign(r)==s,(n,point)
            digest.update(f'{n}\t{a}\t{d}\t{v}\t{r}\n'.encode('ascii'))
            count+=1
        rows.append([n,k,len(tests)])
        if n%100==0:print('through',n,flush=True)
    print('PASS',len(rows),'cases,',len(prior),'previous returns,',count,'paired signs',flush=True)
    return dict(cases=len(rows),prior=len(prior),evaluations_per_implementation=count,
                digest_of_paired_integers=digest.hexdigest(),columns=['n','return','points'],rows=rows)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    cap();assert sys.argv[1:] in ([],['--write'])
    b=(json.dumps(main(),indent=2)+'\n').encode();p=ROOT/'data/cross147.json'
    if sys.argv[1:]:p.write_bytes(b)
    else:assert p.read_bytes()==b

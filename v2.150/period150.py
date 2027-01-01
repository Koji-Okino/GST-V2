"""Minimal periods, exact modular windows and exceptional-prime loss families."""
from budget import ROOT,cap
from coeff150 import *
from coeff149 import primes
from itertools import product
from math import comb,gcd
from hashlib import sha256
import json,sys

def main():
    cap();counts=dict(periods=0,proper_divisor_failures=0,window_values=0,exceptional_families=0,large_exponent_windows=0)
    dig=sha256()
    def record(x):dig.update((json.dumps(x,separators=(',',':'))+'\n').encode())
    for p,h,y,r in product([2,3,5,7,11],range(1,5),range(1,25),range(1,25)):
        M=p**h;T=period(r,p,h,y)
        exact=[comb(T,k)*r**k%M if k<=T else 0 for k in range(y+1)]
        assert exact==power(r,T,y,M)==[1]+[0]*y
        if T>1:
            assert any(power(r,T//p,y,M)[1:]);counts['proper_divisor_failures']+=1
        counts['periods']+=1;record([p,h,y,r,T])
    boxes=[((1,),16),((3,),16),((1,3),8),((2,6),8),((1,4),8),((3,9),8),((1,2,4),5),((1,6,11),5),((2,4,8),5)]
    for r,limit in boxes:
        for a in product(range(1,limit+1),repeat=len(r)):
            full=coefficients(a,r);assert full==recurrence(a,r)
            for y in range(1,len(full)):
                starts=sorted({1,max(1,y-len(r)+1),y})
                for lo in starts:
                    G=gcd(*full[lo:y+1])
                    for p in [2,3,5,7,11]:
                        got,trace=window_valuation(a,r,p,lo,y)
                        assert got==valuation(G,p)
                        assert got<=trace['upper_bound']
                        counts['window_values']+=1;record([r,a,lo,y,p,got])
    examples=[]
    for p,H,t in product([3,5,7,11],range(1,13),range(1,13)):
        Q=p**H;d=p**t
        for kind,a,r in [('merge',(1,Q-1),(1,1+d)),('disappear',(1,Q),(d,1))]:
            C=coefficients(a,r,2);g=gcd(*C[1:]);got=valuation(g,p)
            assert got==min(H,t)
            assert window_valuation(a,r,p,1,2)[0]==got
            counts['exceptional_families']+=1;record([kind,p,H,t,got])
            if p==3 and H==12 and t==1:examples.append(dict(kind=kind,p=p,H=H,t=t,C1=C[1],C2=C[2],gcd=g,valuation=got))
    big=[]
    for p in [2,3,5,7,11]:
        a=(10**60+p**9,10**55+2*p**8,10**50+3*p**7)
        r=(1,1+p**3,p**4)
        C=coefficients(a,r,24);assert C==recurrence(a,r,24)
        for lo,y in [(1,8),(6,8),(13,16),(22,24)]:
            G=gcd(*C[lo:y+1]);v,trace=window_valuation(a,r,p,lo,y)
            assert v==valuation(G,p)
            assert residue(a,r,p,v+1,y)==residue(a,r,p,v+1,y,False)
            counts['large_exponent_windows']+=1
            big.append(dict(p=p,exponents=list(map(str,a)),bases=r,lo=lo,hi=y,valuation=v,trace=trace))
    obj=dict(counts=counts,digest=dig.hexdigest(),boxes=boxes,examples=examples,large=big)
    data=(json.dumps(obj,indent=2)+'\n').encode()
    if '--write' in sys.argv:(ROOT/'data/period150.json').write_bytes(data)
    else:assert (ROOT/'data/period150.json').read_bytes()==data
    print('PASS periods, valuation oracle and exceptional losses',json.dumps(counts,sort_keys=True))
    print('digest',dig.hexdigest())
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    main()

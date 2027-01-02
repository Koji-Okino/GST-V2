"""Optional explicit binary-word check of all six rows in the quantile table."""
from collections import defaultdict
from fractions import Fraction
from pathlib import Path
import csv
from pc_limit import limit_pc

DATA = Path(__file__).resolve().parents[1]/'data'


def check():
    if not __debug__: raise RuntimeError('Run without -O')
    limit_pc()
    # A shorter independent bracket in lambda coordinates.
    D=10**13
    L=363799337236384
    def f(t):
        return t**6-30*t**5-232*t**4-2*t**3-61*t**2-24*t-4
    assert f(Fraction(L,D))<0<f(Fraction(L+1,D))
    den=2*D
    num=L-36*D
    rows={5:25,10:30,20:56,21:120,100:478,1000:2494}
    expected={h:{} for h in rows}
    with (DATA/'coverage.tsv').open(encoding='ascii') as inp:
        for line in csv.DictReader(inp,delimiter='\t'):
            h=int(line['h'])
            if h in rows:
                expected[h][int(line['length'])]=(int(line['first_A']),int(line['first_B']))
    for h,R in rows.items():
        floors={i:i*num//den for i in range(-R,R+1)}
        assert all(v==i*(num+1)//den for i,v in floors.items())
        tape=bytes(floors[i+1]-floors[i] for i in range(-R,R))
        cuts=sorted(range(R+1),key=lambda i:-i*num%den)
        assert cuts==sorted(cuts,key=lambda i:-i*(num+1)%den)
        observed=defaultdict(lambda:(0,0))
        for i,j in zip(cuts,cuts[1:]+[0]):
            word=tape[R-i:2*R-i]
            seen=set()
            for k in range(R-h+1):
                seen.add(word[k:k+h])
                if len(seen)==h+1:
                    a,b=observed[k+h]
                    observed[k+h]=(a+floors[-i]-floors[-j]+int(j==0),b+i-j)
                    break
            else: raise ArithmeticError('Incomplete word')
        assert observed==expected[h]
        print(f'h={h} | {R+1} binary words | {len(observed)} first-completion masses | PASS')


if __name__=='__main__':
    check()

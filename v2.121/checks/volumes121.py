"""Recompute the two eight-call obstructions of Section 7 directly by label."""
from pathlib import Path
from math import comb
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from mix116 import Q,limit_pc

def check():
    for t,k,right,expected,volume in (
            (104,12,True,(3,4092,8384512),313),
            (117,13,False,(0,8380419,8188),315)):
        ans=Q[t]['answers'][13:36]
        first=Q[99]['answers'][13:36]
        assert all((v==first[-1])==(i>=2) for i,v in enumerate(first))
        budget=[2-int(v!=first[-1])-int((i>=k)!=right) for i,v in enumerate(first)]
        masks=tuple(sum(1<<i for i,b in enumerate(budget) if b==a) for a in range(3))
        assert masks==expected
        blocks=list(dict.fromkeys(ans))
        assert len(blocks)==3 and ans[11]==blocks[1]
        b3=[b-int(v!=blocks[1]) for b,v in zip(budget,ans)]
        words=sum(comb(8,j) for a in b3 for j in range(a+1))
        assert words==volume>256
        print('PASS',t,'masks',masks,'middle-child binary volume at depth 8',words,'> 256')

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    limit_pc()
    check()

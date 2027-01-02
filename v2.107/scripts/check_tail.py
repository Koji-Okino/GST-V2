"""Stress the decreasing middle at congruence exceptions, ties and enormous digits."""
from records import *
from support import alternate
def main():
    if not __debug__:raise RuntimeError('Enable assertions')
    limit_pc()
    n=0
    for q in (5,1216,10**12+39,10**50+151):
        for p in (1,q-1):
            for a in (5,19,10**8+7,10**100+1):
                Q=a*q+p
                T=q*q
                l=2*q;r=Q-q-1
                def value(h):return F(T+alternate(h,p,q,Q),h*h)
                high=value(l-1)
                for k in sorted({2,(a+1)//2,a-2,a-1}):
                    for off in (-1,0,1,q//2,q-1):
                        h=k*q+p-1+off
                        if not l<=h<=r:continue
                        assert value(h)<value(h-1)
                        for cutoff,first in [(value(h),h+1),((value(h)+value(h-1))/2,h)]:
                            for end in sorted({h,r,min(h+q//2,r)}):
                                up,down,top,bottom=block(p,q,Q,T,l,end,high,cutoff)
                                assert up==[] and down==([[first,end]] if first<=end else [])
                                assert top==high and bottom==min(value(end),cutoff)
                                n+=1
    print('Synthetic tail tests passed:',n)
if __name__=='__main__':main()

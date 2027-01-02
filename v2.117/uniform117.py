"""Ordered comparison strategy for every substitution budget. Uses only interval queries."""
from adapt116 import *
from fractions import Fraction as F
Q0=F(151,200); B=Q0**3; R=1/(1+Q0+Q0**2)
ranges=[(0,13),(13,36),(36,42)]
GROUP=[0]*13+[1]*23+[2]*6
I=strong('I')
def routes():
    table={}
    for j in I:
        t={}
        for i,v in enumerate(Q[j]['answers']):
            t.setdefault(v,[]).append(i)
        assert all(len({GROUP[i] for i in z})==1 for z in t.values())
        table[j]=t
    return table
route=routes()
cuts={}
for h,(l,u) in enumerate(ranges):
    for c in range(l+1,u):
        cuts[h,c]=next(j for j in I if all(min(v)>=c or max(v)<c for v in route[j].values()))
def bounds():
    assert len(I)==27 and B+R*(1-B)<=Q0
    assert [Q[i]["c"] for i in (90,94)]==[2477,3893]
    assert [[(min(z),max(z),len(z)) for z in route[i].values() if GROUP[z[0]]==1] for i in (90,94)]==[[(13,23,11),(24,35,12)],[(13,27,15),(28,35,8)]]
    assert Q0**2+Q0**3>=1 and R< F(1,2)
    assert 1-R*(1-B)==Q0 and 1+R*(1-B)**2/B<=1/Q0
    assert len(cuts)==39
    for h,(l,u) in enumerate(ranges):
        C=[8,9,8][h]
        def feasible(a,t):
            W=sum(a)/Q0**t
            assert W*Q0**C<2 and W*R*Q0**(C-1)<1
            return W
        if h!=1:W=feasible([1]*(u-l),0)
        else:
            weights=[]
            for v in route[90].values():
                if GROUP[v[0]]!=h:continue
                a=[1 if i in v else B for i in range(l,u)]
                if len(v)==12:
                    for z in route[94].values():
                        if GROUP[z[0]]==h:
                            weights.append(feasible([w if i in z else B*w for i,w in zip(range(l,u),a)],2))
                else:
                    assert len(v)==11
                    weights.append(feasible(a,1))
            assert len(weights)==3
            W=max(weights)
        print('group',h,'size',u-l,'C',C,'max normalized mass',str(W),float(W))
    print('All 39 internal cuts and the three-way identification by every selected interval checked.')
class Local:
    def __init__(self,h):
        self.h=h
        l,u=ranges[h]
        self.ids=range(l,u)
        self.v=[0]*(u-l)
        self.pref=90 if h==1 else None
        self.pivot=None
        self.k=self.out=0
    def ask(self):
        if self.pref is not None:return self.pref
        if self.pivot is None:
            # Integral common rescaling of B**v. No floating-point choices.
            mn=min(self.v);mx=max(self.v)
            vals={i:B.numerator**(i-mn)*B.denominator**(mx-i) for i in set(self.v)}
            w=[vals[i] for i in self.v]
            total=sum(w);left=0
            for i,x in zip(self.ids,w):
                if (left+x)*R.denominator>=total*R.numerator:
                    right=total-left-x
                    if right*R.denominator>=total*R.numerator:
                        self.cut=i+1
                        return cuts[self.h,self.cut]
                    self.pivot=i;self.left_first=left>=right
                    self.k=self.out=0
                    break
                left+=x
        self.left=(self.k%2==0)==self.left_first
        self.cut=self.pivot+int(not self.left)
        # A constant comparison can ignore the within-group answer.
        return cuts.get((self.h,self.cut),90)
    def answer(self,block):
        if self.pref is not None:
            self.v=[x+(i not in block) for x,i in zip(self.v,self.ids)]
            self.pref=94 if self.pref==90 and len(block)==12 else None
            return
        assert max(block)<self.cut or min(block)>=self.cut
        is_left=block[0]<self.cut
        self.v=[x+int((i<self.cut)!=is_left) for x,i in zip(self.v,self.ids)]
        if self.pivot is not None:
            if is_left==self.left:self.out+=1
            else:self.k+=1
            if 2*self.out>=self.k:self.pivot=None
def play(e,get):
    games=[Local(i) for i in range(3)]
    focus=1
    faults=[0]*n
    for step in range(3*e+9):
        active=games[focus]
        q=active.ask()
        received=get(q,list(route[q]))
        v=received if received in route[q] else next(iter(route[q]))
        block=route[q][v];group=GROUP[block[0]]
        if group==focus:active.answer(block)
        focus=group
        faults=[x+int(ans!=v) for x,ans in zip(faults,Q[q]['answers'])]
        if sum(x<=e for x in faults)<2:break
    left=[i for i,x in enumerate(faults) if x<=e]
    if len(left)!=1:raise ValueError('No unique class within budget')
    return left[0]
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    limit_pc();bounds()

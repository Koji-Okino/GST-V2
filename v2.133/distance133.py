"""Integer coverage by inclusion-exclusion and all-distance Newton certificates."""
from budget import ROOT,cap
from math import comb
from itertools import combinations
from fractions import Fraction as F
import json,sys
from check_tickets133 import ratios
def subsets(s):
    for i in range(1,len(s)+1):
        for t in combinations(s,i):yield ''.join(t)
def counts(k):
    B=((k+1)**3-comb(k+2,3),comb(k+4,4),comb(k+2,2))
    E=(comb(k+6,6),(k+1)*(k+2)*(k+3)*(3*k+4)//24,comb(k+3,3))
    def index(t,p):
        a={('ABCD'.index(x)>>p)&1 for x in t}
        return next(iter(a)) if len(a)==1 else 2
    return {t:sum((-1)**(len(u)+1)*B[index(u,1)]*E[index(u,0)] for u in subsets(t)) for t in subsets('ABCD')}
def differences(v):
    z=[]
    while v:
        z.append(v[0]);v=[b-a for a,b in zip(v,v[1:])]
    return z
def main():
    tail=['C','AC','ACD','ABCD']
    c={k:counts(k) for k in range(1,1001)}
    gaps={t:differences([c[k][tail[len(t)-1]]-c[k][t] for k in range(13,24)]) for t in c[1]}
    assert all(min(v)>=0 and (v[0]>0 if t not in tail else not any(v)) for t,v in gaps.items())
    Q=lambda k:2512451*c[k]['ABC']-2464793*c[k]['ACD']
    q=differences([Q(k) for k in range(26,37)])
    assert q[0]==0 and min(q[1:])>0 and min(Q(k) for k in range(13,26))>0
    g,h,l,t=F(35,54),F(7,8),F(35,36),F(2464793,2512451)
    for k,b in c.items():
        mx=[max(v for s,v in b.items() if len(s)==r) for r in range(1,5)]
        R={s:F(v,mx[len(s)-1]) for s,v in b.items()}
        assert R==ratios(k)
        assert R['A' if k<=12 else 'C']==R['ABC' if k<=12 else 'ACD']==1
        assert R['C']>=g and R['ABC']>=t
        assert R['AC']>=h and R['AB' if k<4 else 'AC']>=l
        if k==1:assert R['AD']==R['BC']==1
        else:assert R['AB' if k<4 else 'AC']==1
    tests=[(1,g,[3,24]),(2,h,[1,6]),(2,l,[1,2,6]),(3,t,[2,26])]
    for r,cut,ks in tests:
        for s in subsets('ABCD'):
            if len(s)==r:assert sum(ratios(k)[s]>cut for k in ks)<=1
    w=[(1,24,g,['C']),(1,3,F(1),['A']),(2,6,h,['AC']),(2,2,l,['AB']),(2,1,F(1),['AD','BC']),(3,2,t,['ABC']),(3,26,F(1),['ACD'])]
    rows=[]
    for r,k,x,hit in w:
        v={s:str(y) for s,y in ratios(k).items() if len(s)==r}
        assert [s for s,y in v.items() if F(y)>=x]==hit
        rows.append(dict(stage=r,k=k,target=str(x),ratios=v,success=hit))
    print('PASS 15000 exact cross-comparisons, seven witness tests and four strict benchmark bounds')
    print('PASS 165 Newton coefficients at 13 and 11 at 26, with the finite initial ranges')
    return dict(degree_bound=10,tail_maxima=tail,gaps_at_13=gaps,Q_at_26=q,Q_13_to_25=[Q(k) for k in range(13,26)],witnesses=rows)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    cap(); assert sys.argv[1:] in ([],['--write'])
    raw=(json.dumps(main(),indent=2)+'\n').encode()
    f=ROOT/'data/distance133.json'
    if sys.argv[1:]:f.write_bytes(raw)
    else:assert f.read_bytes()==raw

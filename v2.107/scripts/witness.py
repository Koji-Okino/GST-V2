"""Check every witness position by direct addition and build the small plot in the paper."""
from records import ROOT,prev,F,scan,limit_pc
from support import inherited
from pathlib import Path
import json,sys

def verify():
    cv=prev.bracket()[-1]
    a=0; values={}; runs=[[],[]]
    for p,q,Q in prev.blocks(cv):
        if q>2710:break
        if q==1216:assert (p,Q,a)==(279,2711,1886775)
        for h in range(q,Q):
            a+=inherited(h,p,q,Q)
            if h<1487:continue
            v=values[h]=F(a,h*h)
            if h==1487:hi=lo=v
            for out,ok in zip(runs,(v>hi,v<lo)):
                if ok:
                    if out and out[-1][1]+1==h:out[-1][1]=h
                    else:out.append([h,h])
            hi=max(hi,v);lo=min(lo,v)
    assert len(values)==1224
    assert runs==[[[1488,1493],[1501,1552]],[[1494,1494],[1614,2710]]]
    expected=json.loads((ROOT/'data/checks.json').read_bytes())['sharp_example']
    assert scan(1487,2710,cv)[0]==expected
    for out,key in zip(runs,['high','low']):
        assert expected[key]['runs']==out and expected[key]['count']==sum(r-l+1 for l,r in out)
    assert [int(values[h]*h*h) for h in [1487,1493,1494,1500,1501,1552,1613,1614]]==[2991231,3016428,3019417,3044641,3048845,3263249,3519693,3523897]
    assert values[1551]<values[1552]>values[1553]
    prefix=[0]
    for p,q,Q in prev.blocks(cv):
        if q>125:break
        for h in range(q,min(Q,126)):prefix.append(prefix[-1]+inherited(h,p,q,Q))
    for L in range(1,121):
        high=low=F(prefix[L],L*L)
        found=[[],[]]
        for R in range(L,L+6):
            x=F(prefix[R],R*R)
            if x>high:found[0].append(R);high=x
            if x<low:found[1].append(R);low=x
            obj=scan(L,R,cv)[0]
            for k,pts in zip(('high','low'),found):
                assert [i for a,b in obj[k]['runs'] for i in range(a,b+1)]==pts
    print('Sharpness: 1223 decisions checked by addition; all four ranges agree.')
    return values

def plot(values):
    out=[r'\begin{tikzpicture}[x=0.108cm,y=0.141cm,font=\sffamily\scriptsize]']
    def point(h):
        y=10000*(values[h]-values[1487])
        return f'({h-1487},{float(y):.6f})'
    for y in (0,5,10,15,20):
        out.append(rf'\draw[grid] (0,{y})--(133,{y}); \node[left,color=shade] at (0,{y}) {{{y}}};')
    for h in (1487,1501,1552,1580,1614):
        out.append(rf'\draw[grid] ({h-1487},-5)--({h-1487},20); \node[below,color=shade] at ({h-1487},-5) {{{h}}};')
    out.append(r'\draw[color=shade,line width=0.7pt] plot coordinates {'+' '.join(point(h) for h in range(1487,1621))+'};')
    for l,r,c in [(1488,1493,'teal'),(1501,1552,'teal'),(1494,1494,'amber'),(1614,1620,'amber')]:
        for h in range(l,r+1):out.append(rf'\fill[{c}] {point(h)} circle (1.34pt);')
    out.extend([r'\draw[amber] (7,-0.19)--(11,-3)--(16,-3) node[right,amber]{1494};',
                r'\node[above,teal] at (65,20.3){1552};',
                r'\end{tikzpicture}'])
    return '\n'.join(out)+'\n'

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    limit_pc()
    data=plot(verify()).encode('ascii')
    file=ROOT/'source/witness.tex'
    if sys.argv[1:]==['--write']:file.write_bytes(data)
    else:assert file.read_bytes()==data

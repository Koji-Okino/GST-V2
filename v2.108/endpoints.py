"""Certify the prefix, classify each block and test all four sides of every box."""
from rectangles import ROOT,prev,audit,limit_pc,F
from records import scan
from support import alternate,inherited
from collections import Counter
import json,sys
D=ROOT/'data'
def certify():
    lo,hi,D0,cv=prev.bracket()
    L=10**100
    def write(name,content):
        f=ROOT/name;raw=content.encode('ascii')
        if sys.argv[1:]==['--write']:f.write_bytes(raw)
        else:assert f.read_bytes()==raw,name
    write('data/prefix.json',json.dumps(dict(lower=lo,upper=hi,denominator=D0,partial_quotient_and_denominator=cv),indent=2)+'\n')
    labels=['p','q','Q','T','last','decision']
    lines=['\t'.join(labels)]
    _,rows=audit(L,cv);boxes={r['q']:r for r in rows}
    T=0;counts=Counter();tests=0
    for p,q,Q in prev.blocks(cv):
        H=min(L,Q-1);n=q+p-2;t=n+1
        def B(x):return F(T+alternate(x,p,q,Q),x*x)
        if q==1 or Q<2*q or n<=q or H<=t:reason='shape_or_length'
        elif B(n-1)>=B(n):reason='no_final_rise'
        elif B(n-1)<=B(t):reason='no_start_above_valley'
        else:
            mx,_=prev.pick(p,q,Q,T,t,H)
            if max(map(B,mx))<=B(n):reason='no_higher_peak'
            elif B(H)>=B(t):reason='no_lower_tail'
            else:reason='qualifies'
        assert (reason=='qualifies')==(q in boxes)
        counts[reason]+=1;lines.append('\t'.join(map(str,[p,q,Q,T,H,reason])))
        if q in boxes:
            z=boxes[q];l,r=z['L_min'],z['R_min'];u,v=z['second_high_from'],z['second_high_to']
            assert z['L_max']==n-1 and B(l-1)<=B(t)<B(l)
            assert B(u-1)<=B(n)<B(u) and B(r-1)>=B(t)>B(r)
            assert n-l<=u-t-1
            for start,end,want in [(l,r,1),(n-1,r,1),(l,H,1),(n-1,H,1),(l-1,r,0),(n,r,0),(l,r-1,0),(n-1,r-1,0)]:
                a=scan(start,end,cv)[1]
                runs=[[entry[3:5] for entry in a if entry[0]==q and entry[2]==k] for k in ('high','low')]
                assert (len(runs[0])==len(runs[1])==2)==bool(want)
                if want:assert runs==[[[start+1,n],[u,v]],[[t,t],[r,end]]]
                tests+=1
        T+=alternate(Q-1,p,q,Q)
    assert len(lines)==224 and len(boxes)==33 and tests==264
    write('data/blocks.tsv','\n'.join(lines)+'\n')
    print('Block decisions',dict(counts),'corner and exterior checks',tests)
    p,q,Q,T=279,1216,2711,1886775
    vals={}
    for h in range(q,Q):
        T+=inherited(h,p,q,Q);vals[h]=F(T,h*h)
    assert [int(vals[h]*h*h) for h in (1486,1487,1492,1493,1494,1500,1501,1552,1613,1614)]==[2987035,2991231,3012226,3016428,3019417,3044641,3048845,3263249,3519693,3523897]
    hits=pairs=0
    for l in range(q,Q):
        hi=low=vals[l];up=down=last=0
        for r in range(l+1,Q):
            val=vals[r];kind=0
            if val>hi:hi=val;kind=1;up+=last!=1
            if val<low:low=val;kind=-1;down+=last!=-1
            last=kind;pairs+=1
            assert (up==down==2)==(1487<=l<=1492 and r>=1614)
            hits+=(up==down==2)
    assert (pairs,hits)==(1116765,6582)
    print('First qualifying block:',pairs,'pairs,',hits,'hits.')
    write('source/crossings.tex',plot(vals))

def plot(vals):
    out=[r'\begin{tikzpicture}[x=1cm,y=1cm,font=\sffamily\scriptsize]']
    for left,a,b,title in [(0,1485,1494,'Starting position'),(8,1609,1618,'Ending position')]:
        out.append(rf'\begin{{scope}}[xshift={left}cm]')
        out.append(rf'\node[anchor=west,ink,font=\sffamily\small\bfseries] at (-.25,3.18) {{{title}}};')
        for v in (-2,0,2,4):
            y=(v+2.5)*0.36
            out.append(rf'\draw[grid] (0,{y})--(6.39,{y}) node[pos=0,left,text=shade] {{{v}}};')
        out.append(r'\draw[ink,dashed] (0,.9)--(6.39,.9);')
        for h in range(a,b+1):
            x=.71*(h-a);y=(float(10000*(vals[h]-vals[1494]))+2.5)*.36
            good=1487<=h<=1492 if left==0 else h>=1614
            colour=('teal' if left==0 else 'amber') if good else 'shade'
            if h>a:out.append(rf'\draw[color=shade,line width=.55pt] ({x-.71:.3f},{old:.6f})--({x:.3f},{y:.6f});')
            old=y
            out.append(rf'\fill[color={colour}] ({x:.3f},{y:.6f}) circle ({"2.4" if good else "1.3"}pt);')
            if h in (1485,1487,1490,1492,1494,1609,1611,1614,1616,1618):
                out.append(rf'\node[below,text={colour}] at ({x:.3f},-.29) {{{h}}};')
        out.append(r'\end{scope}')
    return '\n'.join(out+[r'\end{tikzpicture}'])+'\n'
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    limit_pc()
    if sys.argv[1:] in ([],['--write']):certify()
    else:
        N=int(sys.argv[1])
        if not 1<=N<=10**100:raise ValueError('Expected 1 through 10^100')
        info,rows=audit(N,prev.bracket()[-1])
        print(json.dumps(dict(N=N,J=info['starts'],W=sum(z['starts']*(N-z['R_min']+1) for z in rows),
                              inside=info['windows'],contained_rectangles=rows),indent=2))

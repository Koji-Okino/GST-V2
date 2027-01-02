"""Last failure of the width translation for [0;5,200000]."""
from cutoff112 import *

def proof():
    h=history([5,200000])
    y,k=slope(h[1]);B=k.denominator
    lo,L=line(h,y,k);hi,H=line(h,None,F(3))
    g=lo['grid'];e=g//B;gap=lo['up']
    # Solve g*(k*c+beta) == -gap mod g.
    rhs=-gap-int(g*F(lo['intercept']))
    assert rhs%e==0
    res=(rhs//e*pow(k.numerator,-1,B))%B
    t=22765084406
    assert t%B==res and res==173034350
    def checks(c):
        n,d=nd(h,c,y)
        vh=nd(h,c,None)[1]
        a=[L(c),H(c),hi['up']*vh-H(c),(gap+e)*d-L(c)]
        for z in (y-1,y+1):
            nn,dd=nd(h,c,z)
            a.append(nn*d-n*dd)
        return a
    def at(c):return gap*nd(h,c,y)[1]-L(c)
    rows=[diffs(list(r)) for r in zip(*(checks(t+i) for i in range(6)))]
    rows.append(diffs([at(t+B+i) for i in range(6)]))
    assert all(v[0]>0 and min(v)>=0 for v in rows)
    assert at(t)<=0 and 0<gap<gap+e<g
    answers=[]
    for c in [t,t+B,t+1,t+B+1]:
        n,d=nd(h,c,y)
        a,b=nd(h,c,None)
        interval=choose(*advance(*h,c),1)
        assert interval==(n//d+1,(a-1)//b)
        answers.append((c,*interval,interval[1]-interval[0]+1))
    shift=3*B-k.numerator
    assert answers[1][-1]-answers[0][-1]==shift+1
    assert answers[3][-1]-answers[2][-1]==shift
    print('Last failure',t,'first permanent c',t+1,'widths',answers[0][-1],answers[1][-1])
    return dict(last_failure=t,first_permanent=t+1,modulus=B,residue=res,grid=g,
                stride=e,nearest_gap=gap,at_last_failure=at(t),forward_differences=rows,
                witnesses=answers,shift=shift)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    limit_pc()
    raw=(json.dumps(proof(),indent=2)+'\n').encode('ascii')
    path=DATA/'sharp112.json'
    if sys.argv[1:]==['--write']:path.write_bytes(raw)
    else:assert path.read_bytes()==raw

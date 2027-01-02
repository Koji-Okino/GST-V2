"""Certified GST denominator prefix and exact interval census through q <= 10^2000."""
from phase import *
from two_digits import band,save
from support import alternate
import csv,sys
from collections import Counter

def cf(cut=2000):
    D=10**(2*cut+64)
    coeff=[a*D**i for i,a in enumerate((1,-30,-232,-2,-61,-24,-4))]
    def both(z):
        x=36*D+2*z
        y=1;dy=0
        for a in coeff[1:]:
            dy=dy*x+y
            y=y*x+a
        return y,2*dy
    h=D//2
    for i in range(100):
        y,dy=both(h)
        assert y>0 and dy>0
        step=y//dy
        if step==0:break
        h-=step
    l=h-1
    assert both(l)[0]<0<both(h)[0]
    def digits(u):
        v=D;x,y=1,0;lst=[]
        while y<=10**cut:
            a,k=divmod(u,v)
            u,v=v,k
            x,y=y,x+a*y
            lst.append((a,y))
        return lst
    cv=digits(l)
    assert cv==digits(h) and cv[-2][1]<=10**cut<cv[-1][1]
    return cv,dict(power=cut,denominator=D,lower=l,upper=h)

def main():
    cv,br=cf()
    save('bracket111.json',json.dumps(br,indent=2)+'\n')
    last=[];T=0
    fields='index q actual_a low high hit c b first_3 last_2 nearest prev_hit'.split()
    lines=['\t'.join(fields)]
    small=list(csv.DictReader((ROOT/'baseline110_census.tsv').read_text(encoding='ascii').splitlines(),delimiter='\t'))
    counts={k:Counter() for k in (1000,2000)}
    for i,(p,q,Q) in enumerate(prev.blocks(cv),1):
        a=5 if q==1 else (Q-p)//q
        l,h=band(p,q,T) or (0,0)
        hit=int(l<=a<=h)
        if i<=len(small):
            assert (i,q,a,l,h,hit)==tuple(int(small[i-1][name]) for name in ('index','q','actual_a','a_low','a_high','hit'))
        c=b=lo=hi=j=ph=0
        if len(last)>=3:
            s=last[-3][0];r,V,c,_=last[-2];_,W,b,ph=last[-1]
            assert p==c*r+s and q==b*p+r
            if r>=MIN:
                if b==2:
                    lo,hi,j=thresholds(s,r,V)
                    assert interval(lo,hi,c)==(l,h)
                    if r//s==2:
                        vals=five(s,r,V)
                        z=next(v for v in vals if v[0]<=c and (v[1] is None or v[1]>=c))
                        assert z[2]==ph and z[3]==list(range(l,h+1))
                if b>=3:
                    assert (l,h)==((2,2) if b<=selector(r,p,W)[1] else (0,0))
        for k,o in counts.items():
            if q>10**k:continue
            o['blocks']+=1;o['hits']+=hit;o['pairs']+=h-l+1 if l else 0
            o['empty' if not l else 'single' if l==h else 'multiple']+=1
            if not l:o['empty_q_'+str(q)]+=1
            if len(last)>=3 and r>=MIN:
                o['eligible']+=1
                g='b1' if b==1 else 'b2' if b==2 else 'b3plus'
                o[g]+=1;o[g+'_hits']+=hit
                if b>=2:o['b_ge_2_missing_2']+=int(l!=2)
                if b==2:
                    o['I_'+str(l)+'_'+str(h)]+=1
                    o['lo_'+str(lo)]+=1;o['h_equal_j']+=int(hi==j)
                    if c==3:o['c3_given_b2']+=1;o['both_given_c3_b2']+=int(h==3)
                    if r//s==2:o['five_state_'+str(vals.index(z)+1)]+=1
        lines.append('\t'.join(map(str,(i,q,a,l,h,hit,c,b,lo,hi,j,ph))))
        last.append((q,T,a,hit))
        T+=alternate(Q-1,p,q,Q)
    assert len(small)==counts[1000]['blocks']==1976
    for k,o in counts.items():print(k,dict(o),flush=True)
    save('census111.tsv','\n'.join(lines)+'\n')
    save('census111.json',json.dumps(counts,indent=2)+'\n')
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    limit_pc();main()

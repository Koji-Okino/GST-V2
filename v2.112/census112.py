"""Certified GST denominator prefix and exact interval census through q <= 10^4000."""
from phase import *
from two_digits import band,save
from support import alternate
import csv,sys
from collections import Counter

def cf(cut=4000):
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

if hasattr(sys,'set_int_max_str_digits'):sys.set_int_max_str_digits(20000)

def main():
    cv,br=cf()
    save('bracket112.json',json.dumps(br,indent=2)+'\n')
    old=list(csv.DictReader((ROOT/'baseline111_census.tsv').read_text('ascii').splitlines(),delimiter='\t'))
    assert len(old)==3900
    cuts=[100,500,1000,2000,3000,4000]
    levels=[(k,10**k,Counter()) for k in cuts]
    table=['index\tq\tactual_a\tlow\thigh\tcount\thit\tc\tb\teligible\texcess']
    history=[];T=0
    for idx,(p,q,Q) in enumerate(prev.blocks(cv),1):
        if q>levels[-1][1]:break
        a=5 if q==1 else (Q-p)//q
        l,h=band(p,q,T) or (0,0)
        hit=int(l<=a<=h);w=h-l+1 if l else 0
        c=b=r=0
        if len(history)>=3:
            r,c=history[-2];b=history[-1][1]
            assert q==b*p+r and p==c*r+history[-3][0]
        ok=int(r>=MIN)
        if idx<=3900:
            assert (idx,q,a,l,h,hit,c,b)==tuple(map(int,list(old[idx-1].values())[:8]))
        excess=w-c if ok and b==1 else ''
        if ok:
            if b==1:assert 0<=excess<=2
            if b==2:assert (l,h) in [(2,2),(2,3)]
            if b>=3:assert (l,h)==(2,2)
        table.append('\t'.join(map(str,(idx,q,a,l,h,w,hit,c,b,ok,excess))))
        for k,cap,m in levels:
            if q>cap:continue
            m['blocks']+=1;m['hits']+=hit;m['choices']+=w
            m['zero' if w==0 else 'one' if w==1 else 'several']+=1
            if not w:m['empty_'+str(q)]+=1
            if w>m['maximum']:
                m['maximum']=w;m['max_index']=idx;m['max_actual']=a;m['max_low']=l;m['max_high']=h;m['max_c']=c
            if ok:
                m['eligible']+=1;g='b'+str(min(3,b))
                m[g]+=1;m[g+'_hits']+=hit;m[g+'_choices']+=w
                if b==1:
                    m['plus_'+str(excess)]+=1;m['plus_'+str(excess)+'_hits']+=hit
                    m['sum_c']+=c
                    m['explicit_bound']+=int(r>=1024*(c+1)**2)
                if b==2:m['b2_width_'+str(w)]+=1
        history.append((q,a))
        T+=alternate(Q-1,p,q,Q)
    obj={str(k):dict(m) for k,cap,m in levels}
    for k,m in obj.items():
        assert m['b1_choices']==m['sum_c']+m['plus_1']+2*m['plus_2']
        print(k,m,flush=True)
    save('census112.tsv','\n'.join(table)+'\n')
    save('census112.json',json.dumps(obj,indent=2)+'\n')
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    limit_pc();main()

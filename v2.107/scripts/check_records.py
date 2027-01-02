"""Cross-check the root algorithm by summation, and by a separate all-break bisection."""
from records import ROOT,block,prev,F,limit_pc,scan
from support import inherited,alternate
from math import gcd
import sys,json,csv

def runs(points):
    result=[]
    for h in points:
        if result and result[-1][1]==h-1:result[-1][1]=h
        else:result.append([h,h])
    return result

def generic():
    tests=ties=0
    for q in range(2,13):
        for p in range(1,q):
            if gcd(p,q)!=1:continue
            for a in range(1,7):
                Q=a*q+p;T=(q-1)*(q+2)//2+(p*q+37*a)%(q*q+1)
                z=T;v={q-1:F(T,(q-1)**2)}
                for h in range(q,Q):
                    z+=inherited(h,p,q,Q);v[h]=F(z,h*h)
                for l in range(q,Q):
                    top=bottom=v[l-1]
                    highs=[];lows=[]
                    for r in range(l,Q):
                        if v[r] in (top,bottom):ties+=1
                        if v[r]>top:highs.append(r);top=v[r]
                        if v[r]<bottom:lows.append(r);bottom=v[r]
                        got=block(p,q,Q,T,l,r,v[l-1],v[l-1])
                        assert got==(runs(highs),runs(lows),top,bottom),(p,q,Q,l,r,got)
                        tests+=1
    assert tests==127427
    return dict(subintervals=tests,tied_endpoint_cases=ties)

def direct(cv):
    A=0;out=[[],[]];matches=0
    for p,q,Q in prev.blocks(cv):
        if q>10154449:break
        for h in range(q,Q):
            A+=inherited(h,p,q,Q)
            if h<1000:continue
            if h==1000:
                high=low=A;hd=ld=h*h;continue
            asc=A*hd>high*h*h;desc=A*ld<low*h*h
            if asc:high=A;hd=h*h
            if desc:low=A;ld=h*h
            for k,flag in enumerate((asc,desc)):
                if flag:
                    g=out[k]
                    if g and g[-1][-1]+1==h:g[-1][-1]=h
                    else:g.append([h,h])
            matches+=1
    assert A==148779427848164 and matches==10153449
    result=scan(1000,10154449,cv)[0]
    assert out==[result[k]['runs'] for k in ('high','low')]
    return dict(record_decisions=matches,total=A)

def reference(R,cv):
    # No square roots, no four-candidate theorem and no decreasing-tail shortcut.
    T=0;highs=[];lows=[];parts=0
    def add(result,a,b):
        if result and result[-1][-1]==a-1:result[-1][-1]=b
        else:result.append([a,b])
    def first(l,r,predicate):
        while l<r:
            mid=(l+r)//2
            if predicate(mid):r=mid
            else:l=mid+1
        return l
    for p,q,Q in prev.blocks(cv):
        if q>R:break
        def ratio(h):return F(T+alternate(h,p,q,Q),h*h)
        if q<=1000<Q:top=bottom=ratio(1000)
        l=max(1001,q);r=min(R,Q-1)
        if l<=r:
            cuts={l,r+1,Q-1,Q-q}
            if Q>2*q:
                for j in range(q+p-1,Q-q,q):cuts.update([j,j+1])
            bounds=sorted(x for x in cuts if l<=x<=r+1)
            for x,z in zip(bounds,bounds[1:]):
                y=z-1;parts+=1
                # Earliest and latest peaks of a single affine-increment segment.
                m=first(x,y,lambda h:ratio(h)>=ratio(h+1))
                if ratio(m)>top:
                    h=first(x,m,lambda h:ratio(h)>top)
                    add(highs,h,m);top=ratio(m)
                if ratio(x)<bottom:
                    add(lows,x,x);bottom=ratio(x)
                if ratio(y)<bottom:
                    h=first(m,y,lambda h:ratio(h)<bottom)
                    add(lows,h,y);bottom=ratio(y)
        T+=alternate(Q-1,p,q,Q)
    return [highs,lows],parts
def main():
    if not __debug__:raise RuntimeError('Enable assertions')
    limit_pc()
    cv=prev.bracket()[-1]
    old=json.loads((ROOT/'baseline106/data/ranges.json').read_bytes())
    assert old['cf']==[list(z) for z in cv]
    reports=json.loads((ROOT/'data/records.json').read_bytes())
    tally=[]
    for r,earlier in zip(reports,old['reports'],strict=True):
        R=r['R'];assert R==earlier['upper']
        result,parts=reference(R,cv)
        assert result==[r[k]['runs'] for k in ('high','low')]
        assert result[0][-1][-1]==earlier['maximum'][0]['H']
        assert result[1][-1][-1]==earlier['minimum'][0]['H']
        tally.append(parts)
    print('All-break reference agrees at six limits:',tally,flush=True)
    test=scan(1487,2710,cv)[0]
    assert test['high']['runs']==[[1488,1493],[1501,1552]]
    assert test['low']['runs']==[[1494,1494],[1614,2710]]
    small=generic();print(small,flush=True)
    exact=direct(cv);print(exact,flush=True)
    data=dict(generic=small,direct=exact,reference_piece_counts=tally,sharp_example=test,mismatches=0)
    dest=ROOT/'data/checks.json'
    if sys.argv[1:]==['--write']:dest.write_bytes((json.dumps(data,indent=2)+'\n').encode('ascii'))
    else:assert json.loads(dest.read_bytes())==data
if __name__=='__main__':main()

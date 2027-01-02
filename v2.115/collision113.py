"""Two distinct histories give identical full admissible intervals for all c >= 1."""
from periods113 import phase,history,certificate,limit_pc
from count_code import choose,advance,DATA
from rectangles import rect
import sys,json
PREFIXES=[[5,1,79,1,2069],[5,1,94,1,1745]]
HIST=[(485,1003944,1511365019359),(575,1003944,1511274710575)]
def model(c):
    l,u=2*c+c//354-2,3*c-3
    if c==1:return 3,3
    l+=int(c in (2,3,4,706,707,1061,1415,1769) or 349<=c<=353)
    u+=2 if c==2 else int(3<=c<=9)
    return l,u
def subtotal(s,r,c):
    p=c*r+s
    if c==1:return p*p-r*r-r-2*s+2
    return (3*p*p-2*p*r-2*r*r-7*p+6*r+2*c+4)//2
def main():
    limit_pc()
    assert sys.argv[1:] in ([],['--write'])
    certs=[];checks=0;rows=['c\tlow_A\thigh_A\tlow_B\thigh_B']
    for prefix,h in zip(PREFIXES,HIST):
        assert history(prefix)==h
        s,r,V=1,5,23
        for c in prefix[1:]:s,r,V=r,c*r+s,V+subtotal(s,r,c)
        assert (s,r,V)==h
        z=phase(h);cert=certificate(h)
        assert [z[f] for f in ('y','B','a','phase','upper_const','safe_from')]==[1416,354,1,-1062,-3,4096]
        assert len(cert['forward_differences'])==8
        assert all(len(v)==6 and v[0]>0 and min(v)>=0 for v in cert['forward_differences'])
        certs.append(dict(prefix=prefix,P0=z['phase'],J=z['upper_const'],**cert))
    for c in range(1,4096):
        vals=[c]
        for h in HIST:
            s,r,V=h
            l,u=choose(*advance(*h,c),1)
            assert (l,u)==model(c)
            p=c*r+s;q=p+r;T=V+subtotal(s,r,c)+subtotal(r,p,1)
            for v,ok in [(l-1,False),(l,True),(u,True),(u+1,False)]:
                Q=v*q+p
                assert bool(rect(p,q,Q,T,Q-1))==ok,(h,c,v)
                checks+=1
            vals.extend([l,u])
        rows.append('\t'.join(map(str,vals)))
    assert checks==32760 and len(rows)==4096
    out=dict(finite_indices=4095,rectangle_checks=checks,tail_from=4096,certificates=certs)
    for name,content in [('collision113.tsv','\n'.join(rows)+'\n'),('collision113.json',json.dumps(out,indent=2)+'\n')]:
        path=DATA/name
        if sys.argv[1:]:path.write_bytes(content.encode('ascii'))
        else:assert path.read_bytes()==content.encode('ascii')
    print('Same intervals: 4095 paired indices,',checks,'rectangle tests, two tail certificates from 4096.')
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    main()

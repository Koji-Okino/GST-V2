"""Check all four surviving histories by the window test, and certify their tails."""
from phase import ROOT,DATA,limit_pc,history
from collision113 import subtotal,model
from rectangles import rect
from periods113 import phase,certificate
import sys,json

def run():
    survivors=[a for a in json.loads((DATA/'class114.json').read_bytes())['rows'] if a['all_intervals_equal']]
    assert [a['s'] for a in survivors]==[485,493,517,575]
    certs=[]
    for row in survivors:
        h=history(row['prefix'])
        s,r,V=h
        assert h==(row['s'],1003944,row['V'])
        z=phase(h)
        assert [z[k] for k in ('B','a','phase','upper_const','safe_from')]==[354,1,-1062,-3,4096]
        cs=certificate(h)
        assert len(cs['forward_differences'])==8
        assert all(len(d)==6 and min(d)>=0 and d[0]>0 for d in cs['forward_differences'])
        trials=0
        for c in range(1,4096):
            p=c*r+s
            q=p+r
            T=V+subtotal(s,r,c)+subtotal(r,p,1)
            lo,hi=model(c)
            for v,wanted in [(lo-1,False),(lo,True),(hi,True),(hi+1,False)]:
                Q=v*q+p
                assert bool(rect(p,q,Q,T,Q-1))==wanted,(s,c,v)
                trials+=1
        assert trials==16380
        certs.append(dict(s=s,rectangle_tests=trials,**cs))
    print('PASS four histories, 65520 window tests and four certificates from 4096')
    return certs
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    limit_pc()
    raw=(json.dumps(run(),indent=2)+'\n').encode('ascii')
    out=DATA/'endpoints114.json'
    if sys.argv[1:]==['--write']:out.write_bytes(raw)
    else:assert raw==out.read_bytes()

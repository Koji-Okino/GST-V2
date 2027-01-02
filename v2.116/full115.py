"""Compare all increments from index 1 by testing the necessary additive constant."""
from recover114 import *
from collision113 import model
from count_code import DATA,choose,advance
from periods113 import phase
from collections import Counter

def run():
    rows=[];checks=0;matches=[];counts=Counter()
    for s,digits in candidates(1003944,0):
        h=history(digits)
        z=phase(h)
        assert z['B']==354 and z['a']==1 and z['phase']%354==0
        diff=z['upper_const']-z['phase']//354
        stop=max(1770,z['safe_from'])
        bad=None
        for c in range(1,stop):
            l,u=choose(*advance(*h,c),1)
            a,b=model(c);checks+=1
            if (u-l)-(b-a)!=diff:
                bad=dict(index=c,actual_difference=(u-l)-(b-a));break
        if bad is None:matches.append(s)
        else:counts[bad['index']]+=1
        rows.append(dict(s=s,V=h[2],prefix=digits,tail_difference=diff,safe_from=stop,
                         first_deviation_from_tail_constant=bad,all_increments_equal=bad is None))
    assert len(rows)==70 and matches==[485,493,517,575] and checks==35889
    return dict(checks=checks,matches=matches,exclusions_by_index=dict(sorted(counts.items())),rows=rows)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    limit_pc();v=run();print({k:v[k] for k in v if k!='rows'})
    p=DATA/'full115.json';b=(json.dumps(v,indent=2)+'\n').encode('ascii')
    if sys.argv[1:]==['--write']:p.write_bytes(b)
    else:assert p.read_bytes()==b

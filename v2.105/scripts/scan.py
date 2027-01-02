"""Finite scan by the unsimplified support count. Compare ratios by cross products."""
import csv, json, sys
from fractions import Fraction as F
from pathlib import Path
from pc_limit import limit_pc
from support import inherited, previous, intervals, aggregate

def scan():
    limit_pc()
    cv=previous.initialize()
    hi=10_154_449
    samples={591160,1000000,1125630,1182321,hi}
    records=[]
    total=best=0
    where=1
    multiplicity=0
    for p,q,Q in intervals(cv):
        if q>hi: break
        for h in range(q,min(hi+1,Q)):
            total+=inherited(h,p,q,Q)
            if h>=1000:
                d=total*where**2-best*h**2
                if d>0: best,where,multiplicity=total,h,1
                elif d==0: multiplicity+=1
            if h in samples:
                assert total==aggregate(h,cv)
                records.append([h,total])
    assert where==1125630 and multiplicity==1
    assert best==aggregate(where,cv)
    print('Range 1000..10154449, unique maximum at',where,'with A =',best)
    print('Sequential totals:',records)
    bounds=[(3+4*r-10*F(3,16)*t*t)/18 for r,t in [(F(7,10),F(7,10)),(F(4,7),F(3,7))]]
    assert bounds==[F(781,2880),F(1937,7056)] and min(bounds)>F(7,26)>F(1,4)
    print('Transition bounds:',*bounds,'> 7/26 > 1/4')
    return dict(range_inclusive=[1000,hi],maximizer=where,multiplicity=multiplicity,
                samples_H_A=records,transition_bounds=list(map(str,bounds)))

if __name__=='__main__':
    if not __debug__: raise RuntimeError('Enable assertions')
    report=scan()
    path=Path(__file__).resolve().parents[1]/'data/scan.json'
    if sys.argv[1:]==['--write']:path.write_bytes((json.dumps(report,indent=2)+'\n').encode('ascii'))
    else:assert json.loads(path.read_bytes())==report

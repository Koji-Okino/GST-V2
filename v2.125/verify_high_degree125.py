"""Supplemental exact DP at k=5,6 for the six degree-four/five local choices."""
from math import comb
import json
from fixed125 import GROUPS, local_formula
from verify_fixed125 import minimal_clauses, connected, choices, dp
from generate125 import cap

def main():
    cap()
    components=connected(minimal_clauses()[0])
    records=[]
    for group_index,group in enumerate(GROUPS):
        types,rows=next((t,r) for t,r in components if set(t)==group)
        for available in choices(types,rows):
            values=[local_formula(set(available),group_index,k)[1] for k in range(7)]
            row=values[:];coeff=[]
            while row:
                coeff.append(row[0]);row=[b-a for a,b in zip(row,row[1:])]
            degree=max(j for j,c in enumerate(coeff) if c)
            assert degree<=5
            if degree<4:continue
            checks=[]
            for k in (5,6):
                m,count=local_formula(set(available),group_index,k)
                got=dp(available,rows,k,[1]*len(available))
                assert got==(k*m,count),(available,k,got,m,count)
                checks.append(dict(k=k,cost=got[0],count=got[1]))
            records.append(dict(group=group_index,types=available,degree=degree,checks=checks))
    assert len(records)==6
    assert sorted(r['degree'] for r in records)==[4,4,4,4,4,5]
    print('PASS six local choices; 12 supplemental exact unit-cost DP cases at k=5,6')
    print(json.dumps(records,indent=2))

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    main()

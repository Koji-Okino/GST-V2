"""Classify all 70 histories. Sparse changes store exact transient information."""
from full115 import *
from collections import defaultdict
from itertools import combinations

def sequence():
    out=[]
    for s,d in candidates(1003944,0):
        h=history(d);z=phase(h);C=max(1770,z['safe_from'])
        dl=z['phase']//354+3;du=z['upper_const']+3
        assert z['phase']%354==0 and z['B']==354 and z['a']==1
        prev=None;interval=[];delta=[];counts=[]
        for c in range(1,C+1):
            al,au=model(c)
            l,u=choose(*advance(*h,c),1)
            a,b=l-al,u-au
            if (a,b)!=prev:interval.append([c,a,b])
            if prev is None or b-a!=prev[1]-prev[0]:counts.append([c,b-a])
            if prev is not None and b-a!=prev[1]-prev[0]:
                delta.append([c-1,(b-a)-(prev[1]-prev[0])])
            prev=a,b
        assert prev==(dl,du)
        out.append(dict(s=s,safe_from=C,offsets=interval,count_offsets=counts,increment_exceptions=delta))
    return out

def groups(rows,key):
    table=defaultdict(list)
    for a in rows:table[tuple(map(tuple,a[key]))].append(a['s'])
    return list(table.values())
def signatures(rows):
    cols=defaultdict(dict)
    for r in rows:
        for c,d in r['increment_exceptions']:cols[c][r['s']]=d
    return {c:tuple(v.get(r['s'],0) for r in rows) for c,v in sorted(cols.items())}
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    limit_pc()
    rows=sequence()
    sets={k:groups(rows,k) for k in ['offsets','count_offsets','increment_exceptions']}
    col=signatures(rows)
    print('sets',[(k,len(v)) for k,v in sets.items()]);print('cols',len(col),max(col))
    print('max changes',max(len(v['increment_exceptions']) for v in rows))
    v=dict(rows=rows,classes=sets)
    p=DATA/'changes115.json';b=(json.dumps(v,indent=1)+'\n').encode('ascii')
    if sys.argv[1:]==['--write']:p.write_bytes(b)
    else:assert p.read_bytes()==b

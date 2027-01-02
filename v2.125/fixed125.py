"""All-budget shortest fixed designs for every separating interval repertoire."""
from pathlib import Path
from math import comb
from itertools import product
from collections import Counter,defaultdict
from fractions import Fraction
import json,argparse
from repertoires123 import clauses,components,members,bits,minimal_sets
from generate125 import cap

ROOT=Path(__file__).resolve().parent;DATA=ROOT/'data';I=set(range(81,122))
MANDATORY={86,89,90,91,92,94,97,108,110}
FREE={82,83,88,95,96,109}
GROUPS=[{85,93},{84,98,99,100,101,102,103,104},
        {105,106,107},{111,112,113,114},
        {81,87,115,116,117,118,119,120,121}]

def separated(p):
    cs,_=clauses();v=bits(p)
    return all(v&c for c in cs)

def local_formula(p,group,k):
    """Minimum local length at k=1 and count of optimal multiplicity vectors."""
    assert k>=0
    if group==0:return 1,comb(k+len(p)-1,len(p)-1)
    if group==1:
        good=p&{100,102,104}
        if not good:
            t=len(p&{84,98});assert t>=1
            return 4,comb(k+t-1,t-1)
        pairs=((99,100),(101,102),(103,104))
        r=sum(a in p and b in p for a,b in pairs)
        f=sum(b in p and a not in p for a,b in pairs)
        return 3,(k+1)**r-(comb(k+r-1,r) if not f and k else 0)
    if group==2:return (1 if 106 in p else 2),1
    if group==3:
        if 113 in p:return 1,1
        t=len(p&{112,114});assert 111 in p and t
        return 2,comb(k+t-1,t-1)
    assert group==4
    if {117,120}<=p:return 2,1
    t=len(p&{81,119,121});s=len(p&{115,116})
    if 120 not in p:
        assert 118 in p and t and p&{87,117}
        return 3,(k+1)**int({87,117}<=p)*comb(k+t-1,t-1)
    assert 117 not in p and 87 in p
    if 118 in p:return 3,comb(k+s+t,s+t)
    assert s>=1
    return 3,comb(k+s-1,s-1)

def minimum_size(p):
    if not separated(p):raise ValueError('Repertoire does not separate all 42 classes')
    return 17+int(not p&{100,102,104})+int(106 not in p)+int(113 not in p)+int(not {117,120}<=p)

def design_count(p,k):
    if not isinstance(k,int) or k<0:raise ValueError('k must be a nonnegative integer')
    minimum_size(p)
    ans=1
    for i,g in enumerate(GROUPS):ans*=local_formula(p&g,i,k)[1]
    return ans

def unit_covers(p,costs=None):
    """Minimum positive-cost separating subsets, as type sets."""
    if not separated(p):raise ValueError('Repertoire does not separate')
    costs={q:1 for q in p} if costs is None else costs
    if set(costs)!=p or any(not isinstance(v,(int,Fraction)) or v<=0 for v in costs.values()):raise ValueError('An exact positive integer or Fraction cost is required for every available type')
    cs,_=clauses();mask=bits(p)
    covers=[set(members(s)) for s in minimal_sets(cs) if s&mask==s]
    opt=min(sum(costs[q] for q in s) for s in covers)
    return opt,[s for s in covers if sum(costs[q] for q in s)==opt]

def decompose(p,k,x,costs=None):
    """Decompose an optimal k-cover into k minimum-cost separating subsets."""
    if not isinstance(k,int) or k<0:raise ValueError('Invalid k')
    if set(x)-p or any(not isinstance(v,int) or v<0 for v in x.values()):raise ValueError('Invalid multiplicities')
    costs={q:1 for q in p} if costs is None else costs
    price,covers=unit_covers(p,costs);cs,_=clauses();rows=[set(members(c))&p for c in cs]
    if sum(costs[q]*x.get(q,0) for q in p)!=k*price:raise ValueError('Not a minimum-cost schedule')
    if any(sum(x.get(q,0) for q in c)<k for c in rows):raise ValueError('Distance requirement fails')
    x={q:x.get(q,0) for q in p};out=[]
    for level in range(k,0,-1):
        y=next((s for s in covers if all(x[q]>0 for q in s) and
                all(sum(x[q] for q in c)-len(c&s)>=level-1 for c in rows)),None)
        if y is None:raise AssertionError('Integer decomposition failed')
        out.append(sorted(y))
        for q in y:x[q]-=1
    assert not any(x.values())
    return out

def differences(values):
    values=list(values);out=[]
    while values:
        out.append(values[0]);values=[b-a for a,b in zip(values,values[1:])]
    while len(out)>1 and out[-1]==0:out.pop()
    return tuple(out)

def catalogue():
    cs,_=clauses();cc=components(cs)
    bytypes={frozenset(members(v)):choices for v,_,choices in cc}
    table={ (9,(1,)*12):(1,tuple(sorted(MANDATORY))) }
    local=[]
    for i,g in enumerate(GROUPS):
        choices=bytypes[frozenset(g)];summary={}
        for mask in choices:
            p=set(members(mask));m=local_formula(p,i,1)[0]
            vals=tuple(local_formula(p,i,k)[1] for k in range(12))
            key=m,vals
            count,example=summary.get(key,(0,tuple(sorted(p))))
            summary[key]=(count+1,min(example,tuple(sorted(p))))
        local.append(dict(types=sorted(g),repertoires=len(choices),classes=len(summary)))
        nxt={}
        for (m,a),(num,ex) in table.items():
            for (n,b),(cnt,ey) in summary.items():
                key=m+n,tuple(x*y for x,y in zip(a,b))
                num0,ex0=nxt.get(key,(0,tuple(sorted(ex+ey))))
                nxt[key]=num0+num*cnt,min(ex0,tuple(sorted(ex+ey)))
        table=nxt
    hist=Counter();degree_hist=Counter();joint=Counter();items=[]
    for (m,vals),(num,example) in sorted(table.items()):
        coefficients=differences(vals)
        assert len(coefficients)<=11 and all(v>=0 for v in coefficients)
        degree=len(coefficients)-1;num*=64
        assert all(sum(c*comb(k,j) for j,c in enumerate(coefficients) if j<=k)==vals[k] for k in range(12))
        hist[m]+=num;degree_hist[degree]+=num;joint[m,degree]+=num
        items.append(dict(minimum_size=m,newton_coefficients=coefficients,repertoires=num,example=example))
    examples=[]
    for name,p in [('all_types',I),('degree_ten',I-{113,117}),('degree_ten_cost_twenty',I-{106,113,117})]:
        examples.append(dict(name=name,repertoire=sorted(p),minimum_size=minimum_size(p),
                             counts=[design_count(p,k) for k in range(12)],degree=len(differences([design_count(p,k) for k in range(12)]))-1))
    return dict(repertoires=sum(hist.values()),cost_histogram=dict(sorted(hist.items())),
                degree_histogram=dict(sorted(degree_hist.items())),
                joint_histogram=[dict(minimum_size=m,degree=d,repertoires=c) for (m,d),c in sorted(joint.items())],
                polynomial_classes=len({tuple(s['newton_coefficients']) for s in items}),
                cost_polynomial_classes=len(items),local=local,classes=items,examples=examples)

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    cap();ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--write',action='store_true');ap.add_argument('--types',nargs='+',type=int)
    ap.add_argument('--errors',type=int,default=0);ap.add_argument('--erasures',type=int,default=0)
    args=ap.parse_args()
    if args.types is not None:
        p=set(args.types)
        if not p<=I or min(args.errors,args.erasures)<0:raise ValueError('Invalid types or budgets')
        k=2*args.errors+args.erasures+1
        print(json.dumps(dict(k=k,minimum_size=minimum_size(p),minimum_length=k*minimum_size(p),designs=design_count(p,k))))
    else:
        obj=catalogue();path=DATA/'fixed125.json';body=json.dumps(obj,indent=2)+'\n'
        if args.write:path.write_text(body,encoding='ascii')
        else:assert json.loads(path.read_text())==json.loads(body)
        print('PASS repertoires',obj['repertoires'],'costs',obj['cost_histogram'])
        print('Degrees',obj['degree_histogram'])
        print('Distinct count polynomials',obj['polynomial_classes'],'cost-polynomial pairs',obj['cost_polynomial_classes'])
        print('Examples',obj['examples'])

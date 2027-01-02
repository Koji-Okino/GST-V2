"""GST v2.126. Enumerate all positive-cost optimal families via prices 1, 2, 3.

Counts are distinct multiplicity vectors, not decompositions or reading orders.
Completeness and the polynomial degree bound are proved in PROOF_en.md.
Only exact integers/Fractions are used. CC BY 4.0, Koji Okino, 2026.
"""
from pathlib import Path
from itertools import product
from collections import Counter
from fractions import Fraction
from math import comb
import json,argparse
ROOT=Path(__file__).resolve().parent
MANDATORY=(86,89,90,91,92,94,97,108,110)
FREE=(82,83,88,95,96,109)
ROWS=[[(85,93)],[(99,100),(101,102),(103,104),(84,98,100,102,104)],
      [(105,106),(106,107)],[(111,113),(112,113,114)],
      [(87,117),(115,116,117,118),(118,120),(81,119,120,121)]]

def units(rows):
    types=sorted(set().union(*map(set,rows)))
    covers=[]
    for bits in product((0,1),repeat=len(types)):
        s={q for q,b in zip(types,bits) if b}
        if all(s.intersection(r) for r in rows) and all(any(s.intersection(r)=={q} for r in rows) for q in s):
            covers.append(bits)
    return types,covers

def rank(matrix):
    a=[list(map(Fraction,r)) for r in matrix];d=0
    if not a:return 0
    for j in range(len(a[0])):
        p=next((i for i in range(d,len(a)) if a[i][j]),None)
        if p is None:continue
        a[d],a[p]=a[p],a[d];v=a[d][j];a[d]=[x/v for x in a[d]]
        for i in range(d+1,len(a)):
            v=a[i][j];a[i]=[x-v*y for x,y in zip(a[i],a[d])]
        d+=1
    return d

def differences(vals):
    a=list(vals);out=[]
    while a:
        out.append(a[0]);a=[b-c for c,b in zip(a,a[1:])]
    while len(out)>1 and out[-1]==0:out.pop()
    return tuple(out)

def value(poly,k):return sum(c*comb(k,j) for j,c in enumerate(poly) if j<=k)
def multiply(a,b):return differences([value(a,k)*value(b,k) for k in range(len(a)+len(b)-1)])

def catalog():
    local=[];cost_vectors=0
    for name,rows in zip('ABCDE',ROWS):
        types,U=units(rows);faces={}
        for w in product((1,2,3),repeat=len(types)):
            costs=[sum(a*b for a,b in zip(w,s)) for s in U];m=min(costs)
            ids=tuple(i for i,c in enumerate(costs) if c==m)
            faces.setdefault(ids,w);cost_vectors+=1
        records=[]
        for ids,w in sorted(faces.items()):
            F=[U[i] for i in ids];d=rank([[a-b for a,b in zip(s,F[0])] for s in F[1:]])
            points={(0,)*len(types)};counts=[1]
            for k in range(1,d+3):
                points={tuple(a+b for a,b in zip(p,s)) for p in points for s in F}
                counts.append(len(points))
            poly=differences(counts[:d+1]);assert len(poly)==d+1
            assert all(value(poly,k)==n for k,n in enumerate(counts))
            records.append(dict(ids=list(ids),prices=list(w),dimension=d,counts=counts,newton=list(poly)))
        maximal=[f['ids'] for f in records if not any(set(f['ids'])<set(g['ids']) for g in records)]
        local.append(dict(name=name,types=types,rows=rows,units=[[q for q,b in zip(types,s) if b] for s in U],families=records,maximal_families=maximal))
    dist={(1,):[1,[]]}
    for component in local:
        freq=Counter(tuple(f['newton']) for f in component['families'])
        representatives={p:next(i for i,f in enumerate(component['families']) if tuple(f['newton'])==p) for p in freq}
        nxt={}
        for a,(n,rep) in dist.items():
            for b,m in freq.items():
                c=multiply(a,b)
                if c not in nxt:nxt[c]=[0,rep+[representatives[b]]]
                nxt[c][0]+=n*m
        dist=nxt
    global_polys=[dict(newton=list(p),degree=len(p)-1,families=n,representative=rep)
                  for p,(n,rep) in sorted(dist.items(),key=lambda x:(len(x[0]),x[0]))]
    degrees=Counter()
    for p in global_polys:degrees[p['degree']]+=p['families']
    result=dict(version='v2.126',doi='10.5281/zenodo.24891431',ternary_cost_vectors=cost_vectors,
                mandatory=MANDATORY,free=FREE,local=local,global_polynomials=global_polys,
                family_count=sum(degrees.values()),polynomial_count=len(global_polys),degree_frequencies=dict(sorted(degrees.items())))
    assert [len(c['families']) for c in local]==[3,51,3,7,155]
    assert cost_vectors==26361 and result['family_count']==498015 and result['polynomial_count']==245
    return result

def query(repertoire,prices,k,db=None):
    P=set(repertoire)
    if not P<=set(range(81,122)) or not set(MANDATORY)<=P:raise ValueError('Not a separating repertoire')
    if k<0 or int(k)!=k:raise ValueError('k must be a nonnegative integer')
    w={q:Fraction(str(prices.get(str(q),prices.get(q,1)))) for q in P}
    if any(x<=0 for x in w.values()):raise ValueError('Prices must be positive')
    db=db or json.loads((ROOT/'data/weighted126.json').read_text())
    total=sum(w[q] for q in MANDATORY);poly=(1,);family=[];small={q:1 for q in range(81,122)}
    for c in db['local']:
        costs={i:sum(w[q] for q in s) for i,s in enumerate(c['units']) if set(s)<=P}
        if not costs:raise ValueError('Not a separating repertoire')
        best=min(costs.values());ids=[i for i,v in costs.items() if v==best]
        f=next(f for f in c['families'] if f['ids']==ids)
        total+=best;poly=multiply(poly,f['newton']);family.append(ids)
        small.update(zip(c['types'],f['prices']))
    return dict(unit_cost=str(total),cost=str(k*total),k=k,plans=value(poly,k),newton=list(poly),local_ids=family,
                equivalent_full_repertoire_prices={str(q):small[q] for q in sorted(small)})

def main():
    if not __debug__:raise RuntimeError('Enable assertions')
    from rectangles import limit_pc
    limit_pc();ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--write',action='store_true');ap.add_argument('--query',help='JSON with repertoire, prices, k')
    args=ap.parse_args()
    if args.query:
        x=json.loads(Path(args.query).read_text());print(json.dumps(query(x['repertoire'],x.get('prices',{}),x['k']),indent=2));return
    obj=catalog();data=(json.dumps(obj,indent=2)+'\n').encode()
    path=ROOT/'data/weighted126.json'
    if args.write:path.write_bytes(data)
    else:assert path.read_bytes()==data
    print('PASS ternary vectors',obj['ternary_cost_vectors'])
    print('PASS local families',[len(x['families']) for x in obj['local']])
    print('PASS families',obj['family_count'],'polynomials',obj['polynomial_count'])
    print('Degree frequencies',obj['degree_frequencies'])
if __name__=='__main__':main()

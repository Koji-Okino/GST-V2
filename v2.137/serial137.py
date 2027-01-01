"""Construct exact certificates for the full serial graph, including zero."""
from budget import ROOT,cap
from inherited.tickets133 import laws,ORDERS,CORE,HITS,requirements,families
from collections import Counter,deque
from hashlib import sha256
from heapq import heappop,heappush
import csv,io,json,sys

TRI=['ACBD','ACDB','ADCB']
BULK=['ABCD','CABD','CADB','CBAD']
TRANSLATIONS=[(9,0,2,0,7,9,6),(9,2,0,0,5,11,6),(9,0,0,2,9,9,4)]
def vec(d):return tuple(d.get(o,0) for o in ORDERS)
def hits(x):return tuple(sum(v*HITS[o][j] for o,v in zip(ORDERS,x)) for j in range(7))
def valid(x):return min(x)>=0 and all(a>=b for a,b in zip(hits(x),requirements(sum(x))))
def options(n,hh):
    up=[i for i,o in enumerate(ORDERS) if all(hh[j]+HITS[o][j]>=requirements(n+1)[j] for j in range(7))]
    down=[] if n==0 else [i for i,o in enumerate(ORDERS) if all(hh[j]-HITS[o][j]>=requirements(n-1)[j] for j in range(7))]
    return up,down

def write(name,obj):
    raw=(json.dumps(obj,indent=2)+'\n').encode('ascii')
    p=ROOT/'data'/name
    if '--write' in sys.argv:p.write_bytes(raw)
    else:assert p.read_bytes()==raw,name

def table(name,header,rows):
    out=io.StringIO(newline='');w=csv.writer(out,lineterminator='\n');w.writerow(header);w.writerows(rows)
    raw=out.getvalue().encode('ascii');p=ROOT/'data'/name
    if '--write' in sys.argv:p.write_bytes(raw)
    else:assert p.read_bytes()==raw,name

def main():
    cap();assert sys.argv[1:] in ([],['--write'])
    L={n:sorted(vec(x) for x in laws(n)) for n in range(137)}
    assert L[0]==[(0,)*24]
    V=[];offset={}
    for n,xs in L.items():offset[n]=len(V);V.extend(xs)
    adj=[[] for x in V];edges=[]
    for n in range(136):
        ix={x:offset[n+1]+i for i,x in enumerate(L[n+1])}
        for i,x in enumerate(L[n]):
            for o in range(24):
                y=list(x);y[o]+=1;j=ix.get(tuple(y))
                if j is not None:
                    a=offset[n]+i;adj[a].append(j);adj[j].append(a);edges.append((a,j,o))
    # Minimize peak. Depth breaks queue ties only. No shortest-path claim.
    dist={0:(0,0)};parent={0:None};heap=[(0,0,0)]
    while heap:
        peak,depth,i=heappop(heap)
        if dist[i]!=(peak,depth):continue
        for j in adj[i]:
            key=max(peak,sum(V[j])),depth+1
            if key<dist.get(j,(10**9,10**9)):
                dist[j]=key;parent[j]=i;heappush(heap,(*key,j))
    rows=[]
    for n in range(133):
        hist=Counter();isolated=0
        for j,x in enumerate(L[n],offset[n]):
            if not adj[j]:isolated+=1
            else:
                assert j in dist and dist[j][0]<=n+4
                hist[dist[j][0]-n]+=1
        raw=''.join(','.join(map(str,x))+'\n' for x in L[n]).encode('ascii')
        rows.append(dict(n=n,states=len(L[n]),states_sha256=sha256(raw).hexdigest(),
                         isolated=isolated,reachable=len(L[n])-isolated,
                         minimum_extra_histogram=dict(sorted(hist.items()))))
    assert sum(z['states'] for z in rows[1:])==72363
    tree=[]
    for i,x in enumerate(V):
        if not 0<sum(x)<=83 or i not in parent:continue
        assert dist[i][0]<=83
        tree.append((i,parent[i],sum(x),*dist[i]))
    assert len(tree)==7939
    table('root_tree137.csv',['node','parent','tickets','path_peak','length'],tree)
    ee=[e for e in edges if sum(V[e[0]])<=82]
    assert len(ee)==8969
    tx=[vec(dict(zip(CORE,t))) for t in TRANSLATIONS]
    for t in tx:
        i=V.index(t);assert dist[i][0]==33
    print('PASS root tree: 7940 vertices, 7939 edges; all 8969 base edges covered',flush=True)
    print('PASS 72363 states at N=1..132: every nonisolated state reaches zero with at most four extras',flush=True)

    # One closed component below eleven proves the uniform four-spare bound sharp.
    witness=vec({'ABCD':2,'CADB':3,'CBAD':2});start=V.index(witness)
    seen={start};q=deque([start])
    while q:
        i=q.popleft()
        for j in adj[i]:
            if sum(V[j])<=10 and j not in seen:seen.add(j);q.append(j)
    assert len(seen)==14 and 0 not in seen and dist[start][0]==11
    trap=sorted((V[i] for i in seen),key=lambda x:(sum(x),x));path=[];i=start
    while i is not None:path.append(V[i]);i=parent[i]
    assert max(map(sum,path))==11 and path[-1]==(0,)*24
    write('trap137.json',dict(witness=witness,ceiling=10,closed_component=trap,
          path_to_empty=path,path_operations=len(path)-1,minimum_spares=4))
    print('PASS sharpness: closed 14-state component below eleven; escape path',len(path)-1,'operations',flush=True)

    coefficients=[];type_rows=[]
    for r in range(1,34):
        iso=[0,0,0];total=[0,0,0]
        for t,(outside,y,S,A,B,C) in enumerate(families(r)):
            x=vec(dict(zip(CORE,(y,0,S,0,A+S,B,C+S))))
            x=tuple(c+outside.count(o) for o,c in zip(ORDERS,x))
            hh=hits(x);up,down=options(r,hh)
            blocked=bool(up) or any(o in BULK or o in outside for o in (ORDERS[i] for i in down))
            forced=[o for o in TRI if ORDERS.index(o) in down]
            q=0 if blocked else 3-len(forced)
            co=([(S+1)*(S+2)//2,2*S+3,2] if q==3 else
                [S+1,2,0] if q==2 else [1,0,0] if q==1 else [0,0,0])
            iso=[a+b for a,b in zip(iso,co)]
            total=[a+b for a,b in zip(total,[(S+1)*(S+2)//2,2*S+3,2])]
            type_rows.append(dict(residue=r,type=t,outside=outside,y=y,S=S,L=A,M=B,Q=C,
                 up=[ORDERS[i] for i in up],removable=[ORDERS[i] for i in down],
                 rejected=blocked,forced_triangle_zero=forced,free=q,isolated_coefficients=co))
        coefficients.append(dict(residue=r,isolated=iso,total=total))
    discrepancies=[]
    for row in rows[1:]:
        n=row['n'];m,r=divmod(n-1,33);r+=1
        co=coefficients[r-1]['isolated'];pred=co[0]+m*(co[1]+m*co[2])
        if pred!=row['isolated']:discrepancies.append([n,row['isolated'],pred])
    total_exceptions=[]
    for row in rows[1:]:
        n=row['n'];m,i=divmod(n-1,33)
        a,b,c=coefficients[i]['total'];pred=a+b*m+c*m*m
        if pred!=row['states']:total_exceptions.append([n,row['states'],pred])
    assert total_exceptions==[[1,24,156],[2,8,21],[4,34,43],[5,9,10],[7,146,156],[13,922,936]]
    assert discrepancies==[[1,0,114],[4,27,35],[7,115,124],[13,685,699]]
    assert sum(c['isolated'][2] for c in coefficients)==1548
    assert sum(c['total'][2] for c in coefficients)==2162
    assert len(type_rows)==1081
    positives=[];covers=[]
    for n in range(80,113):
        ff=list(families(n));mins=[min(f[i] for f in ff) for i in range(1,6)]
        assert min(mins)>0
        positives.append(dict(n=n,minimum_y_S_L_M_Q=mins))
    for n in range(83,116):
        ff=list(families(n));mins=[min(f[i] for f in ff) for i in range(1,6)]
        assert all(a>=b for a,b in zip(mins,[9,4,5,9,4]))
        old=list(families(n-33))
        for a,b in zip(old,ff):
            assert a[0]==b[0] and [v-u for u,v in zip(a[1:],b[1:])]==[9,2,5,9,4]
        covers.append(dict(n=n,minimum_y_S_L_M_Q=mins,types=len(ff)))
    for n in range(83,137):
        for x in L[n]:
            assert any(all(a>=b for a,b in zip(x,t)) for t in tx)
    write('isolation137.json',dict(convention='N=33*m+r, 1<=r<=33, m>=0',
        types=type_rows,coefficients=coefficients,isolated_exceptions=discrepancies,total_exceptions=total_exceptions,
        exception_order=["tickets","actual","polynomial"],coefficient_order=["constant","linear","quadratic"],
        exact_polynomial_from=14,cumulative_density_numerator=774,cumulative_density_denominator=1081,
        positive_parameter_bases=positives))
    write('induction137.json',dict(translations=tx,core_translations=TRANSLATIONS,
         cover_from=83,cover_bases=covers,vertex_induction_from=84,
         root_tree_vertices=7940,root_tree_edges=7939,base_edges=8969,
         period_counts=requirements(33),parameter_shift=[9,2,5,9,4]))
    write('serial137.json',dict(version='v2.137',doi='10.5281/zenodo.24975268',date='2026-12-09',
        includes_empty=True,orders=ORDERS,rows=rows,base_tree_edges=len(tree),base_edges=len(ee),
        isolated_total_1_to_132=sum(z['isolated'] for z in rows[1:]),author_side_only=True))
    print('PASS 1081 affine types; 33 quadratic count formulas, four isolated and six total exceptions; density 774/1081',flush=True)

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    main()

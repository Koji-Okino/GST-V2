"""Separate author-side check from raw 24-column multiplicity enumeration.

Imports no v2.137 construction code and no inherited tickets133 enumerator.
The raw enumerator is retained byte-for-byte from v2.136.
"""
from budget import ROOT,cap
from inherited.raw136 import O,C,CORE,layer,abstract_bases,bounds,hit,valid,compositions
from collections import Counter,deque,defaultdict
from hashlib import sha256
import csv,json,sys

def read(name):return json.loads((ROOT/'data'/name).read_bytes())
def digest(xs):return sha256(''.join(','.join(map(str,x))+'\n' for x in xs).encode('ascii')).hexdigest()
def add(x,y):return tuple(a+b for a,b in zip(x,y))

def main():
    cap();assert sys.argv[1:] in ([],['--write'])
    report=read('serial137.json');poly=read('isolation137.json');ind=read('induction137.json');trap=read('trap137.json')
    L={n:layer(n) for n in range(137)};V=[];off={}
    for n,xs in L.items():off[n]=len(V);V.extend(xs)
    assert L[0]==[(0,)*24] and report['includes_empty'] and report['orders']==O
    adj=[[] for _ in V];upedges={};edges=0
    for n in range(1,137):
        prev={x:i+off[n-1] for i,x in enumerate(L[n-1])};ee=[]
        for j,y in enumerate(L[n],off[n]):
            for o,c in enumerate(y):
                if c==0:continue
                x=list(y);x[o]-=1;i=prev.get(tuple(x))
                if i is not None:
                    adj[i].append(j);adj[j].append(i);ee.append((i,j));edges+=n<=83
        upedges[n]=ee
    assert edges==8969
    reached={0:0}
    for n in range(1,137):
        q=deque(i for a,b in upedges[n] for i in (a,b) if i in reached)
        while q:
            i=q.popleft()
            for j in adj[i]:
                if j not in reached and sum(V[j])<=n:reached[j]=n;q.append(j)
    total=0;isolated=0
    for n,row in enumerate(report['rows']):
        assert row['n']==n and row['states']==len(L[n]) and row['states_sha256']==digest(L[n])
        isolated_n=sum(not adj[i] for i in range(off[n],off[n]+len(L[n])))
        hh=Counter(reached[i]-n for i in range(off[n],off[n]+len(L[n])) if i in reached)
        assert all(i in reached or not adj[i] for i in range(off[n],off[n]+len(L[n])))
        assert dict(sorted(hh.items()))=={int(k):v for k,v in row['minimum_extra_histogram'].items()}
        assert isolated_n==row['isolated'] and len(L[n])-isolated_n==row['reachable']
        assert max(hh,default=0)<=4
        if n:total+=len(L[n]);isolated+=isolated_n
    assert total==72363 and isolated==report['isolated_total_1_to_132']
    print('PASS raw enumeration: 72363 states,',isolated,'isolated, exact minimum-height histograms at 1..132',flush=True)

    with (ROOT/'data/root_tree137.csv').open(newline='') as f:
        rr=[tuple(map(int,r.values())) for r in csv.DictReader(f)]
    cost={0:(0,0)}
    for node,parent,n,peak,depth in sorted(rr,key=lambda t:t[4]):
        assert node not in cost and parent in cost and parent in adj[node]
        assert n==sum(V[node])<=83
        a,b=cost[parent];assert (peak,depth)==(max(a,n),b+1)
        assert peak<=n+4 and peak<=83
        cost[node]=(peak,depth)
    required={i for n in range(84) for i in range(off[n],off[n]+len(L[n])) if adj[i]}
    assert set(cost)==required and len(cost)==7940 and len(rr)==7939
    tx=list(map(tuple,ind['translations']))
    expected_core=[(9,0,2,0,7,9,6),(9,2,0,0,5,11,6),(9,0,0,2,9,9,4)]
    assert tx==[tuple(dict(zip(CORE,t)).get(o,0) for o in O) for t in expected_core]
    for t in tx:
        assert valid(t,33) and hit(t)==bounds(33) and cost[V.index(t)][0]==33
    for row in ind['cover_bases']:
        n=row['n'];bs=abstract_bases(n);old=abstract_bases(n-33)
        assert bs==sorted(add(x,tx[0]) for x in old)
        params=[]
        for b in bs:
            y,p,l,w,a,c,d=[b[O.index(o)] for o in CORE]
            assert p==w==0
            params.append((y,l,a-l,c,d-l))
        mins=list(map(min,zip(*params)))
        assert mins==row['minimum_y_S_L_M_Q'] and all(a>=b for a,b in zip(mins,[9,4,5,9,4]))
    assert [z['n'] for z in ind['cover_bases']]==list(range(83,116))
    for n in range(104):assert add(bounds(n),bounds(33))==bounds(n+33)
    print('PASS 7939 root-tree edges, three root paths at ceiling 33, and 33 edge-cover induction bases',flush=True)

    group=set(map(tuple,trap['closed_component']));assert len(group)==14
    tested=0
    for x in group:
        assert valid(x,sum(x)) and 7<=sum(x)<=10
        for o in range(24):
            for sign in (-1,1):
                y=list(x);y[o]+=sign;tested+=1
                if min(y)>=0 and sum(y)<=10 and valid(y,sum(y)):assert tuple(y) in group
    assert tuple(trap['witness']) in group and (0,)*24 not in group
    path=list(map(tuple,trap['path_to_empty']))
    assert path[0]==tuple(trap['witness']) and path[-1]==(0,)*24 and max(map(sum,path))==11
    for i,x in enumerate(path):
        assert valid(x,sum(x))
        if i:assert sum(abs(a-b) for a,b in zip(x,path[i-1]))==1
    assert len(path)-1==trap['path_operations'] and tested==672
    print('PASS 14-state closed trap: all 672 signed candidate moves; path to zero at ceiling eleven',flush=True)

    # The full affine types are separately rebuilt at positive parameter bases.
    type_groups=defaultdict(list)
    for t in poly['types']:type_groups[t['residue']].append(t)
    rebuilt=[];type_count=0
    bulk={'ABCD','CABD','CADB','CBAD'};tri=['ACBD','ACDB','ADCB']
    for row in poly['positive_parameter_bases']:
        n=row['n'];r=(n-1)%33+1;m=(n-r)//33
        bs=abstract_bases(n);stored={};co=[0,0,0];tot=[0,0,0];params=[]
        for t in type_groups[r]:
            y,S,A,B,Q=(t[k] for k in ['y','S','L','M','Q'])
            base=tuple(dict(zip(CORE,(y,0,S,0,A+S,B,Q+S))).get(o,t['outside'].count(o)) for o in O)
            assert base not in stored;stored[base]=t
        for x in bs:
            base=tuple(a-m*b for a,b in zip(x,tx[0]));assert base in stored
            t=stored[base];hh=hit(x)
            up=[O[i] for i,c in enumerate(C) if all(a+b>=d for a,b,d in zip(hh,c,bounds(n+1)))]
            down=[O[i] for i,c in enumerate(C) if all(a-b>=d for a,b,d in zip(hh,c,bounds(n-1)))]
            outside={o for o,c in zip(O,x) if o not in CORE and c}
            rejected=bool(up) or bool(set(down)&(bulk|outside))
            forced=[o for o in tri if o in down];q=0 if rejected else 3-len(forced)
            s=x[O.index('ACDB')]-2*m
            v=[(s+1)*(s+2)//2,2*s+3,2] if q==3 else [s+1,2,0] if q==2 else [1,0,0] if q==1 else [0,0,0]
            assert (up,down,rejected,forced,q,v)==(t['up'],t['removable'],t['rejected'],t['forced_triangle_zero'],t['free'],t['isolated_coefficients'])
            co=[a+b for a,b in zip(co,v)];tot=[a+b for a,b in zip(tot,[(s+1)*(s+2)//2,2*s+3,2])]
            y,p,l,w,a,c,d=[x[O.index(o)] for o in CORE];params.append((y,l,a-l,c,d-l))
        mins=list(map(min,zip(*params)))
        assert mins==row['minimum_y_S_L_M_Q'] and min(mins)>0
        assert len(bs)==len(stored)
        rebuilt.append(dict(residue=r,isolated=co,total=tot));type_count+=len(bs)
    assert sorted(rebuilt,key=lambda r:r['residue'])==poly['coefficients'] and type_count==1081
    assert [r['n'] for r in poly['positive_parameter_bases']]==list(range(80,113))
    exceptions=[]
    for n,row in enumerate(report['rows'][1:],1):
        m,r=divmod(n-1,33);r+=1;co=poly['coefficients'][r-1]['isolated'];prediction=co[0]+m*(co[1]+m*co[2])
        if row['isolated']!=prediction:exceptions.append([n,row['isolated'],prediction])
    assert exceptions==poly['isolated_exceptions']==[[1,0,114],[4,27,35],[7,115,124],[13,685,699]]
    ex=[]
    for n in range(1,133):
        m,i=divmod(n-1,33);c=poly['coefficients'][i]['total']
        z=sum(v*m**j for j,v in enumerate(c))
        if z!=len(L[n]):ex.append([n,len(L[n]),z])
    assert ex==poly['total_exceptions'] and [r[0] for r in ex]==[1,2,4,5,7,13]
    assert poly['exact_polynomial_from']==14
    assert sum(r['isolated'][2] for r in rebuilt)*1081==sum(r['total'][2] for r in rebuilt)*774
    print('PASS all 1081 type classifications; quadratic counts, four isolated and six total exceptions and cumulative density',flush=True)
    ext=read('restart137.json');classes=read('counts137.json')
    assert ext['orders']==O and tuple(ext['shift'])==tx[1]
    assert classes['fields']==['zero','one','two','three','four','isolated']
    idx={x:i for i,x in enumerate(V)}
    special=set()
    for m in range(4):
        base=idx[tuple(trap['witness']) if not m else tuple(a+m*b for a,b in zip(trap['witness'],tx[1]))]
        seen={base};q=deque([base])
        while q:
            for j in adj[q.popleft()]:
                if sum(V[j])<=10+33*m and j not in seen:seen.add(j);q.append(j)
        group={V[i] for i in seen}
        assert len(group)==14+int(m>0)
        ref=ext['component_'+str(min(m,1))]
        assert group=={tuple(a+max(0,m-1)*b for a,b in zip(x,tx[1])) for x in ref}
        assert [sum(sum(V[j])==33*m+r for j in seen) for r in range(7,11)]==[3+int(m>0),1,3,7]
        actual=[sum(sum(V[j])==33*m+r and not any(k<j for k in adj[j]) for j in seen) for r in range(7,11)]
        assert actual==[3+int(m>0),0,1,0]
        if m==1:
            assert {o:min(x[i] for x in group) for i,o in enumerate(O) if tx[1][i]}==ext['positive_minima_on_shift_support']
            assert min(ext['positive_minima_on_shift_support'].values())>0
        special.update(seen)
    side=[]
    for x in ext['component_1']:
        for label,t in [('ell',tx[0]),('w',tx[2])]:
            j=idx[add(x,t)];n=sum(V[j]);assert j not in special and j in cost
            assert cost[j][0]==n+int(not any(k<j for k in adj[j]))
            side.append([idx[tuple(x)],label,j,n,cost[j][0]])
    assert side==ext['side'] and len(side)==30
    for i in range(off[133]):
        if i not in reached:continue
        n=sum(V[i])
        assert reached[i]-n==(11-((n-1)%33+1) if i in special else int(i>0 and not any(j<i for j in adj[i])))
        if n<=83:assert cost[i][0]==reached[i]
    print('PASS exact spare classification for every state through 132 and 30 side translations')
    # Rebuild the no-deletion counts at three m values by summing actual
    # nonnegative splits of every unrestricted core triangle.
    induced=[]
    for r in range(1,34):
        col=classes['coefficients'][r-1]
        assert col['r']==r and col['total']==poly['coefficients'][r-1]['total'] and col['isolated']==poly['coefficients'][r-1]['isolated']
        for m in (3,4,5):
            n=33*m+r;count_up=0
            for x in abstract_bases(n):
                hh=hit(x)
                if not any(all(a+b>=d for a,b,d in zip(hh,c,bounds(n+1))) for c in C):continue
                down={j for j,c in enumerate(C) if all(a-b>=d for a,b,d in zip(hh,c,bounds(n-1)))}
                ii=[O.index(o) for o in CORE];S=x[ii[2]]
                if any(x[j]>0 for j in down-set(ii[1:4])):continue
                count_up+=sum(all(not v for k,v in zip(ii[1:4],bits) if k in down) for bits in compositions(S,3))
            ev=lambda k:sum(x*m**j for j,x in enumerate(col[k]))
            assert ev('up_only')==count_up and ev('one')==count_up+{7:-4,9:-1,10:7}.get(r,0)
            assert [ev('two'),ev('three'),ev('four')]==[3*(r==9),int(r==8),4*(r==7)]
            assert sum(ev(k) for k in classes['fields'])==ev('total')
    for n in range(1,133):
        hist=[sum(reached.get(i,-1)==n+b for i in range(off[n],off[n+1])) for b in range(5)]
        hist.append(len(L[n])-sum(hist))
        assert ext['histograms'][n]==[n]+hist
        m,r=divmod(n-1,33);vals=[sum(a*m**j for j,a in enumerate(classes['coefficients'][r][k])) for k in classes['fields']]
        if vals!=hist:induced.append(dict(n=n,actual=hist,polynomial=vals))
    assert induced==classes['histogram_exceptions']
    assert [sum(row[k][2] for row in classes['coefficients']) for k in classes['fields']]==classes['leading_sums']==[572,42,0,0,0,1548]
    print('PASS all six class polynomials, six corrected rows, leading sums',classes['leading_sums'])
    result=dict(exact_spare_classification=True,side_translations=30,author_side_only=True,raw_layers=137,matched_states_1_to_132=total,
        isolated_states_1_to_132=isolated,tree_edges=len(rr),base_edges=edges,
        trap_states=len(trap['closed_component']),trap_candidate_moves=tested,translated_trap_states=len(ext['component_1']),affine_types=type_count,
        coefficient_residues=33,imports_construction=False,minimum_height_histograms=132)
    raw=(json.dumps(result,indent=2)+'\n').encode('ascii');p=ROOT/'data/second137.json'
    if '--write' in sys.argv:p.write_bytes(raw)
    else:assert p.read_bytes()==raw

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    main()

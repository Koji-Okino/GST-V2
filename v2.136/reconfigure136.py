"""Exact certificates for all-count rewrite and serial-buffer connectivity."""
from budget import ROOT,cap
from inherited.tickets133 import laws,ORDERS,CORE,HITS,requirements,families
from voltage136 import voltage,templates
from collections import Counter,deque
import csv,json,sys
from hashlib import sha256

FINITE={3:2,6:5,8:5,11:3,12:2,14:6,15:5,17:3,21:2,26:3,30:5,32:3,33:2}
def residue(n):return (n-1)%33+1
def serial_bound(n):return 0 if n in (3,6) else FINITE.get(residue(n))
def rewrite_bound(n):return 0 if n in (3,6) else 1 if n%3==1 else 2
def state(x):return tuple(x.get(o,0) for o in ORDERS)
def hit(x):return tuple(sum(c*HITS[o][i] for o,c in zip(ORDERS,x)) for i in range(7))
def feasible(x,n):return min(x)>=0 and sum(x)==n and all(a>=b for a,b in zip(hit(x),requirements(n)))
def h(x):return sum(c for o,c in zip(ORDERS,x) if o[0]=='A' and o[-1]=='D')

class DSU:
    def __init__(self,n):self.p=list(range(n));self.s=[1]*n
    def root(self,i):
        while self.p[i]!=i:self.p[i]=self.p[self.p[i]];i=self.p[i]
        return i
    def join(self,i,j):
        a,b=self.root(i),self.root(j)
        if a==b:return False
        if self.s[a]<self.s[b]:a,b=b,a
        self.p[b]=a;self.s[a]+=self.s[b];return True

def rewrite_forest(xs,b):
    n=sum(xs[0]);dsu=DSU(len(xs));seen={};edges=[]
    if n<b:return {len(xs):1},edges
    width=(n+1).bit_length();units=[1<<(width*j) for j in range(24)]
    for i,x in enumerate(xs):
        key=sum(v*u for v,u in zip(x,units));support=[j for j,v in enumerate(x) if v]
        for j in support:
            removals=[(j,)] if b==1 else [(j,k) for k in support if k>j or k==j and x[j]>1]
            for rem in removals:
                z=key-sum(units[k] for k in rem)
                if z in seen:
                    a=seen[z]
                    if dsu.join(i,a):edges.append((i,a,sum(abs(v-w) for v,w in zip(x,xs[a]))//2))
                else:seen[z]=i
    hist=Counter(dsu.s[i] for i in range(len(xs)) if dsu.root(i)==i)
    return dict(sorted(hist.items())),edges

def serial_graph(n,b,layers,up):
    offsets=[];vertices=[]
    for k in range(n,n+b+1):offsets.append(len(vertices));vertices.extend(layers[k])
    adj=[[] for _ in vertices]
    for k in range(b):
        for i,j,o in up[n+k]:
            a,c=offsets[k]+i,offsets[k+1]+j
            adj[a].append(c);adj[c].append(a)
    parent={0:None};q=deque([0])
    while q:
        i=q.popleft()
        for j in adj[i]:
            if j not in parent:parent[j]=i;q.append(j)
    base=len(layers[n]);assert all(i in parent for i in range(base)),(n,b)
    used={0}
    for i in range(base):
        while i not in used:used.add(i);i=parent[i]
    tree=[(i,parent[i]) for i in sorted(used) if i]
    return vertices,parent,tree

def dump(name,obj):
    raw=(json.dumps(obj,indent=2)+'\n').encode('ascii');p=ROOT/'data'/name
    if '--write' in sys.argv:p.write_bytes(raw)
    else:assert p.read_bytes()==raw,name
def table(name,header,rows):
    import io
    out=io.StringIO(newline='');w=csv.writer(out,lineterminator='\n');w.writerow(header);w.writerows(rows)
    raw=out.getvalue().encode('ascii');p=ROOT/'data'/name
    if '--write' in sys.argv:p.write_bytes(raw)
    else:assert p.read_bytes()==raw,name

def main():
    cap();assert sys.argv[1:] in ([],['--write'])
    layers={n:sorted(state(x) for x in laws(n)) for n in range(1,139)}
    for n,xs in layers.items():
        assert len(xs)==len(set(xs)) and all(feasible(x,n) for x in xs)
    up={}
    for n in range(1,138):
        ix={x:i for i,x in enumerate(layers[n+1])};ee=[]
        for i,x in enumerate(layers[n]):
            for o in range(24):
                y=list(x);y[o]+=1;j=ix.get(tuple(y))
                if j is not None:ee.append((i,j,o))
        up[n]=ee
    rewrite_trees=[];serial_trees=[];rows=[]
    for n in range(1,133):
        xs=layers[n];a,e1=rewrite_forest(xs,1);b,e2=rewrite_forest(xs,2)
        assert sum(b.values())==1
        assert (sum(a.values())==1)==(rewrite_bound(n)<=1)
        if n<=82:rewrite_trees.extend((n,*e) for e in (e1 if rewrite_bound(n)<=1 else e2))
        buf=serial_bound(n);serial_nodes=None
        if buf is not None:
            vertices,parent,tree=serial_graph(n,buf,layers,up)
            serial_nodes=len(tree)+1
            if n<=82:serial_trees.extend((n,*e) for e in tree)
        digest=sha256(''.join(','.join(map(str,x))+'\n' for x in xs).encode('ascii')).hexdigest()
        rows.append(dict(n=n,states=len(xs),states_sha256=digest,one_ticket_components=a,two_ticket_components=b,
                         rewrite_bound=rewrite_bound(n),serial_buffer=buf,
                         dead_ends=len(xs)-len({i for i,j,o in up[n]}),serial_tree_nodes=serial_nodes))
    assert sum(z['states'] for z in rows)==72363
    table('rewrite_trees136.csv',['n','child','parent','cost'],rewrite_trees)
    table('serial_trees136.csv',['n','child','parent'],serial_trees)
    print('PASS 132 layers, 72363 laws; rewrite and serial upper bounds',flush=True)

    induction=[]
    for n in range(83,116):
        fs=list(families(n));old=list(families(n-33))
        assert len(fs)==len(old)
        mins=[min(t[j] for t in fs) for j in range(1,6)]
        assert all(a>=b for a,b in zip(mins,[9,4,5,9,4]))
        for x,y in zip(old,fs):
            assert x[0]==y[0] and [b-a for a,b in zip(x[1:],y[1:])]==[9,2,5,9,4]
        induction.append(dict(n=n,templates=len(fs),minimum_y_S_L_M_R=mins))
    rewrite_lower=[]
    for r in range(1,34):
        if r%3==1:continue
        n=r+33 if r in (3,6) else r
        x=min(layers[n],key=h);y=max(layers[n],key=h);assert h(x)<h(y)
        rewrite_lower.append(dict(residue=r,start=n,x=x,y=y,h=[h(x),h(y)]))
    dead=[]
    for r in range(1,34):
        if r in FINITE or r==23:continue
        outgoing={i for i,j,o in up[r]}
        i=next(i for i in range(len(layers[r])) if i not in outgoing)
        x=layers[r][i]
        assert not any(feasible(tuple(v+int(j==o) for j,v in enumerate(x)),r+1) for o in range(24))
        dead.append(dict(residue=r,x=x))
    assert len(dead)==19
    cd=ORDERS.index('CDAB');trap=next(x for x in layers[23] if x[cd]==1)
    no_cd=next(x for x in layers[23] if x[cd]==0)
    assert all(ORDERS[o] in ('CABD','CBAD') for i,j,o in up[23])
    assert all(x[cd]==0 for x in layers[25])
    dump('induction136.json',dict(rows=induction,rewrite_lower=rewrite_lower,dead_witnesses=dead,
         trap23=dict(x=trap,y=no_cd),translation_core_vectors=[
             [9,0,2,0,7,9,6],[9,2,0,0,5,11,6],[9,0,0,2,9,9,4]]))
    print('PASS 33 induction rows, 22 rewrite obstructions, 19 dead ends and residue-23 trap',flush=True)

    certificates=[]
    for r,b in FINITE.items():
        z=voltage(r,b-1);coordinate=1 if r==8 else 0
        comp=next(c for c in z['components'] if 0 in c['members']);members=set(comp['members'])
        assert all(d[coordinate]==0 for d in comp['cycles'])
        phi={i:z['potential'][i][coordinate] for i in members}
        for i,j,a,c,o in z['edges']:
            assert (i in members)==(j in members)
            if i in members:assert phi[j]-phi[i]==(a,c)[coordinate]
        n=r+33 if r in (3,6) else r
        x=templates(n)[0];U=(0,1,-1,0,-1,1,0);V=(0,0,-1,1,1,0,-1)
        move=V if coordinate else U
        y=tuple(v+(move[CORE.index(o)] if o in CORE else 0) for o,v in zip(ORDERS,x))
        assert feasible(x,n) and feasible(y,n)
        cert=dict(residue=r,forbidden_buffer=b-1,coordinate=coordinate,
                  layer_bases=[templates(r+k) for k in range(b)],
                  edges=z['edges'],component=sorted(members),potential=phi,
                  witness_start=n,x=x,y=y)
        certificates.append(cert)
    dump('invariants136.json',certificates)
    print('PASS 13 periodic affine invariants for sharp serial lower bounds',flush=True)

    vertices,parent,_=serial_graph(14,6,layers,up)
    x=templates(14)[0];y=tuple(v+(dict(zip(CORE,(0,1,-1,0,-1,1,0))).get(o,0)) for o,v in zip(ORDERS,x))
    source=vertices.index(x);target=vertices.index(y)
    # Search from the selected lower-bound witness, in both directions at each height.
    index={v:i for i,v in enumerate(vertices)};par={source:None};q=deque([source])
    while q and target not in par:
        i=q.popleft();v=vertices[i]
        for o in range(24):
            for s in (-1,1):
                w=list(v);w[o]+=s;j=index.get(tuple(w))
                if j is not None and j not in par:par[j]=i;q.append(j)
    path=[];i=target
    while i is not None:path.append(vertices[i]);i=par[i]
    path.reverse();assert path[0]==x and path[-1]==y
    assert max(map(sum,path))==20
    table('serial_example136.csv',['step','tickets',*ORDERS],[(i,sum(v),*v) for i,v in enumerate(path)])
    dump('reconfigure136.json',dict(version='v2.136',doi='10.5281/zenodo.24938496',
        date='2026-12-09',orders=ORDERS,finite_residues=FINITE,rows=rows,
        rewrite_certificate_edges=len(rewrite_trees),serial_certificate_edges=len(serial_trees),
        example14=dict(operations=len(path)-1,direct_rewrites=sum(abs(a-b) for a,b in zip(x,y))//2,
                       peak=20),author_side_only=True))
    print('PASS certificate edges',len(rewrite_trees),len(serial_trees),'example operations',len(path)-1,flush=True)

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    main()

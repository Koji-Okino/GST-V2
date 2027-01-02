"""Exact fixed and adaptive query design for the 70-prefix fibre."""
from probes115 import *
from functools import lru_cache
from math import prod

def bits(x):
    while x:
        z=x&-x;yield z.bit_length()-1;x-=z

def fixed(P,n):
    parts=list(P);choices=list(P.values())
    edges={sum(1<<u for u,blocks in enumerate(parts)
               if not any((v>>i)&1 and (v>>j)&1 for v in blocks))
           for i,j in combinations(range(n),2)}
    assert 0 not in edges
    def shrink(E):
        arr=[]
        for q in sorted(set(E),key=lambda v:(v.bit_count(),v)):
            if not any(k&q==k for k in arr):arr.append(q)
        return tuple(arr)
    @lru_cache(None)
    def rec(E):
        if not E:return 0,1,1,()
        if not E[0]:return 1000,0,0,()
        j=max(bits(E[0]),key=lambda j:sum((v>>j)&1 for v in E));b=1<<j
        l,a,c,y=rec(tuple(k for k in E if not k&b))
        l+=1;c*=len(choices[j]);y=tuple(sorted(y+(choices[j][0],)))
        ll,aa,cc,yy=rec(shrink(v&~b for v in E))
        if ll<l:return ll,aa,cc,yy
        if l<ll:return l,a,c,y
        return l,a+aa,c+cc,min(y,yy)
    R=shrink(edges)
    size,sets,weighted,example=rec(R)
    return dict(minimum=size,optimal_partition_sets=sets,example=example,
                essential_constraints=len(R),states=rec.cache_info().currsize),weighted

def adaptive(P,n,groups,answers):
    sets=list(P);indices=[q[0] for q in P.values()]
    @lru_cache(None)
    def adapt(S):
        if S.bit_count()<=1:return (0,-1)
        best=1000;index=-1
        for j,blocks in enumerate(sets):
            children=[v&S for v in blocks if v&S]
            if len(children)<2:continue
            val=1+max(adapt(v)[0] for v in children)
            if val<best:best=val;index=j
        assert index>=0
        return best,index
    def tree(S):
        depth,j=adapt(S)
        if not depth:return dict(predecessors=groups[next(bits(S))])
        c=indices[j];z={}
        for v in sets[j]:
            if v&S:
                ans=answers[c][next(bits(v&S))]
                z[ans]=tree(v&S)
        return dict(c=c,branches=z)
    root=(1<<n)-1
    depth,j=adapt(root)
    return dict(minimum=depth,states=adapt.cache_info().currsize,tree=tree(root))

def family(rows,groups,key):
    ids=[next(i for i,a in enumerate(rows) if a['s']==z[0]) for z in groups]
    inc=key=='increment_exceptions'
    updates=defaultdict(list)
    for i in ids:
        for c,*vs in rows[i][key]:updates[c].append((i,tuple(vs)))
    P=defaultdict(list);answers={};values={};ref={}
    for c in sorted(updates):
        if inc:values={i:(0,) for i in ids}
        values.update(updates[c])
        d=defaultdict(int)
        for j,i in enumerate(ids):d[values[i]]|=1<<j
        k=tuple(sorted(d.values()))
        if len(k)<=1:continue
        P[k].append(c)
        l,u=model(c)
        if inc:
            x,y=model(c+1);base=(y-x-u+l,)
        elif key=='count_offsets':base=(u-l+1,)
        else:base=(l,u)
        answers[c]=[','.join(str(a+b) for a,b in zip(base,values[i])) for i in ids]
        ref[c]=values[ids[0]]
    f,w=fixed(P,len(ids));a=adaptive(P,len(ids),groups,answers)
    if inc:f['optimal_index_sets']=w
    assert len({tuple(answers[c][j] for c in f['example']) for j in range(len(ids))})==len(ids)
    for j,L in enumerate(groups):
        p=a['tree'];depth=0
        while 'c' in p:
            p=p['branches'][answers[p['c']][j]];depth+=1
        assert depth<=a['minimum'] and p['predecessors']==L
    return dict(partitions=len(P),fixed=f,adaptive=a)

def target(rows):
    cols=signatures(rows);n=len(rows)
    active={i for i,v in enumerate(rows) if v['increment_exceptions']}
    assert len(active)==66
    covered={c:{j for j,a in enumerate(col) if a} for c,col in cols.items()}
    assert set().union(*covered.values())==active and all(x!=active for x in covered.values())
    witness=next(i for i,v in enumerate(rows) if v['s']==719)
    two=next(i for i,v in enumerate(rows) if v['s']==1002899)
    F=[k for k,t in covered.items() if witness in t]
    G=[k for k,t in covered.items() if two in t]
    pairs=sorted((i,j) for i in G for j in F if covered[i]|covered[j]==active)
    assert F==[2122,2123] and G==[1,2,3,4,7,9] and pairs==list(product_local([2,4,9],F))
    earliest=[min(k for k,t in covered.items() if i in t) for i in active]
    def where(a,b):
        i,j=[next(i for i,v in enumerate(rows) if v['s']==s) for s in (a,b)]
        return [k for k,vs in cols.items() if vs[i]!=vs[j]]
    assert where(502957,503023)[0]==26548
    assert where(501953,501991)==[1,62744]
    assert len({tuple(v[i] for k,v in cols.items() if k<=26548) for i in range(n)})==42
    return dict(global_minimum_window=[1,26548],nonconstant_indices=len(cols),last=max(cols),first_mismatch_histogram=dict(sorted(Counter(earliest).items())),
        optimal_pairs=pairs,minimum_prefix=max(earliest),minimum_window=[9,2122],
        witness_719=F,witness_1002899=G)

def product_local(A,B):
    return [(i,j) for i in A for j in B]

def run():
    inp=json.loads((DATA/'changes115.json').read_bytes());rows=inp['rows']
    cls=inp['classes'];groups=cls['offsets']
    assert all(groups==groups_local(rows,k)==v for k,v in cls.items())
    assert len(groups)==42 and len(rows)==70 and groups[0]==[485,493,517,575]
    result=dict(classes=groups,multiplicities=dict(sorted(Counter(map(len,groups)).items())),target=target(rows))
    for key in ['increment_exceptions','count_offsets','offsets']:
        z=family(rows,groups,key)
        result[key]=z
        print(key,z['partitions'],z['fixed'],'adaptive',z['adaptive']['minimum'],z['adaptive']['states'],flush=True)
    assert [(result[k]['fixed']['minimum'],result[k]['adaptive']['minimum']) for k in
            ['increment_exceptions','count_offsets','offsets']]==[(24,7),(18,5),(17,5)]
    print(result['target'])
    return result
groups_local=groups
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    limit_pc();v=run()
    p=DATA/'design115.json';b=(json.dumps(v,indent=2)+'\n').encode('ascii')
    if sys.argv[1:]==['--write']:p.write_bytes(b)
    else:assert p.read_bytes()==b

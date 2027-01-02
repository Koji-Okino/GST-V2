"""Second check from sparse endpoint changes. No search or tree-builder imports."""
from bisect import bisect_right
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path
import json, sys
D = Path(__file__).resolve().parent
sys.path.insert(0, str(D/'baseline107'/'baseline106'/'scripts'))
from pc_limit import limit_pc
if not __debug__: raise RuntimeError('Enable assertions')
limit_pc()
def load(k):
    return json.loads((D/'data'/(k+'.json')).read_bytes())
data=load('changes115')
w=load('witness116')
classes=w['classes']
S={r['s']:r['offsets'] for r in data['rows']}
assert len(S)==sum(map(len,classes))==70 and set(S)==set(sum(classes,[]))
assert len(classes)==42 and classes[:3]==[[485,493,517,575],[719,733],[823]]
for g in classes:
    assert all(S[s]==S[g[0]] for s in g)
keys={s:[v[0] for v in a] for s,a in S.items()}
def endpoints(s,c):
    _,a,b=S[s][bisect_right(keys[s],c)-1]
    if c==1:return 3+a,3+b
    return (2*c+c//354-2+int(c in {2,3,4,706,707,1061,1415,1769} or 349<=c<=353)+a,
            3*c-3+int(c<=9)+int(c==2)+b)
def value(s,t,c):
    l,u=endpoints(s,c)
    if t=='I':return f'{l},{u}'
    if t=='w':return str(u-l+1)
    assert t=='D'
    a,b=endpoints(s,c+1)
    return str(b-a-u+l)
def partition(t,c):
    masks=defaultdict(int)
    for i,g in enumerate(classes): masks[value(g[0],t,c)]|=1<<i
    return tuple(sorted(masks.values()))
def check_runs():
    # All endpoint offsets are constant between consecutive breakpoints.
    cuts=sorted(set(x for a in keys.values() for x in a))
    cap=Counter()
    for t in 'DwI':
        for j,c in enumerate(cuts):
            if t=='D':
                if c==1:continue
                c-=1
                length=1
            else:length=cuts[j+1]-c if j+1<len(cuts) else 4
            m=partition(t,c)
            if len(m)>1:cap[t,m]=min(4,cap[t,m]+length)
    found={}
    for q in w['queries']:
        t=q['kind'];m=tuple(q['blocks'])
        assert len(m)<=7 and (t,m) not in found and partition(t,q['c'])==m
        assert q['answers']==[value(g[0],t,q['c']) for g in classes]
        found[t,m]=min(4,sum(4 if b is None else b-a+1 for a,b in q['runs']))
    assert cap==found and len(cap)==122 and len({m for t,m in cap})==117
    print('Endpoint-only reconstruction: 122 typed partitions, 117 distinct, all capacities through 4.')
    for group in ['distinct','repeatable']:
        for tag,plan in w[group].items():
            assert group!='distinct' or len(set(map(tuple,plan)))==len(plan)
            assert all(t in tag[:-1] and c>=1 for t,c in plan)
            words=[[value(g[0],t,c) for t,c in plan] for g in classes]
            assert min(sum(a!=b for a,b in zip(x,y)) for x,y in combinations(words,2))==int(tag[-1])
        print(group,len(w[group]),'schedules recomputed from endpoint changes.')
def check_tree(node,alive,r,used,tag):
    if type(node)==int:
        assert list(alive)==[node]
        return 0
    t,c,children=node
    assert t in tag and c>0 and (t,c) not in used
    true={i:value(classes[i][0],t,c) for i in alive}
    assert set(true.values())==set(children)-{'?'} and ('?' in children)==(r>0)
    assert next(iter(children))!='?'
    depths=[]
    for v,child in children.items():
        x={i:k-int(v!='?' and v!=true[i]) for i,k in alive.items()}
        x={i:k for i,k in x.items() if k>=0}
        assert x
        depths.append(check_tree(child,x,r-int(v=='?'),used|{(t,c)},tag))
    # Every unlisted ordinary symbol charges one error to all survivors.
    # Its resulting budgets are dominated by those on the first ordinary branch.
    return 1+max(depths)
def examples(trees):
    for s in (485,719):
        node=trees['1,1']['tree']
        remaining={g[0]:1 for g in classes}
        trace=[]
        while type(node)!=int:
            t,c,answers=node
            v=['4959,7428','?'][len(trace)] if len(trace)<2 else value(s,t,c)
            if not trace:assert value(s,t,c)=='4958,7428'
            remaining={h:k-int(v!='?' and v!=value(h,t,c)) for h,k in remaining.items()}
            remaining={h:k for h,k in remaining.items() if k>=0}
            trace.append(len(remaining))
            if len(trace)==8:assert set(remaining)==({485} if s==485 else {719,823})
            node=answers[v]
        assert s in classes[node]
        assert trace==[42,42,13,7,5,3,3]+([1] if s==485 else [2,1])
        print(s,trace,classes[node])
if __name__=='__main__':
    check_runs()
    trees=load('trees116')
    for name,d in trees.items():
        e,u=(1,0) if name=='DI' else map(int,name.split(','))
        depth=check_tree(d['tree'],dict.fromkeys(range(42),e),u,set(),'DI' if name=='DI' else 'DwI')
        assert depth==5+3*e+u
    print('All seven trees checked by propagating integer error budgets.')
    examples(trees)

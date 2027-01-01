"""Certify the exact minimum spare capacity for each movable allocation."""
from budget import ROOT,cap
from inherited.tickets133 import ORDERS,CORE,laws,HITS,requirements
from collections import Counter,deque
import sys,csv,json
D=ROOT/'data'
def load(f):return json.loads((D/f).read_bytes())
def plus(x,t,k=1):return tuple(a+k*b for a,b in zip(x,t))
def key(x):return (sum(x),x)
def changes(x,ceiling):
    n=sum(x);h=[sum(a*HITS[o][j] for a,o in zip(x,ORDERS)) for j in range(7)]
    for s in (-1,1):
        if not 0<=n+s<=ceiling:continue
        req=requirements(n+s)
        for i,o in enumerate(ORDERS):
            if x[i]+s>=0 and all(a+s*b>=c for a,b,c in zip(h,HITS[o],req)):
                y=list(x);y[i]+=s;yield tuple(y)
def component(x,ceiling):
    seen={x};q=deque([x])
    while q:
        for y in changes(q.popleft(),ceiling):
            if y not in seen:seen.add(y);q.append(y)
    return seen
def make():
    t0,tp,tw=map(tuple,load('induction137.json')['translations'])
    trap=load('trap137.json');w=tuple(trap['witness'])
    C0=component(w,10);C1=component(plus(w,tp),43)
    assert C0==set(map(tuple,trap['closed_component']))
    assert {plus(x,tp) for x in C0}<C1
    for m,g in enumerate((C0,C1)):
        assert Counter(sum(x)-33*m for x in g)=={7:3+m,8:1,9:3,10:7}
    assert all(all(b==0 or a>0 for a,b in zip(x,tp)) for x in C1)
    assert all({plus(x,tp,k) for x in C1}==component(plus(w,tp,k+1),43+33*k) for k in (1,2))
    special=C0|{plus(x,tp,k) for x in C1 for k in range(3)}
    rows=load('serial137.json')['rows']
    states=[];hist=[];lookup={}
    for n in range(133):
        layer=sorted(tuple(t.get(o,0) for o in ORDERS) for t in laws(n))
        if n<=83:states.extend(layer)
        counts=Counter()
        for x in layer:
            nb=list(changes(x,n+1));down=any(sum(y)<n for y in nb)
            if not nb:counts['isolated']+=1;continue
            value=10-(n-1)%33 if x in special else int(n>0 and not down)
            counts[str(value)]+=1
            if n<=83:lookup[x]=value
        assert counts==Counter(rows[n]['minimum_extra_histogram'])+Counter(isolated=rows[n]['isolated'])
        hist.append([n]+[counts[str(i)] for i in range(5)]+[counts['isolated']])
    paths={(0,)*24:(0,0)}
    with (D/'root_tree137.csv').open() as f:
        for row in csv.DictReader(f):
            i=int(row['node']);x=states[i]
            assert x not in paths and int(row['path_peak'])==sum(x)+lookup[x]
            paths[x]=(i,int(row['path_peak']))
    assert paths.keys()==lookup.keys()
    side=[]
    for x in sorted(C1,key=key):
        for name,t in [('ell',t0),('w',tw)]:
            y=plus(x,t);assert y not in special and y in paths
            i,h=paths[y];assert h==sum(y)+int(not any(changes(y,sum(y))))
            side.append([paths[x][0],name,i,sum(y),h])
    assert len(side)==30
    print('PASS exact base peaks for all',len(paths),'movable states including zero')
    print('PASS two connected closed components at ceilings 10 and 43, sizes 14 and 15')
    print('PASS 30 side translations, spare counts',dict(Counter(r[4]-r[3] for r in side)))
    print('PASS histograms through 132. Exactly four spares at 7, 40, 73, 106:',[r[5] for r in hist if r[5]])
    return dict(orders=ORDERS,component_0=sorted(C0,key=key),component_1=sorted(C1,key=key),
        shift=tp,positive_minima_on_shift_support={o:min(x[i] for x in C1) for i,o in enumerate(ORDERS) if tp[i]},
        side_columns=['source_id','translation','target_id','tickets','tree_peak'],side=side,
        histogram_columns=['N','zero','one','two','three','four','isolated'],histograms=hist)
def classify(x):
    if len(x)!=24 or any(type(i)!=int or i<0 for i in x):raise ValueError('Invalid allocation')
    n=sum(x)
    if any(sum(a*HITS[o][j] for a,o in zip(x,ORDERS))<r for j,r in enumerate(requirements(n))):
        raise ValueError('Allocation is not optimal')
    if not n:return 0
    m,r=divmod(n-1,33);r+=1
    if 7<=r<=10:
        db=load('restart137.json')
        y=plus(x,db['shift'],1-m) if m else x
        if list(y) in db['component_'+str(int(m>0))]:return 11-r
    if any(changes(x,n)):return 0
    return 1 if any(changes(x,n+1)) else 'isolated'
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    cap()
    if sys.argv[1:2]==['--query']:
        d=json.loads(sys.argv[2]);assert isinstance(d,dict) and set(d)<=set(ORDERS)
        print(classify(tuple(d.get(o,0) for o in ORDERS)))
    else:
        assert sys.argv[1:] in ([],['--write'])
        data=(json.dumps(make(),indent=2)+'\n').encode('ascii');p=D/'restart137.json'
        if '--write' in sys.argv:p.write_bytes(data)
        else:assert data==p.read_bytes()

"""Every sixth-order catalogue at every horizon through 33, by two calculations."""
from budget import ROOT,cap
from inherited.tickets133 import laws,CORE,ORDERS,UNIVERSAL
from check_growth134 import O,layer,cost
import csv,io,json,sys

def compute():
    # Bijection-based sparse laws with the positive-part transition cost.
    sparse=[{frozenset()}]
    forced={}
    for n in range(1,34):
        rows=list(laws(n));size=min(map(len,rows))
        good={frozenset(d.items()) for d in rows if len(d)==size}
        sparse.append(good)
        if n in (6,8):
            assert len(good)==1
            forced[str(n)]=sorted(o for o,_ in next(iter(good)))
    assert set(forced['6'])|set(forced['8'])==set(UNIVERSAL)
    candidates=sorted(set(ORDERS)-set(UNIVERSAL))
    primary={}
    for extra in candidates:
        allowed=set(UNIVERSAL)|{extra};dp={frozenset():0};values=[]
        for n in range(1,34):
            nxt={}
            for y in sparse[n]:
                yd=dict(y)
                if not yd.keys()<=allowed:continue
                nxt[y]=min(v+sum(max(0,a-yd.get(o,0)) for o,a in x) for x,v in dp.items())
            dp=nxt;values.append(min(dp.values()))
        primary[extra]=values
    # Raw 24-column search with L1 transition costs. No bijection is used here.
    raw=[{(0,)*24}]
    for n in range(1,34):
        rows=layer(n);size=min(sum(v>0 for v in t) for t in rows)
        raw.append({t for t in rows if sum(v>0 for v in t)==size})
    secondary={}
    for extra in candidates:
        ids={i for i,o in enumerate(O) if o in UNIVERSAL or o==extra}
        dp={(0,)*24:0};values=[]
        for n in range(1,34):
            dp={y:min(v+cost(x,y) for x,v in dp.items()) for y in raw[n]
                if all(i in ids or not a for i,a in enumerate(y))}
            values.append(min(dp.values()))
        secondary[extra]=values
    assert primary==secondary
    old=json.loads((ROOT/'data/growth134.json').read_bytes())
    for extra,values in primary.items():
        assert values[32]==old['six_order_costs_at_33'][extra]
        assert values[25:]==[9 if extra=='ACDB' else 11]*8
    assert len(candidates)==19
    out=io.StringIO();w=csv.writer(out,lineterminator='\n')
    w.writerow(['additional_order']+[f'H{n}' for n in range(26,34)])
    for extra,values in primary.items():w.writerow([extra]+values[25:])
    obj=dict(version='v2.134',revision='v2134b',horizons=list(range(1,34)),
             candidate_count=19,forced_minimum_support_laws=forced,
             minimum_rewrites=primary,two_calculations_equal=True,
             comparisons=19*33,unique_nine_rewrite_addition_H26_to_33='ACDB')
    return {'catalogues134.json':(json.dumps(obj,indent=2)+'\n').encode('ascii'),
            'catalogues134.csv':out.getvalue().encode('ascii')}

def main():
    cap();assert sys.argv[1:] in ([],['--write'])
    for name,value in compute().items():
        p=ROOT/'data'/name
        if sys.argv[1:]:p.write_bytes(value)
        else:assert p.read_bytes()==value,name
    print('PASS all 627 catalogue-horizon costs agree between two calculations')
    print('PASS all 152 costs at H=26..33: ACDB nine; each other addition eleven')
    print('PASS counts six and eight force U; horizon 26 excludes every other catalogue forever')

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    main()

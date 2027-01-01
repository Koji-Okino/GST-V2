"""Audit affine-type totals, the sharp cover threshold, and base singletons."""
from budget import ROOT,cap
from check_reconfigure136 import abstract_bases,bounds,layer,O,CORE
import json,sys

def main():
    cap();assert sys.argv[1:] in ([],['--write'])
    ind=json.loads((ROOT/'data/induction136.json').read_bytes())
    T=[tuple(t[CORE.index(o)] if o in CORE else 0 for o in O) for t in ind['translation_core_vectors']]
    expected={(0,0):1,(0,1):4,(0,2):10,(1,0):28,(1,1):127,(1,2):341};rows=[]
    for r in range(1,34):
        b=bounds(r);slack=r-sum(b[:2]),r-sum(b[2:5]);bs=abstract_bases(r)
        assert len(bs)==expected[slack]
        assert abstract_bases(r+33)==sorted(tuple(a+c for a,c in zip(x,T[0])) for x in bs)
        assert bounds(r+33)==tuple(a+b for a,b in zip(bounds(r),bounds(33)))
        rows.append(dict(residue=r,slacks=slack,types=len(bs)))
    xs=layer(82)
    bad=[x for x in xs if not any(all(a>=b for a,b in zip(x,t)) for t in T)]
    assert len(bad)==3
    assert all([x[O.index(o)] for o in ('ACBD','ACDB','ADCB')]==[1,1,1] for x in bad)
    minima=[min(r['minimum_y_S_L_M_R'][i] for r in ind['rows']) for i in range(5)]
    assert minima==[21,4,11,22,9]
    singleton={n:layer(n) for n in (3,6)}
    assert all(len(x)==1 for x in singleton.values())
    for r in range(1,34):
        if r not in (3,6):assert len(layer(r))>=2
    out=dict(type_totals=[expected[k] for k in sorted(expected)],residue_rows=rows,
             sharp_threshold=83,uncovered_at_82=bad,induction_minima=minima,singletons=singleton)
    raw=(json.dumps(out,indent=2)+'\n').encode('ascii');p=ROOT/'data/structure136.json'
    if sys.argv[1:]:p.write_bytes(raw)
    else:assert p.read_bytes()==raw
    print('PASS six type counts, 33 residue shifts, three obstructions at 82, and singleton exceptions')
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    main()

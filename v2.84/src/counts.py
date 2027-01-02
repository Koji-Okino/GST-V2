"""Rebuild the labelled tables one arc at a time; compare backward timing formulas."""
import argparse
from collections import Counter
from contextlib import ExitStack
import csv
from functools import lru_cache
from math import comb, factorial
from pathlib import Path

from backward import profile as paired_slots
from certificate import ROOT
from correction import evaluate
from gap import first_order
from pool import query, timing
from span_weight import weight

K, M, MOVES = 103, 51, 52
FAMILIES = {
    "incident": 2*(K-2),
    "forward": comb(K-2, 2),
    "interior": comb(K-3, 2),
    "one_boundary": 2*(K-3),
    "across": 1,
}
POOLS = {"empty":(), "interior":("interior",), "one_boundary":("one_boundary",),
         "forward":("forward",), "backward":("interior","one_boundary","across"),
         "full":tuple(FAMILIES)}

def family(u, v):
    if 0 in (u,v): return "incident"
    if u<v: return "forward"
    return ("interior","one_boundary","across")[int(v==1)+int(u==K-1)]

@lru_cache(maxsize=128)
def interior_z(span):
    return evaluate(M,span)[1]

def build(dest):
    if dest.resolve()==(ROOT/"data").resolve():
        raise ValueError("Choose a separate rebuild directory.")
    dest.mkdir(parents=True,exist_ok=True)
    sums, counts = Counter(), Counter()
    C=factorial(2*M)//2**M
    with ExitStack() as files:
        def writer(name,header):
            stream=files.enter_context((dest/name).open('w',encoding='ascii',newline=''))
            table=csv.writer(stream,delimiter='\t',lineterminator='\n')
            table.writerow(header.split())
            return table
        weights=writer("weights.tsv","arms tail head family weight")
        bins=writer("timing.tsv","arms tail head introduction removal chains")
        pools=writer("pools.tsv","arms distance pool arcs shortest_chains")
        for u in range(K):
            for v in range(K):
                if v in (u,(u+1)%K): continue
                times=timing(K,u,v)
                assert len(times)==1326 and min(times.values())>=0
                total=sum(times.values())
                fam=family(u,v)
                if u>v>=1: assert times==paired_slots(K,u,v)
                if fam=="interior":
                    z=interior_z(u-v)
                    assert total==weight(K,u-v)==C*(first_order(M,u-v)-z/(2*M))
                sums[fam]+=total
                counts[fam]+=1
                weights.writerow((K,u,v,fam,total))
                bins.writerows((K,u,v,i,j,times[i,j]) for j in range(2,MOVES+1) for i in range(1,j))
        assert counts==FAMILIES and sum(counts.values())==10403
        for name,types in POOLS.items():
            n=3*C+sum(sums[f] for f in types)
            assert n==query(K,0,[] if name=="empty" else [name])
            pools.writerow((K,MOVES,name,sum(counts[f] for f in types),n))
    print("10403 arc weights, 13794378 timing bins, six pool totals.")

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("output",type=Path)
    build(p.parse_args().output)

"""Exact comparisons against the graph-state executable, with distinct-bin accounting."""
import argparse
from pathlib import Path
import subprocess
from pool import timing

def check(binary):
    def output(*args):
        lines=subprocess.check_output([str(binary.resolve()),*map(str,args)],text=True).splitlines()
        return [tuple(map(int,line.split())) for line in lines]
    def arc(k,u,v,jmax):
        times=timing(k,u,v)
        return [(k,u,v,i,j,times[i,j]) for j in range(2,jmax+1) for i in range(1,j)]
    def allowed(k):
        return ((u,v) for u in range(k) for v in range(k) if v not in (u,(u+1)%k))
    small=0
    for k in (5,7,9,11):
        for u,v in allowed(k):
            rows=output(k,u,v)
            assert rows==arc(k,u,v,k//2+1)
            small+=len(rows)
    k=103
    first=output(k,"--first")
    assert first==[row for u,v in allowed(k) for row in arc(k,u,v,2)]
    checked=set(first)
    # Full profiles of 22 start-incident arcs and three bins at eight other arcs.
    for x in range(2,13):
        for u,v in [(0,x),(k-x,0)]:
            rows=output(k,u,v)
            assert rows==arc(k,u,v,52)
            checked.update(rows)
    for u,v in [(1,3),(1,102),(101,2),(3,2),(102,2),(101,1),(102,1),(35,19)]:
        rows=output(k,u,v,3)
        assert rows==arc(k,u,v,3)
        checked.update(rows)
    assert (small,len(checked))==(2370,10403+22*1325+8*2)
    print(f"Graph-state agreement: {small} small-star bins; {len(checked)} distinct 103-arm bins.")
if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("binary",type=Path)
    check(p.parse_args().binary)

"""Make ticket-by-ticket trajectories for all 7 Pareto points and 3 prefix rules."""
from budget import ROOT,cap
from pathlib import Path
import sys,csv,json,io
def main():
    w=json.loads((ROOT/'data/growth134.json').read_bytes())
    f=io.StringIO(newline='');out=csv.writer(f,lineterminator='\n')
    out.writerow(['schedule','n',*w['core'],'new_ticket','rewrite_from','rewrite_to','cumulative_rewrites','support','minimum_support','excess_positions'])
    k=json.loads((ROOT/'data/second134.json').read_bytes())['minimum_support']
    for label,path in {**w['witness_paths'],**w['prefix_paths']}.items():
        e=d=0;old=[0]*7
        for n,t in enumerate(path,1):
            rem=[o for o,a,b in zip(w['core'],old,t) for _ in range(a-b)]
            add=[o for o,a,b in zip(w['core'],old,t) for _ in range(b-a)]
            assert len(add)==len(rem)+1<=2
            e+=len(rem);s=sum(x>0 for x in t);d+=int(s>k[n-1])
            out.writerow([label,n,*t,add[0],rem[0] if rem else '',add[1] if rem else '',e,s,k[n-1],d])
            old=t
    return f.getvalue().encode('ascii')
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    cap();assert sys.argv[1:] in ([],['--write'])
    f=ROOT/'data/schedules134.csv';raw=main()
    if sys.argv[1:]:f.write_bytes(raw)
    else:assert f.read_bytes()==raw
    print('PASS',len(raw.splitlines())-1,'schedule steps')

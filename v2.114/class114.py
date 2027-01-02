"""Exhaust the aligned tail fibre of the two histories in v2.113."""
from recover114 import *
from collision113 import model
from count_code import choose,advance,DATA
from periods113 import phase
from collections import Counter
def run():
    out=[];counts=Counter();trials=0
    for s,d in candidates(1003944,0):
        h=history(d);z=phase(h)
        assert h[0]==s and z['phase']%354==0
        C=z['safe_from'];J=z['upper_const'];p=z['phase'];P=p-354*J
        tail_low=p==-1062;tail_high=J==-3;tail_width=P==0
        fi=fw=0
        for c in range(1,max(C,1770)):
            if (fi or not(tail_low and tail_high)) and (fw or not tail_width):break
            l,u=choose(*advance(*h,c),1);a,b=model(c);trials+=1
            if not fi and (l,u)!=(a,b):fi=c
            if not fw and u-l!=b-a:fw=c
        same_I=tail_low and tail_high and not fi
        same_w=tail_width and not fw
        for name,v in [('tail',True),('tail_I',tail_low and tail_high),('tail_w',tail_width),('all_I',same_I),('all_w',same_w)]:counts[name]+=int(v)
        out.append(dict(s=s,prefix=d,V=h[2],P0=p,J=J,sufficient_c=C,tail_interval_equal=tail_low and tail_high,tail_width_equal=tail_width,interval_mismatch_witness=fi or None,width_mismatch_witness=fw or None,all_intervals_equal=same_I,all_widths_equal=same_w))
    print(counts,trials,[z['s'] for z in out if z['all_intervals_equal']])
    return dict(counts=dict(counts),comparisons=trials,rows=out)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    limit_pc();v=run();f=DATA/'class114.json'
    raw=(json.dumps(v,indent=2)+'\n').encode('ascii')
    if sys.argv[1:]==['--write']:f.write_bytes(raw)
    else:assert f.read_bytes()==raw

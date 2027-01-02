"""Portable full verification of the interval-only proof graphs; no strategy search."""
from array import array
from collections import Counter
from pathlib import Path
import argparse,gzip,json,struct,sys,time
from truth118 import labels,Q,classes,ALL,limit_pc
from strategy118 import DATA,RECORD,CHUNK,table

def metadata(write=False):
    labels()
    out=[str(len(Q))]
    out.extend(' '.join(map(str,[q['kind'],len(q['blocks']),*q['blocks']])) for q in Q)
    out.append(' '.join(map(str,map(len,classes))))
    value=('\n'.join(out)+'\n').encode('ascii')
    if write:(DATA/'partitions118.txt').write_bytes(value)
    else:assert value==(DATA/'partitions118.txt').read_bytes()
    print('PASS: 8,540 truth recomputations and all partition labels',flush=True)

def graph(e):
    info=table()[e];N=info['nodes'];cap=info['depth'];width=e+1
    # Contiguous integer arrays avoid Python-object storage per state or edge.
    state=array('Q',[0])*(N*width);ways=array('Q',[0])*N;depth=bytearray([255])*N
    assert state.itemsize==ways.itemsize==8
    state[(N-1)*width+e]=ALL;ways[N-1]=1;depth[N-1]=0
    hist=Counter();edges=0
    for part in range(info['parts']-1,-1,-1):
        raw=gzip.decompress((DATA/f'strategyI{e}_{part}.bin.gz').read_bytes())
        start=part*CHUNK;count=min(CHUNK,N-start)
        assert len(raw)==count*32
        for k in range(count-1,-1,-1):
            i=start+k;dp=depth[i];ct=ways[i]
            assert 0<=dp<cap and ct>0
            a=state[i*width:(i+1)*width];m=0
            for v in a:assert m&v==0;m|=v
            assert m.bit_count()>1
            q,n,*kids=RECORD.unpack_from(raw,32*k)
            assert 0<=q<len(Q) and Q[q]['kind']=='I' and 2<=n<=7 and all(v==0 for v in kids[n:])
            blocks=[b for b in Q[q]['blocks'] if b&m]
            assert len(blocks)==n
            for b,child in zip(blocks,kids):
                v=array('Q',[(a[j]&b)|(a[j+1]&~b if j<e else 0) for j in range(width)])
                if child<0:
                    answer=-1-child
                    assert 0<=answer<42 and sum(v)==1<<answer
                    hist[dp+1]+=ct*len(classes[answer])
                else:
                    assert 0<=child<i
                    lo=child*width
                    if depth[child]==255:state[lo:lo+width]=v;depth[child]=dp+1
                    else:assert depth[child]==dp+1 and state[lo:lo+width]==v
                    ways[child]+=ct
                edges+=1
    assert max(hist)==cap
    result=dict(e=e,depth=cap,nodes=N,edges=edges,paths=sum(hist.values()),interval_nodes=N,depths={str(k):v for k,v in sorted(hist.items())})
    for key,value in result.items():assert info[key]==value,(e,key)
    return result

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    limit_pc();p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--graphs',type=int,nargs='*',default=[]);p.add_argument('--write-labels',action='store_true')
    args=p.parse_args();metadata(args.write_labels)
    for e in args.graphs:
        t=time.monotonic();print(graph(e),'seconds',round(time.monotonic()-t,3),flush=True)

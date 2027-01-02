"""Regenerate optional strategy files. The verification does not call this search."""
from search117 import *
from lift117 import suc
import gzip
def make(e):
 depth=3*e+5+int(e>=2)
 s=gen(e)
 now=time.time();n=0;graph=[];index={}
 def step(a,d):
    if (a,d) in index:return index[a,d]
    m=sum(a)
    if m.bit_count()==1:return -first(m)-1
    q=s(a,d)
    if q<0:raise ValueError((e,d,a))
    row=[q]+[step(suc(a,b),d-1) for b in parts[q] if m&b]
    i=len(graph)
    index[a,d]=i;graph.append(row)
    return i
 start=step((0,)*e+(ALL,),depth)
 assert start==len(graph)-1
 print(e,len(graph),s.cache_info(),round(time.time()-now,3),flush=True)
 s.cache_clear()
 return graph
def save(e,g):
 p=DATA/('plan%d.json.gz'%e)
 with gzip.GzipFile(str(p),'wb',mtime=0) as f:f.write(json.dumps(g,separators=(',',':')).encode())
if __name__=='__main__':
 limit_pc()
 for e in ([int(v) for v in sys.argv[1:]] or list(range(7))):save(e,make(e))

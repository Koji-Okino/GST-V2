"""Generate a positive strategy DAG for the 36-class game. The independent replay does not import the search."""
from game122 import *
from classify122 import binary
from time import monotonic
import gzip,sys
H=(97,108,110,118)
def groups(e):
 if e==1:
  return [(H,(91,107,116)),(H+(102,),(90,)),(H+(104,),(90,))]
 r=[(H,tuple(q for q in range(81,119) if q not in (82,83,87,96,99)))]
 if e==2:r += [(H,(87,)),(H+(104,113),(96,))]+[(H+(k,),(99,)) for k in (104,116,117)]
 if e==3:r += [(H+(107,),(87,)),(H+(116,),(99,))]
 return r

def generate(e,ts,qs):
 A=actions(ts);g=game(ts,e);O=(1<<13)-1
 def low(s):return s[1:]+(0,)
 def bscore(x):return tuple(i for k in range(13) for i,m in enumerate(x) if m>>k&1)
 def winx(x,d):return binary(bscore(x),d)
 def nexts(x,s,k):
  if k<0:
   j=-k
   return [(child(x,v),low(s)) for v in ((1<<j)-1,8192-(1<<j))]+[(low(x),s)]
  if k==9:return [(x,child(s,511)),(low(x),child(s,M^511))]
  return [(low(x),child(s,v)) for v in A[k]]+[(x,low(s))]
 @lru_cache(None)
 def gp(x,s,d):
  if sum(x).bit_count()+sum(s).bit_count()<=1:return 0
  if not d:return None
  if not sum(x):return g(s,d) if g(s,d)>0 else None
  if not winx(x,d):return None
  if not sum(s):
   k=next(j for j in range(1,13) if all(winx(child(x,v),d-1) for v in ((1<<j)-1,8192-(1<<j))))
   return -k
  k=g(s,d)
  if k<0:return None
  def tryk(k):return all(gp(a,b,d-1) is not None for a,b in nexts(x,s,k) if sum(a)+sum(b))
  if winx(x,d-1):
   if k==9 and tryk(9):return 9
   if gp(x,low(s),d-1) is not None:
    for j in [k]+list(A):
     if j and j!=9 and tryk(j):return j
   if k!=9 and tryk(9):return 9
  if g(s,d-1)>=0 and gp(low(x),s,d-1) is not None:
   for j in (6,7,5,8,4,9,3,10,2,11,1,12):
    if tryk(-j):return -j
  return None
 table={}
 def walk(x,s,d):
  if sum(x).bit_count()+sum(s).bit_count()<=1:return
  key=(d,*x,*s)
  if key in table:return
  k=gp(x,s,d)
  assert k is not None and k!=0,(e,ts,q,key)
  table[key]=k
  # An answer with no live truth can be mapped to an answer with a live truth.
  for a,b in nexts(x,s,k):
   if (sum(a)+sum(b)) and (sum(a[j]&x[j] for j in range(e+1)) or sum(b[j]&s[j] for j in range(e+1))):walk(a,b,d-1)
 d=7 if e==1 else 3*e+5
 x=(0,)*e+(O,);s=(0,)*e+(M,)
 for q in qs:
  labels=Q[q]['answers'][:36]
  for v in dict.fromkeys(labels):
   mask=sum(1<<i for i,t in enumerate(labels) if t==v)
   walk(child(x,mask&O),child(s,mask>>13),d)
  print('OK',e,ts,q,len(table),flush=True)
 g.cache_clear();gp.cache_clear()
 return [[*k,v] for k,v in sorted(table.items())]

def main(top):
 for e in range(1,top+1):
  t=monotonic();ans=[]
  for ts,qs in groups(e):
   tab=generate(e,ts,qs)
   ans.append([ts,qs,tab])
  with gzip.GzipFile(filename=str(D/f'joint124_{e}.json.gz'),mode='wb',compresslevel=6,mtime=0) as f:f.write(json.dumps(ans,separators=(',',':')).encode())
  print('FINISH',e,sum(len(a[2]) for a in ans),monotonic()-t,flush=True)
  binary.cache_clear()
if __name__=='__main__':
 if not __debug__:raise RuntimeError('Enable assertions')
 limit_pc();main(int(sys.argv[1]) if len(sys.argv)>1 else 5)

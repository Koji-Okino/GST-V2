"""Separate original-catalogue evaluations at actual and predicted boundaries."""
from budget import ROOT,cap
from original145 import difference
from hashlib import sha256
import json,sys
if hasattr(sys,'set_int_max_str_digits'):sys.set_int_max_str_digits(0)

def run():
 d=json.loads((ROOT/'data/rounding145.json').read_text());rows=d['rows']+d['extra']+d['rays'];seen=set();digest=sha256();n=0
 for index,r in enumerate(rows,1):
  j,x=r['j'],r['x'];assert (j,x) not in seen;seen.add((j,x))
  lo,hi=r['changes'];M=r['predicted_return']
  blocks=sorted({j+1,3*j,lo-1,lo,hi-1,hi,M-1,M})
  for m in blocks:
   assert m>j
   sign=1 if m<lo or m>=hi else -1
   v=difference(j,x,m);assert (v>0)-(v<0)==sign,(j,x,m)
   digest.update(f'{j}\t{x}\t{m}\t{v}\n'.encode());n+=1
  if index%128==0:print('original-definition pairs',index,'evaluations',n,flush=True)
 out=dict(pairs=len(seen),evaluations=n,values_sha256=digest.hexdigest(),all_signs_match=True)
 print(out,flush=True);return out
if __name__=='__main__':
 if not __debug__:raise RuntimeError('Enable assertions')
 cap();assert sys.argv[1:] in ([],['--write'])
 raw=(json.dumps(run(),indent=2)+'\n').encode();p=ROOT/'data/recheck145.json'
 if sys.argv[1:]:p.write_bytes(raw)
 else:assert p.read_bytes()==raw

from pathlib import Path
import tempfile,gzip,subprocess,struct,json
import sys
root=Path(__file__).resolve().parents[1];binary=str(Path(sys.argv[1]).resolve());original=gzip.decompress((root/'data/strategyI0_0.bin.gz').read_bytes());results=[]
for kind in ('question','arity','leaf','cycle','padding','truncate','depth'):
 with tempfile.TemporaryDirectory() as td:
  p=Path(td);raw=bytearray(original);d=5
  if kind=='question':struct.pack_into('<H',raw,0,65535)
  elif kind=='arity':struct.pack_into('<H',raw,2,0)
  elif kind=='leaf':
   old=struct.unpack_from('<i',raw,4)[0];assert old<0;struct.pack_into('<i',raw,4,-1-((-old)%42))
  elif kind=='cycle':struct.pack_into('<i',raw,4,0)
  elif kind=='padding':struct.pack_into('<i',raw,28,99)
  elif kind=='truncate':raw=raw[:-1]
  else:d=4
  (p/'strategyI0_0.bin.gz').write_bytes(gzip.compress(raw,mtime=0))
  r=subprocess.run([binary,str(root/'data/partitions118.txt'),'0',str(d),'37',str(p)],capture_output=True,text=True)
  assert r.returncode!=0,(kind,r.stdout)
  results.append(dict(control=kind,rejected=True,returncode=r.returncode,reason=r.stderr.strip()))
assert results==json.loads((root/'checks/negative118.json').read_text())
print(results)

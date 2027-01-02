"""Sequential verification of the GST v2.124 confirmation distribution."""
import sys,json,hashlib,time,subprocess,argparse
from pathlib import Path
from rectangles import limit_pc
ROOT=Path(__file__).resolve().parent

def cap():
    limit_pc()
    if sys.platform.startswith('linux'):
        import resource
        L=resource.RLIMIT_AS;inf=resource.RLIM_INFINITY
        value=min([27500000000]+[x for x in resource.getrlimit(L) if x!=inf])
        resource.setrlimit(L,(value,value))
def manifest():
    rows=(ROOT/'SHA256SUMS.txt').read_text().splitlines();names=[r.split('  ',1)[1] for r in rows]
    assert len(names)==len(set(names))
    assert set(names)=={p.relative_to(ROOT).as_posix() for p in ROOT.rglob('*') if p.is_file() and p.name!='SHA256SUMS.txt' and '__pycache__' not in p.parts}
    for row,name in zip(rows,names):assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==row[:64],name
    print('PASS manifest',len(rows),flush=True)
def summaries():
    def read(n):return json.loads((ROOT/'data'/(n+'.json')).read_bytes())
    ray=read('ray74');assert [ray[k] for k in ('q','base','adjacentPairs','degreeBound')]==[73,1338,73,158]
    a=[s for q in ray['quadrants'] for s in q['signs']]
    assert [s['pos'] for s in a]==[82618,82212,111302,111228]
    assert all(s['neg']==0 and s['pos']+s['zero']==115921 for s in a)
    assert ray['small']['signRows']==4788 and ray['small']['translated']==1260 and not ray['small']['fail'] and not ray['small']['neg']
    spans=read('spans74');assert spans['total']==18697 and not spans['mismatches'] and all(x['direct_sha256']==x['moments_sha256'] for x in spans['rows'])
    rank=read('rank74');assert [x['arms'] for x in rank]==list(range(2669,2682,2)) and [x['strict_prefix'] for x in rank]==[73]*4+[74]*3
    z=read('decoded183');assert z==read('expanded183')
    assert z['lines_excluding_header']==138652878 and z['size_bytes']==42685454434
    assert z['sha256']=='f14dc3139eb38e700f77ba1d93f48964b03b7c7a96c32e3dd5ddc6524cdfaa47'
    assert [p[:2] for p in z['parts']]==[[i,min(i+8,182)] for i in range(0,183,9)] and sum(p[2] for p in z['parts'])==z['size_bytes']
    print('PASS saved boundary, infinite certificate, all 21 stream parts and complete digest',flush=True)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    ap=argparse.ArgumentParser(description=__doc__)
    for s in ('quick','manifest-only','skip-manifest'):ap.add_argument('--'+s,action='store_true')
    args=ap.parse_args();cap();t=time.monotonic()
    if not args.skip_manifest:manifest()
    if args.manifest_only:sys.exit(0)
    summaries()
    def run(name,*extra):
        print('RUN',name,*extra,flush=True)
        cmd=([sys.executable,'-B',name] if name.endswith('.py') else ['node',name])+list(extra)
        subprocess.run(cmd,cwd=ROOT,check=True)
    for name in ('repertoires123.py','classify123.py','verify_lower.py','count124.py','verify_joint124.py','verify_boxes124.py','weights183.py'):run(name)
    run('ray74.mjs','--edge-only')
    if not args.quick:
        run('rank74.py');run('pool183.mjs')
        out=subprocess.check_output(['node','ray74.mjs'],cwd=ROOT)
        assert json.loads(out)==json.loads((ROOT/'data/ray74.json').read_bytes())
        print('PASS infinite ray recomputation',flush=True)
        run('expanded183.mjs');run('decode183.py')
    if sys.platform.startswith('linux'):
        import resource
        print('Largest child peak RSS bytes',resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss*1024,flush=True)
    print('PASS','quick' if args.quick else 'full','seconds',round(time.monotonic()-t,3),flush=True)

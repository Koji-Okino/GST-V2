"""Sequential verification of the GST v2.123 distribution."""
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
    ray=read('ray73');assert [ray[k] for k in ('q','base','adjacentPairs','degreeBound')]==[72,1319,72,156]
    a=[s for q in ray['quadrants'] for s in q['signs']]
    assert [s['pos'] for s in a]==[80598,80197,108528,108455]
    assert all(s['neg']==0 and s['pos']+s['zero']==113050 for s in a)
    assert ray['small']['signRows']==4788 and ray['small']['translated']==1243 and not ray['small']['fail'] and not ray['small']['neg']
    spans=read('spans73');assert spans['total']==18431 and not spans['mismatches'] and all(x['direct_sha256']==x['moments_sha256'] for x in spans['rows'])
    rank=read('rank73');assert [x['arms'] for x in rank]==list(range(2631,2644,2)) and [x['strict_prefix'] for x in rank]==[72]*4+[73]*3
    z=read('decoded181');assert z==read('expanded181')
    assert z['lines_excluding_header']==132673905 and z['size_bytes']==40309895694
    assert z['sha256']=='7323ea1a7a3e27282936ae2f85a7c13547c92408487d12bb1043c64bbac5ee70'
    assert [p[:2] for p in z['parts']]==[[i,min(i+8,180)] for i in range(0,181,9)] and sum(p[2] for p in z['parts'])==z['size_bytes']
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
    for name in ('repertoires123.py','classify123.py','verify_lower.py','verify81.py','weights181.py'):run(name)
    run('ray73.mjs','--edge-only')
    if not args.quick:
        run('rank73.py');run('pool181.mjs')
        out=subprocess.check_output(['node','ray73.mjs'],cwd=ROOT)
        assert json.loads(out)==json.loads((ROOT/'data/ray73.json').read_bytes())
        print('PASS infinite ray recomputation',flush=True)
        run('expanded181.mjs');run('decode181.py')
    if sys.platform.startswith('linux'):
        import resource
        print('Largest child peak RSS bytes',resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss*1024,flush=True)
    print('PASS','quick' if args.quick else 'full','seconds',round(time.monotonic()-t,3),flush=True)

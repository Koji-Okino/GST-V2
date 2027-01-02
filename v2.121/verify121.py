"""Sequential reproducibility entry point; --quick omits certificate generation, path enumeration, rank and streamed replays."""
from pathlib import Path
import argparse,hashlib,json,subprocess,sys,time
from rectangles import limit_pc
ROOT=Path(__file__).resolve().parent
BUDGET=27_500_000_000

def memory_limit():
    limit_pc()  # Windows Job Object: aggregate committed memory of this process tree.
    if sys.platform.startswith('linux'):
        import resource
        soft,hard=resource.getrlimit(resource.RLIMIT_AS)
        cap=min([BUDGET]+[r for r in (soft,hard) if r!=resource.RLIM_INFINITY])
        resource.setrlimit(resource.RLIMIT_AS,(cap,cap))

def manifest():
    lines=(ROOT/'SHA256SUMS.txt').read_text().splitlines()
    names=[s.split('  ',1)[1] for s in lines]
    actual={p.relative_to(ROOT).as_posix() for p in ROOT.rglob('*') if p.is_file()
            and p.name!='SHA256SUMS.txt' and '__pycache__' not in p.parts}
    assert len(names)==len(set(names)) and set(names)==actual,'Manifest file set'
    for line in lines:
        sha,name=line.split('  ',1);assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==sha,name
    print('Manifest',len(lines),'PASS',flush=True)

def run(*args):
    t=time.monotonic();print('RUN',' '.join([Path(str(args[0])).name,*map(str,args[1:])]),flush=True)
    subprocess.run(args,cwd=ROOT,check=True)
    print('DONE seconds',round(time.monotonic()-t,3),flush=True)

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions; do not use -O')
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--quick',action='store_true');ap.add_argument('--manifest-only',action='store_true')
    ap.add_argument('--skip-manifest',action='store_true',help='For package assembly before hashing files')
    args=ap.parse_args();memory_limit();t=time.monotonic()
    if not args.skip_manifest:manifest()
    if args.manifest_only:sys.exit(0)
    for p in ('optimal119.py','lower117.py','certify120.py','small120.py','play120.py','checks/cross120.py','weights177.py','checks/check121.py','classify121.py','certify121.py','lower121.py','bridge121.py'):
        run(sys.executable,'-B',p)
    run(sys.executable,'-B','play121.py','--test')
    if not args.quick:
        run(sys.executable,'-B','checks/paths121.py')
        run(sys.executable,'-B','build120.py');run(sys.executable,'-B','checks/cross120.py','--paths')
        run(sys.executable,'-B','rank71.py');run('node','pool177.mjs')
        print('RUN node ray71.mjs',flush=True)
        out=subprocess.run(['node','ray71.mjs'],cwd=ROOT,capture_output=True,text=True,check=True)
        assert json.loads(out.stdout)==json.loads((ROOT/'data/ray71.json').read_bytes())
        print('Infinite ray PASS',flush=True)
        run('node','expanded177.mjs');run(sys.executable,'-B','decode177.py')
    if sys.platform.startswith('linux'):
        import resource
        print('Largest child peak RSS bytes',resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss*1024,flush=True)
    print('PASS','quick' if args.quick else 'full','seconds',round(time.monotonic()-t,3),flush=True)

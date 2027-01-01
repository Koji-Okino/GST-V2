"""Sequential verification of GST v2.150; use --quick to omit three large reruns."""
from budget import ROOT,cap
from hashlib import sha256
import argparse,json,subprocess,sys,time

def manifest():
    expected={}
    for line in (ROOT/'SHA256SUMS.txt').read_text(encoding='ascii').splitlines():
        h,n=line.split('  ',1)
        assert n not in expected and not n.startswith('/') and '..' not in n.split('/')
        expected[n]=h
    actual={p.relative_to(ROOT).as_posix():sha256(p.read_bytes()).hexdigest()
            for p in ROOT.rglob('*') if p.is_file() and p.name!='SHA256SUMS.txt' and '__pycache__' not in p.parts}
    assert actual==expected,'Manifest mismatch'
    print('PASS manifest',len(expected),'members',flush=True)

def run(name,args,expected_json=None):
    start=time.monotonic();py=args[0].endswith('.py')
    prefix=[sys.executable,'-B','-X','utf8'] if py else ['node','--max-old-space-size=4096']
    print('START',name,flush=True)
    out=subprocess.run(prefix+args,cwd=ROOT,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
    if out.returncode:
        print(out.stdout.decode(errors='replace'));raise RuntimeError(name)
    log=ROOT/'checks'/(args[0].split('.')[0]+'.log')
    if len(args)==1 and log.exists():assert out.stdout.replace(b'\r\n',b'\n')==log.read_bytes().replace(b'\r\n',b'\n'),name
    if name=='parity edges':assert json.loads(out.stdout)==dict(leastPositive=[99,100],checkedThrough=101)
    if expected_json:assert json.loads(out.stdout)==json.loads((ROOT/expected_json).read_bytes()),name
    print(out.stdout.decode('utf-8'),end='' if out.stdout.endswith(b'\n') else '\n',flush=True)
    print('PASS',name,round(time.monotonic()-start,3),'seconds','stdout_sha256',sha256(out.stdout).hexdigest(),flush=True)

def main():
    cap();ap=argparse.ArgumentParser()
    ap.add_argument('--quick',action='store_true');ap.add_argument('--manifest-only',action='store_true')
    ap.add_argument('--skip-manifest',action='store_true',help='Generation copy only')
    args=ap.parse_args();start=time.monotonic()
    if not args.skip_manifest:manifest()
    if args.manifest_only:return
    for f in ['period150.py','lattice150.py','boundary150.py','weights235.py','rotation150.py','pool235.mjs']:run(f,[f])
    run('parity edges',['ray100.mjs','--edge-only'])
    if not args.quick:
        run('all-larger rank',['ray100.mjs'],'data/ray100.json')
        run('formula stream',['expanded235.mjs'])
        run('decoded stream',['decode235.py'])
    if not args.skip_manifest:run('evidence',['evidence150.py'])
    print('PASS','quick (large reruns omitted)' if args.quick else 'full verification',round(time.monotonic()-start,3),'seconds',flush=True)
    if sys.platform.startswith('linux'):
        import resource
        print('Largest child peak RSS bytes',resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss*1024)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions; do not use -O')
    main()

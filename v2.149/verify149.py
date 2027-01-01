"""Sequential verification of the GST v2.149 distribution."""
from budget import ROOT,cap
from hashlib import sha256
import argparse,json,subprocess,sys,time

def manifest():
    expected={}
    for line in (ROOT/'SHA256SUMS.txt').read_text(encoding='ascii').splitlines():
        digest,name=line.split('  ',1)
        assert name not in expected and not name.startswith('/') and '..' not in name.split('/')
        expected[name]=digest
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
    if name=='parity edges':assert json.loads(out.stdout)==dict(leastPositive=[98,99],checkedThrough=100)
    if expected_json:assert json.loads(out.stdout)==json.loads((ROOT/expected_json).read_bytes()),name
    print(out.stdout.decode('utf-8'),end='' if out.stdout.endswith(b'\n') else '\n',flush=True)
    print('PASS',name,round(time.monotonic()-start,3),'seconds','stdout_sha256',sha256(out.stdout).hexdigest(),flush=True)

def main():
    cap();ap=argparse.ArgumentParser()
    ap.add_argument('--quick',action='store_true');ap.add_argument('--manifest-only',action='store_true')
    ap.add_argument('--skip-manifest',action='store_true',help='Only for the generation copy')
    args=ap.parse_args();start=time.monotonic()
    if not args.skip_manifest:manifest()
    if args.manifest_only:return
    for f in ['block149.py','product149.py','sharp149.py','boundary149.py','weights233.py','rotation149.py','pool233.mjs']:run(f,[f])
    run('parity edges',['ray99.mjs','--edge-only'])
    if not args.quick:
        run('all-larger rank',['ray99.mjs'],'data/ray99.json')
        run('formula stream',['expanded233.mjs'])
        run('decoded stream',['decode233.py'])
    if not args.skip_manifest:run('evidence',['evidence149.py'])
    print('PASS','quick (large reruns omitted)' if args.quick else 'full verification',round(time.monotonic()-start,3),'seconds',flush=True)
    if sys.platform.startswith('linux'):
        import resource
        print('Largest child peak RSS bytes',resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss*1024)

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions; do not use -O')
    main()

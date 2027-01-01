"""Verify the v2.147 distribution sequentially within the calculation limit."""
from budget import ROOT,cap
from hashlib import sha256
import argparse,json,subprocess,sys,time

def manifest():
    rows=(ROOT/'SHA256SUMS.txt').read_text(encoding='ascii').splitlines()
    expected={}
    for line in rows:
        digest,name=line.split('  ',1)
        assert name not in expected and not name.startswith('/') and '..' not in name.split('/')
        expected[name]=digest
    actual={p.relative_to(ROOT).as_posix():sha256(p.read_bytes()).hexdigest()
            for p in ROOT.rglob('*') if p.is_file() and p.name!='SHA256SUMS.txt'
            and '__pycache__' not in p.parts}
    assert actual==expected,'Manifest mismatch'
    print('PASS manifest',len(rows),'members',flush=True)

def run(name,args,expected_json=None):
    start=time.monotonic()
    cmd=([sys.executable,'-B','-X','utf8'] if args[0].endswith('.py') else ['node','--max-old-space-size=4096'])+args
    shown=(['python','-B','-X','utf8'] if args[0].endswith('.py') else ['node','--max-old-space-size=4096'])+args
    print('START',name,':',' '.join(shown),flush=True)
    out=subprocess.run(cmd,cwd=ROOT,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
    if out.returncode:
        print(out.stdout.decode(errors='replace'));raise RuntimeError(name)
    if len(args)==1 and (ROOT/'checks'/(args[0].split('.')[0]+'.log')).exists():
        original=(ROOT/'checks'/(args[0].split('.')[0]+'.log')).read_bytes()
        assert out.stdout.replace(b'\r\n',b'\n')==original.replace(b'\r\n',b'\n'),name
    if name=='parity edges':assert json.loads(out.stdout)==dict(leastPositive=[96,97],checkedThrough=98)
    if expected_json:assert json.loads(out.stdout)==json.loads((ROOT/expected_json).read_bytes()),name
    print(out.stdout.decode('utf-8'),end='' if out.stdout.endswith(b'\n') else '\n',flush=True)
    print('PASS',name,round(time.monotonic()-start,3),'seconds',
          'stdout_sha256',sha256(out.stdout).hexdigest(),flush=True)

def main():
    cap();ap=argparse.ArgumentParser()
    ap.add_argument('--quick',action='store_true');ap.add_argument('--manifest-only',action='store_true')
    ap.add_argument('--skip-manifest',action='store_true',help='For a generation copy only')
    a=ap.parse_args();start=time.monotonic()
    if not a.skip_manifest:manifest()
    if a.manifest_only:return
    for f in ['proof147.py','first147.py','grid147.py','finite147.py','boundary147.py','pool229.mjs','weights229.py','rotation147.py']:
        run(f,[f])
    run('parity edges',['ray97.mjs','--edge-only'])
    if not a.quick:
        run('original-formula evaluations',['cross147.py'])
        run('all-larger rank',['ray97.mjs'],'data/ray97.json')
        run('formula stream',['expanded229.mjs'])
        run('decoded stream',['decode229.py'])
    if not a.skip_manifest:run('evidence',['evidence147.py'])
    print('PASS', 'quick (large reruns omitted)' if a.quick else 'full verification',
          round(time.monotonic()-start,3),'seconds',flush=True)
    if sys.platform.startswith('linux'):
        import resource
        print('Largest child peak RSS bytes',resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss*1024)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions; do not use -O')
    main()

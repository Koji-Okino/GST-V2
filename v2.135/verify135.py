"""Verify the review package sequentially within the calculation limit."""
from budget import ROOT,cap
from hashlib import sha256
import argparse,json,subprocess,sys,time

def manifest():
    rows=(ROOT/'SHA256SUMS.txt').read_text(encoding='ascii').splitlines()
    expected={n:h for h,n in (r.split('  ',1) for r in rows)}
    actual={p.relative_to(ROOT).as_posix():sha256(p.read_bytes()).hexdigest()
            for p in ROOT.rglob('*') if p.is_file() and p.name!='SHA256SUMS.txt'
            and '__pycache__' not in p.parts}
    assert len(rows)==len(expected) and actual==expected,'Manifest mismatch'
    print('PASS manifest',len(rows),'members',flush=True)

def run(name,args,expected_json=None):
    start=time.monotonic()
    cmd=([sys.executable,'-B','-X','utf8'] if args[0].endswith('.py') else ['node'])+args
    out=subprocess.run(cmd,cwd=ROOT,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
    if out.returncode:
        print(out.stdout.decode(errors='replace'));raise RuntimeError(name)
    if expected_json:
        assert json.loads(out.stdout)==json.loads((ROOT/expected_json).read_bytes()),name
    print('PASS',name,round(time.monotonic()-start,3),'seconds',flush=True)

def main():
    cap();ap=argparse.ArgumentParser()
    ap.add_argument('--quick',action='store_true');ap.add_argument('--manifest-only',action='store_true')
    ap.add_argument('--skip-manifest',action='store_true',help='Only for a generation copy')
    a=ap.parse_args();start=time.monotonic()
    if not a.skip_manifest:manifest()
    if a.manifest_only:return
    steps=[('ticket formulas',['reconfigure135.py']),('exchange graph',['check_reconfigure135.py']),
           ('serial graph',['check_serial135.py']),('boundary rank',['rank85.py']),
           ('compressed timing',['pool205.mjs']),('timing integers',['weights205.py']),
           ('rotation and pool input',['rotation135.py'])]
    for name,args in steps:run(name,args)
    run('parity edges',['ray85.mjs','--edge-only'])
    if not a.quick:
        run('all-larger rank',['ray85.mjs'],'data/ray85.json')
        run('formula stream',['expanded205.mjs'])
        run('decoded stream',['decode205.py'])
    run('documents and recorded evidence',['document135.py'])
    run('evidence rejection controls',['controls135.py'])
    print('PASS', 'quick (large reruns omitted)' if a.quick else 'full verification',
          round(time.monotonic()-start,3),'seconds',flush=True)
    if sys.platform.startswith('linux'):
        import resource
        print('Largest child peak RSS bytes',resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss*1024)

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions; do not use -O')
    main()

"""Reproduce v2.133; full by default, quick omits large rank and stream runs."""
from pathlib import Path
import argparse,hashlib,json,subprocess,sys,time
from budget import cap
ROOT=Path(__file__).resolve().parent

def manifest():
    expected={}
    for line in (ROOT/'SHA256SUMS.txt').read_text().splitlines():
        h,name=line.split('  ',1);assert name not in expected;expected[name]=h
    actual={p.relative_to(ROOT).as_posix() for p in ROOT.rglob('*') if p.is_file() and p!=ROOT/'SHA256SUMS.txt' and '__pycache__' not in p.parts}
    assert actual==expected.keys(),(actual-expected.keys(),expected.keys()-actual)
    for name,h in expected.items():assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==h,name
    print('PASS manifest',len(expected),'entries',flush=True)

def run(args):
    cmd=([sys.executable,'-B'] if args[0].endswith('.py') else ['node'])+args
    t=time.monotonic();p=subprocess.run(cmd,cwd=ROOT,capture_output=True,text=True)
    if p.returncode:
        print(p.stdout);print(p.stderr);raise RuntimeError('Child failed: '+args[0])
    print('PASS',args[0],round(time.monotonic()-t,3),'seconds',flush=True)
    return p.stdout

def main():
    if not __debug__:raise RuntimeError('Enable assertions')
    cap();ap=argparse.ArgumentParser();ap.add_argument('--quick',action='store_true');ap.add_argument('--manifest-only',action='store_true');ap.add_argument('--skip-manifest',action='store_true');a=ap.parse_args();t=time.monotonic()
    if not a.skip_manifest:manifest()
    if a.manifest_only:return
    db=json.loads((ROOT/'INHERITED133.json').read_text())
    for name,h in db['unchanged'].items():assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==h['sha256'],name
    for row in db['specializations']:assert hashlib.sha256((ROOT/row['target']).read_bytes()).hexdigest()==row['new_sha256'],row['target']
    print('PASS source lineage',len(db['unchanged']),'unchanged and',len(db['specializations']),'specializations',flush=True)
    for prog in ['tickets133.py','check_tickets133.py','tables133.py','distance133.py','certificates133.py','weights201.py','rotation133.py']:
        run([prog])
    d=ROOT/'data'
    edge=json.loads(run(['ray83.mjs','--edge-only']))
    assert edge==json.loads((ROOT/'checks/edge83.log').read_bytes())
    print('PASS parity witnesses and stored stream reports',flush=True)
    if not a.quick:
        run(['rank83.py'])
        run(['pool201.mjs'])
        assert json.loads(run(['ray83.mjs']))==json.loads((d/'ray83.json').read_bytes())
        run(['expanded201.mjs'])
        run(['decode201.py'])
    print('PASS',('quick' if a.quick else 'full'),'verification',round(time.monotonic()-t,3),'seconds',flush=True)
    if sys.platform.startswith('linux'):
        import resource
        print('Largest child peak RSS bytes',resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss*1024,flush=True)
if __name__=='__main__':main()

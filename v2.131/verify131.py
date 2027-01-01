"""Reproduce v2.131; full by default, quick omits large rank and stream runs."""
from pathlib import Path
import argparse,hashlib,json,subprocess,sys,time
from generate131 import cap
ROOT=Path(__file__).resolve().parent

def manifest():
    expected={}
    for line in (ROOT/'SHA256SUMS.txt').read_text().splitlines():
        h,name=line.split('  ',1);expected[name]=h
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
    db=json.loads((ROOT/'INHERITED131.json').read_text())
    for name,h in db['unchanged'].items():assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==h,name
    for row in db['specializations']:assert hashlib.sha256((ROOT/row['target']).read_bytes()).hexdigest()==row['new_sha256'],row['target']
    print('PASS source lineage',len(db['unchanged']),'unchanged and',len(db['specializations']),'specializations',flush=True)
    run(['success131.py']);run(['check_success131.py']);run(['weights197.py']);run(['rotation131.py']);run(['ray81.mjs','--edge-only'])
    d=ROOT/'data';expanded=json.loads((d/'expanded197.json').read_text());decoded=json.loads((d/'decoded197.json').read_text())
    assert expanded==decoded and len(expanded['parts'])==22 and expanded['parts'][-1][:2]==[189,196]
    assert expanded['lines_excluding_header']==197*195*99*98//2
    print('PASS stored stream-report agreement (not stream recomputation)',flush=True)
    if not a.quick:
        run(['rank81.py']);run(['pool197.mjs'])
        assert json.loads(run(['ray81.mjs']))==json.loads((d/'ray81.json').read_text())
        run(['expanded197.mjs']);run(['decode197.py'])
    print('PASS',('quick' if a.quick else 'full'),'verification',round(time.monotonic()-t,3),'seconds',flush=True)
    if sys.platform.startswith('linux'):
        import resource
        print('Largest child peak RSS bytes',resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss*1024,flush=True)
if __name__=='__main__':main()

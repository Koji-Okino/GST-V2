"""Reproduce GST v2.129. Default is full; --quick omits large rank/stream runs."""
from pathlib import Path
import argparse,hashlib,json,subprocess,sys,time
from generate129 import cap
ROOT=Path(__file__).resolve().parent

def manifest():
    expected={}
    for line in (ROOT/'SHA256SUMS.txt').read_text().splitlines():
        h,name=line.split('  ',1);expected[name]=h
    actual={str(p.relative_to(ROOT)).replace('\\','/') for p in ROOT.rglob('*') if p.is_file() and p.name!='SHA256SUMS.txt' and '__pycache__' not in p.parts}
    assert actual==expected.keys(),(actual-expected.keys(),expected.keys()-actual)
    for name,h in expected.items():assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==h,name
    print('PASS manifest',len(expected),'entries',flush=True)

def run(args):
    command=([sys.executable,'-B'] if args[0].endswith('.py') else ['node'])+args
    t=time.monotonic();p=subprocess.run(command,cwd=ROOT,capture_output=True,text=True)
    if p.returncode:print(p.stdout,p.stderr);raise RuntimeError(command)
    print('PASS',args[0],round(time.monotonic()-t,3),'seconds',flush=True)
    return p.stdout

def main():
    if not __debug__:raise RuntimeError('Enable assertions')
    cap();ap=argparse.ArgumentParser();ap.add_argument('--quick',action='store_true');ap.add_argument('--manifest-only',action='store_true');ap.add_argument('--skip-manifest',action='store_true');a=ap.parse_args();start=time.monotonic()
    if not a.skip_manifest:manifest()
    if a.manifest_only:return
    db=json.loads((ROOT/'INHERITED129.json').read_text())
    for name,h in db['unchanged'].items():assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==h,name
    for row in db['specializations']:assert hashlib.sha256((ROOT/row['to']).read_bytes()).hexdigest()==row['new_sha256'],row['to']
    print('PASS source lineage',len(db['unchanged']),'unchanged and',len(db['specializations']),'specialized files',flush=True)
    run(['robust129.py']);run(['check_robust129.py']);run(['weights193.py']);run(['rotation129.py']);run(['ray79.mjs','--edge-only'])
    p=ROOT/'data';expanded=json.loads((p/'expanded193.json').read_text());decoded=json.loads((p/'decoded193.json').read_text())
    assert expanded==decoded and len(expanded['parts'])==22 and expanded['parts'][-1][:2]==[189,192]
    assert expanded['lines_excluding_header']==193*191*97*96//2
    if not a.quick:
        run(['rank79.py']);run(['pool193.mjs'])
        assert json.loads(run(['ray79.mjs']))==json.loads((p/'ray79.json').read_text())
        run(['expanded193.mjs']);run(['decode193.py'])
    print('PASS',('quick' if a.quick else 'full'),'verification',round(time.monotonic()-start,3),'seconds',flush=True)
    if sys.platform.startswith('linux'):
        import resource
        print('Largest child peak RSS bytes',resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss*1024,flush=True)
if __name__=='__main__':main()

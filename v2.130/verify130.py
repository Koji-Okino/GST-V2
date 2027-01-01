"""Reproduce GST v2.130; full by default, quick omits large rank and stream runs."""
from pathlib import Path
import argparse,hashlib,json,subprocess,sys,time
from generate130 import cap
ROOT=Path(__file__).resolve().parent

def manifest():
    expected={}
    for line in (ROOT/'SHA256SUMS.txt').read_text().splitlines():
        h,name=line.split('  ',1);expected[name]=h
    actual={p.relative_to(ROOT).as_posix() for p in ROOT.rglob('*') if p.is_file() and p.name!='SHA256SUMS.txt' and '__pycache__' not in p.parts}
    assert actual==expected.keys(),(actual-expected.keys(),expected.keys()-actual)
    for name,h in expected.items():assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==h,name
    print('PASS manifest',len(expected),'entries',flush=True)

def run(args):
    command=([sys.executable,'-B'] if args[0].endswith('.py') else ['node'])+args
    start=time.monotonic();p=subprocess.run(command,cwd=ROOT,capture_output=True,text=True)
    if p.returncode:
        print(p.stdout);print(p.stderr);raise RuntimeError('Child failed: '+args[0])
    print('PASS',args[0],round(time.monotonic()-start,3),'seconds',flush=True)
    return p.stdout

def main():
    if not __debug__:raise RuntimeError('Enable assertions')
    cap();ap=argparse.ArgumentParser();ap.add_argument('--quick',action='store_true');ap.add_argument('--manifest-only',action='store_true');ap.add_argument('--skip-manifest',action='store_true');a=ap.parse_args();start=time.monotonic()
    if not a.skip_manifest:manifest()
    if a.manifest_only:return
    db=json.loads((ROOT/'INHERITED130.json').read_text())
    for name,h in db['unchanged'].items():assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==h,name
    for row in db['specializations']:assert hashlib.sha256((ROOT/row['target']).read_bytes()).hexdigest()==row['new_sha256'],row['target']
    print('PASS source lineage',len(db['unchanged']),'unchanged and',len(db['specializations']),'specialized files',flush=True)
    run(['random130.py']);run(['check_random130.py']);run(['weights195.py']);run(['rotation130.py']);run(['ray80.mjs','--edge-only'])
    p=ROOT/'data';expanded=json.loads((p/'expanded195.json').read_text());decoded=json.loads((p/'decoded195.json').read_text())
    assert expanded==decoded and len(expanded['parts'])==22 and expanded['parts'][-1][:2]==[189,194]
    assert expanded['lines_excluding_header']==195*193*98*97//2
    if not a.quick:
        run(['rank80.py']);run(['pool195.mjs'])
        assert json.loads(run(['ray80.mjs']))==json.loads((p/'ray80.json').read_text())
        run(['expanded195.mjs']);run(['decode195.py'])
    print('PASS',('quick' if a.quick else 'full'),'verification',round(time.monotonic()-start,3),'seconds',flush=True)
    if sys.platform.startswith('linux'):
        import resource
        print('Largest child peak RSS bytes',resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss*1024,flush=True)
if __name__=='__main__':main()

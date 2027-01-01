"""Reproduce v2.134 sequentially; full by default, quick omits large reruns."""
from budget import cap,ROOT
import argparse,hashlib,json,subprocess,sys,time

def manifest():
    lines=(ROOT/'SHA256SUMS.txt').read_text(encoding='ascii').splitlines()
    expected={n:h for h,n in (s.split('  ',1) for s in lines)}
    actual={x.relative_to(ROOT).as_posix():hashlib.sha256(x.read_bytes()).hexdigest()
            for x in ROOT.rglob('*') if x.is_file() and x.name!='SHA256SUMS.txt'
            and '__pycache__' not in x.parts}
    assert len(lines)==len(expected) and actual==expected
    print('PASS manifest',len(actual),'members',flush=True)

def run(args):
    cmd=([sys.executable,'-B','-X','utf8'] if args[0].endswith('.py') else ['node'])+args
    t=time.monotonic();p=subprocess.run(cmd,cwd=ROOT,capture_output=True,text=True)
    if p.returncode:
        print(p.stdout);print(p.stderr);raise RuntimeError('Failed: '+args[0])
    print('PASS',args[0],round(time.monotonic()-t,3),'seconds',flush=True)
    return p.stdout

def main():
    if not __debug__:raise RuntimeError('Enable assertions')
    cap();p=argparse.ArgumentParser()
    p.add_argument('--quick',action='store_true');p.add_argument('--manifest-only',action='store_true')
    p.add_argument('--skip-manifest',action='store_true');a=p.parse_args();t=time.monotonic()
    if not a.skip_manifest:manifest()
    if a.manifest_only:return
    lineage=json.loads((ROOT/'INHERITED134.json').read_bytes())
    for n,v in lineage['unchanged'].items():
        assert hashlib.sha256((ROOT/n).read_bytes()).hexdigest()==v['sha256'],n
    for v in lineage['specializations']:
        assert hashlib.sha256((ROOT/v['target']).read_bytes()).hexdigest()==v['new_sha256'],v['target']
    print('PASS source lineage',flush=True)
    for prog in ['growth134.py','check_growth134.py','schedules134.py','check_extensions134.py','catalogues134.py',
                 'weights203.py','rotation134.py','document134.py','check_finalization134b.py','check_release134c.py']:
        run([prog])
    d=ROOT/'data'
    assert json.loads(run(['ray84.mjs','--edge-only']))==json.loads((ROOT/'checks/edge84.log').read_bytes())
    assert json.loads((d/'expanded203.json').read_bytes())==json.loads((d/'decoded203.json').read_bytes())
    if not a.quick:
        run(['rank84.py']);run(['pool203.mjs'])
        assert json.loads(run(['ray84.mjs']))==json.loads((d/'ray84.json').read_bytes())
        run(['expanded203.mjs']);run(['decode203.py'])
    print('PASS',('quick' if a.quick else 'full'),'verification',round(time.monotonic()-t,3),'seconds',flush=True)
    if sys.platform.startswith('linux'):
        import resource
        print('Largest child peak RSS bytes',resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss*1024,flush=True)

if __name__=='__main__':main()

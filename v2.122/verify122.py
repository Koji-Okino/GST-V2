"""Sequential launcher for the GST v2.122 distribution."""
import sys,json,hashlib,time,subprocess,argparse
from pathlib import Path
from rectangles import limit_pc
ROOT=Path(__file__).resolve().parent
def cap():
    limit_pc()
    if sys.platform.startswith('linux'):
        import resource
        L=resource.RLIMIT_AS;inf=resource.RLIM_INFINITY
        v=min([27500000000]+[x for x in resource.getrlimit(L) if x!=inf])
        resource.setrlimit(L,(v,v))
def manifest():
    a=(ROOT/'SHA256SUMS.txt').read_text().splitlines()
    names=[r.split('  ',1)[1] for r in a]
    assert len(set(names))==len(names)
    assert set(names)=={p.relative_to(ROOT).as_posix() for p in ROOT.rglob('*') if p.is_file() and p.name!='SHA256SUMS.txt' and '__pycache__' not in p.parts}
    for row,n in zip(a,names):assert hashlib.sha256((ROOT/n).read_bytes()).hexdigest()==row[:64],n
    print('PASS manifest',len(a),flush=True)
def summaries():
    def load(n):return json.loads((ROOT/'data'/(n+'.json')).read_bytes())
    v=load('ray72');assert [v[k] for k in ('q','base','adjacentPairs','degreeBound')]==[71,1301,71,154]
    assert [q['pos'] for q in v['quadrants']]==[[0,600],[1200,-154]]
    a=[s for q in v['quadrants'] for s in q['signs']]
    assert [s['pos'] for s in a]==[78603,78207,105789,105717]
    assert all(s['neg']==0 and s['pos']+s['zero']==110215 for s in a)
    assert [s['edgeMin'] for s in a[:2]]==[71,72]
    t=v['small'];assert (t['signRows'],t['translated'],t['neg'],t['zeroBase'],t['fail'])==(4788,1225,0,[0,0],[])
    s=load('spans72');assert s['total']==18179 and not s['mismatches'] and all(m['direct_sha256']==m['moments_sha256'] for m in s['rows'])
    r=load('rank72');assert [k['arms'] for k in r]==list(range(2595,2608,2)) and [k['strict_prefix'] for k in r]==[71]*4+[72]*3
    z=load('decoded179');assert z==load('expanded179') and z['lines_excluding_header']==126890415
    assert z['size_bytes']==sum(a[2] for a in z['parts'])==38033595604
    assert [x[:2] for x in z['parts']]==[[i,min(i+8,178)] for i in range(0,179,9)]
    assert z['sha256']=='620994596a4a9acce232d861c89367b7a009749ad05acc06e9accb9771762ebc'
    print('PASS saved rank, quadrants, stream digests',flush=True)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    ap=argparse.ArgumentParser(description=__doc__)
    for s in ['quick','manifest-only','skip-manifest']:ap.add_argument('--'+s,action='store_true')
    args=ap.parse_args();cap();t=time.monotonic()
    if not args.skip_manifest:manifest()
    if args.manifest_only:sys.exit(0)
    summaries()
    def run(name):
        print('RUN',name,flush=True)
        cmd=[sys.executable,'-B',name] if name.endswith('.py') else ['node',name]
        subprocess.run(cmd,check=True,cwd=ROOT)
    for n in ['classify122.py','verify_lower.py','verify81.py','weights179.py']:run(n)
    if not args.quick:
        run('rank72.py');run('pool179.mjs')
        out=subprocess.check_output(['node','ray72.mjs'],cwd=ROOT)
        assert json.loads(out)==json.loads((ROOT/'data/ray72.json').read_bytes())
        print('PASS infinite ray',flush=True)
        run('expanded179.mjs');run('decode179.py')
    if sys.platform.startswith('linux'):
        import resource
        print('Largest child peak RSS bytes',resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss*1024,flush=True)
    print('PASS','quick' if args.quick else 'full','seconds',round(time.monotonic()-t,3),flush=True)

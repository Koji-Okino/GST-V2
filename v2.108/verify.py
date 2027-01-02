"""GST v2.108 sequential replay. Run with Python 3.10+ and Node.js 18+."""
import hashlib,json,sys,subprocess,platform,argparse
from rectangles import limit_pc,ROOT

def manifest():
    seen=set()
    for s in (ROOT/'SHA256SUMS.txt').read_text(encoding='ascii').splitlines():
        h,n=s.split('  ',1)
        assert n not in seen and hashlib.sha256((ROOT/n).read_bytes()).hexdigest()==h,n
        seen.add(n)
    needed={x.relative_to(ROOT).as_posix() for x in ROOT.rglob('*') if x.is_file() and x.suffix in ('.py','.mjs','.tsv','.json','.md','.tex','.pdf','.txt') and x.name!='SHA256SUMS.txt'}
    assert needed<=seen,needed-seen
    print('Manifest:',len(seen),'files verified',flush=True)
def verify():
    if not __debug__:raise RuntimeError('Enable assertions')
    limit_pc()
    parser=argparse.ArgumentParser(description=__doc__)
    choices=parser.add_mutually_exclusive_group()
    for mode in ['quick','documents-only','calculations-only']:choices.add_argument('--'+mode,action='store_true')
    args=parser.parse_args()
    def run(name,*params,capture=False):
        cli=['node'] if name.endswith('.mjs') else [sys.executable,'-B']
        print('RUN',name,*params,flush=True)
        return subprocess.run(cli+[name,*params],check=True,cwd=ROOT,stdout=subprocess.PIPE if capture else None).stdout
    if not args.calculations_only:
        manifest();run('documents.py')
        if args.documents_only:return
    print(platform.system(),platform.python_version(),subprocess.check_output(['node','--version'],text=True).strip(),flush=True)
    run('rectangles.py');run('check.py');run('endpoints.py');run('rank58.py')
    rows=json.loads((ROOT/'data/rank58.json').read_bytes())
    assert sum(r['arms']-4 for r in rows)==12528
    assert [(r['arms'],r['strict_prefix']) for r in rows]==[(2087,57),(2089,57),(2091,57),(2093,57),(2095,58),(2097,58)]
    expected=json.loads((ROOT/'data/ray58.json').read_bytes())
    assert (expected['q'],expected['base'],expected['degreeBound'],expected['adjacentPairs'])==(57,1048,126,57)
    assert len(expected['quadrants'])==2 and all(len(a['signs'])==2 for a in expected['quadrants'])
    assert all(s['neg']==0 and s['pos']+s['zero']==74305 for a in expected['quadrants'] for s in a['signs'])
    assert expected['small']['fail']==[] and expected['small']['neg']==0
    assert expected['small']['signRows']==4788 and expected['small']['minLinearOK']==expected['small']['endpointZero']==180
    run('weights.py')
    if args.quick:
        print('PASS: quick checks. Only the ray summary was tested. Node and stream runs omitted.')
        return
    report=json.loads(run('ray58.mjs',capture=True))
    assert report==expected
    print('Rank 58 certificate agrees.',json.dumps(report,indent=2),flush=True)
    run('pool151.mjs','--old','baseline107/data');run('expanded151.mjs');run('decode151.py')
    print('PASS: GST v2.108 calculations.')
if __name__=='__main__':verify()

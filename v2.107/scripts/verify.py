"""Replay all GST v2.107 checks using Python and Node.js, without writing output tables."""
from pathlib import Path
import argparse, hashlib, json, os, platform, subprocess, sys
from pc_limit import limit_pc, BUDGET

ROOT = Path(__file__).resolve().parents[1]
def manifest():
    checked=set()
    for line in (ROOT/'SHA256SUMS.txt').read_text('ascii').splitlines():
        expected,name=line.split('  ',1)
        if name in checked or hashlib.sha256((ROOT/name).read_bytes()).hexdigest()!=expected:
            raise ValueError('Duplicate or hash mismatch for '+name)
        checked.add(name)
    assert set(['data/ray57.json','data/records.json','scripts/verify.py']) <= checked
    print('Verified SHA-256 for',len(checked),'files.',flush=True)

def run(path,*args,capture=False):
    print('RUN',path,*args,flush=True)
    cli=[sys.executable,'-B'] if path.endswith('.py') else ['node']
    proc=subprocess.run(cli+[path,*args],cwd=ROOT,check=True,stdout=subprocess.PIPE if capture else None)
    if capture:
        print(proc.stdout.decode('ascii').strip(),flush=True)
        return proc.stdout

def calculate():
    for path in ('baseline106/scripts/extrema.py','scripts/records.py','scripts/check_records.py',
                 'scripts/check_tail.py','scripts/witness.py','scripts/rank57.py'):
        run(path)
    report=json.loads(run('scripts/ray57.mjs',capture=True))
    assert report==json.loads((ROOT/'data/ray57.json').read_bytes())
    assert (report['q'],report['base'],report['adjacentPairs'],report['degreeBound'])==(56,1029,56,124)
    quads=report['quadrants']
    assert [z['pos'] for z in quads]==[[0,600],[1200,-124]]
    assert [s['edgeMin'] for s in quads[0]['signs']]==[56,57]
    assert all(len(z['signs'])==2 for z in quads)
    assert all(s['pos']+s['zero']==72010 and s['neg']==0 for z in quads for s in z['signs'])
    small=report['small']
    assert small['signRows']==4788 and small['neg']==0 and small['fail']==[]
    assert small['zeroBase']==[0,small['minLinearOK']] and small['minLinearOK']==small['endpointZero']
    print('K(57) = 2057. All 288040 mixed differences nonnegative.',flush=True)
    run('scripts/pools.mjs')
    run('scripts/check_timing_scope.py')
    run('scripts/expanded.mjs')
    run('scripts/verify_timing.py','--digest')
    print('PASS: calculations, rank certificate and both timing streams.',flush=True)

if __name__=='__main__':
    if not __debug__: raise RuntimeError('Run without -O')
    limit_pc()
    cli=argparse.ArgumentParser(description=__doc__)
    group=cli.add_mutually_exclusive_group()
    group.add_argument('--documents-only',action='store_true')
    group.add_argument('--calculations-only',action='store_true')
    args=cli.parse_args()
    print(platform.system(),platform.machine(),'Python',platform.python_version(),'Node',subprocess.check_output(['node','--version'],text=True).strip(),'Windows job budget',BUDGET,'applied',os.name=='nt',flush=True)
    manifest()
    if not args.documents_only:calculate()
    if not args.calculations_only:run('scripts/check_release.py')
    print('PASS: requested v2.107 checks.',flush=True)

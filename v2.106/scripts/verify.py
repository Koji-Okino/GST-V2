"""GST v2.106 sequential replay. Standard Python library and Node.js only."""
import argparse, hashlib, json, os, platform, subprocess, sys
from pathlib import Path
from pc_limit import limit_pc, BUDGET

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ROOT/'scripts'


def manifest():
    checked=set()
    for line in (ROOT/'SHA256SUMS.txt').read_text(encoding='ascii').splitlines():
        expected,name=line.split('  ',1)
        if name in checked or hashlib.sha256((ROOT/name).read_bytes()).hexdigest()!=expected:
            raise ValueError('Duplicate or hash mismatch for '+name)
        checked.add(name)
    print('SHA-256 verified for',len(checked),'listed files.',flush=True)


def run(*cmd, capture=False):
    print("RUN", " ".join(map(str,cmd)),flush=True)
    args=list(cmd)
    if args[0]=='python': args[:1]=[sys.executable,'-B']
    result=subprocess.run(args,cwd=ROOT,check=True,stdout=subprocess.PIPE if capture else None)
    if capture:
        print(result.stdout.decode('ascii').strip(),flush=True)
    print('EXIT',result.returncode,flush=True)
    return result.stdout


def calculations(previous_data):
    for name in ('extrema.py','check.py','rank56.py'):
        run('python','scripts/'+name)
    report=json.loads(run('node','scripts/ray56.mjs',capture=True))
    assert report==json.loads((ROOT/'data/ray56.json').read_bytes())
    assert (report['q'],report['base'],report['adjacentPairs'],report['degreeBound'])==(55,1011,55,122)
    assert len(report['quadrants'])==2
    assert sum(s['pos']+s['zero'] for z in report['quadrants'] for s in z['signs'])==279004
    assert all(s['neg']==0 for z in report['quadrants'] for s in z['signs'])
    print('Rank 56 certified at every odd size from 2023 onwards.',flush=True)
    extra=['--previous-data',str(previous_data)] if previous_data else []
    run('node','scripts/pools.mjs',*extra)
    run('python','scripts/check_timing_scope.py')
    run('node','scripts/expanded.mjs')
    run('python','scripts/verify_timing.py','--digest')
    print('PASS: intervals, cumulative counts, K(56) = 2021 and 147-arm timing tables.',flush=True)


def main():
    if not __debug__: raise RuntimeError('Run without -O')
    limit_pc()
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--previous-data',type=Path,help='Byte-compare regenerated 145-arm tables to this v2.105 data folder')
    cli.add_argument('--documents-only',action='store_true',help='Verify hashes and printed witnesses without replaying the calculations')
    cli.add_argument('--calculations-only',action='store_true',help='Omit document comparisons')
    args=cli.parse_args()
    if args.calculations_only and args.documents_only: cli.error('Choose one mode')
    print('ENVIRONMENT',json.dumps(dict(system=platform.system(),machine=platform.machine(),python=platform.python_version(),
          node=subprocess.check_output(['node','--version'],text=True).strip(),windows_job_limit_bytes=BUDGET,
          windows_job_limit_applied=os.name=='nt')),flush=True)
    manifest()
    if not args.documents_only:
        calculations(args.previous_data.resolve() if args.previous_data else None)
    if not args.calculations_only:
        run('python','scripts/check_release.py')
    print('PASS: document checks.' if args.documents_only else 'PASS: v2.106 calculations.' if args.calculations_only else 'PASS: full v2.106 replay.',flush=True)


if __name__=='__main__': main()

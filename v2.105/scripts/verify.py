"""GST v2.105 sequential replay. Standard Python library and Node.js only."""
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
    if args[0]=='python': args[0]=sys.executable
    result=subprocess.run(args,cwd=ROOT,check=True,stdout=subprocess.PIPE if capture else None)
    if capture:
        print(result.stdout.decode('ascii').strip(),flush=True)
    print('EXIT',result.returncode,flush=True)
    return result.stdout


def calculations(previous_data):
    for name in ('support.py','oscillation.py','scan.py','rank55.py','direct_rows.py'):
        run('python','scripts/'+name)
    report=json.loads(run('node','scripts/ray55.mjs',capture=True))
    assert report==json.loads((ROOT/'data/ray55.json').read_bytes())
    assert (report['q'],report['base'],report['adjacentPairs'],report['degreeBound'])==(54,993,54,120)
    assert len(report['quadrants'])==2
    assert sum(s['pos']+s['zero'] for z in report['quadrants'] for s in z['signs'])==270112
    assert all(s['neg']==0 for z in report['quadrants'] for s in z['signs'])
    print('Rank 55 certified at every odd size from 1987 onwards.',flush=True)
    extra=['--previous-data',str(previous_data)] if previous_data else []
    run('node','scripts/pools.mjs',*extra)
    run('python','scripts/check_timing_scope.py')
    run('node','scripts/expanded.mjs')
    run('python','scripts/verify_timing.py','--digest')
    print('PASS: intervals, cumulative counts, K(55) = 1985 and 145-arm timing tables.',flush=True)


def main():
    if not __debug__: raise RuntimeError('Run without -O')
    limit_pc()
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--previous-data',type=Path,help='Byte-compare regenerated 143-arm tables to this v2.104 data folder')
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
    print('PASS: document checks.' if args.documents_only else 'PASS: v2.105 calculations.' if args.calculations_only else 'PASS: full v2.105 replay.',flush=True)


if __name__=='__main__': main()

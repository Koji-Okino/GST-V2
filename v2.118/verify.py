"""Sequential verification. Quick mode samples graph budgets; full mode checks every edge."""
from pathlib import Path
import argparse,hashlib,json,subprocess,sys,time
from rectangles import limit_pc
ROOT=Path(__file__).resolve().parent

def run(*cmd):
    shown=[Path(str(x)).name if Path(str(x)).is_absolute() else str(x) for x in cmd]
    print('RUN',' '.join(shown),flush=True)
    subprocess.run(list(map(str,cmd)),cwd=ROOT,check=True)

def manifest():
    lines=(ROOT/'SHA256SUMS.txt').read_text().splitlines()
    listed=[line.split('  ',1)[1] for line in lines]
    actual={p.relative_to(ROOT).as_posix() for p in ROOT.rglob('*')
            if p.is_file() and p.name!='SHA256SUMS.txt' and '__pycache__' not in p.parts}
    assert len(listed)==len(set(listed)) and set(listed)==actual,'manifest file set'
    for line in lines:
        sha,name=line.split('  ',1);h=hashlib.sha256()
        with (ROOT/name).open('rb') as f:
            for b in iter(lambda:f.read(1024*1024),b''):h.update(b)
        assert h.hexdigest()==sha,name
    print('Manifest snapshot',len(lines),'PASS',flush=True)

def cpp_graphs():
    import tempfile
    with tempfile.TemporaryDirectory() as d:
        binary=Path(d)/'verify118'
        run('g++','-std=c++20','-O3','verify118.cpp','-lz','-o',binary)
        for row in json.loads((ROOT/'data/strategies118.json').read_bytes()):
            result=subprocess.run([str(binary),'data/partitions118.txt',str(row['e']),
                str(row['depth']),str(row['nodes']),'data'],cwd=ROOT,check=True,
                capture_output=True,text=True)
            report=json.loads(result.stdout)
            for key in ('e','depth','nodes','edges','paths','interval_nodes','depths'):
                assert report[key]==row[key],(row['e'],key)
            print(json.dumps(report,sort_keys=True),flush=True)

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    limit_pc();p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--quick',action='store_true');p.add_argument('--cpp',action='store_true')
    p.add_argument('--manifest-only',action='store_true')
    args=p.parse_args();t=time.monotonic();manifest()
    if args.manifest_only:sys.exit(0)
    run(sys.executable,'-B','checks/check_document118.py')
    run(sys.executable,'-B','checks/check_release118.py')
    run(sys.executable,'-B','lower117.py');run(sys.executable,'-B','uniform117.py')
    if args.cpp and not args.quick:
        run(sys.executable,'-B','verify118.py')
        cpp_graphs()
    else:run(sys.executable,'-B','verify118.py','--graphs',*(range(3) if args.quick else range(9)))
    run(sys.executable,'-B','query118.py','--test')
    run(sys.executable,'-B','query118.py','--witness')
    run(sys.executable,'-B','query118.py','--witness','--erasures','1')
    run(sys.executable,'-B','rank68.py');run(sys.executable,'-B','weights171.py')
    a=json.loads((ROOT/'data/decoded171.json').read_bytes());b=json.loads((ROOT/'data/expanded171.json').read_bytes())
    assert a==b and len(a['parts'])==19 and max(x[2] for x in a['parts'])<27500000000
    if not args.quick:
        run('node','pool171.mjs')
        result=subprocess.run(['node','ray68.mjs'],cwd=ROOT,check=True,capture_output=True,text=True)
        assert json.loads(result.stdout)==json.loads((ROOT/'data/ray68.json').read_bytes())
        print('Infinite-ray certificate PASS',flush=True)
        run('node','expanded171.mjs');run(sys.executable,'-B','decode171.py')
    print('PASS', 'quick' if args.quick else 'full','seconds',round(time.monotonic()-t,3),flush=True)

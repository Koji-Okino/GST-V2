"""Sequential verification of the GST v2.128 distribution."""
from pathlib import Path
import argparse,hashlib,json,subprocess,sys,time
from generate128 import cap
ROOT=Path(__file__).resolve().parent


def manifest():
    lines=(ROOT/'SHA256SUMS.txt').read_text().splitlines()
    names=[s.split('  ',1)[1] for s in lines]
    actual={p.relative_to(ROOT).as_posix() for p in ROOT.rglob('*') if p.is_file()
            and p.name!='SHA256SUMS.txt' and '__pycache__' not in p.parts}
    assert len(names)==len(set(names)) and set(names)==actual
    for s,n in zip(lines,names):
        assert hashlib.sha256((ROOT/n).read_bytes()).hexdigest()==s[:64],n
    print('PASS manifest',len(names),flush=True)


def summaries():
    def read(name):return json.loads((ROOT/'data'/(name+'.json')).read_text())
    d=read('coverage128');assert d['doi']=='10.5281/zenodo.24891476'
    rows=d['series'];assert [r['k'] for r in rows]==list(range(1,81))
    assert [r['maxima'] for r in rows[:4]]==[[588,864,1008,1080],[34776,53406,67014,74304],
        [725760,1114560,1450560,1630560],[8268750,12600000,16734375,18900000]]
    assert rows[0]['real_family_collections']==[2,2,432,46656]
    assert rows[0]['binary_family_collections']==[2,2,18,81]
    assert rows[0]['integer_price_collections'][-1]==25*2**82
    assert all(r['integer_price_collections'][-1]==2**82 for r in rows[1:])
    v=read('verification128');assert v['passed']
    assert [v[t] for t in ('pair_rows','distinct_rows','minimal_rows','local_vectors',
        'price_vectors','tested_collections','global_explicit','union_values')]==[
        861,318,22,2699698,355178,273440,1705944,1200]
    z=read('expanded191');assert z==read('decoded191')
    assert z['lines_excluding_header']==164611440 and z['size_bytes']==53465468204
    assert [p[:2] for p in z['parts']]==[[i,min(i+8,190)] for i in range(0,191,9)]
    assert sum(p[2] for p in z['parts'])==z['size_bytes']
    r=read('ray78');assert [r[k] for k in ('q','base','adjacentPairs','degreeBound')]==[77,1410,77,166]
    signs=[s for q in r['quadrants'] for s in q['signs']]
    assert [s['pos'] for s in signs]==[90948,90522,122748,122670]
    assert [s['zero'] for s in signs]==[36817,37243,5017,5095]
    assert all(s['neg']==0 and s['pos']+s['zero']==127765 for s in signs)
    assert r['small']['signRows']==4788 and r['small']['translated']==1330
    assert not r['small']['neg'] and not r['small']['fail']
    s=read('spans78');assert s['total']==19705 and s['mismatches']==0
    assert all(a['direct_sha256']==a['moments_sha256'] for a in s['rows'])
    rows=read('rank78');assert [a['arms'] for a in rows]==list(range(2813,2826,2))
    assert [a['strict_prefix'] for a in rows]==[77]*4+[78]*3
    p=read('pool191');assert p['integerEntries']==3433680 and p['zero']==4514021
    assert p['summary']['nonzero']==160097419 and p['summary']['profiles']==753
    print('PASS exact catalogue, rank certificate, timing summaries and 22 partition digests plus whole stream',flush=True)


if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    ap=argparse.ArgumentParser(description=__doc__)
    for flag in ('manifest-only','skip-manifest','quick'):ap.add_argument('--'+flag,action='store_true')
    args=ap.parse_args();cap();started=time.monotonic()
    if args.skip_manifest and args.manifest_only:ap.error('Conflicting manifest switches')
    if not args.skip_manifest:manifest()
    if args.manifest_only:raise SystemExit(0)
    summaries()
    def run(name,*extra):
        print('RUN',name,*extra,flush=True)
        cmd=([sys.executable,'-B','-X','utf8'] if name.endswith('.py') else ['node'])+[name,*extra]
        subprocess.run(cmd,cwd=ROOT,check=True)
    run('budget_check128.py');run('coverage128.py');run('check_coverage128.py')
    run('weights191.py');run('rotation128.py');run('ray78.mjs','--edge-only')
    if not args.quick:
        run('rank78.py');run('pool191.mjs')
        out=subprocess.check_output(['node','ray78.mjs'],cwd=ROOT)
        assert json.loads(out)==json.loads((ROOT/'data/ray78.json').read_text())
        print('PASS infinite rank recomputation',flush=True)
        run('expanded191.mjs');run('decode191.py')
    if sys.platform.startswith('linux'):
        import resource
        print('Largest child peak RSS bytes',resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss*1024,flush=True)
    print('PASS','quick' if args.quick else 'full','seconds',round(time.monotonic()-started,3),flush=True)

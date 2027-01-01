"""Sequential verification of the GST v2.127 distribution."""
from pathlib import Path
import argparse,hashlib,json,subprocess,sys,time
from generate127 import cap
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
    d=read('minimal127');assert d['doi']=='10.5281/zenodo.24891458'
    assert d['total_degree']==14 and d['leading_coefficient']=='1/34560'
    assert [d['series'][k]['total'] for k in (1,2,3)]==[1080,74304,1630560]
    assert d['series'][1]['counts_by_excess_length']==[14,172,454,368,72]
    assert d['series'][3]['cover_multiplicity_counts']=={'1':1203360,'2':395200,'4':32000}
    v=read('verification127');assert v['all_passed'] and v['bounded_vectors_examined']==2699703
    assert v['local_cases']==25 and v['incompatible_pairs']==6
    z=read('expanded189');assert z==read('decoded189')
    assert z['lines_excluding_header']==157806495
    assert [p[:2] for p in z['parts']]==[[i,i+8] for i in range(0,189,9)]
    assert sum(p[2] for p in z['parts'])==z['size_bytes']
    r=read('ray77');assert [r[k] for k in ('q','base','adjacentPairs','degreeBound')]==[76,1392,76,164]
    signs=[s for q in r['quadrants'] for s in q['signs']]
    assert [s['pos'] for s in signs]==[88828,88407,119834,119757]
    assert [s['zero'] for s in signs]==[35922,36343,4916,4993]
    assert all(s['neg']==0 and s['pos']+s['zero']==124750 for s in signs)
    assert r['small']['signRows']==4788 and r['small']['translated']==1312
    assert not r['small']['neg'] and not r['small']['fail']
    s=read('spans77');assert s['total']==19453 and s['mismatches']==0
    assert all(a['direct_sha256']==a['moments_sha256'] for a in s['rows'])
    rows=read('rank77');assert [a['arms'] for a in rows]==list(range(2777,2790,2))
    assert [a['strict_prefix'] for a in rows]==[76]*4+[77]*3
    p=read('pool189');assert p['integerEntries']==3326425 and p['zero']==4372364
    assert p['summary']['nonzero']==153434131 and p['summary']['profiles']==745
    print('PASS exact catalogue, rank certificate, timing summaries and 21 stream digests',flush=True)


if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    ap=argparse.ArgumentParser(description=__doc__)
    for flag in ('manifest-only','skip-manifest','quick'):ap.add_argument('--'+flag,action='store_true')
    args=ap.parse_args();cap();started=time.monotonic()
    if not args.skip_manifest:manifest()
    if args.manifest_only:raise SystemExit(0)
    summaries()
    def run(name,*extra):
        print('RUN',name,*extra,flush=True)
        cmd=([sys.executable,'-B'] if name.endswith('.py') else ['node'])+[name,*extra]
        subprocess.run(cmd,cwd=ROOT,check=True)
    run('budget_check127.py');run('minimal127.py');run('verify_minimal127.py')
    run('weights189.py');run('ray77.mjs','--edge-only')
    if not args.quick:
        run('rank77.py');run('pool189.mjs')
        out=subprocess.check_output(['node','ray77.mjs'],cwd=ROOT)
        assert json.loads(out)==json.loads((ROOT/'data/ray77.json').read_text())
        print('PASS infinite rank recomputation',flush=True)
        run('expanded189.mjs');run('decode189.py')
    if sys.platform.startswith('linux'):
        import resource
        print('Largest child peak RSS bytes',resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss*1024,flush=True)
    print('PASS','quick' if args.quick else 'full','seconds',round(time.monotonic()-started,3),flush=True)

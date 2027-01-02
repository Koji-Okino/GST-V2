"""Sequential verification of the GST v2.125 confirmation distribution."""
from pathlib import Path
import argparse,hashlib,json,subprocess,sys,time
from generate125 import cap
ROOT=Path(__file__).resolve().parent

def manifest():
    lines=(ROOT/'SHA256SUMS.txt').read_text().splitlines()
    names=[line.split('  ',1)[1] for line in lines]
    assert len(names)==len(set(names))
    actual={p.relative_to(ROOT).as_posix() for p in ROOT.rglob('*') if p.is_file()
            and p.name!='SHA256SUMS.txt' and '__pycache__' not in p.parts}
    assert set(names)==actual
    for line,name in zip(lines,names):assert hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==line[:64],name
    print('PASS manifest',len(names),flush=True)

def summaries():
    def read(name):return json.loads((ROOT/'data'/(name+'.json')).read_text())
    c=read('fixed125')
    assert c['repertoires']==302818560 and c['polynomial_classes']==59 and c['cost_polynomial_classes']==194
    assert c['cost_histogram']=={'17':81788928,'18':142934016,'19':67633152,'20':10220544,'21':241920}
    assert c['degree_histogram']['10']==1280 and sum(c['degree_histogram'].values())==302818560
    z=read('expanded185');assert z==read('decoded185')
    assert z['lines_excluding_header']==144831690 and z['size_bytes']==45185097910
    assert z['sha256']=='250e81b1cb58bf9caa50571324e6d2140c1feb58431908c3a38cbdec4722789a'
    assert len(z['parts'])==21 and [p[:2] for p in z['parts']]==[[i,min(i+8,184)] for i in range(0,185,9)]
    assert sum(p[2] for p in z['parts'])==z['size_bytes']
    assert z['parts'][-1][2]==1066562971
    r=read('ray75');assert [r[k] for k in ('q','base','adjacentPairs','degreeBound')]==[74,1356,74,160]
    values=[s for q in r['quadrants'] for s in q['signs']]
    assert [x['pos'] for x in values]==[84663,84252,114111,114036]
    assert [x['zero'] for x in values]==[34165,34576,4717,4792]
    assert all(x['neg']==0 and x['pos']+x['zero']==118828 for x in values)
    assert r['small']['signRows']==4788 and r['small']['translated']==1277 and not r['small']['neg'] and not r['small']['fail']
    s=read('spans75');assert s['total']==18949 and not s['mismatches']
    assert all(x['direct_sha256']==x['moments_sha256'] for x in s['rows'])
    rows=read('rank75');assert [x['arms'] for x in rows]==list(range(2705,2718,2))
    assert [x['strict_prefix'] for x in rows]==[74]*4+[75]*3
    p=read('pool185');assert p['integerEntries']==3118662 and p['zero']==4098003
    assert p['summary']['nonzero']==140733687
    print('PASS saved catalogue, boundary and infinite rank certificate, 185-arm profiles and all 21 stream digests',flush=True)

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
    run('repertoires123.py');run('fixed125.py');run('verify_fixed125.py')
    run('weights185.py');run('ray75.mjs','--edge-only')
    if not args.quick:
        run('rank75.py');run('pool185.mjs')
        out=subprocess.check_output(['node','ray75.mjs'],cwd=ROOT)
        assert json.loads(out)==json.loads((ROOT/'data'/'ray75.json').read_text())
        print('PASS infinite rank recomputation',flush=True)
        run('expanded185.mjs');run('decode185.py')
    if sys.platform.startswith('linux'):
        import resource
        print('Largest child peak RSS bytes',resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss*1024,flush=True)
    print('PASS','quick' if args.quick else 'full','seconds',round(time.monotonic()-started,3),flush=True)

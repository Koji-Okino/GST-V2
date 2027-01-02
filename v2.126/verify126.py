"""Sequential verification of the GST v2.126 proposal distribution."""
from pathlib import Path
import argparse,hashlib,json,subprocess,sys,time
from generate126 import cap
ROOT=Path(__file__).resolve().parent

def manifest():
    lines=(ROOT/'SHA256SUMS.txt').read_text().splitlines()
    names=[line.split('  ',1)[1] for line in lines]
    assert len(names)==len(set(names))
    actual={p.relative_to(ROOT).as_posix() for p in ROOT.rglob('*') if p.is_file()
            and p.name!='SHA256SUMS.txt' and '__pycache__' not in p.parts}
    assert set(names)==actual
    for line,name in zip(lines,names):
        assert len(line[:64])==64 and hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==line[:64],name
    print('PASS manifest',len(names),flush=True)

def summaries():
    def read(name):return json.loads((ROOT/'data'/(name+'.json')).read_text())
    c=read('weighted126');assert c['family_count']==498015 and c['polynomial_count']==245
    assert c['degree_frequencies']['14']==1 and sum(c['degree_frequencies'].values())==498015
    z=read('expanded187');assert z==read('decoded187')
    assert z['lines_excluding_header']==151214745
    assert len(z['parts'])==21 and [p[:2] for p in z['parts']]==[[i,min(i+8,186)] for i in range(0,187,9)]
    assert sum(p[2] for p in z['parts'])==z['size_bytes']
    r=read('ray76');assert [r[k] for k in ('q','base','adjacentPairs','degreeBound')]==[75,1374,75,162]
    values=[s for q in r['quadrants'] for s in q['signs']]
    assert [x['pos'] for x in values]==[86733,86317,116955,116879]
    assert [x['zero'] for x in values]==[35038,35454,4816,4892]
    assert all(x['neg']==0 and x['pos']+x['zero']==121771 for x in values)
    assert r['small']['signRows']==4788 and r['small']['translated']==1294 and not r['small']['neg'] and not r['small']['fail']
    s=read('spans76');assert s['total']==19201 and not s['mismatches']
    assert all(x['direct_sha256']==x['moments_sha256'] for x in s['rows'])
    rows=read('rank76');assert [x['arms'] for x in rows]==list(range(2741,2754,2))
    assert [x['strict_prefix'] for x in rows]==[75]*4+[76]*3
    p=read('pool187');assert p['integerEntries']==3221427 and p['zero']==4233702
    assert p['summary']['nonzero']==146981043 and p['summary']['profiles']==737
    from weighted126 import query
    for name,cost,count in [('maximum',60,725760),('degree14',63,470400)]:
        x=read('example_'+name+'_k3');a=query(x['repertoire'],x['prices'],x['k'])
        assert a['cost']==str(cost) and a['plans']==count
        b=query(range(81,122),a['equivalent_full_repertoire_prices'],3)
        assert a['local_ids']==b['local_ids'] and a['newton']==b['newton']
    assert query(range(81,122),{},3)['plans']==216
    print('PASS catalogue, examples, rank certificate, 187-arm profiles and all 21 stream digests',flush=True)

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
    run('weighted126.py');run('verify_weighted126.py');run('weights187.py');run('ray76.mjs','--edge-only')
    if not args.quick:
        run('rank76.py');run('pool187.mjs')
        out=subprocess.check_output(['node','ray76.mjs'],cwd=ROOT)
        assert json.loads(out)==json.loads((ROOT/'data'/'ray76.json').read_text())
        print('PASS infinite rank recomputation',flush=True)
        run('expanded187.mjs');run('decode187.py')
    if sys.platform.startswith('linux'):
        import resource
        print('Largest child peak RSS bytes',resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss*1024,flush=True)
    print('PASS','quick' if args.quick else 'full','seconds',round(time.monotonic()-started,3),flush=True)

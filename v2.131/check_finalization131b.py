"""Check editorial finalization; optional exact comparison with the reviewed ZIP."""
from pathlib import Path
from tempfile import TemporaryDirectory
from contextlib import redirect_stdout
import importlib.util,shutil,io,json,hashlib,zipfile,argparse
base=Path(__file__).resolve().parent
ap=argparse.ArgumentParser();ap.add_argument('--reviewed-zip',type=Path);ap.add_argument('--write',action='store_true');args=ap.parse_args()
if not __debug__:raise RuntimeError('Enable assertions')
spec=importlib.util.spec_from_file_location('doc_final',base/'document131.py');mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
controls=[]
with TemporaryDirectory() as td:
    root=Path(td)/'trial';shutil.copytree(base,root);mod.ROOT=root
    cases=['excluded_name','typographic_apostrophe','witness_fraction']
    for case in cases:
        backups={}
        if case=='excluded_name':
            p=root/'README.md';backups[p]=p.read_bytes();p.write_text(p.read_text()+'\n'+''.join(map(chr,(67,108,97,117,100,101)))+'\n')
        elif case=='typographic_apostrophe':
            p=root/'paper/metadata131.json';backups[p]=p.read_bytes();v=json.loads(p.read_text());old='One nested lottery can simultaneously attain the optimum at every stage.'
            new='One nested lottery can attain every stage'+chr(0x2019)+'s optimum simultaneously.'
            assert old in v['description'];v['description']=v['description'].replace(old,new);p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n')
            p=root/'ZENODO.txt';backups[p]=p.read_bytes();p.write_text(p.read_text().replace(old,new))
        else:
            p=root/'PROOF_ja.md';backups[p]=p.read_bytes();s=p.read_text();assert s.count('521/819')==1;p.write_text(s.replace('521/819','522/819'))
        try:
            with redirect_stdout(io.StringIO()):mod.main()
        except AssertionError:controls.append({'case':case,'detected':True})
        else:raise AssertionError('Negative control was not detected: '+case)
        finally:
            for p,v in backups.items():p.write_bytes(v)
    with redirect_stdout(io.StringIO()):mod.main()
print('PASS three finalization negative controls and restored positive control')
report={'status':'PASS','scope':'author-side selected editorial-check controls; not exhaustive','controls':controls,'restored_positive_control':True}
if args.write:(base/'checks/editorial_controls131b.json').write_text(json.dumps(report,indent=2)+'\n')
else:assert json.loads((base/'checks/editorial_controls131b.json').read_text())==report
assert hashlib.sha256((base/'GST_v2.131_EN.pdf').read_bytes()).hexdigest()=='92ba9d700fbed9ef9e1e01865b948da5f94775674cfcd9426b5a330b58e2e0cd'
if args.reviewed_zip:
    # Compare every member with the reviewed ZIP; do not use modified workspace copies as a baseline.
    with zipfile.ZipFile(args.reviewed_zip) as z:
        old={n:z.read(n) for n in z.namelist()}
    new={p.relative_to(base).as_posix():p.read_bytes() for p in base.rglob('*') if p.is_file() and '__pycache__' not in p.parts}
    changed=sorted(n for n in old.keys()&new.keys() if old[n]!=new[n]);same=sorted(n for n in old.keys()&new.keys() if old[n]==new[n]);added=sorted(new.keys()-old.keys());removed=sorted(old.keys()-new.keys())
    assert not removed
    expected={'README.md','REVIEW131.md','CHECKS.txt','PROOF_ja.md','document131.py','ZENODO.txt','paper/metadata131.json'}
    assert set(changed)-{'SHA256SUMS.txt'}==expected,changed
    for n in ['PROOF_en.md','GST_v2.131_EN.pdf']:
        assert old[n]==new[n]
    math_files=[n for n in old if n.startswith('data/') or (n.endswith(('.py','.mjs')) and n!='document131.py')]
    assert all(old[n]==new[n] for n in math_files)
    print('PASS exact reviewed-to-final diff: changed',len(changed),'added',len(added),'same',len(same),'removed',len(removed))
    print('PASS mathematical data/programs and English proof/PDF unchanged')

"""Audit the final files. Optionally compare the entire reviewed archive."""
from pathlib import Path
from fractions import Fraction as F
from hashlib import sha256
from generate132 import cap
from zipfile import ZipFile
import json,sys,subprocess,argparse,re
R=Path(__file__).resolve().parent
def get(path):return (R/path).read_bytes()
def digest(x):return sha256(x).hexdigest()
def check():
    if not __debug__:raise RuntimeError('Enable assertions')
    cap()
    parser=argparse.ArgumentParser()
    parser.add_argument('--reviewed-zip',type=Path)
    args=parser.parse_args()
    a=json.loads(get('REVISION132b.json'))
    old=a['reviewed_members']
    assert len(old)==78 and a['review_result']==dict(items=67,PASS=62,FAIL=0,OPEN=5)
    assert a['reviewed_archive_sha256']=='f0f0cdba53c8797460c5c32443d7a58f32cbd1fcd4bd01ea8037ce0cb1076e43'
    if args.reviewed_zip:
        assert digest(args.reviewed_zip.read_bytes())==a['reviewed_archive_sha256']
        with ZipFile(args.reviewed_zip) as z:
            assert z.testzip() is None and len(z.namelist())==78
            assert {n:digest(z.read(n)) for n in z.namelist()}==old
        print('PASS original v2132a archive and all 78 original member hashes')
    changed={n for n,h in old.items() if n!='SHA256SUMS.txt' and digest(get(n))!=h}
    assert sorted(changed)==a['changed_excluding_manifest']
    assert all(not n.startswith('data/') for n in changed)
    assert {n for n in changed if n.endswith(('.py','.mjs'))}=={'paper/build_pdf.py','document132.py'}
    for n in ['ZENODO.txt','REFERENCES.txt','INHERITED132.json','SOURCE_DIFF132.patch','verify132.py']:
        assert n not in changed
    print('PASS all reviewed data, numerical programs, provenance and submission fields unchanged')
    study=R/'inherited/study132'
    hashes={'check_targetblind132.py':'ac925fa1d29a554867c5a8239dcdb377c83110a88bfd32d650fe1b0da42e3ae0',
    'targetblind132_initial.json':'765df3ee530ee815be360d595fb8db2170ca27e96bf97f22d294999d673baed8',
    'exact_check.log':'0f944cbe4bd360ce40ae6b95104203de54bb0e3fa98c37bf6270b8f1f93fa65e'}
    assert all(digest((study/n).read_bytes())==h for n,h in hashes.items())
    out=subprocess.check_output([sys.executable,'-B','-X','utf8','check_targetblind132.py'],cwd=study)
    assert out.replace(b'\r\n',b'\n')==get('checks/study132_rerun.log')==(study/'exact_check.log').read_bytes()
    print('PASS initial study rerun and two matching output logs (LF normalized on Windows)')
    db=json.loads(get('data/targetblind132.json'))
    floor=list(map(lambda p:F(*p),[[2,3],[1,3],[6,11],[3,11],[2,11],[2,3],[1,3],[1,1]]))
    assert len(db['series'])==1000
    for l in range(4):
        for j,v in enumerate(floor):
            values=[F(*row['success'][l][j]) for row in db['series']]
            assert min(values)==v
            if j==2:assert values[0]==1 and values[5]==v
    assert max((s+82)//2 for s in range(4,2398))==1239<1483
    for lang in ['en','ja']:
        src=get('PROOF_'+lang+'.md').decode()
        assert re.findall(r'^## ([1-9])\. ',src,re.M)==list('123456789')
        assert '1239' in src
    print('PASS 32 endpoint minima, k=1 and 6 example, m0=1483 and nine section headings in both languages')
if __name__=='__main__':check()

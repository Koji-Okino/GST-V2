"""Optional comparison with the two unmodified input ZIPs, in argument order."""
import csv, hashlib, json, sys, zipfile
from pathlib import Path
from pc_limit import limit_pc

root=Path(__file__).resolve().parents[1]
def verify_zip(path, manifest, digest, entries):
    assert hashlib.sha256(path.read_bytes()).hexdigest()==digest
    with zipfile.ZipFile(path) as z:
        assert z.testzip() is None
        files={i.filename:z.read(i) for i in z.infolist() if not i.is_dir()}
        assert len(files)==entries+1
        rows=files[manifest].decode('ascii').splitlines()
        listed=set()
        for row in rows:
            sha,key=row.split('  ',1)
            assert hashlib.sha256(files[key]).hexdigest()==sha and key not in listed
            listed.add(key)
        assert listed==set(files)-{manifest}
    print(path.name,path.stat().st_size,'bytes,',entries,'verified members plus manifest, SHA-256',digest)
    return files

def main():
    limit_pc()
    if not __debug__:raise RuntimeError('Run without -O')
    if len(sys.argv)!=3:raise SystemExit('Expected proposal ZIP and v2.106 distribution ZIP')
    a,b=map(Path,sys.argv[1:])
    p=verify_zip(a,'SHA256SUMS','7659100d0b51740349f63bdb309fb99ed02e63b961c7e3b4d7d25a91b8014f72',24)
    v=verify_zip(b,'SHA256SUMS.txt','6c93a1c9d9686bd320649ff385d609d57c795ef4bddf3153eb877b48afa54d6d',37)
    inherited=[k for k in p if k.startswith('baseline106/')]
    assert len(inherited)==9 and all(p[k]==v[k.split('/',1)[1]] for k in inherited)
    old=root/'baseline106'
    inputs=[f for f in old.rglob('*') if f.is_file() and f.suffix!='.pyc']
    assert len(inputs)==13 and all(f.read_bytes()==v[f.relative_to(old).as_posix()] for f in inputs)
    data=root/'data'
    for key in ['runs.tsv','records.json','checks.json','timing149_profiles.tsv']:
        assert p[key]==(data/key.replace('149_', '_')).read_bytes()
    for key,name in [('summary','pools.json'),('checks','timing_checks.json')]:
        assert json.loads(p['pool149.json'])[key]==json.loads((data/name).read_bytes())
    assert json.loads(p['rank57.json'])['rows']==json.loads((data/'rank57.json').read_bytes())['rows']
    print('PASS: 9 original and 13 release baseline files. Four byte comparisons, pool summary, scope and six exact rank rows agree.')
if __name__=='__main__':main()

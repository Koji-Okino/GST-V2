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
    if len(sys.argv)!=3:raise SystemExit('Expected proposal ZIP and v2.105 distribution ZIP')
    a,b=map(Path,sys.argv[1:])
    p=verify_zip(a,'SHA256SUMS','4e5bddf98dc4d7bbe213be53960c8fdb9b263d9010d7bbec607322213936047a',26)
    v=verify_zip(b,'SHA256SUMS.txt','e4d7fb2ab251e40d391947d787d5199daca09c432392fe39a56e4756922ab685',42)
    inherited=[k for k in p if k.startswith('baseline105/')]
    assert len(inherited)==12 and all(p[k]==v[k.split('/',1)[1]] for k in inherited)
    print('All 12 baseline files match v2.105.')
    data=root/'data'
    for key,name in [('timing147_profiles.tsv','timing_profiles.tsv'),('interval_extrema.tsv','interval_extrema.tsv'),('ranges.json','ranges.json'),('baseline105/data/denominator_blocks.tsv','blocks105.tsv')]:
        assert p[key]==(data/name).read_bytes()
        print(name,'BYTE_EQUAL')
    for key,name in [('summary','pools.json'),('checks','timing_checks.json')]:
        assert json.loads(p['pool147.json'])[key]==json.loads((data/name).read_bytes())
    with (data/'rank_windows.tsv').open(encoding='ascii',newline='') as f:
        tab=list(csv.DictReader(f,delimiter='\t'))
    assert [{k:int(v) for k,v in r.items()} for r in tab]==json.loads(p['rank56.json'])['rows']
    print('147-arm pool summary, scope, six ranks and exact rational margins agree.')
    print('PASS: inputs and values.')
if __name__=='__main__':main()

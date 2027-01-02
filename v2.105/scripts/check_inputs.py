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
    if len(sys.argv)!=3:raise SystemExit('Expected proposal ZIP and v2.104 distribution ZIP')
    a,b=map(Path,sys.argv[1:])
    p=verify_zip(a,'SHA256SUMS','501e9a6c064baa6ea7fed3d17fa32a1268c460d6c6388212e8bf30705ffcc47a',24)
    v=verify_zip(b,'SHA256SUMS.txt','d26f965556c5930eb5fe66f214c3e2bc3a1f072a9c062752fda536ff7903177f',34)
    inherited=[k for k in p if k.startswith('baseline104/')]
    assert len(inherited)==11 and all(p[k]==v[k.split('/',1)[1]] for k in inherited)
    print('All 11 baseline files match v2.104.')
    data=root/'data'
    for name in ('denominator_blocks.tsv','examples.tsv','timing_profiles.tsv'):
        assert p['timing145_profiles.tsv' if name=='timing_profiles.tsv' else name]==(data/name).read_bytes()
        print(name,'BYTE_EQUAL')
    assert json.loads(p['pool145_checks.json'])['summary']==json.loads((data/'pools.json').read_bytes())
    assert json.loads(p['pool145_checks.json'])['checks']==json.loads((data/'timing_checks.json').read_bytes())
    keys=('arms','rank','candidate_span','candidate_rank','span_two_rank','strict_prefix','difference_numerator','difference_denominator')
    with (data/'rank_windows.tsv').open(encoding='ascii',newline='') as f:
        tab=list(csv.reader(f,delimiter='\t'))[1:]
    assert [list(map(int,r)) for r in tab]==[[r[k] for k in keys] for r in json.loads(p['rank55_checks.json'])['rows']]
    print('145-arm pool summary, scope, six ranks and exact rational margins agree.')
    print('PASS: inputs and values. The earlier proposal contains the weaker 1/4 bound.')
if __name__=='__main__':main()

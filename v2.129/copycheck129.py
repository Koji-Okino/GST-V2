"""Check ZIP inventory and standalone PDF, optionally comparing final copies."""
from pathlib import Path
from hashlib import sha256,md5
import argparse,zipfile,json

def info(p):
    b=p.read_bytes();return dict(name=p.name,bytes=len(b),sha256=sha256(b).hexdigest(),md5=md5(b).hexdigest())
def check(zpath,pdf):
    with zipfile.ZipFile(zpath) as z:
        names=z.namelist();assert len(names)==len(set(names));assert z.testzip() is None
        expected={name:h for h,name in (l.split('  ',1) for l in z.read('SHA256SUMS.txt').decode().splitlines())}
        assert set(names)==set(expected)|{'SHA256SUMS.txt'}
        for name,h in expected.items():assert sha256(z.read(name)).hexdigest()==h,name
        assert z.read('GST_v2.129_EN.pdf')==pdf.read_bytes()
    return dict(zip=info(zpath),pdf=info(pdf),members=len(names),manifest_entries=len(expected),pdf_equal=True)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    ap=argparse.ArgumentParser();ap.add_argument('zip',type=Path);ap.add_argument('pdf',type=Path);ap.add_argument('--copy',nargs=2,action='append',default=[]);a=ap.parse_args();result=check(a.zip,a.pdf)
    for z,p in a.copy:
        b=check(Path(z),Path(p));assert (b['zip']['sha256'],b['pdf']['sha256'])==(result['zip']['sha256'],result['pdf']['sha256'])
    print(json.dumps(result,indent=2))

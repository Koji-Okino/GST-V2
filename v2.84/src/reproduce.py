"""Rebuild every table in sequence and compare the complete bytes by SHA-256."""
import argparse
import hashlib
from pathlib import Path
import subprocess
import sys

ROOT=Path(__file__).resolve().parents[1]
TABLES=('quadrants','translated_rows','rankings','spans103','boundaries','gap_orders',
        'shifted_gap','span_two','spacings','weights','timing','pools')

def digest(path):
    h=hashlib.sha256()
    with path.open('rb') as f:
        for block in iter(lambda:f.read(1<<20),b''):
            h.update(block)
    return h.digest()

def rebuild(dest):
    if not __debug__:
        raise RuntimeError('Enable Python assertions for certificate generation.')
    dest=dest.resolve()
    if dest==ROOT/'data' or (dest.exists() and any(dest.iterdir())):
        raise ValueError('Use a fresh or empty directory for regenerated tables.')
    dest.mkdir(parents=True,exist_ok=True)
    for script in ('certificates','rankings','shifted_gap','span_two','spacings','counts'):
        subprocess.run([sys.executable,str(ROOT/'src'/(script+'.py')),str(dest)],check=True)
    for name in TABLES:
        filename=name+'.tsv'
        if digest(dest/filename)!=digest(ROOT/'data'/filename):
            raise ValueError('Mismatch: '+filename)
    print(f'All {len(TABLES)} regenerated tables match by SHA-256.')

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('output',type=Path)
    rebuild(p.parse_args().output)

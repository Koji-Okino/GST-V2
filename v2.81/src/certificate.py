"""Shared proof bounds and writer for tabular data."""
import csv
from pathlib import Path

from runner import ROOT

CORNERS = ((0,430), (860,-70))
LARGE = 1718
THRESHOLD = 555

def save(dest,name,header,rows):
    import hashlib
    dest.mkdir(parents=True,exist_ok=True)
    path=dest/name
    baseline=ROOT/'data'/name
    if path.resolve()==baseline.resolve():
        raise ValueError('Choose a separate rebuild directory')
    with path.open('w',encoding='ascii',newline='') as f:
        writer=csv.writer(f,delimiter='\t',lineterminator='\n')
        writer.writerow(header.split())
        n=0
        for row in rows:
            writer.writerow(row)
            n+=1
    if baseline.exists():
        def digest(p):
            h=hashlib.sha256()
            with p.open('rb') as f:
                for chunk in iter(lambda:f.read(1024*1024),b''):
                    h.update(chunk)
            return h.digest()
        assert digest(path)==digest(baseline),name
    print(name,n,flush=True)


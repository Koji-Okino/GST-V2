"""Check the sparse coefficient table without any symbolic algebra dependency."""
from pathlib import Path
import csv, json, hashlib
from itertools import groupby

def check():
    root=Path(__file__).resolve().parent/'data'
    summaries=json.loads((root/'cone114.json').read_bytes())
    total=0
    with (root/'coeff114.tsv').open(encoding='ascii',newline='') as f:
        rows=csv.reader(f,delimiter='\t')
        assert next(rows)==['test','x','z','t','coefficient']
        for (key,block),ref in zip(groupby(rows,key=lambda a:a[0]),summaries,strict=True):
            assert key==ref['test']
            terms=[(tuple(map(int,row[1:4])),int(row[4])) for row in block]
            assert all(min(e)>=0 and v>0 for e,v in terms)
            assert terms[0]==((0,0,0),ref['constant'])
            assert all(a[0]<b[0] for a,b in zip(terms,terms[1:]))
            assert len(terms)==ref['terms'] and max(sum(e) for e,v in terms)==ref['degree']
            raw=''.join('%d,%d,%d:%d\n'%(*e,v) for e,v in terms).encode('ascii')
            assert hashlib.sha256(raw).hexdigest()==ref['sha256']
            total+=len(terms)
    assert len(summaries)==292 and total==51166
    print('PASS 292 coefficient lists, 51166 positive nonzero coefficients, all digests')
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    check()

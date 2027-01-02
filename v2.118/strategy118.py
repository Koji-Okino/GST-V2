"""Read the interval-only proof graphs with a bounded four-chunk cache."""
from pathlib import Path
from functools import lru_cache
import gzip,json,struct
ROOT=Path(__file__).resolve().parent
DATA=ROOT/'data'
RECORD=struct.Struct('<HH7i')
CHUNK=1000000
@lru_cache(1)
def table():return json.loads((DATA/'strategies118.json').read_bytes())
@lru_cache(4)
def chunk(e,p):
    buf=gzip.decompress((DATA/f'strategyI{e}_{p}.bin.gz').read_bytes())
    assert len(buf)%32==0 and len(buf)<=32*CHUNK
    return buf
def row(e,i):
    assert 0<=i<table()[e]['nodes']
    q,n,*children=RECORD.unpack_from(chunk(e,i//CHUNK),32*(i%CHUNK))
    assert 2<=n<=7 and all(v==0 for v in children[n:])
    return q,children[:n]

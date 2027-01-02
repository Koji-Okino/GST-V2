"""Check every integer coefficient and store one reproducible digest per row.

Encoding: nonnegative integers use minimal unsigned big-endian bytes preceded
by a four-byte big-endian length. Zero has length zero.
"""
import argparse
import csv
import hashlib
from pathlib import Path
from certificate import CORNERS, LARGE, THRESHOLD
from runner import DEGREE, quadrant, rows, shift

def summary(values):
    digest = hashlib.sha256()
    positive = zero = 0
    for value in values:
        assert value >= 0
        positive += value > 0
        zero += value == 0
        raw = value.to_bytes((value.bit_length()+7)//8, 'big')
        digest.update(len(raw).to_bytes(4,'big'))
        digest.update(raw)
    return (positive, zero, digest.hexdigest())

def cover(dest):
    with (dest/'quadrants.tsv').open('w',newline='',encoding='ascii') as f:
        table=csv.writer(f,delimiter='\t',lineterminator='\n')
        table.writerow('a h sign t positive zero sha256'.split())
        for a,h in CORNERS:
            for side,sign in enumerate('+-'):
                cols=quadrant(a,h,side)
                if a==0:
                    first=33+side
                    assert all(v==0 for col in cols for v in col[:first])
                    assert cols[0][first]>0
                for t,col in enumerate(cols):
                    assert all(v==0 for v in col[DEGREE-t+1:])
                    table.writerow((a,h,sign,t,*summary(col)))
                print('quadrant',a,h,sign,'checked',flush=True)
    rows.cache_clear()

def bounded(dest):
    with (dest/'translated_rows.tsv').open('w',newline='',encoding='ascii') as f:
        table=csv.writer(f,delimiter='\t',lineterminator='\n')
        table.writerow('s base sign constant_sign positive zero sha256'.split())
        for s in range(4,LARGE):
            base=max(THRESHOLD,(s+34)//2)
            for side,sign in enumerate('+-'):
                row=shift(s,base,side)
                assert (row[0]==0)==(side==1 and s==2*base-33)
                assert row[0]>0 or row[1]>0
                table.writerow((s,base,sign,int(row[0]>0),*summary(row)))
            rows.cache_clear()
            if s%200==0: print('small spans through s =',s,flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('output',type=Path)
    p.add_argument('--part',choices=('quadrants','bounded','both'),default='both')
    a=p.parse_args();a.output.mkdir(parents=True,exist_ok=True)
    if a.part in ('quadrants','both'): cover(a.output)
    if a.part in ('bounded','both'): bounded(a.output)

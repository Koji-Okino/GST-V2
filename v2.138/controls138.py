"""Rejection tests on copies in memory. No edits to archived evidence."""
from evidence138 import *
from query138 import profile,distance,ORDERS
from weights211 import query
from tempfile import TemporaryDirectory
from pathlib import Path
def reject(fn,*args):
    try:fn(*args)
    except (AssertionError,ValueError):return
    raise RuntimeError('Corrupt control accepted')
def main():
    cap()
    for f in ('solve138.py','ray88.mjs'):
        x=load('checks/'+f.split('.')[0]+'.json');x['argv'][0]='unexpected';reject(receipt,f,x)
    y=load('data/ray88.json');y['quadrants'][0]['signs'][0]['neg']=1;reject(ray,y)
    a=load('data/expanded211.json');b=load('data/decoded211.json')
    b['parts'][-1][-1]='0'*64;reject(stream,a,b)
    z=[dict(ABCD=4,ADCB=1,CABD=2,CADB=4,CBAD=2).get(o,0) for o in ORDERS]
    assert [distance(z,h) for h in (12,13,14,15)]==[None,19,15,15]
    assert profile([True]+[0]*23) is None and profile([-1]+[0]*23) is None
    assert profile([0]*23) is None and profile([0]*23+[7]) is None
    assert profile([dict(ABCD=1,BCAD=1,CADB=2).get(o,0) for o in ORDERS])=='isolated'
    with TemporaryDirectory() as tmp:
        p=Path(tmp)/'bad.tsv'
        for row in ('0\t0','0\t1','210\t0','211\t3'):
            p.write_text('tail\thead\n'+row+'\n',encoding='ascii');reject(query,p,0)
    print('PASS altered receipts, rank signs, stream part, invalid inputs, ceilings and isolation')
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    main()

"""In-memory rejection controls. Do not change any package member."""
from evidence137 import *
def reject(fn,*args):
    try:fn(*args)
    except AssertionError:return
    raise AssertionError('Unexpected acceptance '+fn.__name__)
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    cap()
    en=txt('PROOF_en.md');ja=txt('PROOF_ja.md')
    printed(en,ja)
    reject(printed,en.replace('-ACBD,','-ADCB,'),ja)
    reject(printed,en,ja.replace('-ACBD,','-ADCB,'))
    reject(printed,en.replace('190m^2','191m^2'),ja)
    reject(printed,en,ja.replace('190m^2','191m^2'))
    a=load('data/expanded209.json');b=load('data/decoded209.json')
    streams(a,b);b['parts'][-1][-1]='0'*64;reject(streams,a,b)
    d=load('data/ray87.json');ray(d);d['quadrants'][1]['signs'][1]['neg']=1;reject(ray,d)
    r=load('checks/serial137.json');record(r,'serial137')
    for k in list(r['inputs']):
        h=r['inputs'][k];r['inputs'][k]='0'*64;reject(record,r,'serial137');r['inputs'][k]=h
    print('PASS rejection of two changed moves, two changed coefficients, a part digest, a negative sign and',len(r['inputs']),'changed source digests')
    stages='check_serial137 counts137 decode209 rank87 restart137 rotation137 serial137 weights209'.split()
    for stage in stages:
        r=load('checks/'+stage+'.json')
        record(r,stage)
        for name in ('/'+'test/bin/python','X'+':'+chr(92)+'test'+chr(92)+'python.exe'):
            r['argv'][0]=name
            reject(record,r,stage)
    print('PASS rejection of absolute interpreter names in all eight Python receipts (16 controls)')

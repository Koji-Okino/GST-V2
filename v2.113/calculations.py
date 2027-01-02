"""Regenerate the numerical results with standard Python and Node."""
from phase import ROOT,DATA,limit_pc
from hashlib import sha256
import json,subprocess,sys,time
def main():
    if not __debug__:raise RuntimeError('Enable assertions')
    assert sys.argv[1:] in ([],['--quick'])
    limit_pc();start=time.perf_counter()
    import platform
    print('GST v2.113 numerical replay',platform.system(),platform.machine(),platform.python_version(),flush=True)
    def load(k):return json.loads((DATA/(k+'.json')).read_bytes())
    ray=load('ray63')
    assert [ray[k] for k in ('q','base','adjacentPairs','degreeBound')]==[62,1138,62,136]
    assert [p['pos'] for p in ray['quadrants']]==[[0,600],[1200,-136]]
    assert [(o['pos'],o['zero'],o['neg']) for p in ray['quadrants'] for o in p['signs']]==[(61773,24547,0),(61422,24898,0),(82713,3607,0),(82650,3670,0)]
    assert [o['edgeMin'] for o in ray['quadrants'][0]['signs']]==[62,63]
    assert [ray['small'][k] for k in ('signRows','translated','endpointZero','minLinearOK','neg','fail')]==[4788,1070,92,92,0,[]]
    assert [(r['arms'],r['strict_prefix']) for r in load('rank63')]==[(2267+2*i,62+int(i>=4)) for i in range(7)]
    assert load('expanded161')==load('decoded161')==dict(lines_excluding_header=82940760,size_bytes=21758131922,sha256='ec02c9b5555b5f80de8348ebc490574c7773703e1288cf73ae7174bea2e889c4')
    def run(f):
        cmd=['node'] if f.endswith('.mjs') else [sys.executable,'-B']
        result=subprocess.run(cmd+[f],cwd=ROOT,check=True,stdout=subprocess.PIPE if f=='ray63.mjs' else None)
        if f=='ray63.mjs':
            assert json.loads(result.stdout)==ray
            print(result.stdout.decode('ascii'),flush=True)
            print('62 adjacent pairs, 345280 mixed differences and 4788 signed rows regenerated.',flush=True)
        print('PASS',f,flush=True)
    for f in ['audit113.py','inverse113.py','sharp112.py','collision113.py','rank63.py','weights.py']:run(f)
    if not sys.argv[1:]:
        for f in ['ray63.mjs','pool161.mjs','expanded161.mjs','decode161.py']:run(f)
    assert load('spans63')['total']==15883
    print('PASS',sys.argv[1:] or ['full'],round(time.perf_counter()-start,3),'s')
if __name__=='__main__':main()

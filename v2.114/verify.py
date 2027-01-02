"""Regenerate author-side GST v2.114 checks, one job at a time."""
from phase import ROOT,DATA,limit_pc
from hashlib import sha256
import json,subprocess,sys,time,os
def main():
    if not __debug__:raise RuntimeError('Enable assertions')
    assert sys.argv[1:] in ([],['--quick'])
    limit_pc();start=time.perf_counter()
    seen=set()
    for line in (ROOT/'SHA256SUMS.txt').read_text('ascii').splitlines():
        digest,f=line.split('  ',1)
        assert f not in seen and (ROOT/f).resolve().is_relative_to(ROOT)
        assert sha256((ROOT/f).read_bytes()).hexdigest()==digest,f
        seen.add(f)
    assert {'verify.py','cone114.py','class114.py','data/ray64.json','PROOF_ja.md'}<=seen
    print('PASS manifest',len(seen),flush=True)
    def load(k):return json.loads((DATA/(k+'.json')).read_bytes())
    ray=load('ray64')
    assert [ray[k] for k in ('q','base','adjacentPairs','degreeBound')]==[63,1157,63,138]
    assert [p['pos'] for p in ray['quadrants']]==[[0,600],[1200,-138]]
    assert [(o['pos'],o['zero'],o['neg']) for p in ray['quadrants'] for o in p['signs']]==[(63543,25288,0),(63187,25644,0),(85137,3694,0),(85073,3758,0)]
    assert [o['edgeMin'] for o in ray['quadrants'][0]['signs']]==[63,64]
    assert [ray['small'][k] for k in ('signRows','translated','endpointZero','minLinearOK','neg','fail')]==[4788,1088,74,74,0,[]]
    assert load('expanded163')==load('decoded163')==dict(lines_excluding_header=87153003,size_bytes=23232195510,sha256='8e2b2878a3d954a47ffc806633245e05e2166fe68c1cee4255ae1fbda8dcc216')
    assert load('class114')['counts']==dict(tail=70,tail_I=23,tail_w=32,all_I=4,all_w=4)
    assert [z['s'] for z in load('class114')['rows'] if z['all_intervals_equal']]==[485,493,517,575]
    assert load('audit114')['census'][-1]['certified_unique']==8935640
    assert len(load('cone114'))==292 and sum(u['terms'] for u in load('cone114'))==51166
    assert sum(r['histories'] for r in load('families114'))==30212
    assert load('families114')[-1]['histories']==26590 and load('spans64')['total']==16149
    def run(f):
        cmd=['node'] if f.endswith('.mjs') else [sys.executable,'-B']
        t=time.perf_counter()
        extra=['--old',os.environ['GST_OLD_DATA']] if f=='pool163.mjs' and os.environ.get('GST_OLD_DATA') else []
        result=subprocess.run(cmd+[f]+extra,cwd=ROOT,check=True,stdout=subprocess.PIPE if f=='ray64.mjs' else None)
        if f=='ray64.mjs':assert json.loads(result.stdout)==ray
        print('PASS',f,round(time.perf_counter()-t,3),'s',flush=True)
    for f in ['audit114.py','cone114.py','coeff114.py','collision113.py','class114.py','rank64.py','weights.py']:run(f)
    if not sys.argv[1:]:
        for f in ['family114.py','ray64.mjs','pool163.mjs','expanded163.mjs','decode163.py']:run(f)
    print('PASS',sys.argv[1:] or ['full'],round(time.perf_counter()-start,3),'s')
if __name__=='__main__':main()

"""GST v2.117. Standard library verification, with optional full Node.js replay."""
from phase import ROOT,DATA,limit_pc
import sys,time,json,os,subprocess
from hashlib import sha256
def main():
    if not __debug__:raise RuntimeError('enable assertions')
    limit_pc()
    assert sys.argv[1:] in ([],['--quick'])
    quick=bool(sys.argv[1:]);start=time.perf_counter();seen=set()
    for line in (ROOT/'SHA256SUMS.txt').read_text('ascii').splitlines():
        h,f=line.split('  ',1)
        assert f not in seen and (ROOT/f).resolve().is_relative_to(ROOT)
        assert sha256((ROOT/f).read_bytes()).hexdigest()==h,f
        seen.add(f)
    assert {'PROOF_ja.md','data/lower117.json','data/plans117.json','data/ray67.json','uniform117.py','plans117.py','verify.py'}<=seen
    print('Manifest',len(seen),'OK',flush=True)
    def read(t):return json.loads((DATA/(t+'.json')).read_bytes())
    ray=read('ray67')
    assert [ray[k] for k in ('q','base','adjacentPairs','degreeBound')]==[66,1211,66,144]
    assert [v['pos'] for v in ray['quadrants']]==[[0,600],[1200,-144]]
    assert [(s['pos'],s['zero'],s['neg']) for u in ray['quadrants'] for s in u['signs']]==[(69003,27577,0),(68632,27948,0),(92619,3961,0),(92552,4028,0)]
    assert [v['edgeMin'] for v in ray['quadrants'][0]['signs']]==[66,67]
    assert [ray['small'][k] for k in ('signRows','translated','endpointZero','minLinearOK','neg','fail')]==[4788,1139,21,21,0,[]]
    stream=read('expanded169')
    assert stream==read('decoded169')
    assert stream['lines_excluding_header']==100756110 and stream['size_bytes']==28099822246
    assert stream['sha256']=='ac3865c3f534c39bb0afb1de4f1b69bf4d0392795af263296c93cdf4df9ae541'
    assert len(stream['parts'])==13 and sum(p[2] for p in stream['parts'])==stream['size_bytes']
    assert all((a,b)==(13*i,13*i+12) and z<=2203776273 and len(h)==64 for i,(a,b,z,h) in enumerate(stream['parts']))
    def run(name,*args):
        init=time.perf_counter()
        cmd=['node'] if name.endswith('.mjs') else [sys.executable,'-B']
        p=subprocess.run(cmd+[name,*args],cwd=ROOT,check=True,stdout=subprocess.PIPE if name=='ray67.mjs' else None)
        if name=='ray67.mjs':assert json.loads(p.stdout)==ray
        print('PASS',name,round(time.perf_counter()-init,3),'s',flush=True)
    if not quick:
        for f in ['full115','probes115','cross115','design115']:run(f+'.py')
    run('lower117.py');run('plans117.py');run('uniform117.py')
    run('query117.py','--test')
    run('rank67.py');run('weights.py')
    if not quick:
        run('ray67.mjs')
        run('pool169.mjs',*(['--old',os.environ['GST_OLD_DATA']] if os.environ.get('GST_OLD_DATA') else []))
        run('expanded169.mjs');run('decode169.py')
    print('PASS','quick' if quick else 'full',round(time.perf_counter()-start,3),'s')
if __name__=='__main__':main()

"""GST v2.116. Standard library verification, with optional full Node.js replay."""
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
    assert {'PROOF_ja.md','data/lower116.json','data/fixed116.json','data/trees116.json','data/ray66.json','verify.py'}<=seen
    print('Manifest',len(seen),'OK',flush=True)
    def read(t):return json.loads((DATA/(t+'.json')).read_bytes())
    ray=read('ray66')
    assert [ray[k] for k in ('q','base','adjacentPairs','degreeBound')]==[65,1193,65,142]
    assert [v['pos'] for v in ray['quadrants']]==[[0,600],[1200,-142]]
    assert [(s['pos'],s['zero'],s['neg']) for u in ray['quadrants'] for s in u['signs']]==[(67158,26803,0),(66792,27169,0),(90090,3871,0),(90024,3937,0)]
    assert [v['edgeMin'] for v in ray['quadrants'][0]['signs']]==[65,66]
    assert [ray['small'][k] for k in ('signRows','translated','endpointZero','minLinearOK','neg','fail')]==[4788,1122,39,39,0,[]]
    assert read('expanded167')==read('decoded167')==dict(lines_excluding_header=96056730,size_bytes=26398803609,sha256='289dfdd0e111c1f89964950732ccfb25d2d256ff26d8d8e0510311e9eba899eb')
    def run(name,*args):
        init=time.perf_counter()
        cmd=['node'] if name.endswith('.mjs') else [sys.executable,'-B']
        p=subprocess.run(cmd+[name,*args],cwd=ROOT,check=True,stdout=subprocess.PIPE if name=='ray66.mjs' else None)
        if name=='ray66.mjs':assert json.loads(p.stdout)==ray
        print('PASS',name,round(time.perf_counter()-init,3),'s',flush=True)
    if not quick:
        for f in ['full115','probes115','cross115','design115']:run(f+'.py')
    run('fixed116.py');run('lower116.py');run('query116.py','--test')
    if not quick:run('robust116.py')
    run('rank66.py');run('weights.py')
    if not quick:
        run('ray66.mjs')
        run('pool167.mjs',*(['--old',os.environ['GST_OLD_DATA']] if os.environ.get('GST_OLD_DATA') else []))
        run('expanded167.mjs');run('decode167.py')
    print('PASS','quick' if quick else 'full',round(time.perf_counter()-start,3),'s')
if __name__=='__main__':main()

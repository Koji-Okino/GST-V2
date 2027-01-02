"""Sequential author-side replay for the GST v2.115 distribution."""
from phase import ROOT,DATA,limit_pc
import os,sys,time,subprocess,json,shutil,tempfile
from hashlib import sha256

def main():
    if not __debug__:raise RuntimeError('Enable assertions')
    limit_pc()
    assert sys.argv[1:] in ([],['--quick'])
    start=time.perf_counter()
    seen=set()
    for line in (ROOT/'SHA256SUMS.txt').read_text('ascii').splitlines():
        h,f=line.split('  ',1)
        assert f not in seen and (ROOT/f).resolve().is_relative_to(ROOT)
        assert sha256((ROOT/f).read_bytes()).hexdigest()==h,f
        seen.add(f)
    assert {'verify.py','PROOF_ja.md','data/design115.json','data/census115.tsv','data/ray65.json'}<=seen
    print('Manifest',len(seen),'OK',flush=True)
    def read(name):return json.loads((DATA/(name+'.json')).read_bytes())
    ray=read('ray65')
    assert [ray[k] for k in ('q','base','adjacentPairs','degreeBound')]==[64,1175,64,140]
    assert [v['pos'] for v in ray['quadrants']]==[[0,600],[1200,-140]]
    assert [(s['pos'],s['zero'],s['neg']) for u in ray['quadrants'] for s in u['signs']]==[(65338,26040,0),(64977,26401,0),(87596,3782,0),(87531,3847,0)]
    assert [v['edgeMin'] for v in ray['quadrants'][0]['signs']]==[64,65]
    assert [ray['small'][k] for k in ('signRows','translated','endpointZero','minLinearOK','neg','fail')]==[4788,1105,56,56,0,[]]
    assert read('expanded165')==read('decoded165')==dict(lines_excluding_header=91523685,size_bytes=24777351651,sha256='d96fa3d16422e0715367e76b4fe2d4571486ad6cad510cc66fad618763519b68')
    def run(name,*args):
        init=time.perf_counter()
        cmd=['node'] if name.endswith('.mjs') else [sys.executable,'-B']
        p=subprocess.run(cmd+[name,*args],cwd=ROOT,check=True,stdout=subprocess.PIPE if name=='ray65.mjs' else None)
        if name=='ray65.mjs':assert json.loads(p.stdout)==ray
        print('PASS',name,round(time.perf_counter()-init,3),'s',flush=True)
    run('audit115.py');run('full115.py')
    if not sys.argv[1:]:
        run('probes115.py')
        run('cross115.py')
        if os.environ.get('GST_CPP')=='1':
            with tempfile.TemporaryDirectory() as tmp:
                exe=os.path.join(tmp,'census115.exe' if os.name=='nt' else 'census115')
                subprocess.run(['g++','-O3','-std=c++17',str(ROOT/'census115.cpp'),'-o',exe],check=True)
                raw=subprocess.check_output([exe])
                if os.name=='nt':raw=raw.replace(b'\r\n',b'\n')
                assert raw==(DATA/'census115.tsv').read_bytes()
                print('PASS C++ census 64361 output rows (LF)',flush=True)
    run('design115.py');run('query115.py','--test')
    run('rank65.py');run('weights.py')
    if not sys.argv[1:]:
        run('ray65.mjs')
        run('pool165.mjs',*(['--old',os.environ['GST_OLD_DATA']] if os.environ.get('GST_OLD_DATA') else []))
        run('expanded165.mjs');run('decode165.py')
    print('PASS',sys.argv[1:] or ['full'],round(time.perf_counter()-start,3),'s')
if __name__=='__main__':main()

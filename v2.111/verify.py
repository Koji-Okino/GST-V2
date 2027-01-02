"""Replay GST v2.111. See README.md for the three check modes."""
import shutil,hashlib,sys,subprocess,json,time
from phase import DATA,ROOT,MIN,limit_pc,five,history,thresholds
def check():
    if not __debug__:raise RuntimeError('Enable assertions')
    if sys.argv[1:] not in ([],['--quick'],['--documents-only']):raise SystemExit('Use --quick, --documents-only or no arguments')
    limit_pc()
    t=time.perf_counter()
    seen=set()
    for ln in (ROOT/'SHA256SUMS.txt').read_text(encoding='ascii').splitlines():
        digest,f=ln.split('  ',1)
        assert (ROOT/f).resolve().is_relative_to(ROOT) and f not in seen and hashlib.sha256((ROOT/f).read_bytes()).hexdigest()==digest,f
        seen.add(f)
    assert len(seen)==49 and {'GST_v2.111_EN.pdf','data/census111.tsv','documents.py','verify.py','audit111.py'}<=seen
    print('Manifest verified',len(seen),flush=True)
    def data(f):return json.loads((DATA/f).read_bytes())
    def run(f,capture=False):
        start=time.perf_counter()
        cmd=['node'] if f.endswith('mjs') else [sys.executable,'-B']
        result=subprocess.run(cmd+[f],cwd=ROOT,check=True,stdout=subprocess.PIPE if capture else None)
        print('PASS',f,round(time.perf_counter()-start,3),'s',flush=True)
        return result.stdout
    only=sys.argv[1:]==['--documents-only']
    text=only or (shutil.which('pdftotext') and shutil.which('pdfinfo'))
    subprocess.run([sys.executable,'-B','documents.py']+(['--pdf-text'] if text else []),cwd=ROOT,check=True)
    if only:return
    assert five(*history([5,200000,2]))==[(1,1,0,[2]),(2,3,1,[2]),(4,187499,1,[2,3]),(187500,333331,1,[3]),(333332,None,0,[3])]
    assert thresholds(*history([5,200000,1]))==(3,93748,93749)
    for f in ('census111.py','test111.py','rank61.py','weights.py'):run(f)
    c=data('census111.json')['2000']
    assert [c[k] for k in ('blocks','hits','pairs','empty','eligible','b2','I_2_2','I_2_3','b_ge_2_missing_2')]==[3900,558,102209,5,3882,640,442,198,0]
    assert [r['strict_prefix'] for r in data('rank61.json')]==[60]*4+[61]*2
    ray=data('ray61.json')
    assert [ray[k] for k in ('q','base','degreeBound','adjacentPairs')]==[60,1102,132,60]
    assert len(ray['quadrants'])==2 and all(len(y['signs'])==2 for y in ray['quadrants'])
    assert all(x['neg']==0 and x['pos']+x['zero']==81406 for y in ray['quadrants'] for x in y['signs'])
    assert [x['edgeMin'] for x in ray['quadrants'][0]['signs']]==[60,61]
    assert [ray['small'][k] for k in ('signRows','translated','endpointZero','minLinearOK','neg','fail')]==[4788,1035,127,127,0,[]]
    stream=data('expanded157.json')
    assert stream==data('decoded157.json') and stream['lines_excluding_header']==74976135 and stream['size_bytes']==19046219286
    proof=(ROOT/'PROOF_ja.md').read_text(encoding='utf-8')
    for w in [stream['sha256'],'K(61)=2203','325,624','74,976,135','19,046,219,286','102,209','660,010','174,160',*data('pool157.json')['summary']['ratio']]:
        assert w in proof,w
    if sys.argv[1:]:
        print('PASS quick. Certificate and stream summaries checked without regenerating the ray or streams.',flush=True)
    else:
        run('audit111.py')
        assert json.loads(run('ray61.mjs',True))==ray
        for f in ('pool157.mjs','expanded157.mjs','decode157.py'):run(f)
        print('PASS full.',flush=True)
    print('Total elapsed seconds',round(time.perf_counter()-t,3))
if __name__=='__main__':check()

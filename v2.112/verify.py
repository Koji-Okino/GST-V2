"""Replay GST v2.112 release. Full by default, use --quick for smaller checks."""
from count_code import *
import subprocess,hashlib,time,csv
def check():
    if not __debug__:raise RuntimeError('Enable assertions')
    if sys.argv[1:] not in ([],['--quick'],['--documents-only']):raise SystemExit('Use --quick, --documents-only or no arguments')
    limit_pc()
    t=time.perf_counter();seen=set()
    for ln in (ROOT/'SHA256SUMS.txt').read_text(encoding='ascii').splitlines():
        digest,f=ln.split('  ',1)
        assert (ROOT/f).resolve().is_relative_to(ROOT) and f not in seen
        assert hashlib.sha256((ROOT/f).read_bytes()).hexdigest()==digest,f
        seen.add(f)
    assert len(seen)==58
    print('PASS manifest',len(seen),flush=True)
    def data(f):return json.loads((DATA/f).read_bytes())
    def keys(obj,words):return [obj[k] for k in words.split()]
    with (DATA/'census112.tsv').open(encoding='ascii') as inp:
        assert sum(1 for _ in inp)==7739
    z=data('census112.json')['4000']
    assert keys(z,'blocks hits choices zero one several eligible b1 plus_0 plus_1 plus_2 explicit_bound')==[7738,1153,176654,5,4027,3706,7720,3306,263,2622,421,3306]
    assert keys(data('tests112.json'),'prefixes bounds one_test words gst_checked mismatches')==[6220,74640,49760,14641,3306,0]
    assert keys(data('audit112.json'),'actual hits unit_blocks boundary_trials mismatches')==[7738,1153,3306,13224,0]
    assert [r['strict_prefix'] for r in data('rank62.json')]==[61]*4+[62]*2
    ray=data('ray62.json')
    assert keys(ray,'q base degreeBound adjacentPairs')==[61,1120,134,61]
    assert len(ray['quadrants'])==2 and all(len(y['signs'])==2 for y in ray['quadrants'])
    assert all(x['neg']==0 and x['pos']+x['zero']==83845 for y in ray['quadrants'] for x in y['signs'])
    assert [x['edgeMin'] for x in ray['quadrants'][0]['signs']]==[61,62]
    assert keys(ray['small'],'signRows translated endpointZero minLinearOK neg fail')==[4788,1052,110,110,0,[]]
    stream=data('expanded159.json')
    assert stream==data('decoded159.json') and stream['lines_excluding_header']==78883080 and stream['size_bytes']==20354991930
    proof=(ROOT/'PROOF_ja.md').read_text(encoding='utf-8')
    for w in [stream['sha256'],'K(62)=2239','335,380','78,883,080','20,354,991,930','176,654','14,641','74,640',*data('pool159.json')['summary']['ratio']]:
        assert w in proof,w
    import documents,calculations,shutil
    only=sys.argv[1:]==['--documents-only']
    documents.main(only or bool(shutil.which('pdfinfo') and shutil.which('pdftotext')))
    if not only:calculations.run_all(bool(sys.argv[1:]))
    print('PASS release',sys.argv[1:] or ['full'],round(time.perf_counter()-t,3),'seconds')
if __name__=='__main__':check()

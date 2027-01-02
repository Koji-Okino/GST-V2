"""Recompute GST v2.109 release outputs sequentially, with optional short checks."""
from digits import ROOT,limit_pc
import json,hashlib,sys,subprocess
def main():
    if not __debug__:raise RuntimeError('Enable assertions')
    if sys.argv[1:] not in ([],['--quick'],['--documents-only'],['--calculations-only']):raise SystemExit('See README.md for modes')
    limit_pc()
    if '--calculations-only' not in sys.argv:
        seen=set()
        for line in (ROOT/'SHA256SUMS.txt').read_text(encoding='ascii').splitlines():
            sha,n=line.split('  ',1)
            assert n not in seen and hashlib.sha256((ROOT/n).read_bytes()).hexdigest()==sha,n
            seen.add(n)
        print('Manifest:',len(seen),'verified',flush=True)
        actual={f.relative_to(ROOT).as_posix() for f in ROOT.rglob('*') if f.is_file() and '__pycache__' not in f.parts and f.name!='SHA256SUMS.txt'}
        assert seen<=actual
        from documents import check
        check()
        if '--documents-only' in sys.argv:return
    def run(f,capture=False):
        print('RUN',f,flush=True)
        cli=['node'] if f.endswith('mjs') else [sys.executable,'-B']
        return subprocess.run(cli+[f],check=True,cwd=ROOT,stdout=subprocess.PIPE if capture else None).stdout
    def data(n):return json.loads((ROOT/'data'/n).read_bytes())
    run('digits.py');run('test_digits.py');run('audit.py');run('rank59.py');run('weights.py')
    assert [z['strict_prefix'] for z in data('rank59.json')]==[58]*4+[59]*2
    ray=data('ray59.json')
    assert (ray['q'],ray['base'],ray['degreeBound'],ray['adjacentPairs'])==(58,1066,128,58)
    assert sum(z['pos']+z['zero'] for a in ray['quadrants'] for z in a['signs'])==306544
    assert all(z['neg']==0 for a in ray['quadrants'] for z in a['signs'])
    assert ray['small']['fail']==[] and ray['small']['signRows']==4788
    assert data('decoded153.json')==data('expanded153.json')
    if '--quick' in sys.argv:
        print('PASS quick. The ray and expanded streams were checked as summaries only.');return
    assert json.loads(run('ray59.mjs',True))==ray
    run('pool153.mjs');run('expanded153.mjs');run('decode153.py')
    print('PASS calculations.' if '--calculations-only' in sys.argv else 'PASS full.')
if __name__=='__main__':main()

"""Sequential GST v2.110 replay, standard libraries only."""
import hashlib,sys,subprocess,json
from digits import ROOT,limit_pc
def main():
    if not __debug__:raise RuntimeError('Enable assertions')
    if sys.argv[1:] not in ([],['--quick'],['--documents-only'],['--calculations-only']):raise SystemExit('See README.md for modes.')
    limit_pc()
    if '--calculations-only' not in sys.argv:
        seen=set()
        for line in (ROOT/'SHA256SUMS.txt').read_text(encoding='ascii').splitlines():
            digest,name=line.split('  ',1)
            assert name not in seen and hashlib.sha256((ROOT/name).read_bytes()).hexdigest()==digest,name
            seen.add(name)
        print('Manifest verified',len(seen),flush=True)
        from documents import check
        check()
        if '--documents-only' in sys.argv:return
    def data(name):return json.loads((ROOT/'data'/name).read_bytes())
    def run(name,capture=False):
        print('RUN',name,flush=True)
        cmd=['node'] if name.endswith('.mjs') else [sys.executable,'-B']
        return subprocess.run(cmd+[name],cwd=ROOT,check=True,stdout=subprocess.PIPE if capture else None).stdout
    for name in ['two_digits.py','check110.py','coding.py','rank60.py','weights.py']:run(name)
    assert data('census.json')[-1]['blocks']==1976 and data('census.json')[-1]['hits']==270
    assert data('coding.json')['actual_digits']==1976 and data('coding.json')['actual_hits']==270
    assert [r['strict_prefix'] for r in data('rank60.json')]==[59]*4+[60]*2
    ray=data('ray60.json')
    assert [ray[k] for k in ('q','base','degreeBound','adjacentPairs')]==[59,1084,130,59]
    assert all(x['neg']==0 and x['pos']+x['zero']==79003 for y in ray['quadrants'] for x in y['signs'])
    assert [x['edgeMin'] for x in ray['quadrants'][0]['signs']]==[59,60]
    small=ray['small']
    assert [small[k] for k in ('signRows','translated','endpointZero','minLinearOK','neg','fail')]==[4788,1018,145,145,0,[]]
    assert data('expanded155.json')==data('decoded155.json')
    if '--quick' in sys.argv:
        print('PASS quick. Certificate and stream summaries checked without regenerating the ray or streams.')
        return
    run('audit110.py')
    assert json.loads(run('ray60.mjs',True))==ray
    for name in ('pool155.mjs','expanded155.mjs','decode155.py'):run(name)
    print('PASS calculations.' if '--calculations-only' in sys.argv else 'PASS full.')
if __name__=='__main__':main()

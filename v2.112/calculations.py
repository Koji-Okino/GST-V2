"""Run all arithmetic components with assertions and no intermediate stream files."""
from phase import ROOT,DATA,limit_pc
import sys,subprocess,time,json
def run_all(quick=False):
    if not __debug__:raise RuntimeError('Enable assertions')
    limit_pc()
    start=time.perf_counter()
    def run(f,capture=False,extra=()):
        cmd=['node'] if f.endswith('.mjs') else [sys.executable,'-B']
        t=time.perf_counter()
        obj=subprocess.run(cmd+[f,*extra],cwd=ROOT,check=True,stdout=subprocess.PIPE if capture else None)
        if capture:assert json.loads(obj.stdout)==json.loads((DATA/'ray62.json').read_bytes())
        print('PASS',f,round(time.perf_counter()-t,3),'s',flush=True)
    for f in ('cutoff112.py','sharp112.py','test112.py','period112.py','rank62.py','weights.py'):run(f)
    run('count_code.py',extra=('--word','1','3','5','2','0','10','1000000'))
    if not quick:
        for f in ('census112.py','audit112.py','ray62.mjs','pool159.mjs','expanded159.mjs','decode159.py'):run(f,f=='ray62.mjs')
    print('PASS',('quick' if quick else 'full'),'arithmetic. Elapsed seconds',round(time.perf_counter()-start,3),flush=True)
if __name__=='__main__':run_all()

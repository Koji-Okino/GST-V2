"""Negative controls on copies of the new coverage certificate only."""
from pathlib import Path
from copy import deepcopy
import subprocess,sys,json,tempfile,time
from generate129 import cap
ROOT=Path(__file__).resolve().parent

def main():
    cap();base=json.loads((ROOT/'data/robust129.json').read_text());out=[]
    cases=[('guarantee',lambda d:d['guarantees'][2].__setitem__(0,d['guarantees'][2][0]+1)),
           ('newton',lambda d:d['triple_newton_coefficients'].__setitem__(1,d['triple_newton_coefficients'][1]+1)),
           ('finite_gap',lambda d:d['triple_finite_gaps'][0].__setitem__('gap',d['triple_finite_gaps'][0]['gap']+1)),
           ('union',lambda d:d['series'][25]['unions'].__setitem__('00,01,10',d['series'][25]['unions']['00,01,10']+1)),
           ('price',lambda d:d['price_counts'][1]['counts'].__setitem__(2,d['price_counts'][1]['counts'][2]+1)),
           ('worst',lambda d:d['worst_distances'].__setitem__(2,27))]
    with tempfile.TemporaryDirectory() as td:
        for name,mutate in [('unchanged',None)]+cases:
            d=deepcopy(base)
            if mutate:mutate(d)
            p=Path(td)/(name+'.json');p.write_text(json.dumps(d));t=time.monotonic()
            run=subprocess.run([sys.executable,'-B',str(ROOT/'check_robust129.py'),'--input',str(p)],capture_output=True,text=True)
            assert (run.returncode==0)==(mutate is None),(name,run.stdout,run.stderr)
            if mutate:assert 'AssertionError' in run.stderr,(name,run.stderr)
            out.append(dict(case=name,exit_code=run.returncode,seconds=round(time.monotonic()-t,3),detected=mutate is not None))
            print(name,run.returncode,flush=True)
    result=dict(scope='Six data mutations; not a completeness proof for the checker',results=out)
    (ROOT/'checks/mutation129.json').write_text(json.dumps(result,indent=2)+'\n')
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    main()

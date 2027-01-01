"""Limited single-field corruption checks against the separate certificate reader."""
import copy,json,tempfile
from pathlib import Path
from check_random130 import main
from generate130 import cap
ROOT=Path(__file__).resolve().parent

def run():
    cap();src=ROOT/'data/random130.json';base=json.loads(src.read_text());main(src,False)
    tests=[('mixture_probability',('first_probabilities',1,0)),('guarantee',('guarantees',2,0)),
        ('dual_weight',('dual',0,'first_probability',0)),('dual_score',('dual',1,'rows',0,'score',0)),
        ('dual_slack',('dual',2,'rows',1,'slack',0)),('pair_newton',('pair_newton','coefficients',1)),
        ('triple_newton',('triple_newton','coefficients',10)),('finite_gap',('pair_newton','finite',0,'gap')),
        ('union_count',('series',14,'unions','01,10')),('expected_ratio',('series',25,'expected_ratios',2,0)),
        ('nested_bound',('nested','lower',0)),('nested_mass',('nested','examples',0,'mass',0,0))]
    report=[]
    with tempfile.TemporaryDirectory() as tmp:
        path=Path(tmp)/'changed.json'
        for name,keys in tests:
            obj=copy.deepcopy(base);ref=obj
            for k in keys[:-1]:ref=ref[k]
            ref[keys[-1]]+=1;path.write_text(json.dumps(obj))
            try:main(path,False)
            except AssertionError:report.append(dict(test=name,detected=True))
            else:raise AssertionError('Mutation escaped: '+name)
    out=dict(control='PASS',mutations=report,scope='12 single-field changes; local enumeration skipped in repeated trials; not exhaustive fault coverage')
    print(json.dumps(out,indent=2));return out
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    obj=run();(ROOT/'checks/mutation130.json').write_text(json.dumps(obj,indent=2)+'\n')

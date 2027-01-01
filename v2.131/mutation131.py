"""Limited fault-injection checks for selected exact certificate fields."""
from pathlib import Path
from tempfile import TemporaryDirectory
from functools import lru_cache
from copy import deepcopy
import json
from generate131 import cap
import check_success131 as checker
ROOT=Path(__file__).resolve().parent

def main():
    cap();checker.counts=lru_cache(None)(checker.counts)
    source=json.loads((ROOT/'data/success131.json').read_text())
    changes=[('threshold',['thresholds',0,0]),('witness_ratio',['witnesses',0,'rows',0,'ratios',0,0]),
      ('witness_mask',['witnesses',1,'rows',0,'strict_success',0]),('upper_bound',['witnesses',2,'upper_bound',1]),
      ('fixed_single',['fixed_certificates','single_finite',0,0]),('newton',['fixed_certificates','triple_newton','coefficients',3]),
      ('union',['series',0,'unions','00']),('optimum',['series',12,'optima',1]),
      ('success',['series',25,'success_probabilities',4,2,0]),('law_mass',['nested_laws',4,0,'probability',0]),
      ('D_identity',['nested_uniqueness',1,'nonnegative_D',0]),('derived_minimum',['minimum_order_counts',3]),
      ('unique_matrix',['nested_uniqueness',0,'matrix',1,0]),('unique_mass',['nested_uniqueness',1,'masses',0,0])]
    results=[]
    with TemporaryDirectory() as tmp:
        path=Path(tmp)/'trial.json'
        for name,keys in changes:
            db=deepcopy(source);obj=db
            for key in keys[:-1]:obj=obj[key]
            obj[keys[-1]]+=1;path.write_text(json.dumps(db))
            try:checker.main(path,local=False)
            except AssertionError:results.append(dict(name=name,detected=True))
            else:raise AssertionError('Undetected corruption: '+name)
    report=dict(status='PASS',detected=len(results),trials=results,scope='selected one-field corruptions; not exhaustive')
    (ROOT/'checks/mutation131.json').write_text(json.dumps(report,indent=2)+'\n')
    print('PASS',len(results),'selected certificate corruptions detected')
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    main()

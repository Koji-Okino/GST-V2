"""Check that altered evidence and invalid pool inputs are rejected."""
from budget import ROOT,cap
from evidence136 import collect,validate
from weights207 import query
from check_manuscript136 import validate as validate_manuscript
from copy import deepcopy
from tempfile import TemporaryDirectory
from pathlib import Path
import json,sys

def main():
    cap();original=collect(ROOT);validate(original);rejected=[]
    changes=[('missing stream part',lambda x:x['expanded207']['parts'].pop()),
             ('wrong rank base',lambda x:x['ray86'].__setitem__('base',1555)),
             ('negative Newton coefficient',lambda x:x['ray86']['quadrants'][0]['signs'][0].__setitem__('neg',1)),
             ('missing affine edge total',lambda x:x['second136'].__setitem__('abstract_edges',471)),
             ('wrong type count',lambda x:x['structure136']['type_totals'].__setitem__(5,340)),
             ('decoder digest mismatch',lambda x:x['decoded207'].__setitem__('sha256','0'*64)),
             ('wrong rotation count',lambda x:x['rotation136'].__setitem__('start_arc_pairs',207*206*206))]
    for name,change in changes:
        e=deepcopy(original);change(e)
        try:validate(e)
        except AssertionError:rejected.append(name)
        else:raise AssertionError('Accepted altered evidence: '+name)
    en=(ROOT/'PROOF_en.md').read_text();ja=(ROOT/'PROOF_ja.md').read_text()
    raw=(ROOT/'data/serial_example136.csv').read_text();validate_manuscript(en,ja,raw)
    old_en='-ACDB, -CABD, -CBAD, -ABCD, -CADB, -CABD'
    old_ja='-ACDB,-CABD,-CBAD,-ABCD,-CADB,-CABD'
    altered=[('old English final removal',en.replace(old_en,old_en[:-4]+'CADB'),ja),
             ('old Japanese final removal',en,ja.replace(old_ja,old_ja[:-4]+'CADB')),
             ('wrong printed excess',en.replace('| 5, 4, 3, 2, 1, 0 |','| 5, 4, 3, 2, 1, 1 |'),ja)]
    for name,ee,jj in altered:
        assert (ee,jj)!=(en,ja)
        try:validate_manuscript(ee,jj,raw)
        except AssertionError:rejected.append(name)
        else:raise AssertionError('Accepted corrupted manuscript: '+name)
    with TemporaryDirectory() as tmp:
        p=Path(tmp)/'pool.tsv'
        for name,edge in [('loop',(1,1)),('rim arc',(206,0)),('negative endpoint',(-1,1)),('out-of-range endpoint',(0,207))]:
            p.write_text(f'tail\thead\n{edge[0]}\t{edge[1]}\n')
            try:query(p,0)
            except ValueError:rejected.append(name)
            else:raise AssertionError('Accepted invalid optional arc')
    print('PASS rejection controls',len(rejected),json.dumps(rejected))
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    main()

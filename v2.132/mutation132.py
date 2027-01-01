"""Negative controls for the separate checker, on private temporary copies."""
from check_targetblind132 import main,cap,ROOT
import json,sys,tempfile
from pathlib import Path
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    cap()
    source=ROOT/'data/targetblind132.json'
    assert main(source,False)['status']=='PASS'
    changes=['competitive_ratios.1.0','endpoint_targets.1.1.1','upper_certificates.1.rows.0.success.1',
             'upper_certificates.0.dual_weights.0.0','nested.rank','nested.matrix.3.1',
             'nested.affine_mass.4.1.0','nested.vertices.2.mass.1.0','nested.minimum_support',
             'nested.minimum_laws','fixed_certificates.triple.coefficients.10',
             'normalized_gap_newton_at_13.00,01.4','series.0.unions.00,01','series.999.success.3.7.0',
             'finite_scan.normalized_checks','finite_scan.minimum_ratios.0.0.1']
    results=[]
    with tempfile.TemporaryDirectory() as d:
        path=Path(d)/'altered.json'
        for key in changes:
            obj=json.loads(source.read_bytes());it=obj
            names=[int(x) if x.isdigit() and len(x)!=2 else x for x in key.split('.')]
            for j in names[:-1]:it=it[j]
            j=names[-1];j=int(j) if isinstance(it,list) else j
            it[j]+=1;path.write_text(json.dumps(obj),encoding='utf-8')
            try:main(path,False)
            except AssertionError:results.append(key)
            else:raise AssertionError('undetected '+key)
    result={'clean_control':'PASS','detected':len(results),'fields':results}
    data=(json.dumps(result,indent=2)+'\n').encode();p=ROOT/'checks/mutation132.json'
    if sys.argv[1:]==['--write']:p.write_bytes(data)
    else:assert p.read_bytes()==data
    print('PASS clean control and',len(results),'selected single-integer changes')

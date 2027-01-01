"""Negative controls for the release-evidence checker, using disposable copies."""
from budget import ROOT,cap
from pathlib import Path
from tempfile import TemporaryDirectory
import json,shutil,subprocess,sys

def main():
    cap();assert sys.argv[1:] in ([],['--write'])
    def mutate_json(root,name,fn):
        p=root/name;x=json.loads(p.read_bytes());fn(x);p.write_text(json.dumps(x)+'\n')
    def replace_text(root,name,old,new):
        p=root/name;s=p.read_text();assert old in s;p.write_text(s.replace(old,new))
    def shared_typo(root):
        for name in ('PROOF_en.md','PROOF_ja.md','CHECKS.txt'):
            replace_text(root,name,'8,531,075','8,530,075')
        replace_text(root,'checks/rotation135.log','8531075','8530075')
        mutate_json(root,'data/rotation135.json',lambda x:x.update(start_arc_pairs=8530075))
    cases=[
      ('English old rotation total','English rotation count equals derived product',lambda r:replace_text(r,'PROOF_en.md','8,531,075','8,530,075')),
      ('Japanese old rotation total','Japanese rotation count equals derived product',lambda r:replace_text(r,'PROOF_ja.md','8,531,075','8,530,075')),
      ('CHECKS old rotation total','CHECKS rotation count equals derived product',lambda r:replace_text(r,'CHECKS.txt','8,531,075','8,530,075')),
      ('log old rotation total','rotation log equals derived product',lambda r:replace_text(r,'checks/rotation135.log','8531075','8530075')),
      ('report old rotation total','rotation report equals derived product',lambda r:mutate_json(r,'data/rotation135.json',lambda x:x.update(start_arc_pairs=8530075))),
      ('shared old rotation total','rotation report equals derived product',shared_typo),
      ('wrong DOI','title and DOI metadata',lambda r:mutate_json(r,'metadata135.json',lambda x:x.update(doi='10.5281/zenodo.0'))),
      ('wrong rank base','global rank parameters',lambda r:mutate_json(r,'data/ray85.json',lambda x:x.update(base=1537))),
      ('negative Newton coefficient','599512 nonnegative Newton coefficients',lambda r:mutate_json(r,'data/ray85.json',lambda x:x['quadrants'][0]['signs'][0].update(neg=1))),
      ('wrong first-success rank','last failure and first success ranks',lambda r:mutate_json(r,'data/rank85.json',lambda x:x[3].update(candidate_rank=86))),
      ('changed decoded stream','whole labelled-stream agreement',lambda r:mutate_json(r,'data/decoded205.json',lambda x:x.update(sha256='0'*64))),
      ('missing matching part','23 contiguous stream parts',lambda r:[mutate_json(r,n,lambda x:x['parts'].pop()) for n in ('data/expanded205.json','data/decoded205.json')]),
      ('changed serial total','full24 serial graph results',lambda r:mutate_json(r,'data/serial_search135.json',lambda x:x.update(ordered_endpoint_pairs=15706))),
      ('changed inherited source','unchanged continuation/direct_rows.py',lambda r:(r/'continuation/direct_rows.py').write_text((r/'continuation/direct_rows.py').read_text()+'\n# control mutation\n')),
    ]
    reports=[]
    with TemporaryDirectory(prefix='gst135_controls_') as t:
        copy=Path(t)/'review';shutil.copytree(ROOT,copy,ignore=shutil.ignore_patterns('__pycache__'))
        files={p.relative_to(copy):p.read_bytes() for p in copy.rglob('*') if p.is_file()}
        def run():return subprocess.run([sys.executable,'-B','-X','utf8','document135.py'],cwd=copy,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
        base=run();assert base.returncode==0,base.stdout
        for label,expected,fn in cases:
            fn(copy);result=run()
            assert result.returncode!=0 and 'AssertionError: '+expected in result.stdout,(label,result.stdout)
            reports.append(dict(control=label,expected_rejection=expected,rejected=True))
            for name,b in files.items():
                p=copy/name
                if p.read_bytes()!=b:p.write_bytes(b)
            print('PASS rejected:',label,flush=True)
        assert run().returncode==0
    report=dict(positive_baselines=2,negative_controls=reports,
                scope='release-evidence validation only; not an additional mathematical proof')
    raw=(json.dumps(report,indent=2)+'\n').encode('ascii');p=ROOT/'data/controls135.json'
    if sys.argv[1:]:p.write_bytes(raw)
    else:assert p.read_bytes()==raw
    print('PASS',len(cases),'negative controls and two positive baselines')

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    main()

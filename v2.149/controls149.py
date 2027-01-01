"""Four altered-input controls in disposable copies; originals are never modified."""
from budget import ROOT,cap
from pathlib import Path
from tempfile import TemporaryDirectory
from hashlib import sha256
import json,shutil,subprocess,sys

def call(root,script,*args):
    p=subprocess.run([sys.executable,'-B','-X','utf8',script,*args],cwd=root,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
    out=p.stdout.replace(str(root).encode(),b'<CONTROL_ROOT>')
    return dict(exit_code=p.returncode,stdout_sha256=sha256(out).hexdigest()),out

def main():
    cap();assert sys.argv[1:] in ([],['--write'])
    cases=[]
    with TemporaryDirectory(prefix='gst149_controls_') as tmp:
        root=Path(tmp)
        for name in ['budget.py','coeff149.py','block149.py','product149.py','sharp149.py','verify149.py']:
            shutil.copyfile(ROOT/name,root/name)
        shutil.copytree(ROOT/'continuation',root/'continuation',ignore=shutil.ignore_patterns('__pycache__'))
        (root/'data').mkdir()
        for name,description in [('block149','block total increased by one'),('product149','product total increased by one'),('sharp149','inherited gcd changed from 20 to 25')]:
            path=root/'data'/f'{name}.json';original=(ROOT/'data'/f'{name}.json').read_bytes();path.write_bytes(original)
            baseline,_=call(root,name+'.py');assert baseline['exit_code']==0
            obj=json.loads(original)
            if name=='block149':obj['totals']['blocks']+=1
            elif name=='product149':obj['blocks']+=1
            else:obj['inherited_counterexample']['gcd']=25
            path.write_text(json.dumps(obj,indent=2)+'\n')
            altered,out=call(root,name+'.py');assert altered['exit_code']!=0 and b'AssertionError' in out
            cases.append(dict(name=name,change=description,baseline=baseline,altered=altered,detected=True))
            path.write_bytes(original)
        sample=root/'README.md';sample.write_text('Control fixture.\n')
        files=sorted(p for p in root.rglob('*') if p.is_file())
        (root/'SHA256SUMS.txt').write_text(''.join(sha256(p.read_bytes()).hexdigest()+'  '+p.relative_to(root).as_posix()+'\n' for p in files))
        baseline,_=call(root,'verify149.py','--manifest-only');assert baseline['exit_code']==0
        sample.write_text('Changed control fixture.\n')
        altered,out=call(root,'verify149.py','--manifest-only');assert altered['exit_code']!=0 and b'Manifest mismatch' in out
        cases.append(dict(name='manifest',change='one file changed after manifest creation',baseline=baseline,altered=altered,detected=True))
    obj=dict(scope='Detection of changed saved inputs, not coverage of every mathematical assertion',cases=cases)
    if sys.argv[1:]:(ROOT/'checks/controls149.json').write_text(json.dumps(obj,indent=2)+'\n')
    print('PASS four altered-input controls; every baseline passed and every altered input failed')

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    main()

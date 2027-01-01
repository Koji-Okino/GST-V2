"""Four saved-input corruption controls in disposable copies."""
from budget import ROOT,cap
from pathlib import Path
from tempfile import TemporaryDirectory
from hashlib import sha256
import shutil,subprocess,json,sys

def call(root,script,*args):
    p=subprocess.run([sys.executable,'-B','-X','utf8',script,*args],cwd=root,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
    text=p.stdout.replace(str(root).encode(),b'<CONTROL_ROOT>')
    return dict(exit_code=p.returncode,stdout_sha256=sha256(text).hexdigest()),text

def main():
    cap();cases=[]
    with TemporaryDirectory(prefix='gst150_controls_') as tmp:
        r=Path(tmp);(r/'data').mkdir()
        for n in ['budget.py','coeff149.py','coeff150.py','period150.py','lattice150.py','verify150.py','boundary150.py']:
            shutil.copyfile(ROOT/n,r/n)
        shutil.copytree(ROOT/'continuation',r/'continuation',ignore=shutil.ignore_patterns('__pycache__'))
        for n in ['period150.json','lattice150.json','rank100.json','spans100.json']:shutil.copyfile(ROOT/'data'/n,r/'data'/n)
        for name,file,key in [('period150','period150.json','periods'),('lattice150','lattice150.json','exponent_vectors'),('boundary150','rank100.json','candidate_rank')]:
            p=r/'data'/file;original=p.read_bytes()
            baseline,_=call(r,name+'.py');assert baseline['exit_code']==0
            obj=json.loads(original)
            if name=='period150':obj['counts'][key]+=1
            elif name=='lattice150':obj[key]+=1
            else:obj[0][key]+=1
            p.write_text(json.dumps(obj,indent=2)+'\n')
            altered,out=call(r,name+'.py');assert altered['exit_code']!=0 and b'AssertionError' in out
            cases.append(dict(name=name,change=key+' increased by one',baseline=baseline,altered=altered,detected=True))
            p.write_bytes(original)
        p=r/'README.md';p.write_text('Control fixture.\n')
        paths=sorted(x for x in r.rglob('*') if x.is_file())
        (r/'SHA256SUMS.txt').write_text(''.join(sha256(x.read_bytes()).hexdigest()+'  '+x.relative_to(r).as_posix()+'\n' for x in paths))
        baseline,_=call(r,'verify150.py','--manifest-only');assert baseline['exit_code']==0
        p.write_text('Changed fixture.\n');altered,out=call(r,'verify150.py','--manifest-only')
        assert altered['exit_code']!=0 and b'Manifest mismatch' in out
        cases.append(dict(name='manifest',change='file changed after manifest creation',baseline=baseline,altered=altered,detected=True))
    obj=dict(scope='Saved-data and manifest corruption detection; not mutation coverage of every mathematical assertion',cases=cases)
    if '--write' in sys.argv:(ROOT/'checks/controls150.json').write_text(json.dumps(obj,indent=2)+'\n')
    print('PASS four changed-input controls; all baselines pass and all altered inputs fail')
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    main()

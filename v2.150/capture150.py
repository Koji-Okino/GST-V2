"""Linux generation recorder; normal verification does not require this tool."""
from pathlib import Path
from hashlib import sha256
import subprocess,sys,time,json,resource,platform
from budget import ROOT,cap
cap()
for src in sys.argv[1:]:
    name=Path(src).stem
    node=src.endswith('.mjs')
    args=(['node','--max-old-space-size=4096'] if node else [sys.executable,'-B','-X','utf8'])+[src]+([] if name=='ray100' else ['--write'])
    shown=(['node','--max-old-space-size=4096'] if node else ['python','-B','-X','utf8'])+args[(2 if node else 4):]
    inputs={str(p.relative_to(ROOT)):sha256(p.read_bytes()).hexdigest() for p in [ROOT/src,ROOT/'budget.py',*sorted((ROOT/'continuation').glob('*.*'))]}
    if name in ('period150','lattice150'):
        inputs['coeff150.py']=sha256((ROOT/'coeff150.py').read_bytes()).hexdigest()
        inputs['coeff149.py']=sha256((ROOT/'coeff149.py').read_bytes()).hexdigest()
    extra={'weights235':['decode235.py','data/pool235.json','data/timing235_profiles.tsv'],
           'rotation150':['weights235.py','decode235.py','data/arcs.tsv'],
           'decode235':['data/pool235.json','data/timing235_profiles.tsv']}
    for path in extra.get(name,[]):inputs[path]=sha256((ROOT/path).read_bytes()).hexdigest()
    print('START',name,flush=True);start=time.monotonic()
    run=subprocess.run(args,cwd=ROOT,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
    (ROOT/'checks'/f'{name}.log').write_bytes(run.stdout)
    rec=dict(argv=shown,inputs=inputs,exit_code=run.returncode,elapsed=round(time.monotonic()-start,3),max_child_rss_so_far_bytes=resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss*1024,stdout_sha256=sha256(run.stdout).hexdigest(),python=platform.python_version(),node=subprocess.check_output(['node','--version'],text=True).strip())
    (ROOT/'checks'/f'{name}.json').write_text(json.dumps(rec,indent=2)+'\n')
    if run.returncode:print(run.stdout.decode());sys.exit(run.returncode)
    if name=='ray100':(ROOT/'data/ray100.json').write_bytes(run.stdout)
    print('PASS',name,rec['elapsed'],'seconds',flush=True)

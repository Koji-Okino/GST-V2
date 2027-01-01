from pathlib import Path
import subprocess as sp,sys,time,json,hashlib,resource,platform
from budget import cap
cap()
for src in sys.argv[1:]:
 a=Path(src).stem
 args=(['node','--max-old-space-size=4096'] if src.endswith('mjs') else [sys.executable,'-B','-X','utf8'])+[src]+([] if a=='ray87' else ['--write'])
 t=time.monotonic()
 h=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
 inputs={str(p):h(p) for p in sorted([Path(src),Path('budget.py'),*Path('continuation').glob('*.*'),*Path('inherited').glob('*.py')])}
 # Execute with the selected interpreter. Only the published command uses its portable name.
 shown=['node' if src.endswith('mjs') else 'python',*args[1:]]
 print('RUN',shown,flush=True)
 r=sp.run(args,stdout=sp.PIPE,stderr=sp.STDOUT)
 if r.returncode: print(r.stdout.decode()[-3000:]);sys.exit(r.returncode)
 Path('checks/'+a+'.log').write_bytes(r.stdout)
 if a=='ray87':Path('data/ray87.json').write_bytes(r.stdout)
 rec=dict(argv=shown,inputs=inputs,exit_code=r.returncode,elapsed=round(time.monotonic()-t,3),max_child_rss_so_far_bytes=resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss*1024,stdout_sha256=h('checks/'+a+'.log'),python=platform.python_version(),node=sp.check_output(['node','-v']).decode().strip())
 Path('checks/'+a+'.json').write_text(json.dumps(rec,indent=2)+'\n')
 print(a,rec['elapsed'],flush=True)

"""Regenerate rank-84 and 203-arm numerical data sequentially in a working copy."""
from pathlib import Path
import subprocess,sys,time,json,argparse
from budget import cap
ROOT=Path(__file__).resolve().parent

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    cap();start=time.monotonic()
    stages=[('rank84',['rank84.py','--write']),('pool203',['pool203.mjs','--write']),
            ('weights203',['weights203.py','--write']),('edge84',['ray84.mjs','--edge-only']),
            ('ray84',['ray84.mjs']),('expanded203',['expanded203.mjs','--write']),
            ('decode203',['decode203.py','--write']),('rotation134',['rotation134.py'])]
    parser=argparse.ArgumentParser();parser.add_argument('--from-stage',choices=[n for n,_ in stages]);options=parser.parse_args()
    if options.from_stage:stages=stages[[n for n,_ in stages].index(options.from_stage):]
    for name,args in stages:
        cmd=([sys.executable,'-B'] if args[0].endswith('.py') else ['node'])+args
        t=time.monotonic();print('RUN',*(['python3','-B'] if args[0].endswith('.py') else ['node']),*args,flush=True)
        result=subprocess.run(cmd,cwd=ROOT,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
        (ROOT/'checks'/f'{name}.log').write_bytes(result.stdout)
        if result.returncode:
            print(result.stdout.decode(errors='replace'),flush=True)
            raise SystemExit(result.returncode)
        if name=='ray84':
            obj=json.loads(result.stdout)
            (ROOT/'data'/'ray84.json').write_text(json.dumps(obj,indent=2)+'\n')
        print('PASS',name,round(time.monotonic()-t,3),flush=True)
    if sys.platform.startswith('linux'):
        import resource
        print('Largest child peak RSS bytes',resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss*1024,flush=True)
    print('PASS numerical generation seconds',round(time.monotonic()-start,3),flush=True)

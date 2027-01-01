"""Regenerate rank-82 and 199-arm numerical data sequentially in a working copy."""
from pathlib import Path
import subprocess,sys,time,json,argparse
from rectangles import limit_pc
ROOT=Path(__file__).resolve().parent

def cap():
    limit_pc()
    if sys.platform.startswith('linux'):
        import resource
        old=resource.getrlimit(resource.RLIMIT_AS)
        bound=min([27500000000]+[a for a in old if a!=resource.RLIM_INFINITY])
        resource.setrlimit(resource.RLIMIT_AS,(bound,bound))

if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    cap();start=time.monotonic()
    stages=[('rank82',['rank82.py','--write']),('pool199',['pool199.mjs','--write']),
            ('weights199',['weights199.py','--write']),('edge82',['ray82.mjs','--edge-only']),
            ('ray82',['ray82.mjs']),('expanded199',['expanded199.mjs','--write']),
            ('decode199',['decode199.py','--write'])]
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
        if name=='ray82':
            obj=json.loads(result.stdout)
            (ROOT/'data'/'ray82.json').write_text(json.dumps(obj,indent=2)+'\n')
        print('PASS',name,round(time.monotonic()-t,3),flush=True)
    if sys.platform.startswith('linux'):
        import resource
        print('Largest child peak RSS bytes',resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss*1024,flush=True)
    print('PASS numerical generation seconds',round(time.monotonic()-start,3),flush=True)

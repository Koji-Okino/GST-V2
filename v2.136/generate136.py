"""Regenerate the complete numerical certificates sequentially in a working copy."""
from budget import ROOT,cap
import subprocess,sys,time,json,argparse
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    cap();start=time.monotonic()
    stages=[('rank86',['rank86.py','--write']),('pool207',['pool207.mjs','--write']),
            ('weights207',['weights207.py','--write']),('edge86',['ray86.mjs','--edge-only']),
            ('ray86',['ray86.mjs']),('expanded207',['expanded207.mjs','--write']),
            ('decode207',['decode207.py','--write']),('rotation136',['rotation136.py','--write'])]
    ap=argparse.ArgumentParser();ap.add_argument('--from-stage',choices=[n for n,_ in stages]);a=ap.parse_args()
    if a.from_stage:stages=stages[[n for n,_ in stages].index(a.from_stage):]
    for name,args in stages:
        cmd=([sys.executable,'-B','-X','utf8'] if args[0].endswith('.py') else ['node'])+args
        t=time.monotonic();print('START',name,flush=True)
        result=subprocess.run(cmd,cwd=ROOT,stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
        (ROOT/'checks'/f'{name}.log').write_bytes(result.stdout)
        if result.returncode:
            print(result.stdout.decode(errors='replace'),flush=True);raise SystemExit(result.returncode)
        if name=='ray86':
            obj=json.loads(result.stdout);(ROOT/'data'/'ray86.json').write_text(json.dumps(obj,indent=2)+'\n')
        print('PASS',name,round(time.monotonic()-t,3),'seconds',flush=True)
    if sys.platform.startswith('linux'):
        import resource
        print('Largest child peak RSS bytes',resource.getrusage(resource.RUSAGE_CHILDREN).ru_maxrss*1024,flush=True)
    print('PASS generation seconds',round(time.monotonic()-start,3),flush=True)

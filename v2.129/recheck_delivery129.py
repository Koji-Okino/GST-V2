"""Fresh extraction and recorded checks of the delivered ZIP and English PDF."""
from pathlib import Path
from datetime import datetime,timezone
import argparse,json,os,platform,subprocess,sys,time,zipfile
from copycheck129 import check,info

def now():return datetime.now(timezone.utc).isoformat()
def identity(p):return {k:os.getxattr(p,k).decode() for k in os.listxattr(p) if k.startswith('user.library')}
def main():
    ap=argparse.ArgumentParser();ap.add_argument('zip',type=Path);ap.add_argument('pdf',type=Path);ap.add_argument('output',type=Path);a=ap.parse_args()
    a.zip=a.zip.resolve();a.pdf=a.pdf.resolve();out=a.output.resolve();out.mkdir(exist_ok=False)
    initial=check(a.zip,a.pdf);record=dict(started=now(),inputs=initial,source_identities={'zip':identity(a.zip),'pdf':identity(a.pdf)},python=sys.version,platform=platform.platform(),commands=[])
    ex=out/'extracted';ex.mkdir()
    with zipfile.ZipFile(a.zip) as z:
        for n in z.namelist():assert (ex/n).resolve().is_relative_to(ex)
        z.extractall(ex)
    inventory={str(p.relative_to(ex)):info(p) for p in ex.rglob('*') if p.is_file()}
    (out/'inventory.json').write_text(json.dumps(inventory,indent=2)+'\n')
    for name,cmd in [('quick',[sys.executable,'-B','-X','utf8','verify129.py','--quick']),('document',[sys.executable,'-B','-X','utf8','document129.py'])]:
        t=time.monotonic();start=now();run=subprocess.run(cmd,cwd=ex,capture_output=True)
        so=out/(name+'.stdout.log');se=out/(name+'.stderr.log');so.write_bytes(run.stdout);se.write_bytes(run.stderr)
        record['commands'].append(dict(name=name,command=cmd,cwd=str(ex),started=start,finished=now(),seconds=round(time.monotonic()-t,3),exit_code=run.returncode,stdout=info(so),stderr=info(se)))
        if run.returncode:
            (out/'run_record.json').write_text(json.dumps(record,indent=2)+'\n');raise RuntimeError(name)
    assert check(a.zip,a.pdf)==initial
    assert inventory=={str(p.relative_to(ex)):info(p) for p in ex.rglob('*') if p.is_file()}
    record['finished']=now();record['unchanged_after_checks']=True;record['inventory']=info(out/'inventory.json')
    (out/'run_record.json').write_text(json.dumps(record,indent=2)+'\n');print(json.dumps(record,indent=2))
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    main()

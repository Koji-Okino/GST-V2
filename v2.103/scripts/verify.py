"""Replay GST v2.103 sequentially under the Windows process-tree memory budget."""
import argparse,hashlib,json,subprocess,sys
from pathlib import Path
from pc_limit import limit_pc

def main():
    if not __debug__: raise RuntimeError('Run without -O')
    limit_pc()
    cli=argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--previous-data',type=Path,help='Byte-compare regenerated 139-arm tables to this v2.102 data folder')
    args=cli.parse_args()
    root=Path(__file__).resolve().parents[1];scripts=root/'scripts'
    for line in (root/'SHA256SUMS.txt').read_text(encoding='ascii').splitlines():
        expected,name=line.split('  ',1)
        if hashlib.sha256((root/name).read_bytes()).hexdigest()!=expected:
            raise ValueError('Hash mismatch for '+name)
    for name in ('check_release.py','waiting.py','classify.py','rank53.py','direct_rows.py'):
        subprocess.run([sys.executable,str(scripts/name)],check=True)
    report=subprocess.check_output(['node',str(scripts/'ray53.mjs')],text=True)
    assert json.loads(report)==json.loads((root/'data/ray53.json').read_bytes())
    print('Rank 53 verified at every odd size from 1915 onwards.',flush=True)
    command=['node',str(scripts/'pools.mjs')]
    if args.previous_data: command.extend(['--previous-data',str(args.previous_data)])
    subprocess.run(command,check=True)
    subprocess.run([sys.executable,str(scripts/'check_timing_scope.py')],check=True)
    subprocess.run(['node',str(scripts/'expanded.mjs')],check=True)
    subprocess.run([sys.executable,str(scripts/'verify_timing.py'),'--digest'],check=True)
    print('PASS: explicit collection classification and count, K(53) = 1913, and 141-arm enumeration.',flush=True)

if __name__=='__main__': main()

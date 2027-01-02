"""Check the configured memory budget and Linux inheritance in small subprocesses.

Does not allocate memory near the limit. Windows job-object execution must be
checked on Windows; this program checks only its configured BUDGET elsewhere.
"""
from pathlib import Path
import json
import runpy
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
BUDGET = 27_500_000_000


def main():
    if not __debug__:
        raise RuntimeError('Enable assertions')
    config = runpy.run_path(str(ROOT / 'baseline107/baseline106/scripts/pc_limit.py'))
    assert config['BUDGET'] == BUDGET
    print('PASS Windows configured BUDGET', BUDGET, flush=True)
    if not sys.platform.startswith('linux'):
        print('OPEN Linux runtime checks require Linux')
        return
    code = '''
import json, resource, subprocess, sys
from generate126 import cap
budget = 27500000000
mode = sys.argv[1]
old = resource.getrlimit(resource.RLIMIT_AS)
finite = [n for n in old if n != resource.RLIM_INFINITY]
target = min([budget] + finite)
if mode == 'stricter_soft':
    resource.setrlimit(resource.RLIMIT_AS, (target - 1000000, old[1]))
elif mode == 'stricter_hard':
    resource.setrlimit(resource.RLIMIT_AS, (target - 2000000, target - 2000000))
before = resource.getrlimit(resource.RLIMIT_AS)
expected = min([budget] + [n for n in before if n != resource.RLIM_INFINITY])
cap()
actual = resource.getrlimit(resource.RLIMIT_AS)
assert actual == (expected, expected), (mode, actual, expected)
child = json.loads(subprocess.check_output([sys.executable, '-B', '-c',
    'import json, resource; print(json.dumps(resource.getrlimit(resource.RLIMIT_AS)))'], text=True))
assert child == [expected, expected], (mode, child, expected)
print(json.dumps({'mode': mode, 'before': before, 'effective': actual, 'child': child}))
'''
    for mode in ('inherited', 'stricter_soft', 'stricter_hard'):
        result = subprocess.check_output([sys.executable, '-B', '-c', code, mode], cwd=ROOT, text=True)
        record = json.loads(result)
        print('PASS Linux limit and child inheritance', json.dumps(record, sort_keys=True), flush=True)
    print('OPEN Windows job-object runtime was not executed on this Linux host')


if __name__ == '__main__':
    main()

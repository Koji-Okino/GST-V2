"""Replay GST v2.90 Final from its extracted directory."""
import csv
import hashlib
import json
import subprocess
import sys
from pathlib import Path

from pc_limit import limit_pc
from mkprop290 import fixed_error, thresholds, upper
from exact_rows import errors


def main():
    limit_pc()
    if not __debug__:
        raise RuntimeError("Run without -O.")
    root = Path(__file__).resolve().parents[1]
    for row in (root/'SHA256SUMS.txt').read_text().splitlines():
        digest, path = row.split('  ', 1)
        assert hashlib.sha256((root/path).read_bytes()).hexdigest() == digest, path
    for m in (64,128,700,750):
        all_spans = list(errors(m))[::-1]
        for p in range(min(m-4,100)):
            assert fixed_error(m,p)[0] == all_spans[p]
    for rank, bound, least in [(1,128,19),(2,512,57)]:
        assert upper(rank) == bound and thresholds(rank,bound)[-1][-1] == least
    script = root/'scripts'
    result = subprocess.check_output(['node', str(script/'ray40.mjs')],text=True)
    assert json.loads(result) == json.loads((root/'data/ray40.json').read_text())
    computed = thresholds(40,750)
    with (root/'data/thresholds.tsv').open() as f:
        expected = [tuple(map(int,row)) for row in list(csv.reader(f,delimiter='\t'))[1:]]
    assert computed == expected
    historical = [19,57,93,129,165,203,239,275,311,347,385,421,457,493,529,567,
                  603,639,675,711,747,785,821,857,893,929,967,1003,1039,1075,
                  1111,1149,1185,1221,1257,1293,1331,1367]
    assert [v for _,_,v in computed[:38]] == historical
    assert computed[38:] == [(39,700,1403),(40,718,1439)]
    subprocess.run(['node',str(script/'pools.mjs')],check=True)
    subprocess.run([sys.executable,str(script/'verify_timing.py'),'--digest'],check=True)
    print("PASS: rank proofs, 40 least thresholds, 115-arm counts and stream hash.")


if __name__ == '__main__':
    main()

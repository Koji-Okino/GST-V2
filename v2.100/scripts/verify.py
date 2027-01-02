"""Replay GST v2.100 in sequence under the Windows process-tree memory budget."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys

from pc_limit import limit_pc


def main():
    if not __debug__:
        raise RuntimeError("Run without -O")
    limit_pc()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--previous-data", type=Path,
                        help="Also byte-compare both 133-arm tables with this v2.99 data folder")
    args = parser.parse_args()
    root = Path(__file__).resolve().parents[1]
    scripts = root / "scripts"
    for line in (root / "SHA256SUMS.txt").read_text(encoding="ascii").splitlines():
        expected, name = line.split("  ", 1)
        if hashlib.sha256((root / name).read_bytes()).hexdigest() != expected:
            raise ValueError(f"Hash mismatch for {name}")
    subprocess.run([sys.executable, str(scripts / "missing.py")], check=True)
    subprocess.run([sys.executable, str(scripts / "rank50.py")], check=True)
    subprocess.run([sys.executable, str(scripts / "direct_rows.py")], check=True)
    report = subprocess.check_output(["node", str(scripts / "ray50.mjs")], text=True)
    assert json.loads(report) == json.loads((root / "data/ray50.json").read_bytes())
    print("Rank 50 verified at every odd size from 1805 onwards.", flush=True)
    pools = ["node", str(scripts / "pools.mjs")]
    if args.previous_data:
        pools.extend(["--previous-data", str(args.previous_data)])
    subprocess.run(pools, check=True)
    subprocess.run(["node", str(scripts / "expanded.mjs")], check=True)
    subprocess.run([sys.executable, str(scripts / "verify_timing.py"), "--digest"], check=True)
    print("PASS: missing counts and guarantees, K(50) = 1803, and 135-arm enumeration.")


if __name__ == "__main__":
    main()

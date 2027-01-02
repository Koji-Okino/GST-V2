"""Replay GST v2.92 from the extracted archive."""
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
    root = Path(__file__).resolve().parents[1]
    scripts = root / "scripts"
    for line in (root / "SHA256SUMS.txt").read_text(encoding="ascii").splitlines():
        expected, name = line.split("  ", 1)
        actual = hashlib.sha256((root / name).read_bytes()).hexdigest()
        if actual != expected:
            raise ValueError(f"Hash mismatch: {name}")
    subprocess.run([sys.executable, str(scripts / "profile_algebra.py")], check=True)
    ray = subprocess.check_output(["node", str(scripts / "ray42.mjs")], text=True)
    reference = json.loads((root / "data/ray42.json").read_text(encoding="ascii"))
    assert json.loads(ray) == reference
    print("Verified the rank-42 certificate for every m >= 775.", flush=True)
    subprocess.run([sys.executable, str(scripts / "rank42.py")], check=True)
    subprocess.run(["node", str(scripts / "pools.mjs")], check=True)
    subprocess.run(["node", str(scripts / "expanded.mjs")], check=True)
    subprocess.run([sys.executable, str(scripts / "verify_timing.py"), "--digest"], check=True)
    print("PASS: bounded error, least threshold at rank 42, and 119-arm enumeration.")


if __name__ == "__main__":
    main()

from pathlib import Path
import subprocess,sys

ROOT = Path(__file__).resolve().parent
commands = [
    [sys.executable, "verify_timing.py", "--digest"],
    [sys.executable, "rankings.py"],
    ["node", "rank_certificate.mjs"],
    ["node", "gaps.mjs"],
    ["node", "pools.mjs"],
    ["node", "fixed_offsets.mjs"],
    ["node", "check_boundaries.mjs"],
]
if __name__ == "__main__":
    for exe, name, *args in commands:
        print("Verifying", name, flush=True)
        subprocess.run([exe, str(ROOT / name), *args], check=True)
    print("All v2.88 Final records verified.")

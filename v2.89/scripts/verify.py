"""Replay the v2.89 rank and counting checks sequentially, from an extracted copy."""
from pathlib import Path
import subprocess
import sys

SCRIPTS = Path(__file__).resolve().parent


def main():
    if not __debug__:
        raise RuntimeError("Run with Python assertions enabled.")
    for program, path, options in [
        (sys.executable, "certificate.py", []),
        (sys.executable, "check_error.py", []),
        ("node", "pools.mjs", []),
        (sys.executable, "verify_timing.py", ["--digest"]),
    ]:
        print("Verifying", path, flush=True)
        subprocess.run([program, str(SCRIPTS / path), *options], check=True)
    print("All GST v2.89 checks passed.")


if __name__ == "__main__":
    main()

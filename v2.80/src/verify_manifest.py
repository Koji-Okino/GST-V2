"""Verify the distribution's file list and SHA-256 hashes without modifying it."""
import hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "MANIFEST.sha256"


def main():
    expected = {}
    for line in MANIFEST.read_text(encoding="ascii").splitlines():
        digest, name = line.split("  ", 1)
        if name in expected:
            raise ValueError(f"Duplicate entry: {name}")
        expected[name] = digest
    actual = {p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*")
              if p.is_file() and p != MANIFEST and "__pycache__" not in p.parts}
    if actual != expected.keys():
        raise ValueError(f"File list mismatch: {sorted(actual ^ expected.keys())}")
    for name, digest in expected.items():
        h = hashlib.sha256()
        with (ROOT / name).open("rb") as stream:
            for chunk in iter(lambda: stream.read(1 << 20), b""):
                h.update(chunk)
        if h.hexdigest() != digest:
            raise ValueError(f"Hash mismatch: {name}")
    print(f"{len(expected)} files match MANIFEST.sha256.")


if __name__ == "__main__":
    main()

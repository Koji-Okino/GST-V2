"""Rebuild the v2.89 data from an empty directory and compare both 111-arm TSVs."""
import argparse
import hashlib
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
PREVIOUS_SHA256 = "0cbb86075b6296a8db7ac2ccec6168929c3ad88875f6403742f36d50034937f7"
GENERATED = ("uniform_certificate.json", "pools.json", "arcs.tsv",
             "timing_profiles.tsv", "timing_checks.json")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("previous_zip", type=Path, help="Local GST_v2.88_distribution.zip")
    args = parser.parse_args()
    if not __debug__:
        parser.error("Enable Python assertions.")
    digest = hashlib.sha256(args.previous_zip.read_bytes()).hexdigest()
    if digest != PREVIOUS_SHA256:
        parser.error("The supplied file does not match the v2.88 distribution SHA-256.")
    print("GST v2.88 distribution SHA-256:", digest, flush=True)
    with TemporaryDirectory() as tmp:
        base = Path(tmp)
        scripts, data, previous = (base / d for d in ("scripts", "data", "previous"))
        scripts.mkdir()
        data.mkdir()
        previous.mkdir()
        with ZipFile(args.previous_zip) as archive:
            for name in ("arcs.tsv", "timing_profiles.tsv"):
                (previous / name).write_bytes(archive.read("data/"+name))
        for name in ("certificate.py","timing.mjs","pools.mjs"):
            shutil.copyfile(ROOT / "scripts" / name, scripts / name)
        subprocess.run([sys.executable, str(scripts/"certificate.py"), "--write"], check=True)
        subprocess.run(["node", str(scripts/"pools.mjs"), "--write", "--previous-data",
                        str(previous)], check=True)
        if {path.name for path in data.iterdir()} != set(GENERATED):
            raise ValueError("Unexpected set of generated files")
        for name in GENERATED:
            result = (data/name).read_bytes()
            if result != (ROOT/"data"/name).read_bytes():
                raise ValueError("Byte mismatch: "+name)
            print(f"v2.89: {name} | {len(result)} bytes | {hashlib.sha256(result).hexdigest()} | BYTE_EQUAL")
    print("Five v2.89 files and both v2.88 reference tables agree byte for byte.")


if __name__ == "__main__":
    main()

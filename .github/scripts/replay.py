"""Verify a registered, immutable GST-V2 distribution without editing it."""
import argparse
import hashlib
import json
import os
import re
import resource
import subprocess
import sys
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[2]
PROFILES = ROOT / ".github/replay-profiles.json"
VERSION = re.compile(r"v2\.[0-9]+")
LIMIT = 27_500_000_000


def require(value, message):
    if not value:
        raise SystemExit(message)


def digest(path):
    with path.open("rb") as f:
        return hashlib.file_digest(f, "sha256").hexdigest()


def check_manifest(folder, filename):
    manifest = folder / filename
    require(manifest.is_file() and not manifest.is_symlink(), f"Missing manifest: {filename}")
    expected = {}
    for line in manifest.read_text(encoding="utf-8-sig").splitlines():
        if not line.strip():
            continue
        match = re.fullmatch(r"([0-9a-fA-F]{64})[ \t]+\*?(.+)", line)
        require(match, f"Invalid SHA-256 row: {line!r}")
        checksum, name = match.groups()
        name = name.removeprefix("./")
        path = PurePosixPath(name)
        require(not path.is_absolute() and ".." not in path.parts and name not in expected,
                f"Unsafe or duplicate manifest entry: {name}")
        target = folder / name
        require(target.is_file() and not target.is_symlink()
                and target.resolve().is_relative_to(folder.resolve()), f"Missing/unsafe file: {name}")
        require(digest(target) == checksum.lower(), f"SHA-256 mismatch: {name}")
        expected[name] = checksum.lower()
    require(expected, "Empty manifest")
    actual = {p.relative_to(folder).as_posix() for p in folder.rglob("*")
              if p.is_file() or p.is_symlink()}
    require(actual == set(expected) | {filename}, f"Manifest coverage mismatch: {sorted(actual ^ (set(expected) | {filename}))}")
    print(f"Manifest OK: {len(expected)} SHA-256 digests", flush=True)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("version")
    parser.add_argument("--mode", choices=["full", "quick", "manifest"], default="full")
    args = parser.parse_args()
    require(VERSION.fullmatch(args.version), "Invalid version")
    profiles = json.loads(PROFILES.read_text(encoding="utf-8"))
    require(args.version in profiles, f"No verified reproduction profile for {args.version}. Add a reviewed profile before claiming verification.")
    profile = profiles[args.version]
    folder = ROOT / args.version
    require(folder.is_dir() and not folder.is_symlink(), "Missing version directory")
    filename = profile["manifest"]
    require(PurePosixPath(filename).name == filename, "Manifest must be a root filename")
    before = digest(folder / filename)
    check_manifest(folder, filename)
    soft, hard = resource.getrlimit(resource.RLIMIT_AS)
    cap = min([LIMIT] + [x for x in (soft, hard) if x != resource.RLIM_INFINITY])
    resource.setrlimit(resource.RLIMIT_AS, (cap, cap))
    env = os.environ.copy()
    env.pop("PYTHONOPTIMIZE", None)
    env.update(PYTHONDONTWRITEBYTECODE="1", PYTHONUTF8="1",
               OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1")
    key = "manifest_check" if args.mode == "manifest" else args.mode
    commands = profile.get(key)
    if args.mode != "manifest":
        require(isinstance(commands, list) and commands, f"{args.mode} mode not reviewed for {args.version}")
    for command in commands or []:
        require(isinstance(command, list) and command and all(isinstance(x, str) for x in command),
                "Invalid reproduction command")
        print("RUN", command, flush=True)
        subprocess.run(command, cwd=folder, env=env, check=True)
    require(digest(folder / filename) == before, "Manifest itself changed during replay")
    check_manifest(folder, filename)
    print(f"GST {args.version}: {args.mode} verification passed.", flush=True)


if __name__ == "__main__":
    main()

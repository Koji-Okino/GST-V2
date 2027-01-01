"""Select changed version directories and changed explicit reproduction profiles."""
import json
import os
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PROFILE = ".github/replay-profiles.json"
PATTERN = re.compile(r"v2\.[0-9]+")


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)


def main():
    versions = sorted((p.name for p in ROOT.iterdir() if p.is_dir() and not p.is_symlink()
                       and PATTERN.fullmatch(p.name)), key=lambda s: int(s[3:]))
    current = json.loads((ROOT / PROFILE).read_text(encoding="utf-8"))
    event = os.environ["EVENT_NAME"]
    mode = "full"
    if event == "workflow_dispatch":
        requested = os.environ.get("REQUESTED_VERSION", "").strip()
        mode = os.environ.get("REQUESTED_MODE", "full")
        if mode not in ("full", "quick", "manifest"):
            raise SystemExit("Invalid verification mode")
        if requested:
            if requested not in versions:
                raise SystemExit(f"Unknown version: {requested}")
            targets = [requested]
        else:
            if not versions:
                raise SystemExit("No version folders registered")
            targets = versions[-1:]
    else:
        before, after = os.environ.get("BEFORE_SHA", ""), os.environ["AFTER_SHA"]
        if not before or set(before) == {"0"}:
            targets = versions
        else:
            changed = git("diff", "--name-only", "--no-renames", "-z", before, after).decode("utf-8").split("\0")
            names = {x.split("/")[0] for x in changed if x}
            if PROFILE in changed:
                previous = subprocess.run(["git", "show", f"{before}:{PROFILE}"], cwd=ROOT,
                                          capture_output=True)
                old = json.loads(previous.stdout) if previous.returncode == 0 else {}
                names.update(v for v in set(old) | set(current) if old.get(v) != current.get(v))
            targets = [v for v in versions if v in names]
    rows = []
    for v in targets:
        p = current.get(v, {})
        rows.append({"version": v, "python": p.get("python", "3.12.16"),
                     "node": p.get("node", "24"), "mode": mode})
    print("Verification targets:", rows)
    with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as f:
        f.write("matrix=" + json.dumps({"include": rows}, separators=(",", ":")) + "\n")
        f.write("has_targets=" + ("true" if rows else "false") + "\n")


if __name__ == "__main__":
    main()

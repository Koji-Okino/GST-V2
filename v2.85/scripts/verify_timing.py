"""Verify the stored timing data. Optionally expand all 14,903,070 bins to TSV."""
import argparse
import csv
import hashlib
from pathlib import Path
from math import factorial

ROOT = Path(__file__).resolve().parents[1]
MOVES = 53

def unpack(field, length, scale):
    if field == "-":
        return [0] * length
    result = []
    current = 0
    for token in field.split(","):
        current += int(token, 36) * scale
        result.append(current)
    assert len(result) == length
    return result

def profiles():
    result = {}
    with (ROOT / "data/timing_profiles.tsv").open(encoding="utf-8", newline="") as inp:
        for row in csv.DictReader(inp, delimiter="\t"):
            scale = int(row["gcd"])
            first = unpack(row["first_row"], 52, scale)
            diag = unpack(row["diagonal"], 51, scale)
            slope = unpack(row["slope_by_i"], 50, scale)
            change = unpack(row["changes_at_i2"], 50, scale)
            bins = list(first)
            for i in range(2, MOVES):
                value = diag[i-2]
                for j in range(i+1, MOVES+1):
                    bins.append(value)
                    if j < MOVES:
                        value += change[j-3] + (i-2) * slope[j-3]
            assert len(bins) == 1378 and min(bins) >= 0
            result[(row["family"], int(row["span"]))] = bins
    return result

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--timing", type=Path, help="New output TSV path (roughly 2.5 GB)")
    args = parser.parse_args()
    for line in (ROOT / "SHA256SUMS.txt").read_text(encoding="ascii").splitlines():
        expected, name = line.split("  ", 1)
        assert hashlib.sha256((ROOT / name).read_bytes()).hexdigest() == expected, name
    lookup = profiles()
    summary = {key: (sum(bins), sum(value > 0 for value in bins)) for key, bins in lookup.items()}
    empty = 3 * factorial(104) // 2**52
    total, positive, seen = empty, 0, set()
    with (ROOT / "data/arcs.tsv").open(encoding="ascii", newline="") as inp:
        rows = list(csv.DictReader(inp, delimiter="\t"))
    pairs = [(i, j) for i in range(1, MOVES) for j in range(i+1, MOVES+1)]
    assert len(lookup) == 409 and len(rows) == 10815
    for row in rows:
        u, v = int(row["tail"]), int(row["head"])
        family = ("incident" if 0 in (u, v) else "forward" if u < v else
                  "double" if (u, v) == (104, 1) else "single" if v == 1 or u == 104 else "interior")
        span = (v if u == 0 else 105-u) if family == "incident" else abs(u-v)
        assert (row["family"], int(row["span"])) == (family, span)
        assert u != v and v != (u+1) % 105 and (u, v) not in seen
        seen.add((u, v))
        weight, nz = summary[family, span]
        assert weight == int(row["weight"])
        total += weight
        positive += nz
    assert positive == 14170727 and len(rows) * len(pairs) - positive == 732343
    assert total*1496652988204934237976886950254396923923504 == (empty//3)*10608065875369085311343486139347915300192096551
    print("Verified member hashes, 409 timing profiles, 10,815 arc weights and 14,903,070 bins.")
    if args.timing:
        with args.timing.open("x", encoding="ascii", newline="") as out:
            out.write("tail\thead\tintroduced\tremoved\tcount\n")
            for row in rows:
                key = row["family"], int(row["span"])
                for (i, j), value in zip(pairs, lookup[key]):
                    out.write(f"{row['tail']}\t{row['head']}\t{i}\t{j}\t{value}\n")

if __name__ == "__main__":
    main()

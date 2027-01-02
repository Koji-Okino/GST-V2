"""Verify the stored timing data. Optionally expand all 16,077,285 bins to TSV."""
import argparse
import csv
import hashlib
from pathlib import Path
from math import factorial

ROOT = Path(__file__).resolve().parents[1]
MOVES = 54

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
            first = unpack(row["first_row"], MOVES-1, scale)
            diag = unpack(row["diagonal"], MOVES-2, scale)
            slope = unpack(row["slope_by_i"], MOVES-3, scale)
            change = unpack(row["changes_at_i2"], MOVES-3, scale)
            bins = list(first)
            for i in range(2, MOVES):
                value = diag[i-2]
                for j in range(i+1, MOVES+1):
                    bins.append(value)
                    if j < MOVES:
                        value += change[j-3] + (i-2) * slope[j-3]
            assert len(bins) == 1431 and min(bins) >= 0
            result[(row["family"], int(row["span"]))] = bins
    return result

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--timing", type=Path, help="New output TSV path (expanded counts, for local storage)")
    parser.add_argument("--pool", type=Path, help="TSV with tail and head columns, one optional arc per row")
    parser.add_argument("--start", type=int, default=0, choices=range(107), metavar="0..106")
    args = parser.parse_args()
    if not __debug__:
        parser.error("Run this verifier with Python assertions enabled.")
    for line in (ROOT / "SHA256SUMS.txt").read_text(encoding="ascii").splitlines():
        expected, name = line.split("  ", 1)
        assert hashlib.sha256((ROOT / name).read_bytes()).hexdigest() == expected, name
    lookup = profiles()
    summary = {key: (sum(bins), sum(value > 0 for value in bins)) for key, bins in lookup.items()}
    empty = 3 * factorial(106) // 2**53
    total, positive, seen = empty, 0, set()
    with (ROOT / "data/arcs.tsv").open(encoding="ascii", newline="") as inp:
        rows = list(csv.DictReader(inp, delimiter="\t"))
    pairs = [(i, j) for i in range(1, MOVES) for j in range(i+1, MOVES+1)]
    assert len(lookup) == 417 and len(rows) == 11235
    for row in rows:
        u, v = int(row["tail"]), int(row["head"])
        family = ("incident" if 0 in (u, v) else "forward" if u < v else
                  "double" if (u, v) == (106, 1) else "single" if v == 1 or u == 106 else "interior")
        span = (v if u == 0 else 107-u) if family == "incident" else abs(u-v)
        assert (row["family"], int(row["span"])) == (family, span)
        assert 0 <= u < 107 and 0 <= v < 107
        assert u != v and v != (u+1) % 107 and (u, v) not in seen
        seen.add((u, v))
        weight, nz = summary[family, span]
        assert weight == int(row["weight"])
        total += weight
        positive += nz
    assert positive == 15301523 and len(rows) * len(pairs) - positive == 775762
    assert total*7341664699442139361527921382880988612829200 == (empty//3)*54073799032708961214447911924960550789439822327
    print("Verified member hashes, 417 timing profiles, 11,235 arc weights and 16,077,285 bins.")
    if args.pool:
        weights = {(int(r["tail"]), int(r["head"])): int(r["weight"]) for r in rows}
        selected = set()
        with args.pool.open(encoding="utf-8-sig", newline="") as inp:
            reader = csv.DictReader(inp, delimiter="\t")
            if not reader.fieldnames or not {"tail", "head"}.issubset(reader.fieldnames):
                parser.error("The pool needs a tab-separated tail and head header.")
            for arc in reader:
                u, v = int(arc["tail"]), int(arc["head"])
                if (u, v) not in weights:
                    parser.error(f"Invalid optional arc {u} -> {v}")
                selected.add(((u-args.start) % 107, (v-args.start) % 107))
        print("Shortest chains:", empty + sum(weights[key] for key in selected))
    if args.timing:
        with args.timing.open("x", encoding="ascii", newline="") as out:
            out.write("tail\thead\tintroduced\tremoved\tcount\n")
            for row in rows:
                key = row["family"], int(row["span"])
                for (i, j), value in zip(pairs, lookup[key]):
                    out.write(f"{row['tail']}\t{row['head']}\t{i}\t{j}\t{value}\n")

if __name__ == "__main__":
    main()

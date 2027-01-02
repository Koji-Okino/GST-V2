"""Verify the stored timing data. Optionally expand all 26,350,170 bins to TSV."""
import argparse
from contextlib import nullcontext
import json
import csv
import hashlib
from pathlib import Path
from math import factorial

ROOT = Path(__file__).resolve().parents[1]
MOVES = 61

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
            assert len(bins) == 1830 and min(bins) >= 0
            result[(row["family"], int(row["span"]))] = bins
    return result

def main():
    from pc_limit import limit_pc
    limit_pc()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--timing", type=Path, help="New output TSV path (expanded counts, for local storage)")
    parser.add_argument("--digest", action="store_true", help="Hash all expanded rows without saving the TSV")
    parser.add_argument("--pool", type=Path, help="TSV with tail and head columns, one optional arc per row")
    parser.add_argument("--start", type=int, default=0, choices=range(121), metavar="0..120")
    args = parser.parse_args()
    if not __debug__:
        parser.error("Run this verifier with Python assertions enabled.")
    for line in (ROOT / "SHA256SUMS.txt").read_text(encoding="ascii").splitlines():
        expected, name = line.split("  ", 1)
        assert hashlib.sha256((ROOT / name).read_bytes()).hexdigest() == expected, name
    lookup = profiles()
    summary = {key: (sum(bins), sum(value > 0 for value in bins)) for key, bins in lookup.items()}
    empty = 3 * factorial(120) // 2**60
    total, positive, seen = empty, 0, set()
    with (ROOT / "data/arcs.tsv").open(encoding="ascii", newline="") as inp:
        rows = list(csv.DictReader(inp, delimiter="\t"))
    pairs = [(i, j) for i in range(1, MOVES) for j in range(i+1, MOVES+1)]
    assert len(lookup) == 473 and len(rows) == 14399
    for row in rows:
        u, v = int(row["tail"]), int(row["head"])
        family = ("incident" if 0 in (u, v) else "forward" if u < v else
                  "double" if (u, v) == (120, 1) else "single" if v == 1 or u == 120 else "interior")
        span = (v if u == 0 else 121-u) if family == "incident" else abs(u-v)
        assert (row["family"], int(row["span"])) == (family, span)
        assert 0 <= u < 121 and 0 <= v < 121
        assert u != v and v != (u+1) % 121 and (u, v) not in seen
        seen.add((u, v))
        weight, nz = summary[family, span]
        assert weight == int(row["weight"])
        total += weight
        positive += nz
    assert positive == 25221559 and len(rows) * len(pairs) - positive == 1128611
    assert total * 46552989561342295106177485629364302944640902658000 == (empty//3) * 440250072555993821045070097861285903258936198834611341
    declared = json.loads((ROOT/"data/pools.json").read_bytes())
    assert total == int(declared["full"]) and empty == int(declared["empty"])
    assert empty//3 == int(declared["C"])
    assert seen == {(u,v) for u in range(121) for v in range(121) if u!=v and v!=(u+1)%121}
    assert [int(r["weight"]) for r in rows if (r["tail"],r["head"])==("0","2")] == [empty//(3*7140)]
    print("Verified member hashes, 473 timing profiles, 14,399 arc weights and 26,350,170 bins.")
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
                selected.add(((u-args.start) % 121, (v-args.start) % 121))
        print("Shortest chains:", empty + sum(weights[key] for key in selected))
    if args.timing or args.digest:
        encoded = {key: [f"{i}\t{j}\t{value}\n".encode("ascii")
                         for (i, j), value in zip(pairs, bins)]
                   for key, bins in lookup.items()}
        digest = hashlib.sha256()
        header = b"tail\thead\tintroduced\tremoved\tcount\n"
        digest.update(header)
        size = len(header)
        with (args.timing.open("xb") if args.timing else nullcontext()) as out:
            if out:
                out.write(header)
            for row in rows:
                key = row["family"], int(row["span"])
                prefix = f"{row['tail']}\t{row['head']}\t".encode("ascii")
                block = prefix + prefix.join(encoded[key])
                size += len(block)
                digest.update(block)
                if out:
                    out.write(block)
        reference = json.loads((ROOT/"data/expanded.json").read_text(encoding="ascii"))
        assert len(rows) * len(pairs) == reference["lines_excluding_header"]
        assert size == reference["size_bytes"]
        assert digest.hexdigest() == reference["sha256"]
        print(f"Expanded TSV: {size} bytes, SHA-256 {digest.hexdigest()}")


if __name__ == "__main__":
    main()

"""Verify the stored timing data. Optionally expand all 60,780,825 bins to TSV."""
import argparse
from contextlib import nullcontext
import json
import csv
import hashlib
import subprocess
from pathlib import Path
from fractions import Fraction
from math import factorial

ROOT = Path(__file__).resolve().parents[1]
MOVES = 75
# Exact ratio printed in Section 7, checked independently of pools.json.
PRINTED_FULL_NUMERATOR = 888942344657594032353952563035969934343274602706102059603838810897
PRINTED_FULL_DENOMINATOR = 61628533144323319805041019214872667122623244842250953166565600

def validate_printed_ratio(total, C):
    if total * PRINTED_FULL_DENOMINATOR != C * PRINTED_FULL_NUMERATOR:
        raise ValueError("Section 7 printed full-pool ratio mismatch")


def validate_timing_checks(checks, lookup, rows):
    """Tie the recorded check scope to this release and to the actual arc table."""
    arms = 2 * MOVES - 1
    interior = [row for row in rows if row["family"] == "interior"]
    spans = {int(row["span"]) for row in interior}
    profile_spans = {span for family, span in lookup if family == "interior"}
    if spans != set(range(1, arms - 3)) or profile_spans != spans:
        raise ValueError("Interior spans do not cover the release arm count")
    if len(interior) != (arms - 3) * (arms - 4) // 2:
        raise ValueError("Interior arc count does not match the release arm count")
    expected = {
        "physicalFiveArmBins": 45, "emptyFive": "18", "checkedArms": arms,
        f"distinctInteriorWeights{arms}": len(spans),
        f"interiorArcs{arms}": len(interior),
    }
    if checks != expected:
        raise ValueError(f"Timing check coverage mismatch: expected {expected}, received {checks}")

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
            assert len(bins) == 2775 and min(bins) >= 0
            result[(row["family"], int(row["span"]))] = bins
    return result

def compare_direct(lookup):
    """Compare every packed value with the corresponding uncompressed timing formula."""
    seen = set()
    command = ["node", str(ROOT / "scripts/timing.mjs"), "--profile-values"]
    with subprocess.Popen(command, stdout=subprocess.PIPE, text=True, encoding="ascii") as process:
        for line in process.stdout:
            key, values = json.loads(line)
            family, span = key.rsplit("_", 1)
            profile_id = family, int(span)
            assert profile_id not in seen and profile_id in lookup
            assert list(map(int, values)) == lookup[profile_id], profile_id
            seen.add(profile_id)
        if process.wait() != 0:
            raise RuntimeError("Direct timing program failed")
    assert seen == lookup.keys()
    print("All 1,623,375 profile entries match the direct formula exactly.")


def main():
    from pc_limit import limit_pc
    limit_pc()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--timing", type=Path, help="New output TSV path (expanded counts, for local storage)")
    parser.add_argument("--digest", action="store_true", help="Hash all expanded rows without saving the TSV")
    parser.add_argument("--pool", type=Path, help="TSV with tail and head columns, one optional arc per row")
    parser.add_argument("--start", type=int, default=0, choices=range(149), metavar="0..148")
    args = parser.parse_args()
    if not __debug__:
        parser.error("Run this verifier with Python assertions enabled.")
    for line in (ROOT / "SHA256SUMS.txt").read_text(encoding="ascii").splitlines():
        expected, name = line.split("  ", 1)
        assert hashlib.sha256((ROOT / name).read_bytes()).hexdigest() == expected, name
    lookup = profiles()
    summary = {key: (sum(bins), sum(value > 0 for value in bins)) for key, bins in lookup.items()}
    empty = 3 * factorial(148) // 2**74
    total, positive, seen = empty, 0, set()
    with (ROOT / "data/arcs.tsv").open(encoding="ascii", newline="") as inp:
        rows = list(csv.DictReader(inp, delimiter="\t"))
    checks = json.loads((ROOT / "data/timing_checks.json").read_bytes())
    validate_timing_checks(checks, lookup, rows)
    print("Timing check coverage verified against the arc table: 149 arms, 145 spans, 10585 arcs.")
    pairs = [(i, j) for i in range(1, MOVES) for j in range(i+1, MOVES+1)]
    assert len(lookup) == 585 and len(rows) == 21903
    families = {}
    for row in rows:
        u, v = int(row["tail"]), int(row["head"])
        family = ("incident" if 0 in (u, v) else "forward" if u < v else
                  "double" if (u, v) == (148, 1) else "single" if v == 1 or u == 148 else "interior")
        span = (v if u == 0 else 149-u) if family == "incident" else abs(u-v)
        assert (row["family"], int(row["span"])) == (family, span)
        assert 0 <= u < 149 and 0 <= v < 149
        assert u != v and v != (u+1) % 149 and (u, v) not in seen
        seen.add((u, v))
        weight, nz = summary[family, span]
        assert weight == int(row["weight"])
        total += weight
        positive += nz
        group = families.setdefault(family, {"profiles": set(), "arcs": 0, "positive": 0, "zero": 0})
        group["profiles"].add(span)
        group["arcs"] += 1
        group["positive"] += nz
        group["zero"] += len(pairs) - nz
    with (ROOT / "data/families.tsv").open(encoding="ascii", newline="") as inp:
        table = {r["family"]: tuple(int(r[k]) for k in ("arcs", "profiles", "positive", "zero"))
                 for r in csv.DictReader(inp, delimiter="\t")}
    assert table == {name: (g["arcs"], len(g["profiles"]), g["positive"], g["zero"])
                     for name, g in families.items()}
    assert positive == 58655211 and len(rows) * len(pairs) - positive == 2125614
    declared = json.loads((ROOT/"data/pools.json").read_bytes())
    validate_printed_ratio(total, empty // 3)
    print("Decoded full-pool total matches the printed Section 7 ratio.")
    ratio = Fraction(total, empty // 3)
    assert list(map(int, declared["ratio"])) == [ratio.numerator, ratio.denominator]
    assert total == int(declared["full"]) and empty == int(declared["empty"])
    assert empty//3 == int(declared["C"])
    assert seen == {(u,v) for u in range(149) for v in range(149) if u!=v and v!=(u+1)%149}
    assert [int(r["weight"]) for r in rows if (r["tail"],r["head"])==("0","2")] == [empty//(3*10878)]
    print("Verified member hashes, 585 timing profiles, 21,903 arc weights and 60,780,825 bins.")
    if args.digest:
        compare_direct(lookup)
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
                selected.add(((u-args.start) % 149, (v-args.start) % 149))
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

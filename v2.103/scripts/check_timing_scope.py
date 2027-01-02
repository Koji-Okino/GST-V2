"""Regression checks for accepting timing evidence from the wrong arm count."""
import csv
import json
from pathlib import Path
from pc_limit import limit_pc
from verify_timing import validate_timing_checks


def main():
    limit_pc()
    root = Path(__file__).resolve().parents[1]
    with (root / "data/arcs.tsv").open(encoding="ascii", newline="") as f:
        rows = list(csv.DictReader(f, delimiter="\t"))
    with (root / "data/timing_profiles.tsv").open(encoding="ascii", newline="") as f:
        keys = [(r["family"], int(r["span"])) for r in csv.DictReader(f, delimiter="\t")]
    actual = json.loads((root / "data/timing_checks.json").read_bytes())
    validate_timing_checks(actual, keys, rows)
    old = {"physicalFiveArmBins": 45, "emptyFive": "18",
           "distinctInteriorWeights137": 133, "interiorArcs137": 8911}
    wrong_values = dict(actual, distinctInteriorWeights141=135, interiorArcs141=9180)
    wrong_target = dict(actual, checkedArms=139)
    missing = dict(actual)
    del missing["checkedArms"]
    cases = [
        ("original precheck-01 report", old, keys, rows),
        ("old values under current keys", wrong_values, keys, rows),
        ("wrong explicit arm count", wrong_target, keys, rows),
        ("missing explicit arm count", missing, keys, rows),
        ("missing longest interior profile", actual,
         [k for k in keys if k != ("interior", 137)], rows),
        ("missing interior arc", actual, keys,
         [r for r in rows if not (r["tail"] == "3" and r["head"] == "2")]),
    ]
    for name, report, lookup, arcs in cases:
        try:
            validate_timing_checks(report, lookup, arcs)
        except ValueError:
            print("REJECTED:", name)
        else:
            raise RuntimeError("Incorrect timing coverage accepted: " + name)
    print("PASS: current 141-arm coverage accepted; six wrong-scope cases rejected.")


if __name__ == "__main__":
    main()

"""Check the coverage, sign counts, and numerical margins quoted in the paper."""
from collections import Counter
import csv
from fractions import Fraction
from pathlib import Path

from certificate import CORNERS, LARGE, THRESHOLD
from runner import DEGREE, ROOT

DATA = ROOT / "data"


def read(name):
    with (DATA / (name + ".tsv")).open(encoding="ascii", newline="") as stream:
        return list(csv.DictReader(stream, delimiter="\t"))


def counts(rows):
    return tuple(sum(int(row[key]) for row in rows) for key in ("positive", "zero"))


def check():
    quadrants = read("quadrants")
    expected = [(a, h, sign, t) for a, h in CORNERS
                for sign in "+-" for t in range(DEGREE + 1)]
    assert [(int(r["a"]), int(r["h"]), r["sign"], int(r["t"]))
            for r in quadrants] == expected
    assert all(int(r["positive"]) + int(r["zero"]) == DEGREE + 1 for r in quadrants)
    assert counts(quadrants) == (66330, 92074)

    translated = read("translated_rows")
    assert [(int(r["s"]), r["sign"]) for r in translated] == [
        (s, sign) for s in range(4, LARGE) for sign in "+-"]
    for r in translated:
        s, base = int(r["s"]), int(r["base"])
        assert base == max(THRESHOLD, (s+28)//2)
        assert int(r["constant_sign"]) == int(r["sign"] == "+" or s != 2*base-27)
    assert counts(translated) == (2752526, 6688)

    shifted = read("shifted_gap")
    assert [(r["polynomial"], int(r["power"])) for r in shifted] == [
        (key, i) for key, degree in [("numerator", 36), ("denominator", 40)]
        for i in range(degree+1)]
    assert all(int(r["coefficient"]) > 0 for r in shifted)
    assert [int(shifted[i]["coefficient"]) for i in (36, -1)] == [32505856, 8388608]

    spacings = read("spacings")
    sizes = Counter(r["quantity"] for r in spacings)
    assert len(sizes) == 52 and len(spacings) == 6644
    assert all(int(r["coefficient"]) > 0 for r in spacings)
    thresholds = {r["quantity"]: 2*int(r["base"])+1 for r in spacings if r["order"] == "0"}
    assert [thresholds[f"g27-g{i}"] for i in range(1,27)] == [
        *([1003]*8), 1029, 1061, 1091, 1123, 1153, 1183, 1215, 1245, 1275,
        1305, 1335, 1365, 1395, 1425, 1453, 1483, 1513, 1543]

    boundary = {int(r["arms"]): r for r in read("boundaries")}
    for arms, key, exponent, lower in [
            (1001, "E_endpoint_minus_abs_E2", 9, -615), (1003, "E_endpoint_minus_abs_E2", 9, 1384),
            (1541, "g27_minus_g26", 12, -3), (1543, "g27_minus_g26", 12, 9)]:
        value = Fraction(boundary[arms][key]) * 10**exponent
        assert Fraction(lower,1000) < value < Fraction(lower+1,1000)
    print("Quadrants: 66,330 positive and 92,074 zero coefficients.")
    print("Translated rows: 2,752,526 positive and 6,688 zero coefficients.")
    print("Shifted numerator/denominator: 37 and 41 positive coefficients.")
    print("52 spacing polynomials: all 6,644 coefficients positive; all 26 crossing bases agree.")
    print("Four strict rational enclosures verified.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable Python assertions.")
    check()

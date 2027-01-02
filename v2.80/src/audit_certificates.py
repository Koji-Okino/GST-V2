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
    assert counts(quadrants) == (74550, 103534)

    translated = read("translated_rows")
    assert [(int(r["s"]), r["sign"]) for r in translated] == [
        (s, sign) for s in range(4, LARGE) for sign in "+-"]
    for r in translated:
        s, base = int(r["s"]), int(r["base"])
        assert base == max(THRESHOLD, (s+30)//2)
        assert int(r["constant_sign"]) == int(r["sign"] == "+" or s != 2*base-29)
    assert counts(translated) == (2968623, 6923)

    shifted = read("shifted_gap")
    assert [(r["polynomial"], int(r["power"])) for r in shifted] == [
        (key, i) for key, degree in [("numerator", 38), ("denominator", 42)]
        for i in range(degree+1)]
    assert all(int(r["coefficient"]) > 0 for r in shifted)
    assert [int(shifted[i]["coefficient"]) for i in (38, -1)] == [65011712, 16777216]

    spacings = read("spacings")
    sizes = Counter(r["quantity"] for r in spacings)
    assert len(sizes) == 56 and len(spacings) == 7687
    assert all(int(r["coefficient"]) > 0 for r in spacings)
    thresholds = {r["quantity"]: 2*int(r["base"])+1 for r in spacings if r["order"] == "0"}
    assert [thresholds[f"g29-g{i}"] for i in range(1,29)] == [
        *([1075]*8), 1085, 1117, 1149, 1179, 1211, 1241, 1271, 1301, 1333, 1363,
        1393, 1423, 1453, 1483, 1513, 1541, 1571, 1601, 1631, 1659]
    assert thresholds["g29"] == 1075
    assert all(thresholds[f"T{r}_{29-r}"] == 1075 for r in range(2,29))

    boundary = {int(r["arms"]): r for r in read("boundaries")}
    for arms, key, exponent, lower in [
            (1073, "E_endpoint_minus_abs_E2", 9, -1118), (1075, "E_endpoint_minus_abs_E2", 9, 508),
            (1657, "g29_minus_g28", 15, -7656), (1659, "g29_minus_g28", 15, 872)]:
        value = Fraction(boundary[arms][key]) * 10**exponent
        assert Fraction(lower,1000) < value < Fraction(lower+1,1000)
    print("Quadrants: 74,550 positive and 103,534 zero coefficients.")
    print("Translated rows: 2,968,623 positive and 6,923 zero coefficients.")
    print("Shifted numerator/denominator: 39 and 43 positive coefficients.")
    print("56 spacing polynomials: all 7,687 coefficients positive; all 28 crossing bases agree.")
    print("Four strict rational enclosures verified.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable Python assertions.")
    check()

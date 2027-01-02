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
    assert counts(quadrants) == (70380, 97720)

    translated = read("translated_rows")
    assert [(int(r["s"]), r["sign"]) for r in translated] == [
        (s, sign) for s in range(4, LARGE) for sign in "+-"]
    for r in translated:
        s, base = int(r["s"]), int(r["base"])
        assert base == max(THRESHOLD, (s+29)//2)
        assert int(r["constant_sign"]) == int(r["sign"] == "+" or s != 2*base-28)
    assert counts(translated) == (2758920, 6670)

    shifted = read("shifted_gap")
    assert [(r["polynomial"], int(r["power"])) for r in shifted] == [
        (key, i) for key, degree in [("numerator", 37), ("denominator", 41)]
        for i in range(degree+1)]
    assert all(int(r["coefficient"]) > 0 for r in shifted)
    assert [int(shifted[i]["coefficient"]) for i in (37, -1)] == [4063232, 1048576]

    spacings = read("spacings")
    sizes = Counter(r["quantity"] for r in spacings)
    assert len(sizes) == 54 and len(spacings) == 7156
    assert all(int(r["coefficient"]) > 0 for r in spacings)
    thresholds = {r["quantity"]: 2*int(r["base"])+1 for r in spacings if r["order"] == "0"}
    assert [thresholds[f"g28-g{i}"] for i in range(1,28)] == [
        *([1039]*8), 1057, 1089, 1119, 1151, 1181, 1213, 1243, 1273, 1303,
        1333, 1363, 1393, 1423, 1453, 1483, 1513, 1543, 1571, 1601]
    assert thresholds["g28"] == 1039
    assert all(thresholds[f"T{r}_{28-r}"] == 1039 for r in range(2,28))

    boundary = {int(r["arms"]): r for r in read("boundaries")}
    for arms, key, exponent, lower in [
            (1037, "E_endpoint_minus_abs_E2", 9, -896), (1039, "E_endpoint_minus_abs_E2", 9, 903),
            (1599, "g28_minus_g27", 15, -5731), (1601, "g28_minus_g27", 15, 4443)]:
        value = Fraction(boundary[arms][key]) * 10**exponent
        assert Fraction(lower,1000) < value < Fraction(lower+1,1000)
    print("Quadrants: 70,380 positive and 97,720 zero coefficients.")
    print("Translated rows: 2,758,920 positive and 6,670 zero coefficients.")
    print("Shifted numerator/denominator: 38 and 42 positive coefficients.")
    print("54 spacing polynomials: all 7,156 coefficients positive; all 27 crossing bases agree.")
    print("Four strict rational enclosures verified.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable Python assertions.")
    check()

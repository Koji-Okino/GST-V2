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
    assert counts(quadrants) == (78840, 109516)

    translated = read("translated_rows")
    assert [(int(r["s"]), r["sign"]) for r in translated] == [
        (s, sign) for s in range(4, LARGE) for sign in "+-"]
    for r in translated:
        s, base = int(r["s"]), int(r["base"])
        assert base == max(THRESHOLD, (s+31)//2)
        assert int(r["constant_sign"]) == int(r["sign"] == "+" or s != 2*base-30)
    assert counts(translated) == (3186007, 7175)

    shifted = read("shifted_gap")
    assert [(r["polynomial"], int(r["power"])) for r in shifted] == [
        (key, i) for key, degree in [("numerator", 39), ("denominator", 43)]
        for i in range(degree+1)]
    assert all(int(r["coefficient"]) > 0 for r in shifted)
    assert [int(shifted[i]["coefficient"]) for i in (39, -1)] == [8126464, 2097152]

    spacings = read("spacings")
    sizes = Counter(r["quantity"] for r in spacings)
    assert len(sizes) == 58 and len(spacings) == 8237
    assert all(int(r["coefficient"]) > 0 for r in spacings)
    thresholds = {r["quantity"]: 2*int(r["base"])+1 for r in spacings if r["order"] == "0"}
    assert [thresholds[f"g30-g{i}"] for i in range(1,30)] == [
        *([1111]*8), 1113, 1145, 1177, 1207, 1239, 1269, 1299, 1331, 1361, 1391,
        1421, 1451, 1481, 1511, 1541, 1571, 1601, 1631, 1659, 1689, 1719]
    assert thresholds["g30"] == 1111
    assert all(thresholds[f"T{r}_{30-r}"] == 1111 for r in range(2,30))

    boundary = {int(r["arms"]): r for r in read("boundaries")}
    for arms, key, exponent, lower in [
            (1109, "E_endpoint_minus_abs_E2", 9, -1293), (1111, "E_endpoint_minus_abs_E2", 9, 181),
            (1717, "g30_minus_g29", 15, -1660), (1719, "g30_minus_g29", 15, 5450)]:
        value = Fraction(boundary[arms][key]) * 10**exponent
        assert Fraction(lower,1000) < value < Fraction(lower+1,1000)
    print("Quadrants: 78,840 positive and 109,516 zero coefficients.")
    print("Translated rows: 3,186,007 positive and 7,175 zero coefficients.")
    print("Shifted numerator/denominator: 40 and 44 positive coefficients.")
    print("58 spacing polynomials: all 8,237 coefficients positive; all 29 crossing bases agree.")
    print("Four strict rational enclosures verified.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable Python assertions.")
    check()

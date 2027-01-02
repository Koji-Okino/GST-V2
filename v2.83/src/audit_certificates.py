"""Check the completeness, endpoint cases and signs of the serialized proof tables."""
import csv
from collections import Counter
from fractions import Fraction
from certificate import CORNERS, LARGE, OFFSET, ROOT, THRESHOLD
from runner import DEGREE


def records(name):
    with (ROOT / name).open(encoding="ascii", newline="") as stream:
        return list(csv.DictReader(stream, delimiter="\t"))


def sign_totals(rows):
    return tuple(sum(int(row[field]) for row in rows) for field in ("positive", "zero"))


def audit():
    quadrants = records("data/quadrants.tsv")
    keys = [(int(r["a"]), int(r["h"]), r["sign"], int(r["t"])) for r in quadrants]
    assert keys == [(a,h,sign,t) for a,h in CORNERS for sign in "+-" for t in range(DEGREE+1)]
    assert all(int(r["positive"])+int(r["zero"]) == DEGREE+1 for r in quadrants)
    assert sign_totals(quadrants) == (87780,121984)

    translated = records("data/translated_rows.tsv")
    assert [(int(r["s"]),r["sign"]) for r in translated] == [
        (s,sign) for s in range(4,LARGE) for sign in "+-"]
    for r in translated:
        s,base = int(r["s"]),int(r["base"])
        assert base == max(THRESHOLD,(s+OFFSET+1)//2)
        assert int(r["constant_sign"]) == int(r["sign"]=="+" or s!=2*base-OFFSET)
    assert sign_totals(translated) == (4618335,8759)
    zeros = [r for r in translated if r["constant_sign"]=="0"]
    linear = records("verification/endpoint_linear.tsv")
    assert len(zeros) == len(linear) == 463
    for row,proof in zip(zeros,linear):
        assert all(row[k]==proof[k] for k in ("s","base","sign"))
        assert row["sha256"] == proof["row_sha256"]
        assert int(proof["constant"])==0 and int(proof["linear"])>0

    gap = records("data/shifted_gap.tsv")
    assert [(r["polynomial"],int(r["power"])) for r in gap] == [
        (label,i) for label,n in [("numerator",42),("denominator",46)] for i in range(n)]
    assert all(int(r["coefficient"])>0 for r in gap)
    assert [int(gap[i]["coefficient"]) for i in (41,-1)] == [16252928,4194304]
    span = records("data/span_two.tsv")
    assert Counter((r["sign"],r["polynomial"]) for r in span) == {
        ("+","numerator"):41,("+","denominator"):43,("-","numerator"):40,("-","denominator"):42}
    assert all(int(r["coefficient"])>0 for r in span)

    spacings = records("data/spacings.tsv")
    bases={r["quantity"]:2*int(r["base"])+1 for r in spacings if r["order"]=="0"}
    assert (len(bases),len(spacings)) == (62,9394)
    assert all(int(r["coefficient"])>0 for r in spacings)
    assert bases["g32"]==1185 and all(bases[f"T{r}_{32-r}"]==1185 for r in range(2,32))
    assert [bases[f"g32-g{i}"] for i in range(1,32)] == [1185]*9 + [
        1201,1233,1263,1295,1325,1357,1387,1417,1449,1479,1509,1539,1569,1599,1629,
        1659,1689,1717,1747,1777,1807,1835]
    b = {int(r["arms"]):r for r in records("data/boundaries.tsv")}
    assert set(b)=={1183,1185,1833,1835}
    assert Fraction(b[1183]["E_endpoint_minus_abs_E2"])<0<Fraction(b[1185]["E_endpoint_minus_abs_E2"])
    assert Fraction(b[1833]["g32_minus_g31"])<0<Fraction(b[1835]["g32_minus_g31"])
    print("Four 229 by 229 grids, 4148 translated rows, 463 endpoint linear coefficients verified.")
    print("Reduced gap and span-two coefficients positive. All 62 spacing polynomials and crossing bases verified.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable Python assertions.")
    audit()

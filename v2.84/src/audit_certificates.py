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
    assert sign_totals(quadrants) == (92430,128470)

    translated = records("data/translated_rows.tsv")
    assert [(int(r["s"]),r["sign"]) for r in translated] == [
        (s,sign) for s in range(4,LARGE) for sign in "+-"]
    for r in translated:
        s,base = int(r["s"]),int(r["base"])
        assert base == max(THRESHOLD,(s+OFFSET+1)//2)
        assert int(r["constant_sign"]) == int(r["sign"]=="+" or s!=2*base-OFFSET)
    assert sign_totals(translated) == (5340968,9462)
    zeros = [r for r in translated if r["constant_sign"]=="0"]
    linear = records("verification/endpoint_linear.tsv")
    assert len(zeros) == len(linear) == 526
    for row,proof in zip(zeros,linear):
        assert all(row[k]==proof[k] for k in ("s","base","sign"))
        assert row["sha256"] == proof["row_sha256"]
        assert int(proof["constant"])==0 and int(proof["linear"])>0

    gap = records("data/shifted_gap.tsv")
    assert [(r["polynomial"],int(r["power"])) for r in gap] == [
        (label,i) for label,n in [("numerator",43),("denominator",47)] for i in range(n)]
    assert all(int(r["coefficient"])>0 for r in gap)
    assert [int(gap[i]["coefficient"]) for i in (42,-1)] == [260046848,67108864]
    span = records("data/span_two.tsv")
    assert Counter((r["sign"],r["polynomial"]) for r in span) == {
        ("+","numerator"):42,("+","denominator"):44,("-","numerator"):41,("-","denominator"):43}
    assert all(int(r["coefficient"])>0 for r in span)

    spacings = records("data/spacings.tsv")
    bases={r["quantity"]:2*int(r["base"])+1 for r in spacings if r["order"]=="0"}
    assert (len(bases),len(spacings)) == (64,10001)
    assert all(int(r["coefficient"])>0 for r in spacings)
    assert bases["g33"]==1221 and all(bases[f"T{r}_{33-r}"]==1221 for r in range(2,33))
    assert [bases[f"g33-g{i}"] for i in range(1,33)] == [1221]*9 + [
        1229,1261,1293,1323,1355,1385,1415,1447,1477,1507,1537,1567,1597,
        1627,1657,1687,1717,1747,1777,1807,1835,1865,1895]
    b = {int(r["arms"]):r for r in records("data/boundaries.tsv")}
    assert set(b)=={1219,1221,1893,1895}
    assert Fraction(b[1219]["E_endpoint_minus_abs_E2"])<0<Fraction(b[1221]["E_endpoint_minus_abs_E2"])
    assert Fraction(b[1893]["g33_minus_g32"])<0<Fraction(b[1895]["g33_minus_g32"])
    print("Four 235 by 235 grids, 4468 translated rows, 526 endpoint linear coefficients verified.")
    print("Reduced gap and span-two coefficients positive. All 64 spacing polynomials and crossing bases verified.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable Python assertions.")
    audit()

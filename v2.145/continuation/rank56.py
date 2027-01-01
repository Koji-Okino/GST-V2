"""Compare every span at the last failure and at every size up to the ray."""
import csv
import sys
from pathlib import Path

from exact_rows import errors
from pc_limit import limit_pc

HEADER = ("arms", "rank", "candidate_span", "candidate_rank", "span_two_rank",
          "strict_prefix", "candidate_minus_two_numerator", "candidate_minus_two_denominator")
DATA = Path(__file__).resolve().parents[1] / "data" / "rank_windows.tsv"


def window(m, rank):
    row = list(errors(m))
    values = list(map(abs, row))
    candidate = len(row) - rank + 1
    maximum = -1
    prefix = len(row)
    for span, value in enumerate(values, start=1):
        if value <= maximum:
            prefix = len(row) - span
        maximum = max(maximum, value)
    diff = values[candidate-1] - values[1]
    def strict_rank(index):
        target = values[index]
        if values.count(target) != 1:
            raise ArithmeticError("Tied witness")
        return 1 + sum(x > target for x in values)
    return (2*m+1, rank, candidate, strict_rank(candidate-1), strict_rank(1),
            prefix, diff.numerator, diff.denominator)


def main():
    limit_pc()
    cases = [(m, 56) for m in range(1007,1013)]
    from direct_rows import direct
    for m,_ in cases:
        assert list(direct(m)) == list(errors(m)), m
    print("Direct sums match moment calculations at all 12,096 spans.")
    rows = [window(m, rank) for m, rank in cases]
    assert all(r[3:6] == (57,56,55) for r in rows[:3])
    assert all(r[3:5] == (56,57) for r in rows[3:])
    assert all(row[5] == 56 for row in rows[3:])
    assert rows[2][-2] < 0 < rows[3][-2]
    if sys.argv[1:] == ["--write"]:
        with DATA.open("w", newline="", encoding="ascii") as f:
            w = csv.writer(f, delimiter="\t", lineterminator="\n")
            w.writerow(HEADER)
            w.writerows(rows)
    else:
        with DATA.open(encoding="ascii",newline="") as f:
            reader = csv.reader(f,delimiter="\t")
            assert tuple(next(reader)) == HEADER
            assert rows == [tuple(map(int,r)) for r in reader]
    print("All-span scan verified. Last failure at 2019 arms, success at 2021, 2023 and 2025.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    main()

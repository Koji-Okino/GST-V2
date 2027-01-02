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
    cases = [(700,39),(701,39),(718,40),(719,40)]
    cases.extend((m,41) for m in range(736,750))
    rows = [window(m, rank) for m, rank in cases]
    for m, rank, candidate_rank, two in [(700,39,40,39),(701,39,39,40),
                                           (718,40,41,40),(719,40,40,41),
                                           (736,41,42,41),(737,41,41,42)]:
        row = rows[cases.index((m, rank))]
        assert row[3:5] == (candidate_rank,two)
    assert rows[4][5] == 40 and all(row[5] >= 41 for row in rows[5:])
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
    print("All-span scan verified. Last failure at 1473 arms, success at 1475 through 1499.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    main()

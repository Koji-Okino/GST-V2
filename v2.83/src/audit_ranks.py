"""Reconstruct rankings directly from first-cut chord weights at the four boundary stars."""
import argparse
import csv
from pathlib import Path
from fractions import Fraction
from math import factorial
from certificate import ROOT
from correction import coefficient
from gap import first_order
from rankings import discrepancies
from span_weight import weight

def audit():
    total=0
    for m in (591,592,916,917):
        C=factorial(2*m)//2**m
        # The first-cut expression uses orders d, d-1 and d-2. Build
        # successive falling-factorial columns by (n)_d=(n)_(d-1)(n-d+1).
        columns = {0: [1] * (2*m+1)}
        for d,z,a,e in discrepancies(m):
            columns[d] = [value * (n-d+1) for n,value in enumerate(columns[d-1])]
            columns.pop(d-3, None)
            def falling(n, order):
                return columns[order][n]
            t=Fraction(d+3,2*m)
            alt_z=2*m*(first_order(m,d)-Fraction(weight(2*m+1,d,falling=falling),C))
            alt_a=(t/(2-t))**2-(coefficient(t)+Fraction(d==1,2))/m
            assert (alt_z,alt_a,alt_a-alt_z)==(z,a,e)
            total+=1
    print(f"First-cut weights agree at all {total} boundary size/span pairs.")
def check_prior(path):
    with path.open(encoding="ascii", newline="") as stream:
        prior = {int(r["arms"]): r for r in csv.DictReader(stream, delimiter="\t")}
    with (ROOT / "data/rankings.tsv").open(encoding="ascii", newline="") as stream:
        current = {int(r["arms"]): r for r in csv.DictReader(stream, delimiter="\t")}
    sizes = range(1185, 1778, 2)
    for k in sizes:
        for rank in range(1, 34):
            column = f"rank{rank}"
            assert prior[k][column] == current[k][column] == str(k-3-rank)
    print(f"All 33 leading widths agree with v2.82 at each of {len(sizes)} odd sizes, 1185 to 1777.")

if __name__ == "__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--prior-rankings",type=Path,help="also check the v2.82 rankings.tsv")
    args=p.parse_args()
    audit()
    if args.prior_rankings:
        check_prior(args.prior_rankings)

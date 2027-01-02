"""Evaluate the recorded floor laws against the historical list and the new calculation."""
import argparse
import csv
from collections import Counter
from hashlib import sha256
from pathlib import Path
from certificate import ROOT

RANKS = (493,529,567,603,639,675,711,747,785,821,857,893,929,967,1003,1039,1075,1111,1149,1185)
GAPS = (721,779,839,897,955,1015,1073,1131,1191,1249,1307,1367,1425,1483,1543,1601,1659,1719,1777,1835)
SOURCES = {
    "GST_v2.84_predictions_01.md": (4037,"3f0d44c58b9c9e37db9159a7941aec5250b4ff2cb3b75c283c7af530f32417aa"),
    "GST_v2.84_predictions_01_addendum_ja.md": (3355,"5ba330ef66421e629181e0eecdffa08729b226d01c4b73f692e3987d8f769093"),
}

def read_table(name):
    with (ROOT/"data"/name).open(encoding="ascii",newline="") as stream:
        return list(csv.DictReader(stream,delimiter="\t"))

def score(label, first, history, new, laws):
    for a,b,c in laws:
        predicted = lambda j: 2*((a*j-b)//c)+1
        misses = [j for j,v in enumerate(history,first) if predicted(j)!=v]
        extra=predicted(first+len(history))
        print(f"{label} ({a}n-{b})/{c}: {len(history)-len(misses)}/20; "
              f"misses {misses}; next {extra}; observed {new}; "
              f"total {20-len(misses)+int(extra==new)}/21")

def main(source_dir=None):
    if source_dir is not None:
        for name,(size,digest) in SOURCES.items():
            raw=(source_dir/name).read_bytes()
            assert (len(raw),sha256(raw).hexdigest())==(size,digest)
            print(name,size,digest)
    rankings=read_table("rankings.tsv")
    failures=[int(r["arms"]) for r in rankings if any(
        r[f"rank{i}"]!=str(int(r["arms"])-3-i) for i in range(1,35))]
    rank=max(failures)+2
    assert rank<int(rankings[-1]["arms"])
    gap_records=read_table("gap_orders.tsv")
    first_gap=next(int(r["arms"]) for r in gap_records if all(
        int(r[f"position{i}"])==i for i in range(1,34)))
    assert (rank,first_gap)==(1221,1895)
    score("rank",14,RANKS,rank,((91,42,5),(164,81,9),(200,86,11)))
    score("gap",13,GAPS,first_gap,((88,63,3),(293,200,10),(323,239,11)))
    coeff=read_table("shifted_gap.tsv")
    counts=Counter(r["polynomial"] for r in coeff)
    assert counts=={"numerator":43,"denominator":47}
    assert all(int(r["coefficient"])>0 for r in coeff)
    print("Reduced translated coefficients: 43 numerator, 47 denominator, all positive.")

if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--sources",type=Path,help="directory containing the two original forecast records")
    main(parser.parse_args().sources)

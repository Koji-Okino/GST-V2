"""Regression checks for the 217-arm rotation in the timing theorem and TIMING217.md."""
from pathlib import Path
from tempfile import TemporaryDirectory
import csv
import math
import json,sys
from budget import cap
from weights217 import query

ROOT = Path(__file__).resolve().parent


def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    cap()
    assert sys.argv[1:] in ([], ['--write'])
    n = 217
    with (ROOT / 'data/arcs.tsv').open(encoding='ascii', newline='') as table:
        arcs = {(int(row['tail']), int(row['head'])): int(row['weight'])
                for row in csv.DictReader(table, delimiter='\t')}
    assert len(arcs) == n * (n - 2)
    # Derive the inverse relabelling by walking the ordered rim from b.
    # Check the formula for both endpoints of every optional arc.
    count = 0
    rim = list(range(n))
    for b in rim:
        rank = {v: i for i, v in enumerate(rim[b:] + rim[:b])}
        assert len(rank) == n
        for u, v in arcs:
            edge = rank[u], rank[v]
            assert edge == ((u - b) % n, (v - b) % n) and edge in arcs
            count += 1
    assert count == n * len(arcs)
    report = dict(arms=n, optional_arcs=len(arcs), start_arc_pairs=count)
    data = (json.dumps(report,indent=2)+'\n').encode('ascii')
    target = ROOT/'data/rotation141.json'
    if sys.argv[1:]:target.write_bytes(data)
    else:assert target.read_bytes() == data
    print('PASS cyclic relabelling for', n, 'starts and', len(arcs), 'arcs:', count, 'pairs')
    # A fixed singleton crosses the seam for some b. Include a duplicate
    # in the file to exercise the set convention in the actual pool reader.
    base = 3 * (math.factorial(n - 1) // (1 << 108))
    with TemporaryDirectory() as tmp:
        path = Path(tmp) / 'pool.tsv'
        path.write_text('tail\thead\n0\t2\n0\t2\n', encoding='ascii')
        for b in (0, 1, 2, 3, 108, 214, 215, 216):
            order = rim[b:] + rim[:b]
            assert query(path, b) == base + arcs[order.index(0), order.index(2)]
        print('PASS pool reader on eight starts including 215 and 216, with a duplicate arc')
        path.write_text('tail\thead\n215\t0\n216\t1\n2\t216\n0\t215\n', encoding='ascii')
        for b in (1, 215, 216):
            order = rim[b:] + rim[:b]
            rel = [(order.index(u), order.index(v)) for u, v in ((215,0),(216,1),(2,216),(0,215))]
            assert query(path,b) == base + sum(arcs[e] for e in rel)
        print('PASS three multi-arc wraparound queries')


if __name__ == '__main__':
    main()

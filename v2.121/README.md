# Generative Structural Theory v2.121

**Optimal First Queries for All Error Budgets in 78 Interval Repertoires, a Single Ternary Node at Two Errors, and Shortest-Chain Counts for Every 177-Arm Pool**

Koji Okino · SD Lab LLC · 7 December 2026 · DOI 10.5281/zenodo.24860240

Start with GST_v2.121_EN.pdf. The source is GST_v2.121_EN.tex. PROOF_ja.md gives the Japanese proof with the same theorem numbers and a shorter section structure. The prior v2.120 proof is used for the experiment, the unrestricted optimum, the constant-cost erasure reduction, the weighted continuation, and the rank and timing formulas.

## Main result

Let U be the 21 types that appear in at least one minimum repertoire of 17 interval types. Exactly 78 subsets of U separate the 42 classes. Every one of them achieves the mixed optimum. If the prescribed start belongs to the repertoire, its excess cost is zero or one call. At two errors every start is optimal. At three or more only type 99, where present, costs an extra call. At two errors this type requires just one ternary node in the ordered middle-range tree, and two of the ten ternary types can individually supply that node.

## Files

| File | Purpose |
|---|---|
| GST_v2.121_EN.pdf, GST_v2.121_EN.tex, PROOF_ja.md | English paper, LaTeX source and Japanese proof |
| ZENODO.txt, CHECKS.txt, checks/full121.log | Repository metadata, computational notes and full verification transcript |
| classify121.py, data/starts121.json | All 78 sets, representative indices, usable binary cuts and four lists of optimal starts per set |
| certify121.py, data/extra23.tsv | Direct integer and normalized edge checks for the new table |
| build121.cpp | Optional heuristic that discovers the new table |
| bridge121.py | Binary and single-node recursions, enumeration of all 25,354 possible placement states and expanded trees |
| checks/volumes121.py | Direct check of the two eight-call volume obstructions in Section 7 |
| lower121.py, data/lower121.json | Obstruction after the 21-label response to type 99 |
| play121.py, checks/paths121.py | Decoder, binary words and interval trace enumeration |
| rank71.py, ray71.mjs | Boundary and infinite comparison checks |
| TIMING177.md, weights177.py, data/arcs.tsv | Timing formulas, all arc weights and chosen-pool evaluation |
| pool177.mjs, expanded177.mjs, decode177.py | Profile generation and two complete streams |
| verify121.py, SHA256SUMS.txt | Launcher and exact file manifest |

## Replay

Use 64-bit Python 3.10 or later with assertions enabled. Full replay also needs Node.js 18 or later. No third-party Python package is required. Run in a fresh extraction.

~~~text
python -B verify121.py --manifest-only
python -B verify121.py --quick
python -B verify121.py
~~~

Quick mode replays old and new strategy certificates and lower bounds, all repertoire classifications, the single-node dynamic program, seeded tests, history and weight checks. It reads the saved rank and digest summaries. The full command also enumerates paths, rebuilds the prior comparison rules, recomputes the rank and generates the two timing streams in chunks. The infinite comparison and the two complete streams can take several minutes each. Keep generated output and logs outside the extraction so that the strict manifest test remains meaningful.

On Windows the launcher requires a Job Object limiting the process tree to 27,500,000,000 bytes. On Linux it caps each process at this or a tighter inherited address-space limit. Use the launcher for Node stages. The streams occupy bounded chunks and need no expanded disk file. The optional C++ search is outside the standard verification and is unnecessary to check the proof.

Run python -B checks/volumes121.py separately to reconstruct the two masks and middle-child volumes of Section 7 directly from the endpoint strings. This supplements the two recursions and the placement test in the launcher.

## Paper source

Compile GST_v2.121_EN.tex twice with pdfLaTeX in a separate working directory. The source uses Latin Modern, MathPazo, AMS math and symbols, microtype, booktabs, xcolor, fancyhdr, geometry and hyperref. The compiled paper in this archive is the same file as the standalone English PDF. Neither LaTeX nor a C++ compiler is needed for verification.

## Examples

~~~text
python -B play121.py --palette 0 --first 99 --errors 2 --erasures 0 --target 25
python -B play121.py --palette 0 --first 99 --errors 3 --erasures 0 --target 25
python -B weights177.py --pool pool.tsv --start 0
~~~

The first two commands simulate truthful replies and show worst-case guarantees of 12 and 16 calls. Repertoires 0–13 retain v2.120 numbering. Repertoires 14–77 follow in increasing size, then lexicographic order. The four start lists are for e=0,1,2,≥3. Call play121.play(p,e,u,first,read) for adversarial trials. The callback receives a type and a tuple of registered endpoint strings, and returns an ordinary symbol or None for an erasure. Early stopping is allowed. For a suboptimal start the decoder deliberately ignores the first call and proceeds at type 91. Input pools use tab-separated tail and head columns with leaf labels from 0 to 176. Duplicate arcs count once.

To reproduce the optional heuristic in a separate Linux working copy, run the following from its root. The program reads data/rules23.tsv. The exact verifier is authoritative if a compiler changes the heuristic tie ordering.

~~~text
g++ -std=c++17 -O3 build121.cpp -o ../build121
(ulimit -v 2000000 && ../build121 > ../rebuilt.tsv)
cmp ../rebuilt.tsv data/extra23.tsv
~~~

Earlier numbered files supply inherited computations. Use the launcher above for this version. Older standalone options may expect historical data. The verification uses only the contents of this distribution.

Copyright 2026 Koji Okino. Creative Commons Attribution 4.0 International.

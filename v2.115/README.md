# Generative Structural Theory v2.115 — Counting Exceptional Denominators, Moments of Indistinguishable History Counts, Optimal Fixed and Adaptive Observations, and Shortest-Chain Counts for Every 165-Arm Pool

Koji Okino · SD Lab LLC · ORCID 0009-0003-9273-9813 · 6 December 2026  
DOI 10.5281/zenodo.24850341

The English paper is GST_v2.115_EN.pdf. Its source is source/paper.tex. PROOF_en.md and PROOF_ja.md give the English text and the Japanese proof. ZENODO.txt contains the record fields. REPLAY.txt records the combined numerical run. PROVENANCE.txt identifies its inputs and which comparisons were performed.

Theorems 1–2 apply to four equivalence relations on histories. Theorem 3 counts eventual indexed increment collisions only. Theorems 4–5 restrict the query problem to 70 prefixes with one known tail. Theorems 6–7 concern the rank and the 165-arm shortest-chain calculation.

## Try the decision trees

The experiment presupposes the known indexed tail (B,a,j) = (354,1,0), hence one of 70 possible histories. A query reads one value at the requested index. The trees identify one of 42 distinguishable classes. They cannot distinguish members of the same class. Do not combine different query types within a run.

    python -B query115.py delta --simulate 485
    python -B query115.py count --simulate 719
    python -B query115.py interval --simulate 501991
    python -B query115.py --test

Omit --simulate and its argument to enter actual values interactively. Enter a single integer for delta or count, or two integers separated by a comma for interval. For the target class only, checking that the increments at 2 and 2122 are 0 and 1 already suffices. Use the trees for the general 42-way problem.

## Reproduction

Extract all files. Use 64-bit Python 3.10+ with assertions enabled, and Node.js 18+ for full mode. The Python replay needs only the standard library. On Windows the launcher enforces the 27,500,000,000-byte job limit. Run one command at a time. No expanded 24.8 GB file is written.

    python -B verify.py --quick
    python -B verify.py

Quick mode checks SHA-256, the entire census by the divisor algorithm, the target classification, optimal query designs from stored changes, all three trees using actual values, finite rank comparisons, the saved ray summary and the 165-arm timing integers. Full mode also rebuilds all 1,331,200 interval evaluations, the two-quadrant certificate, the profiles and both stream digests. To include byte comparisons with the 163-arm tables, set GST_OLD_DATA to the absolute path of the extracted v2.114 data folder. Without it, the old table digests are checked. The recorded full run used both GST_OLD_DATA and GST_CPP=1. The latter requests a direct C++ census using g++ with GNU C++17 support. Without it the Python audit still checks every census outcome. In full mode cross115.py also checks the covering modulo 601 and the lower and upper bounds of every finite interval via integer quadratic tests. No external review is asserted.

To repeat both optional checks from PowerShell with the earlier distribution extracted, set $env:GST_CPP = "1" and $env:GST_OLD_DATA to the absolute path of its data directory before running the full command. The default run can be made without the old distribution or a compiler.

For the paper run XeLaTeX twice on source/paper.tex, preferably with a separate output directory. The fonts are P052, Open Sans, DejaVu Sans Mono and Latin Modern Math. The PDF in this package is the issued copy. Different PDF serialization can change its checksum without changing the page images.

## Evidence

- data/census115.tsv lists all 64,361 denominators not resolved by the old sufficient condition. Positive s values are a witness pair. Zeros denote uniqueness. The last two columns describe the direct search effort, not class sizes. census115.cpp is an optional GNU C++17 generator for this fixed range. To re-create its output on Linux use g++ -O3 -std=c++17 census115.cpp -o census115 and ./census115 > new.tsv, then compare new.tsv with the supplied TSV. The default Python audit uses divisor enumeration, modular inverses and an exhaustive residue check for negative rows. It needs no compiler.
- full115.py tests equality to the target by subtracting the eventual count difference. Its deviation index concerns widths relative to that constant. The first actual increment mismatch is in design115.json. The two histograms answer different questions.
- probes115.py reconstructs the 70 histories from the phase, certifies cutoffs and stores changes relative to the reference in collision113.model. Endpoints and counts are piecewise constant offsets, with entries at the start of each run. Increment offsets are zero except at the listed indices. Each row includes the first index from which the certified constant offsets are used.
- design115.py reduces the resulting columns to partitions. For fixed queries it solves the exact pair-separation problem by include/exclude recursion. For adaptive queries it minimizes worst-case depth over all possible first splits of every reachable subset. The corresponding JSON contains fixed examples and decision trees with branches labelled by actual observations. Only for increments does the report count actual optimal index sets, in addition to sets of partitions.
- data/rank65.json gives exact margins, spans65.json identifies signed rows and ray65.json records the integer signs. The Python and Node.js timing calculations share mathematical inputs. Use python -B weights.py --pool pool.tsv --start 7 for a tab-separated list of optional arcs with columns tail and head, labelled 0 through 164. Exclude loops and directed rim arcs.
- The baseline107 tree and earlier supporting modules are inherited from GST v2.114. Old standalone entry points may need data from their original releases.

© 2026 Koji Okino · Creative Commons Attribution 4.0 International (https://creativecommons.org/licenses/by/4.0/).

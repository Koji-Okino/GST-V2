# Generative Structural Theory v2.79

Koji Okino · SD Lab LLC · 2026-12-01 · ORCID 0009-0003-9273-9813  
Version DOI 10.5281/zenodo.24650758

Read **GST_v2.79_EN.pdf** for the three theorems. **PROOF_en.md** and **PROOF_ja.md** give the proofs in English and Japanese. **ZENODO_METADATA.txt** contains the title, description, keywords, references and creator fields.

## Query a fixed pool

Number the leaves from 0 through 92 in the direction of the initial cycle. Pass the arm count, starting leaf, and optional arcs in the original labels. Each invocation prints the exact number of shortest chains. All 93-arm queries have distance 47.

~~~sh
python src/pool.py 93 0
python src/pool.py 93 0 full
python src/pool.py 93 7 5,9 10,3
~~~

The first query selects the empty pool. The second selects every optional arc. In the third, subtracting start 7 modulo 93 sends the arcs to (91,2) and (3,89). Add their two weights to the empty-pool count. Each distinct arc contributes once. Named families are defined relative to the starting leaf.

## Numerical tables

The eleven TSV files use ASCII headers and LF line endings. All integers and fractions are exact.

| File in data/ | Data rows | Contents |
|:---|---:|:---|
| rankings.tsv | 799 | Top 30 distinct widths at every odd size from 5 through 1,601. A dash marks an unavailable rank. Where a following width exists, it is compared strictly with the last recorded width. |
| gap_orders.tsv | 282 | Increasing order of the 28 gaps from 1,039 through 1,601 arms. |
| boundaries.tsv | 4 | Signed differences for the endpoint and the last two gaps at 1,037, 1,039, 1,599 and 1,601 arms. |
| spans93.tsv | 89 | Exact scale, approximation and discrepancy for each interior width on 93 arms. |
| quadrants.tsv | 820 | Positive and zero counts and digest of each row of 205 mixed differences, at two corners and both signs. |
| translated_rows.tsv | 3,188 | Base, sign of the constant term, sign counts and row digest for both signs at every integer s from 4 through 1,597. |
| shifted_gap.tsv | 80 | Ordinary power coefficients of the reduced last-gap difference at m = 800 + y. |
| spacings.tsv | 7,156 | Bases and Newton coefficients for 54 gap and difference polynomials. |
| weights.tsv | 8,463 | Labelled optional arcs, families and shortest-chain weights at start zero. |
| timing.tsv | 9,148,503 | Every labelled introduction–removal count, including zeros. |
| pools.tsv | 6 | Sizes and exact counts for the empty, interior, one-boundary, forward, backward and full pools at start zero. |

The eleven tables occupy 1,230,642,272 bytes. Keeping the original tables and one regenerated set requires 2,461,284,544 bytes for the tables. The largest extracted file, **timing.tsv**, occupies 1,226,381,659 bytes. Extract and rebuild in a PC directory outside Drive sync. Keep individual files over 400 MB on the PC only. The PC computation ceiling is 27,500,000,000 bytes.

## Verify and reproduce

Use Python 3.10 or newer with SymPy and assertions enabled. Run the commands from the extracted package root. The first command uses GNU coreutils, available under WSL. The rebuild directory must be absent or empty.

~~~sh
sha256sum -c MANIFEST.sha256
python src/reproduce.py ../rebuild_v279
python src/endpoint.py
python src/audit_clearing.py
python src/audit_certificates.py
python src/check_tables.py
python src/audit_ranks.py
~~~

**reproduce.py** generates all eleven tables and compares the full bytes by SHA-256. **verification/regeneration.txt** gives the matched digests. **MANIFEST.sha256** covers every other file in this package.

**certificates.py** constructs every integer coefficient before summarizing it. At each quadrant and sign, its t-th row is indexed by the order of the h difference, and entries within the row are ordered by the a difference. The hash input for each nonnegative integer is a four-byte big-endian length followed by its minimal unsigned big-endian encoding (zero has length zero). The polynomial degree bound, coverage and strict witnesses are given in Section 3. The tables include the zero constant terms on the equality boundary.

**check_tables.py** checks every serialized timing entry, every arc sum, all six pool totals, and an explicit two-arc pool at every starting leaf. It also recovers all gap-order rows algebraically. **audit_ranks.py** independently reconstructs the discrepancies via first-cut weights at the four boundary stars. To check agreement with all 253 overlapping odd sizes, add the command-line option **--prior-rankings PATH** pointing to the v2.78 **data/rankings.tsv**.

The separate graph-state check requires a C++17 compiler supporting unsigned 128-bit integers and the GMP development library.

~~~sh
g++ -O3 -std=c++17 -D_GLIBCXX_ASSERTIONS src/state_check.cpp -lgmpxx -lgmp -o ../state_check279
python src/graph_audit.py ../state_check279
~~~

The comparison covers 32,239 distinct bins on 93 arms and all 2,370 bins on 5, 7, 9 and 11 arms. The family formulas and paired-slot enumeration also agree at every bin of the 4,186 backward arcs. Each check's scope and result appear in **verification/**.

## Rebuild the figure and paper

The figure requires Matplotlib. The typesetting source uses XeLaTeX, Latin Modern Roman, Latin Modern Sans and Latin Modern Math. Run from the package root, with the document output on the PC.

~~~sh
python src/plot_ranks.py figures/crossover.png
xelatex -jobname=GST_v2.79_EN src/paper.tex
xelatex -jobname=GST_v2.79_EN src/paper.tex
~~~

Font and graphics versions can affect the PDF and image bytes. The supplement adapts earlier GST distributions by Koji Okino under CC BY 4.0. Five version-specific references appear in the paper and in **ZENODO_METADATA.txt**.

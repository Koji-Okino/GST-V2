# Generative Structural Theory v2.78

Koji Okino · SD Lab LLC · 2026-12-01 · ORCID 0009-0003-9273-9813  
Version DOI 10.5281/zenodo.24629463

The English paper is **GST_v2.78_EN.pdf**. The two proof texts are **PROOF_en.md** and **PROOF_ja.md**. The publication fields are in **ZENODO_METADATA.txt**. The numerical results, code and executed checks are in **data/**, **src/** and **verification/**.

## Query the number of shortest chains

From the extracted package root, pass the arm count, the prescribed starting leaf, and the optional arcs in the original labels. The shortest distance for every 91-arm query is 46. Omitting arcs selects the empty pool. A named family uses labels relative to the starting leaf.

~~~sh
python src/pool.py 91 0
python src/pool.py 91 0 full
python src/pool.py 91 7 5,9 10,3
~~~

In the last example, rotation sends the two arcs to (89,2) and (3,87). The program adds their weights to the empty-pool count. Repeating an explicit arc counts it once. The empty and full counts have 126 and 129 decimal digits, respectively. Six exact examples appear in **pools.tsv**.

## Numerical tables

The eleven tab-separated files use an ASCII header and LF line terminators. Fractions are exact. A dash in the ranking table marks an unavailable rank.

| File in data/ | Data rows | What the rows contain |
|:---|---:|:---|
| rankings.tsv | 770 | Top 29 distinct spans at every odd size from 5 to 1,543. The last recorded rank is compared strictly to the following span whenever one exists. |
| gap_orders.tsv | 271 | Indices of the 27 gaps in increasing order at odd sizes from 1,003 to 1,543. |
| boundaries.tsv | 4 | Exact signed endpoint and gap differences at 1,001, 1,003, 1,541 and 1,543 arms. |
| spans91.tsv | 87 | The parameters and errors of every interior span on 91 arms. |
| quadrants.tsv | 796 | Sign counts and digest of each row of 199 mixed differences, at both corners for both signs. |
| translated_rows.tsv | 3,188 | Base, constant-term sign, sign counts and digest at both signs for each integer s from 4 through 1,597. |
| shifted_gap.tsv | 78 | Ordinary power coefficients after translating the reduced last-gap difference by m = 771 + y. |
| spacings.tsv | 6,644 | Bases and exact positive Newton coefficients of 52 spacing polynomials. |
| weights.tsv | 8,099 | Optional arcs, their families and shortest-chain weights at start zero. |
| timing.tsv | 8,382,465 | Counts at each labelled arc and each introduction–removal pair, including zeros. |
| pools.tsv | 6 | Shortest distances, sizes and chain counts for six fixed pools at start zero. |

The numerical tables occupy 1,097,024,280 bytes. A second full set brings this to 2,194,048,560 bytes. The largest file, **timing.tsv**, occupies 1,093,134,661 bytes. Keep the extracted directory and rebuild outputs on the PC outside its Drive sync folder. The supplied PC ceiling is 27,500,000,000 bytes. Keep individual files larger than 400 MB on the PC only.

## Reproduce and verify

Use Python 3.10 or newer with SymPy and assertions enabled. Run in the package root. The new rebuild directory must be empty or absent. The rebuild compares the complete bytes of every table by SHA-256.

~~~sh
sha256sum -c MANIFEST.sha256
python src/reproduce.py ../rebuild_v278
python src/endpoint.py
python src/audit_clearing.py
python src/audit_certificates.py
python src/check_tables.py
python src/audit_ranks.py
~~~

The two signs in **runner.py** use indices 0 for plus and 1 for minus. **certificates.py** checks each integer coefficient before summarizing it. Its row hashes encode each nonnegative integer by a four-byte big-endian length followed by the shortest unsigned big-endian representation. Zero has length zero. The bound on total degree and the strict witnesses are proved in Section 3 of the paper. **verification/regeneration.txt** records the digests from two executions of the generators. **MANIFEST.sha256** covers every other file in this package.

The graph-state enumeration requires a C++17 compiler with unsigned 128-bit integers and GMP. These commands also work under WSL with the GMP development package installed.

~~~sh
g++ -O3 -std=c++17 -D_GLIBCXX_ASSERTIONS src/state_check.cpp -lgmpxx -lgmp -o ../state_check278
python src/graph_audit.py ../state_check278
~~~

The graph-state calculation checks 30,863 distinct 91-arm bins as well as all 2,370 bins on 5, 7, 9 and 11 arms. The paired-slot and family formulas agree on every bin of the 4,005 backward arcs. **check_tables.py** compares every serialized timing entry and every arc sum, all six pool counts and an explicit two-arc pool at all 91 starts. **audit_ranks.py** recovers all 5,072 boundary discrepancies by first-cut weights. To repeat the table comparison with v2.77 over 241 odd sizes, pass the predecessor's **data/rankings.tsv** to **audit_ranks.py** using the option **--prior-rankings PATH**.

## Rebuild the paper

The figure requires Matplotlib. The paper uses XeLaTeX, Latin Modern Roman, Latin Modern Sans and Latin Modern Math. From the package root run

~~~sh
python src/plot_ranks.py figures/crossover.png
xelatex -jobname=GST_v2.78_EN src/paper.tex
xelatex -jobname=GST_v2.78_EN src/paper.tex
~~~

Font and graphics versions can affect PDF and image bytes. The supplement adapts earlier GST distributions by Koji Okino under CC BY 4.0. See the paper or **ZENODO_METADATA.txt** for the five version-specific references.

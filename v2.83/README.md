# Generative Structural Theory v2.83

Koji Okino · SD Lab LLC · 2026-12-01 · ORCID 0009-0003-9273-9813  
Version DOI 10.5281/zenodo.24699779

The five-page paper is **GST_v2.83_EN.pdf**. The English and Japanese proofs are **PROOF_en.md** and **PROOF_ja.md**. **ZENODO_METADATA.txt** contains the deposit text and five references. The author-side check of the second review package passed all 150 items. All 22 perturbation families were detected and all 14 control items passed. The endpoint linear-coefficient comparison passed all six items and detected all six perturbations. The five DOI links on page 5 each occupy one printed line.

The canonical English PDF is 129,176 bytes and its SHA-256 is `dc4edde9d1990b5b569922978469cf48375eabb3cddb5071b238962239ec684c`. Extract it from this ZIP to obtain the exact comparison copy.

## Results

The longest 33 spans rank first in decreasing order of span on every odd unit-arm star with at least 1,185 arms. At 1,183 arms span two still precedes the endpoint at rank 33. The proof uses a multiplier-degree bound of 74, two integer quadrants and translated binomial coefficients at each of the 2,074 smaller values of s. The last of 32 gaps overtakes its predecessor at 1,835 arms. On 101 arms each fixed pool and starting leaf have distance 51. The shortest-chain count is additive in labelled arc weights after rotation.

## Use the count for a specific pool

Number the leaves from 0 to 100. For every optional arc u→v in a pool, look up the row of **data/weights.tsv** with tail (u−b) mod 101 and head (v−b) mod 101, where b is the prescribed start. Sum the weights once per distinct arc and add 3 × 100! / 2⁵⁰. The command-line examples give the empty pool, the full pool and a two-arc pool at start 7.

~~~sh
python src/pool.py 101 0
python src/pool.py 101 0 full
python src/pool.py 101 7 5,9 10,3
~~~

For the third example the two lookup rows are (99,2) and (3,97).

## Data tables

All tables are ASCII TSV files with LF line endings. Counts below exclude the header.

| File under data/ | Rows | Contents |
|---|---:|---|
| rankings.tsv | 916 | First 34 distinct widths at every odd size from 5 through 1,835. A dash denotes an unavailable rank. |
| boundaries.tsv | 4 | Exact rank and gap margins at 1,183, 1,185, 1,833 and 1,835 arms. |
| gap_orders.tsv | 326 | Strict increasing order of gap indices from 1,185 through 1,835 arms. |
| spans101.tsv | 97 | All spans and the values of t, Z, A and E at 101 arms. |
| quadrants.tsv | 916 | Counts and coefficient digests for all four 229 × 229 grids. |
| translated_rows.tsv | 4,148 | Counts and coefficient digests for both comparisons, 4 ≤ s ≤ 2,077. |
| span_two.tsv | 166 | Shifted ordinary coefficients for both endpoint comparisons with span two. |
| shifted_gap.tsv | 88 | Reduced last-gap difference at m = 917 + y. |
| spacings.tsv | 9,394 | Newton coefficients for 62 gap and higher-difference polynomials. |
| weights.tsv | 9,999 | Labelled arc weights for start zero. |
| timing.tsv | 12,748,725 | All integer introduction–removal counts, including zero. |
| pools.tsv | 6 | Exact counts for six representative pools. |

For a row digest each integer is encoded in minimal unsigned big-endian bytes, preceded by its unsigned four-byte big-endian length. The length of zero is zero. The quadrant tables record one digest across the orders in a for each order in h. The translated-row table includes the constant-term sign.

## Reproduction and numerical checks

Use Python 3.10 or later with assertions enabled and SymPy. The main regeneration script requires an empty destination. On Windows, the forward slashes in these Python commands may be used as written.

~~~sh
python src/verify_manifest.py
python src/reproduce.py ../rebuild_v283
python src/endpoint.py
python src/audit_certificates.py
python src/audit_clearing.py
python src/audit_clearing.py --endpoint-linear
python src/check_tables.py
python src/audit_ranks.py
~~~

The `--endpoint-linear` command writes TSV to standard output. The delivered file is **verification/endpoint_linear.tsv**. It compares direct rational first differences with the translated coefficients of all 463 rows with zero constant term. To cross-check the 297 shared stars, pass `--prior-rankings PATH` to **audit_ranks.py** with the path to **data/rankings.tsv** from the v2.82 final distribution. The predecessor hash is in **verification/predecessor.txt**.

The certificate regeneration works with Python integer multiplication. For faster translated rows compile **src/packed_mul.cpp** with C++17 and GMP, then set the environment variable `GST_PACKED_MUL` to the absolute executable path. The two routes implement the same exact integer convolution. The supplied logs describe computations performed during preparation of this package.

The graph-state check requires GCC or Clang with unsigned 128-bit integers and GMP. It checks 38,043 distinct bins on 101 arms and all 2,370 bins at 5, 7, 9 and 11 arms. The paired-slot calculation in **counts.py** checks every backward-arc profile. All 12 data tables were regenerated and compared by SHA-256. The graph-state and first-cut checks use distinct calculations from the principal formulas.

~~~sh
g++ -O3 -std=c++17 -D_GLIBCXX_ASSERTIONS src/state_check.cpp -lgmpxx -lgmp -o ../state_check283
python src/graph_audit.py ../state_check283
~~~

To rebuild the illustration and paper, use Matplotlib and a standard XeLaTeX installation with Latin Modern fonts. Create the destination directory before compiling.

~~~sh
python src/plot_ranks.py figures/crossover.png
xelatex -output-directory=../paper_build -jobname=GST_v2.83_EN src/paper.tex
xelatex -output-directory=../paper_build -jobname=GST_v2.83_EN src/paper.tex
~~~

## PC and release copies

The data tables occupy 1,908,974,658 bytes. The delivered and regenerated data together occupy 3,817,949,316 bytes. The PC computation limit is 27,500,000,000 bytes. Extract and regenerate in an unsynced PC directory. The 1,902,853,970-byte **timing.tsv** stays on the PC. Copy GST_v2.83_distribution.zip and its extracted GST_v2.83_EN.pdf to the PC version folder and to the corresponding Drive folder, subject to the 400,000,000-byte per-file limit on Drive.

~~~text
…\V2\v2.83\
G:\マイドライブ\AI\V2\v2.83\
~~~

© 2026 Koji Okino · CC BY 4.0. Source routines adapted from earlier GST distributions by Koji Okino.

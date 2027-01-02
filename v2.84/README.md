# Generative Structural Theory v2.84

Koji Okino · SD Lab LLC · 2026-12-01 · ORCID 0009-0003-9273-9813  
Version DOI 10.5281/zenodo.24699787

The paper is **GST_v2.84_EN.pdf** (A4, five pages). The text proofs are **PROOF_en.md** and **PROOF_ja.md**. **ZENODO_METADATA.txt** supplies the title, deposit description, keywords and five references. The exact English PDF for byte comparisons can also be extracted from this ZIP.

The final English PDF is 130,050 bytes (SHA-256: 14359a5539e36256ee2f8187e453f7a7e66af3a99c1e81443cb00e8542af6394). The Figure 1 caption in the paper gives the same two differences as the English proof. The twelve data tables match Precheck 01 byte for byte.

## Results

The 34 longest spans occupy the top 34 absolute-error ranks in strict descending order of span for every odd unit-arm star with at least 1,221 arms. The sharp transition exchanges span two and the rank-34 endpoint. Within this regime the 33 adjacent gaps first increase strictly at 1,895 arms. All 43 and 47 ordinary coefficients of the reduced last-gap difference at the new base are positive. For 103 arms, every fixed pool and specified start have shortest distance 52. Add the weights for the selected arcs to the empty-pool count to obtain the exact shortest-chain count.

## Applying the count to a fixed pool

Label the leaves from 0 through 102 in cycle order. For each distinct optional arc u→v look up the row of **data/weights.tsv** with tail (u−b) mod 103 and head (v−b) mod 103, where b is the specified starting leaf. Sum these weights once per selected arc and add 3 × 102! / 2⁵¹. Self-loops and initial forward cycle arcs are excluded from a fixed pool. The named pool groups in **pools.tsv** are defined relative to the starting leaf.

~~~sh
python src/pool.py 103 0
python src/pool.py 103 0 full
python src/pool.py 103 7 5,9 10,3
~~~

For the third example the lookup rows are (101,2) and (3,99).

## Data and certificates

All twelve data tables are ASCII TSV files with LF line endings. Row counts exclude the header.

| File in data/ | Rows | Contents |
|---|---:|---|
| rankings.tsv | 946 | First 35 distinct widths, every odd size from 5 to 1,895. Unavailable ranks are marked with a dash. |
| boundaries.tsv | 4 | Exact margins at 1,219, 1,221, 1,893 and 1,895 arms. |
| gap_orders.tsv | 338 | Gap indices in strictly increasing order of gap value, from 1,221 to 1,895 arms. |
| spans103.tsv | 99 | Values of t, Z, A and E for each 103-arm span. |
| quadrants.tsv | 940 | Sign counts and coefficient digests for four 235 × 235 grids. |
| translated_rows.tsv | 4,468 | Sign counts, constant-term signs and coefficient digests for both signs, 4 ≤ s ≤ 2,237. |
| span_two.tsv | 170 | Translated coefficients of both endpoint comparisons with span two. |
| shifted_gap.tsv | 90 | All reduced numerator and denominator coefficients of the last-gap difference at m = 947 + y. |
| spacings.tsv | 10,001 | Newton coefficients of 64 polynomials, with each base. |
| weights.tsv | 10,403 | Labelled arc weights for start zero. |
| timing.tsv | 13,794,378 | All introduction–removal counts, including zero. |
| pools.tsv | 6 | Shortest-chain counts for six representative pools. |

The row digest encodes each nonnegative integer in minimal unsigned big-endian bytes, preceded by the four-byte unsigned big-endian length. Zero has length zero. Each quadrant digest runs over orders in a at one order in h. The 526 zero-constant rows each have positive linear coefficient. **verification/endpoint_linear.tsv** records the integer coefficient and its full row digest.

## Forecast records

The original forecast was saved on 2026-12-01 at 13:55:26 JST. The addendum was saved at 14:10:56 JST. These are the creation times recorded for the two source files. The original used eleven sizes, including the proposed v2.83 values. The addendum listed twenty historical sizes. The score counts below are computed against those listed values. The 308 shared ranking rows were also checked against the manifest-verified v2.83 final table.

| Record | Bytes | SHA-256 |
|---|---:|---|
| GST_v2.84_predictions_01.md | 4,037 | 3f0d44c58b9c9e37db9159a7941aec5250b4ff2cb3b75c283c7af530f32417aa |
| GST_v2.84_predictions_01_addendum_ja.md | 3,355 | 5ba330ef66421e629181e0eecdffa08729b226d01c4b73f692e3987d8f769093 |

The 88/3 gap law now matches 21/21 entries. The 293/10 and 323/11 alternatives match 17/21 and 18/21. All three rank candidates agree at rank 34, and the 43/47 coefficient-count prediction was assessed separately. See **verification/predictions.txt** for all six formulas, misses and scores. The earlier rank-35 prediction remains outside this release's evaluation.

## Reproduction

Use Python 3.10 or later with assertions enabled and SymPy. The rebuild requires an empty output directory and compares every table with the delivered bytes. Run from the package root. The following scripts verify the archive inventory, regenerate tables, test certificates and check the two independent boundary formulas.

~~~sh
python src/verify_manifest.py
python src/reproduce.py ../rebuild_v284
python src/endpoint.py
python src/audit_certificates.py
python src/audit_clearing.py
python src/audit_clearing.py --endpoint-linear
python src/check_tables.py
python src/audit_ranks.py
python src/check_predictions.py
~~~

**check_tables.py** rereads all 13,794,378 bins and checks sums, six pool totals, rotation at every start, all gap orders and boundary values. **audit_ranks.py** uses first-cut weights at all 6,212 boundary size/span pairs. It also accepts **--prior-rankings PATH** for the v2.83 final rankings.tsv. If the two original forecast files are available, pass their directory with **--sources PATH** to **check_predictions.py** to verify their exact bytes.

The certificate calculations use Python integer multiplication. For faster binomial translations, compile **src/packed_mul.cpp** with C++17 and GMP and set **GST_PACKED_MUL** to the absolute path of the executable. **verification/regeneration.txt** records matching SHA-256 hashes for all twelve tables. The second timing table was hashed as its bytes were generated.

The graph-state audit uses GCC or Clang with unsigned 128-bit integers and GMP. On 103 arms it enumerates the first bin of every arc, the full profile of 22 incident arcs, and three bins for eight other arcs. It agrees at all 39,569 distinct selected bins and all 2,370 bins for 5, 7, 9 and 11 arms. Separately, the paired-slot calculation checks every backward timing profile.

~~~sh
g++ -O3 -std=c++17 src/packed_mul.cpp -lgmp -o ../packed_mul284
g++ -O3 -std=c++17 -D_GLIBCXX_ASSERTIONS src/state_check.cpp -lgmpxx -lgmp -o ../state_check284
python src/graph_audit.py ../state_check284
~~~

Rebuild the figure with Matplotlib. For the paper use XeLaTeX with Latin Modern fonts. Create the paper output directory before compilation.

~~~sh
python src/plot_ranks.py figures/crossover.png
xelatex -output-directory=../paper_build -jobname=GST_v2.84_EN src/paper.tex
xelatex -output-directory=../paper_build -jobname=GST_v2.84_EN src/paper.tex
~~~

## PC and release copies

The twelve data tables occupy 2,119,542,024 bytes. A delivered and a regenerated set occupy 4,239,084,048 bytes together. Allow room for the ZIP, sources and temporary computations within the PC limit of 27,500,000,000 bytes. Extract and regenerate in a local PC directory outside Drive synchronization. The 2,112,871,049-byte timing.tsv stays on the PC.

After final confirmation, copy the confirmed distribution ZIP and matching English PDF to both version folders below. Only files at or below 400,000,000 bytes go to Drive. The author performs the Zenodo deposit.

~~~text
…\V2\v2.84\
G:\マイドライブ\AI\V2\v2.84\
~~~

© 2026 Koji Okino · CC BY 4.0. Source routines adapted from earlier GST distributions by Koji Okino.

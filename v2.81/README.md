# Generative Structural Theory v2.81

Koji Okino · SD Lab LLC · 2026-12-01 · ORCID 0009-0003-9273-9813  
Version DOI 10.5281/zenodo.24650796

The three theorems and proofs are in **GST_v2.81_EN.pdf**. The English and Japanese proof texts are **PROOF_en.md** and **PROOF_ja.md**. **ZENODO_METADATA.txt** supplies the title, description, keywords, references and creator details for the deposit.

The English PDF extracted from this ZIP has 128,510 bytes and SHA-256 349d8a79f62d8ba63bf3dcec4d1bffd9811e676c2773282972dadb9b83038fad.

Extract GST_v2.81_EN.pdf from this ZIP for the standalone deposit file. Its SHA-256 is listed above and in MANIFEST.sha256.

## Reproduce a count

Label the leaves 0 through 96 along the initial directed cycle. Supply a starting leaf in these labels and then the selected optional arcs. Run Python 3.10 or later with assertions enabled.

~~~sh
python src/pool.py 97 0
python src/pool.py 97 0 full
python src/pool.py 97 7 5,9 10,3
~~~

The first two commands give the empty and full pool counts. The third rotates the arcs by subtracting 7 modulo 97, producing (95,2) and (3,93). Its count is the sum of the two corresponding weights and three times 96! / 2^48. Named families in the query tool use labels relative to the starting leaf. The shortest distance is 49 in every case.

## Data tables

Each table is ASCII with tab-separated fields and LF line endings. The row counts exclude headers.

| File in data/ | Rows | Interpretation |
|---|---:|---|
| rankings.tsv | 858 | Top 32 distinct widths by absolute discrepancy, every odd size from 5 to 1,719. A dash indicates no such rank. All reported neighboring ranks are strict, including the cutoff wherever another span exists. |
| gap_orders.tsv | 305 | The 30 gap indices in order of increasing gap, for every odd size from 1,111 to 1,719. |
| boundaries.tsv | 4 | Exact endpoint-minus-absolute-span-two and last-gap-minus-previous-gap values. |
| spans97.tsv | 93 | Width, scale, exact scaled error, corrected approximation and signed discrepancy on 97 arms. |
| quadrants.tsv | 868 | Count and digest for each of 217 rows at each of two corners and two signs. Each row has 217 coefficients. |
| translated_rows.tsv | 3,428 | The two translated Newton rows at each s from 4 to 1,717, including the sign of the constant term. |
| shifted_gap.tsv | 84 | All 40 numerator and 44 denominator coefficients after shifting the reduced difference to m = 859 + y. |
| spacings.tsv | 8,237 | Newton coefficients for 58 cleared gap and higher-difference polynomials, including each base. |
| weights.tsv | 9,215 | All labelled optional arcs at start zero, with family and integer weight. |
| timing.tsv | 10,836,840 | Exact count in each labelled arc and introduction–removal bin, including zeros. |
| pools.tsv | 6 | Exact counts for the empty, interior, one-boundary, forward, backward and full pools. |

In the two certificate tables, each row's SHA-256 digest covers the ordered integer coefficients. A nonnegative coefficient is encoded as a four-byte unsigned big-endian length followed by that many minimal unsigned big-endian bytes. Zero has length zero. In **quadrants.tsv**, t is the order in the h direction. Within each row, the coefficient index is the order in the a direction. For **translated_rows.tsv**, the order is that of the one-variable Newton basis. Section 3 of the paper explains why these finite tests prove a comparison at every subsequent odd size.

## Check the delivered bytes and reproduce the tables

The timing table is 1,530,377,890 bytes after extraction. Keep it on the PC in an unsynced folder. The eleven data tables occupy 1,535,478,646 bytes in total. Keeping both the delivered tables and a regenerated copy requires 3,070,957,292 bytes for those two sets. The PC computation limit is 27,500,000,000 bytes. Copy the release ZIP and its extracted English PDF to the PC version directory (.../V2/v2.81/) and to the corresponding V2/v2.81/ folder in My Drive. Keep individual files larger than 400,000,000 bytes on the PC.

From the extracted package root, use a fresh sibling directory for the rebuild. Python scripts use exact integers or fractions. Symbolic checks require SymPy. Keep Python assertions enabled throughout.

~~~sh
python src/verify_manifest.py
python src/reproduce.py ../rebuild_v281
python src/endpoint.py
python src/audit_clearing.py
python src/audit_certificates.py
python src/check_tables.py
python src/audit_ranks.py
~~~

**verify_manifest.py** verifies the payload file list and SHA-256 hashes. **reproduce.py** reruns all five table generators and compares the eleven regenerated files byte for byte by SHA-256. **verification/regeneration.txt** records the matching digests. **audit_clearing.py** checks the cleared polynomial identities against the occupancy calculation at 84 sign/size/span combinations. **audit_certificates.py** reads the tables and checks sign counts, crossing thresholds, degrees and rational enclosures.

The TSV block at the end of **verification/bounded.txt** gives the constant and linear Newton coefficients for each of the 319 minus rows with zero constant term (s = 1080, 1082, ..., 1716). Its final column links each result to the complete translated coefficient row in **data/translated_rows.tsv**. Reproduce this block with `python src/audit_clearing.py --endpoint-linear`. The check reconstructs each complete row, checks its digest and sign totals, and evaluates the cleared comparison at the base and the next integer. Their difference equals the recorded positive linear coefficient in every row.

**check_tables.py** reads every stored timing bin, verifies its labels and value, sums each arc, checks the six pools and tests rotation on a two-arc example at all 97 starts. It also checks the 305 gap-order rows and the four last-gap boundary rationals against symbolic endpoints. **audit_ranks.py** invokes the first-cut weight expression at all 5,640 widths from the four boundary stars. To check the 275 common odd sizes from 1,111 to 1,659, append **--prior-rankings PATH** pointing at v2.80 **data/rankings.tsv** after verifying that package. Its table hash is in **verification/predecessor.txt**.

The author-side comparison of the preceding review package passed 129 of 131 items on the initial run. A subsequent comparison with the supplied byte counts and SHA-256 digests passed the two remaining items. Together the two runs cover all 131 items.

## Graph-state computation

The separate graph-state enumerator uses C++17, unsigned 128-bit integers and GMP. Give the Python script the platform-specific path to the compiled executable.

~~~sh
g++ -O3 -std=c++17 -D_GLIBCXX_ASSERTIONS src/state_check.cpp -lgmpxx -lgmp -o ../state_check281
python src/graph_audit.py ../state_check281
~~~

The enumeration agrees on 35,081 distinct 97-arm bins and all 2,370 small-star bins at 5, 7, 9 and 11 arms. The separate paired-deletion-slot calculation checks every timing bin for each of the 4,560 backward arcs. The additive formula covers all 2^9215 pools and arbitrary prescribed starts.

## Figure and PDF

The figure uses Matplotlib. Exact rational values are converted to floating point only when plotting. The paper uses XeLaTeX with the Latin Modern Roman, Sans and Math fonts. Create the output directory first.

~~~sh
python src/plot_ranks.py figures/crossover.png
xelatex -output-directory=../paper_build -jobname=GST_v2.81_EN src/paper.tex
xelatex -output-directory=../paper_build -jobname=GST_v2.81_EN src/paper.tex
~~~

Font and graphics versions may affect the PDF and figure bytes. Source adapted from previous GST distributions by Koji Okino under CC BY 4.0.

# Generative Structural Theory v2.80

Koji Okino · SD Lab LLC · 2026-12-01 · ORCID 0009-0003-9273-9813  
Version DOI 10.5281/zenodo.24650777

**GST_v2.80_EN.pdf** contains the three theorems. **PROOF_en.md** and **PROOF_ja.md** give the full arguments. **ZENODO_METADATA.txt** contains the title, description, keywords, complete references and creator fields. The verification records describe the calculations used to prepare it.

To obtain the byte-identical standalone English PDF, extract GST_v2.80_EN.pdf from this ZIP. The 5-page file is 131,636 bytes. Its SHA-256 is 66f1f117bbe9f06f97611396e74cf5fa74b763418361b5bc9d13c6d9c443b38f.

## Reproduce a shortest-chain count

Leaves have labels 0 through 94 in the direction of the initial cycle. Specify the number of arms, the starting leaf and the selected optional arcs in the original leaf labels. Each command prints an exact integer.

~~~sh
python src/pool.py 95 0
python src/pool.py 95 0 full
python src/pool.py 95 7 5,9 10,3
~~~

The examples select the empty pool, the full pool, and a two-arc pool. In the third query, subtracting 7 modulo 95 sends the arcs to (93,2) and (3,91). Add the two weights at start zero to three times 94! / 2^47. A given arc adds its weight once. The named families in **pool.py** use coordinates relative to the starting leaf. The shortest distance is 48 for every query on 95 arms.

## Numerical tables

| File in data/ | Data rows | Contents |
|:---|---:|:---|
| rankings.tsv | 828 | Top 31 distinct spans at every odd size from 5 through 1,659. A dash marks an unavailable span. Whenever a further span exists, its discrepancy is strictly below the last recorded one. |
| gap_orders.tsv | 293 | Permutation of the 29 adjacent gaps in increasing order at all odd sizes from 1,075 through 1,659. |
| boundaries.tsv | 4 | Signed endpoint-versus-span-two and last-gap differences at the four boundary stars. |
| spans95.tsv | 91 | Span, scale, exact scaled error, corrected approximation and signed discrepancy on 95 arms. |
| quadrants.tsv | 844 | Counts and SHA-256 digests for 211 integer coefficients per row at two corners and both signs. |
| translated_rows.tsv | 3,308 | Base, sign of the constant term, counts of positive and zero coefficients, and row digest for both signs at each integer s from 4 through 1,657. |
| shifted_gap.tsv | 82 | Ordinary power coefficients of the reduced numerator and denominator of the final gap difference at m = 829 + y. |
| spacings.tsv | 7,687 | Newton coefficients, bases and orders for 56 gap and difference polynomials. |
| weights.tsv | 8,835 | Labelled arcs, disjoint families and exact weights at start zero. |
| timing.tsv | 9,965,880 | Counts for every labelled arc and ordered introduction–removal time pair, including zeros. |
| pools.tsv | 6 | Exact shortest-chain counts for the empty, interior, one-boundary, forward, backward and full pools at start zero. |

The tables use ASCII and LF line endings. All comparisons and counts use integers or rational numbers. The figure uses floating point after evaluating the exact rational differences.

## Verify the package and rebuild the tables

Use an unsynced PC directory for extraction and rebuilding. Keep **timing.tsv** (1,369,009,102 bytes) on the PC. Only the compressed ZIP and the English PDF should be copied to Drive after the version is confirmed. After confirmation, place the release files in the PC version directory (…\V2\v2.80\) and copy the ZIP and English PDF to G:\マイドライブ\AI\V2\v2.80\. The PC computation ceiling is 27,500,000,000 bytes. The eleven files in **data/** occupy 1,373,675,868 bytes, and retaining a second copy for regeneration requires 2,747,351,736 bytes for the two table sets.

Run these commands from the extracted package root with Python 3.10 or newer, SymPy and assertions enabled. The manifest verifier uses the Python standard library. It checks the payload filenames and hashes. Use a fresh or empty sibling directory for the rebuild.

~~~sh
python src/verify_manifest.py
python src/reproduce.py ../rebuild_v280
python src/endpoint.py
python src/audit_clearing.py
python src/audit_certificates.py
python src/check_tables.py
python src/audit_ranks.py
~~~

**reproduce.py** regenerates all eleven tables and compares their complete bytes by SHA-256. **verification/regeneration.txt** records both runs' matched digests. The packaged **MANIFEST.sha256** covers every other payload file.

**certificates.py** constructs the individual integer coefficients. Each quadrant row corresponds to a fixed order of the h difference, with entries indexed by the a difference. The digest for each row uses a four-byte big-endian length followed by the minimal unsigned big-endian encoding of each coefficient. Zero has length zero. Section 3 gives the polynomial degree bound, domain coverage and strict witnesses. The translated table keeps the zeros at the equality boundary.

**check_tables.py** reads all 9,965,880 serialized bins, checks each label and count, sums every arc, reconstructs all six pool totals, and evaluates a two-arc example at all 95 starts. Its second check reconstructs all 293 gap orders and the four exact last-gap boundary values from the symbolic endpoints.

**audit_ranks.py** recovers the four boundary stars via first-cut weights, using a different expression from the binomial ranking calculation. To compare the 264 overlapping odd sizes with the previous distribution, append **--prior-rankings PATH** pointing to v2.79 **data/rankings.tsv**. The predecessor table's digest is recorded in **verification/predecessor.txt**.

## Graph-state check, figure and paper

The graph-state check requires a C++17 compiler with unsigned 128-bit integer support and the GMP development library. From the extracted package root:

~~~sh
g++ -O3 -std=c++17 -D_GLIBCXX_ASSERTIONS src/state_check.cpp -lgmpxx -lgmp -o ../state_check280
python src/graph_audit.py ../state_check280
~~~

The graph search checks 33,645 distinct timing bins on 95 arms, and all 2,370 bins on 5, 7, 9 and 11 arms. Separately, the family and paired-slot calculations agree on every bin of all 4,371 backward arcs. The 2^8835 pools are covered by the additive theorem and one recorded weight per optional arc.

The figure requires Matplotlib. The English paper uses XeLaTeX with Latin Modern Roman, Latin Modern Sans and Latin Modern Math. Build the PDF in a separate existing directory:

~~~sh
python src/plot_ranks.py figures/crossover.png
xelatex -output-directory=../paper_build -jobname=GST_v2.80_EN src/paper.tex
xelatex -output-directory=../paper_build -jobname=GST_v2.80_EN src/paper.tex
~~~

Font and graphics versions can affect PDF and image bytes. The source adapts earlier GST distributions by Koji Okino under CC BY 4.0.

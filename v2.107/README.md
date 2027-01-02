# Generative Structural Theory v2.107

A Sharp Two-Interval Bound for Upper and Lower Records of Quadratically Normalized Cumulative Counts of Full Collection Processes, and Shortest-Chain Counts for Every 149-Arm Pool

Koji Okino · SD Lab LLC · ORCID 0009-0003-9273-9813  
5 December 2026 · DOI 10.5281/zenodo.24784830 · CC BY 4.0

## Reading the results

- GST_v2.107_EN.pdf is the English paper. PROOF_en.md and PROOF_ja.md contain the proofs and a supplementary list of all 18 inclusive intervals. ZENODO.txt contains the deposit metadata.
- data/records.json gives both counts and merged runs for six searches starting at 1,000. The initial point sets both levels. A tie never counts. data/runs.tsv also identifies the containing denominator blocks through 10^100. Treat large fields as integers or decimal strings. Spreadsheet imports with floating-point conversion may lose digits.
- data/checks.json contains the sharpness example, short-interval tests, direct sum and all-break comparison. The program in scripts/witness.py checks all 1,223 decisions and reconstructs the paper's plot. Only the plot coordinates use floating-point rounding.
- data/rank57.json gives six all-span rankings and reduced absolute-error margins. data/ray57.json summarizes the replayable integer certificate for m >= 1029. The program scripts/ray57.mjs constructs the polynomial coefficients and mixed differences anew. The two sign grids at each of two bases have 72,010 entries apiece.
- data/arcs.tsv lists all 21,903 arc weights at start zero. data/timing_profiles.tsv holds the 585 profiles, keyed by family and span. data/families.tsv, pools.json, timing_checks.json and expanded.json give the group counts, totals, coverage and canonical stream digest. At start zero an incident arc has span v for 0 to v and 149-u for u to 0. Other arcs use the absolute difference of the labels.
- The manifest SHA256SUMS.txt covers every other member. REPLAY.txt records the calculation and input checks. The archive contains no expanded timing table.

## Verification

Extract the entire archive and run from its root with 64-bit Python 3.10+ and Node.js 18+ on PATH. Python's standard library and Node's built-ins suffice. Leave assertions enabled. No network access is required.

    python -B scripts/verify.py

The verifier executes the manifest check, earlier extrema, record comparisons, tail tests, figure check, rank scan, infinite-range certificate, timing formulas, previous tables, negative controls, both expanded-stream hashes, and printed-witness checks. The certificate may take several minutes. On Windows the launcher assigns its process tree to a 27,500,000,000-byte memory job. Use the Python entry points and run one command at a time. The recorded execution was on Linux.

    python -B scripts/verify.py --documents-only
    python -B scripts/verify.py --calculations-only

The first mode checks the manifest, metadata, printed values in both proofs and the TeX source, the plotted data, and the PDF file signature. It does not inspect rendered pages. The second mode runs the mathematical and timing computations. An optional check of the two original input ZIPs takes their local paths in this order.

    python -B scripts/check_inputs.py GST_v2.107_proposal.zip GST_v2.106_distribution.zip

## Queries

    python -B scripts/records.py 1487 2710
    python -B scripts/verify_timing.py --pool pool.tsv --start 7

Record queries require 1 <= L <= R <= 10^100. The proof uses unit-cost integer square root and floor division, given a sufficient prefix. This implementation constructs a fixed certified prefix and uses reduced fractions. Its wall time and bit complexity are separate from the arithmetic bound.

A pool is a UTF-8 TSV with header fields tail and head, labels 0 through 148 and no loops or rim arcs. Repeated rows denote the same arc. A header-only file denotes the empty pool. Start 7 in the example can be replaced by any leaf, default 0.

## Timing format and resource use

For each profile, multiply the successive signed base-36 increments by the row gcd and take prefix sums. A dash denotes an all-zero array. Store the first row and the diagonal (i,i+1) for i >= 2. At fixed j, the change to j+1 is changes_at_i2[j-3] plus (i-2) times slope_by_i[j-3], using zero-based array indices. Pairs are ordered first by i and then by j. The decoder checks each integer against the direct formula when run with --digest.

The canonical TSV uses ASCII with LF line endings, one final LF, and the five tab-separated header fields tail, head, introduced, removed, count. Arcs are sorted by tail then head. Default verification hashes this stream in memory one arc at a time. A new local file is written only with the optional --timing PATH switch to scripts/verify_timing.py. It requires 14,468,571,267 bytes. Keep any such expansion on a local disk outside cloud-synced folders.

## Sources and license

The English PDF can be rebuilt in source/ by running XeLaTeX twice on paper.tex with P052 (URW Base 35 at the path specified in the source), Open Sans, DejaVu Sans Mono and Latin Modern Math. The mathematical checks do not require TeX. The main article has 12 pages.

The 13 files in baseline106/ are unmodified extracts of GST v2.106, DOI 10.5281/zenodo.24784807. Nine also accompanied the proposal. The two 147-arm tables and two inputs to the preceding checks are included for local replay. The rank, timing and budget programs adapt earlier implementations credited in the paper. This edition introduces the strict record algorithm, the rank-57 certificate, the 149-arm tables and the associated checks. The checks reuse the cited counting laws and are author-side computational checks.

© 2026 Koji Okino. Creative Commons Attribution 4.0 International. https://creativecommons.org/licenses/by/4.0/

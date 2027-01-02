# Generative Structural Theory v2.108

Classification and Rarity of Observation Windows Attaining Both Two-Interval Record Bounds for Quadratically Normalized Cumulative Counts of Full Collection Processes, and Shortest-Chain Counts for Every 151-Arm Pool

Koji Okino · SD Lab LLC · ORCID 0009-0003-9273-9813  
5 December 2026 · DOI 10.5281/zenodo.24802331 · CC BY 4.0

## How to read the results

GST_v2.108_EN.pdf contains the paper. PROOF_en.md and PROOF_ja.md give the two text versions. ZENODO.txt gives the deposit metadata. The plot in the PDF shows the two strict crossings for the first rectangle. See source/crossings.tex for the plotted coordinates.

Only strict improvements after the initial value count. Levels persist across denominator boundaries. Restrict the positions of the records to a single block and count maximal runs in each direction there. If both counts are two, the start belongs to that block. Later endpoints can be in other blocks.

- data/prefix.json gives the certified bracket and continued-fraction prefix. data/blocks.tsv lists the first failed condition or success for all 223 blocks through 10^100. For the initial block only, p = 1 is a placeholder.
- data/rectangles.tsv gives every nonempty rectangle. Each row lists p, q, Q, T = A(q-1), a and inclusive endpoints. The ends and windows columns use R_max = min(N,Q-1). Replace R_max by N to count windows extending beyond that block. For all 33 rows the valley is at t and the first peak at t-1. The upper runs are [L+1,t-1] and [second_high_from,second_high_to]. The lower runs are {t} and [R_min,min(R,Q-1)].
- data/summary.json counts contained windows. In data/checks.json the fields inside and all_windows report the two conventions. At N = 3000 the contained count is 6582, the unrestricted count is 8322. Read large fields as arbitrary-precision integers. Floating-point imports can silently change endpoints.
- data/rank58.json lists the six boundary tests and their reduced signed margins. data/ray58.json summarizes the exact certificate for m >= 1048. The verifier regenerates coefficients and forward differences from the formulas.
- data/arcs.tsv gives every weight at start zero. data/families.tsv gives the five family counts. data/timing151_profiles.tsv holds the 593 profiles. data/pool151.json provides totals and the reduced ratio. The two streams are summarized in data/expanded151.json and data/decoded151.json.

## Verification

Extract the entire ZIP. From its root, run with 64-bit Python 3.10+ and Node.js 18+ on PATH, using standard libraries and enabled assertions. No network connection or other distribution is required.

    python -B verify.py

The launcher runs the checks sequentially. On Windows it applies a 27,500,000,000-byte memory limit to its job. Run one Python command at a time. The full replay takes several minutes. REPLAY.txt records the author-side computations on Linux. These calculations share the underlying count laws.

    python -B verify.py --documents-only
    python -B verify.py --quick
    python -B verify.py --calculations-only

The first mode checks the manifest, PDF signature, selected metadata, printed data in both proofs and TeX, and sample pool queries. It does not parse rendered pages. Quick mode additionally checks the searches, first rectangle, figure source, direct rank scan, stored certificate summary, weights and decoded timing entries. It omits the Node programs and both expanded streams. The calculations-only mode runs all arithmetic checks including the certificate and both streams, skipping the manifest and document tests.

## Queries

    python -B endpoints.py 3000
    python -B weights.py --pool pool.tsv --start 7

Give an integer N from 1 through 10^100 to list rectangles and both totals. In the proof the operation count assumes a supplied prefix, unit-cost integer square roots and floor division. The query builds the fixed prefix and uses reduced fractions.

For a pool, supply a UTF-8 TSV with header columns tail and head. The labels are 0 through 150. Loops and directed rim arcs are invalid. Repeated rows select an arc only once. A header alone selects the empty pool. The default start is zero. The result counts shortest chains of 76 moves.

## Timing representation

For an incident arc the span is (head-tail) mod 151. Other spans are absolute differences. For each row of the profile table, decode each field as signed base-36 increments, take prefix sums and multiply by the row gcd. A dash encodes an all-zero array. The first row and the diagonal j = i+1 for i >= 2 are stored explicitly. With zero-based array indices the change from j to j+1 is changes_at_i2[j-3] + (i-2) times slope_by_i[j-3]. The script weights.py checks every decoded integer against a separate implementation of the timing formulas.

The expanded stream uses ASCII, LF endings and one final LF. The tab-separated header is tail, head, introduced, removed, count. Sort numerically by the first four fields. Both hashing programs process one labelled arc at a time without writing the 15,520,191,219-byte stream.

## Sources and attribution

The TeX source requires XeLaTeX with P052, Open Sans, DejaVu Sans Mono and Latin Modern Math installed. From source run xelatex paper.tex twice. Build in a working copy so auxiliary files remain separate from the deposited archive.

The 14 files under baseline107 are unchanged extracts from GST v2.107, DOI 10.5281/zenodo.24784830, by Koji Okino. Only the entry points in the current root are intended for this release. Earlier standalone commands may require other files from their original distributions. The rank, timing and record programs extend the cited methods and the source text reuses the rank and pool framework with updated proofs and computed witnesses. The bounding argument, rectangle tests, classification tables, new figure and 151-arm results are presented in this version.

© 2026 Koji Okino. Licensed under Creative Commons Attribution 4.0 International (https://creativecommons.org/licenses/by/4.0/).

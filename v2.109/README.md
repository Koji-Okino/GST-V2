# Generative Structural Theory v2.109 — Admissible Next Partial Quotients for Simultaneous Upper and Lower Record Runs, a Sharp Asymptotic Bound on Their Number, and Shortest-Chain Counts for Every 153-Arm Pool

Koji Okino · SD Lab LLC · ORCID 0009-0003-9273-9813  
5 December 2026 · DOI 10.5281/zenodo.24802373 · CC BY 4.0

## Reading the release

GST_v2.109_EN.pdf is the 12-page paper. PROOF_en.md and PROOF_ja.md contain the English and Japanese texts. ZENODO.txt contains the deposit metadata. The editable paper and Figure 1 are in source. From that directory compile paper.tex twice with XeLaTeX in a working copy. Use P052, Open Sans, DejaVu Sans Mono, Latin Modern Math and TikZ. This is separate from the numerical replay.

Each trial fixes a prefix, its last two denominators p and q, and T = A(q-1). Only the next digit a changes. The test uses the entire block ending at aq+p-1. A terminal 1 is retained in a specified list of partial quotients. Each trial starts afresh from the stated history. The sharp limsup is over prefixes beginning with 5. Along a single infinite expansion the normalized count tends to zero.

- data/prefix.json stores both rational bounds for the GST slope and their common prefix.
- data/digits.tsv contains the 223 rows selected by q <= 10^100. The initial block has p = 1 as a placeholder, q = 1 and a fixed first digit of 5. A pair of zero endpoints means no digit works. Other endpoints are inclusive. The hit column refers to the actual digit.
- data/candidate_windows.tsv lists all 842 admissible (q,a) pairs with their inclusive rectangles. A trial endpoint may exceed the cutoff on q. data/summary109.json includes the extremizing family. data/limits.tsv lists exact rational comparisons for 2 <= d <= 215, including the formal candidate d = 25 excluded in §3.1. The comparison table itself does not assume that a gap is realizable.
- data/tests.json gives test counts. brute_starts counts successful starts at the final endpoint over the 696 small blocks. The membership test also checks every individual pair.
- data/rank59.json gives exact boundary rankings and reduced margins. data/ray59.json summarizes the integer certificate. The programs regenerate the coefficients and differences.
- data/arcs.tsv lists all 23,103 weights for start zero. data/families.tsv gives the five subtotals. data/timing153_profiles.tsv stores the 601 compressed profiles. data/pool153.json gives the empty and full counts, normalization and reduced ratio. Read large integer fields with arbitrary precision.

## Verification

Extract the entire ZIP. In the extracted directory run the following command with 64-bit Python 3.10+ and Node.js 18+ on PATH, using standard libraries and enabled assertions.

    python -B verify.py

The launcher checks the manifest and the documents, then runs all calculations sequentially, including both expanded streams. On Windows the launcher sets a 27,500,000,000-byte job memory limit. Run one command at a time. The recorded computations used Linux. No network access or external data are needed.

    python -B verify.py --documents-only
    python -B verify.py --quick
    python -B verify.py --calculations-only

The first checks the manifest, PDF signature, selected metadata and proof tables, plot coordinates and sample queries. Rendered pages are checked separately. Quick mode adds digit tests, all-span rankings, weights and individual timing entries. It checks the stored certificate and stream summaries while omitting the Node.js computations and expanded streams. Calculations-only mode runs all numerical checks without the manifest or document checks. REPLAY.txt records the preparation runs.

## Queries

    python -B next_digit.py --q 1216
    python -B next_digit.py --q 100 --digit 9
    python -B next_digit.py --prefix 5 5 1000000 1
    python -B weights.py --pool pool.tsv --start 7

Select a GST denominator q >= 5 from the table or list the digits of a prefix after its initial zero. The command returns the inclusive interval or null and the count. A stored denominator defaults to its actual digit. Use --digit to ask for a specific rectangle. The first example gives 6,582 windows. The third gives 362,319 admissible choices. The constant arithmetic bound concerns the interval once p, q and T are available.

For the pool query supply a UTF-8 TSV with tail and head columns. Labels run from 0 through 152. Loops and directed rim arcs are invalid. Repeated rows select a single arc. A header alone selects the empty pool. The default start is zero. The output counts shortest chains of 77 moves.

## Timing representation

An incident arc has span (head-tail) mod 153. For all other arcs take the absolute difference. Within each profile decode signed base-36 increments by prefix summation and multiply by the row gcd. A dash represents an all-zero vector. Store the first row and the diagonal j = i+1 for i >= 2. With zero-based array indices the change from j to j+1 is changes_at_i2[j-3] + (i-2) times slope_by_i[j-3]. The program weights.py checks all 1,758,526 entries against a separate implementation of the formulas.

The expanded stream uses ASCII, tabs, LF endings and one final LF. Its header fields are tail, head, introduced, removed, count. Rows are in numeric order by the first four fields. The direct Node.js and decoded Python programs hash the stream one labelled arc at a time without writing a 16,631,932,456-byte file. The reports are data/expanded153.json and data/decoded153.json.

## Attribution

The 12 files in baseline107, rectangles.py, data/prefix.json, baseline108_blocks.tsv and baseline108_rectangles.tsv are unchanged extracts from Koji Okino, GST v2.108, DOI 10.5281/zenodo.24802331, CC BY 4.0. The last two tables have been renamed. Use the entry points above. Earlier standalone commands may require other files of their original distributions.

The rank and pool programs and parts of Sections 4–7 adapt the earlier framework to rank 59 and 153 arms. The digit classification, sharp bound, proofs, figure, census and related programs are presented in this version. The computations share mathematical inputs.

© 2026 Koji Okino. Creative Commons Attribution 4.0 International (https://creativecommons.org/licenses/by/4.0/).

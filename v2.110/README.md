# Generative Structural Theory v2.110 — Two Successive Partial Quotients for Simultaneous Record Runs, Eventual Admissibility at Algebraic Slopes, Binary Coding, and Shortest-Chain Counts for Every 155-Arm Pool

Koji Okino · SD Lab LLC · ORCID 0009-0003-9273-9813  
5 December 2026 · DOI 10.5281/zenodo.24802417 · CC BY 4.0

## Contents

GST_v2.110_EN.pdf is the 12-page paper. PROOF_en.md and PROOF_ja.md are the English and Japanese texts. ZENODO.txt contains the deposit metadata. The editable manuscript is source/paper.tex. To typeset a separate copy, run XeLaTeX twice on paper.tex with P052, Open Sans, DejaVu Sans Mono and Latin Modern Math. Typesetting is separate from the numerical checks.

## Main distinction

Given a genuine prefix beginning with 5 and ending in denominators r,p, set W=A(p-1). Append b, then a. The new block starts at q=bp+r and ends at aq+p-1. The function selector(r,p,W) returns the inclusive range of b permitting some successful a, and the nearest test integer j. It requires p >= 1,000,000. The function choose(r,p,W,b) returns the inclusive interval for a or None. Its p need not reach this cutoff. The critical construction specifies whether any a works. The bounded-digit construction specifies whether the actual a works. Both constructions use the count law on a family of continued fractions. For the GST slope, the question of infinitely many actual successes remains open.

## Tables

- data/bracket.json records a rational enclosure for the algebraic slope. data/census.tsv contains 1,976 blocks selected by q <= 10^1000. Indexing starts at 1. The first block is a fixed failure. The a_low and a_high columns are zero for an empty set. Columns b through nearest are zero where the p cutoff is not met. Earlier denominators can be recovered from preceding rows. No endpoint cutoff is imposed on a changed block. Parse all integers exactly.
- data/census.json gives four cutoffs. Its other field is the sum of empty and hits. The old 223 rows are compared with baseline109_digits.tsv. data/examples.tsv has two-step witnesses. The five initial digit lists in this file omit only the leading zero.
- data/tests110.json and data/coding.json summarize generated histories, binary schedules, and the full GST check. The actual decisions use the earlier rectangle algorithm with an alternate sum for the incoming history. data/audit110.json reports the full search through the first failed valley test for 1,974 histories, the small-window enumeration and the dense first-digit tests on the five examples.
- data/rank60.json contains exact rational margins at the six sizes. data/ray60.json summarizes the regenerated integer certificate. data/pool155.json and data/families.tsv give totals and family counts. data/arcs.tsv gives every individual arc weight. data/timing155_profiles.tsv uses the encoding of GST v2.109. Two JSON reports record the same labelled expanded-stream digest.
- The stream uses ASCII and LF with tab-separated columns tail, head, introduced, removed, count in numeric order by the first four fields. The stream is hashed in memory one labelled arc at a time. The 17,806,326,952-byte stream is never written to disk.


## Reproduce the checks

Extract the entire archive. Use 64-bit Python 3.10+ with assertions enabled and Node.js 18+ on PATH. Standard libraries suffice. Run one command at a time in the extracted directory. No network or external data are needed. The launcher sets a Windows job memory limit of 27,500,000,000 bytes. The recorded calculations used Linux.

    python -B verify.py

The default command checks the SHA-256 manifest, selected document values and sample queries, then runs the numerical programs in sequence. It rebuilds the census, interval checks, binary constructions, all-span scan, weights, extended audit, infinite-range certificate, timing profiles and both complete streams. The stored JSON files report the results. The polynomials and forward differences are regenerated when the certificate is checked.

    python -B verify.py --documents-only
    python -B verify.py --quick
    python -B verify.py --calculations-only

Documents-only verifies the manifest, PDF signature, selected metadata, numerical tables and sample queries. Quick mode also checks the census, generated prefixes, binary coding, finite rank scan and all timing entries. It omits audit110.py and uses the saved ray and stream summaries. Calculations-only runs the complete numerical sequence without the manifest or document checks. REPLAY.txt identifies the input archive and records the preparation runs.

## Queries

    python -B next_pair.py --prefix 5 200000 --b 166663 --a 2
    python -B next_pair.py --prefix 5 5 40000 --b 1
    python -B next_pair.py --q 1216
    python -B next_pair.py --q 100 --a 9
    python -B weights.py --pool pool.tsv --start 7

The prefix is the list of partial quotients after the leading zero. The first example returns J = [2,166663] and I = [2,2]. The second gives 14,493 choices from 105,505 to 119,997. For a stored GST denominator q >= 16, the first digit b is fixed by its history. The next digit defaults to the actual value. The third query gives 6,582 windows. All interval endpoints are inclusive. A null interval or rectangle means no solution. Large outputs require arbitrary-precision integers.

For the pool query supply a UTF-8 TSV with tail and head columns and labels from 0 to 154. Loops and directed rim arcs are invalid. Repeated rows select a single arc. A header alone selects the empty pool. The default start is zero. The result counts shortest chains of 78 moves.

## Timing representation and prior tables

For incident arcs use the span (head-tail) mod 155. For other arcs use the absolute difference. In each profile, take prefix sums of signed base-36 increments and multiply by the row gcd. A dash represents an all-zero vector. Read the first row and the diagonal j = i+1 for i >= 2. With zero-based array indices the change from j to j+1 is changes_at_i2[j-3] + (i-2) times slope_by_i[j-3]. The program weights.py checks all 1,828,827 entries against a separate implementation of the timing formulas.

The default check compares the reconstructed 153-arm tables with recorded hashes. To repeat the byte comparison, run the following optional command with the data directory from the extracted v2.109 release.

    node pool155.mjs --old ../v2.109/data

## Attribution

The baseline107 directory, digits.py, rectangles.py and baseline109_digits.tsv (renamed from data/digits.tsv) are unchanged extracts from Koji Okino, GST v2.109, DOI 10.5281/zenodo.24802373, CC BY 4.0. Sections 4–7, the rank and timing programs and parts of the small-window audit adapt the earlier methods. Use the entry points above. Older standalone commands may need data from their original releases. The checks share mathematical inputs.

© 2026 Koji Okino · Creative Commons Attribution 4.0 International (https://creativecommons.org/licenses/by/4.0/).

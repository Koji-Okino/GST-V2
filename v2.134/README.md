# Generative Structural Theory v2.134

Growing Coverage Lotteries One Ticket at a Time: 768 Append-Only Blocks,
Nine Rewrites, a Unique Set of Six Orders, and Shortest-Chain Counts for
Every 203-Arm Pool

Koji Okino · SD Lab LLC · 2026-12-09 · DOI 10.5281/zenodo.24981736

Final distribution v2134c. Author-side exact calculations; independent review
remains pending. The English manuscript is PROOF_en.md and its PDF is
GST_v2.134_EN.pdf. PROOF_ja.md is the Japanese proof. No Japanese PDF is
included. The publication metadata are in ZENODO.txt and REFERENCES.txt.

## Main results and files

The labels A, B, C, D stand for the four maximal families 00, 01, 10, 11.
Digits 1 through 7 denote ABCD, ACBD, ACDB, ADCB, CABD, CADB, CBAD.
Every growth step must attain all four sharp factors of v2.133.

- data/blocks134.txt lists the 768 complete append-only length-33 words.
  These concatenate freely. Shorter feasible prefixes may be dead ends.
- data/growth134.json records the domination map, all 33 frontiers, all
  19 sixth-order candidates, terminal path counts and witness allocations.
- data/schedules134.csv gives 10 realizations, each with 33 steps. A row's
  new-ticket and rewrite assignments are one physical realization of its
  allocation transition, not additional factors in path counts.
- The schedule free_minimum minimizes cumulative rewrites at every stopping
  count. Its rewrite steps are 7,10,12,16,18,19,24,25,26. The Pareto schedule
  9,0 is a different, total-cost-optimal path and is not prefix-optimal.
- For all seven Pareto schedules and free_minimum, append future_word from
  growth134.json repeatedly after step 33. No further rewrites or support
  excess occur. fixed_minimum instead continues with fixed_success blocks.
  For factor optimality alone within the original five-order catalogue,
  repeat fixed_success from the start, paying one rewrite at each 33t+8.
- data/catalogues134.json records all 627 minimum costs for 19 additions
  at horizons 1 through 33, compared by two calculations. The CSV displays
  every horizon from 26 through 33: ACDB costs nine and every other addition
  costs eleven at every one of these horizons.
- data/second134.json reports the separate raw 24-column calculation.
  data/extensions134.json adds the unrestricted append tree, (E,B)
  frontiers, terminal costs through 66 and continuation path counts.
- RANK84.md specifies the signed errors and all-larger-count certificate;
  data/rank84.json, spans84.json and ray84.json give the computed summaries.
- TIMING203.md specifies all timing formulas. data/timing203_profiles.tsv
  compresses all 801 profiles; data/arcs.tsv lists every optional-arc weight
  for start zero. data/families.tsv gives family subtotals.
- data/expanded203.json and decoded203.json hash the same logical labelled
  stream, including zeros, with 23 part hashes. The huge expanded text is
  streamed into hashes and is not stored or included in this package.

## Reproduction

Use Python 3.10 or later and Node.js 18 or later. Keep assertions enabled.
From a clean extraction run:

    python -B -X utf8 verify134.py
    python -B -X utf8 verify134.py --quick
    python -B -X utf8 verify134.py --manifest-only

The full sequential driver regenerates all checks, including the two streams
and rank certificate. Quick mode omits the large rank and stream reruns,
but still compares every compressed profile entry with the timing formulas.
No verification command changes packaged data. Capture logs outside the
extracted tree. Generation switches --write are for a separate working copy.

The computation budget is 27,500,000,000 bytes. The sequential driver caps
its Windows job tree, and sets Linux address-space limits. Stream parts are
also checked against this limit. Peak child resident memory and durations
are recorded in checks/generation134.log. No expanded stream file is needed.

To evaluate a fixed pool, supply a TSV with tail and head columns:

    python -B -X utf8 weights203.py --pool pool.tsv --start 0

Both arc endpoints rotate modulo 203 for a nonzero start. Duplicate arcs
count once, invalid optional arcs are rejected. Use starts from 0 through 202.

## Provenance and checks

SOURCE134.json identifies the initial source archive's v2133b lineage.
INHERITED134.json adds the received initial archive and all current unchanged
files and specializations. SOURCE_DIFF134.patch records changes to the listed
inherited scripts, documents and data. Its exact included targets and the
intentional exclusion of PROOF_ja.md are recorded in INHERITED134.json under
patch_scope. Japanese prose remains only in PROOF_ja.md; that file's changes
are tracked by old and new SHA-256 values instead of duplicated patch text.
REVISION134b.json preserves the historical v2134a-to-v2134b record.
REVISION134c.json records the current v2134b-to-v2134c changes and unchanged
files. The English manuscript, English PDF and mathematical data are unchanged
from v2134b. The complete original English proof of v2.133 is included for the
seven-count reduction and support formula. These inherited ingredients and
the timing identities are not new independent proofs in this package.

SHA256SUMS.txt lists every packaged file except itself. The manifest does
include the lineage records and all unchanged inherited members.
REVIEW134.md identifies the distinctions raised during initial review and
the requested checks for this final distribution. CHECKS.txt records
completed author-side checks and remaining external-review limitations.

The v2134b review reported 78 PASS, one FAIL and five OPEN items out of 84.
The reported failure concerned literal names in a metadata-check expression.
The same check now constructs its terms from integer character codes.
checks/document134c.log records the exact document checker hash and individual
metadata/numerical assertions. Earlier logs remain as historical records.
These are author-side results; the external review checker was not rerun here.
The five OPEN items remain explicitly listed in REVIEW134.md. Final distribution
is a release designation, not a claim of independent mathematical verification.

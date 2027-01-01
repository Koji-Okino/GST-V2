# Generative Structural Theory v2.144 — v2144b revised review draft

**A Critical Position Boundary for Double Order Reversals, Quadratic Return
Times, and Shortest-Chain Counts for Every 223-Arm Pool**

Koji Okino / SD Lab LLC / ORCID 0009-0003-9273-9813.
Date: 2026-12-10. DOI 10.5281/zenodo.25003361. Licence: CC BY 4.0.

## Main results

- Compare code 10420 at x with 10120 at x−2, in degree j=x+y,
  x≥3,y≥1. The second count is eventually larger exactly when 3x−j≥3.
- For fixed integer c along j=3x−c, sufficiently large degrees have exactly
  one reversal for c≤2 and two for c≥3. The first block is asymptotic to
  1.400087287347… times j. For c≥3 the return block is
  j²/[9(2c−5)] − (122c²−680c+933)j/[36(2c−5)²] + o(j).
- At c=3 this becomes j²/9+j/4+o(j). The exact degree-3000 example changes
  at blocks 4201 and 1000750, with 996549 consecutive negative blocks.
- The fixed interval 334j/1000≤x≤337j/1000 through degree 1024 selects
  1575 pairs: 410 single and 1165 double reversals, with no integer ties.
  Its first double reversal is at degree 273. The single reversal at
  degree 1000 proves a necessary uniform onset of at least 1001.
- K(94)=3403. Every optional-arc pool on 223 arms has shortest length 112.

This is a census of one specified two-code construction, not all catalogue
pairs through 1024. Positive final sign for all j≥1001 does not prove that
every pair there reverses twice. Sufficiency of 1001 remains open. The
fixed-c sequences and the fixed interval are different asymptotic regimes.
No bounded O(1) error or explicit onset is asserted for the return formula.

## Files

`PROOF_en.md` and `GST_v2.144_EN.pdf` give the English paper.
`PROOF_ja.md` gives the Japanese proof; no Japanese PDF is supplied.
`ZENODO.md` contains publication metadata. `REVIEW144.md` lists eight review
points. `RANK94.md` and `TIMING223.md` give continuation details.
`SOURCE144.json` identifies 26 inherited or adapted files and their hashes.
`CHECKS.txt` describes the execution scope and receipts.
`REVISION144.md` documents v2144b. Historical PDF and staged-quick records
from v2144a are retained under `checks/v2144a/`; the ten generation receipts
at `checks/` still refer to the unchanged computational sources and data.

The `data` directory holds exact JSON certificates, catalogue data, arcs,
family totals and timing profiles. `checks` holds logs and receipts. The
`inherited` directory retains earlier definitions and proofs used here;
these files retain their original versions and dates.

## Reproduction

Use a fresh extraction with Python 3.10 or later and Node.js with BigInt
support (generation used Python 3.12.16 and Node.js v24.22.3). Run:

```text
python -B -X utf8 verify144.py --quick
python -B -X utf8 verify144.py
```

The second command is full verification. Neither command rewrites data.
Do not use Python's `-O` option. The manifest excludes only itself and
`__pycache__` files. A manifest-only check is available with `--manifest-only`.
`--skip-manifest` is intended only for an unfinished generation copy.

Quick mode recomputes algebraic identities and the 231 coefficient audit,
seven rank windows, all timing profiles, weights, rotations and the required
rank parity edges; it checks saved receipts and cross-file invariants.
Full mode additionally recomputes all selected power certificates, original
catalogue values at every certified boundary, all four rank grids, and both
complete logical streams. The generation scripts accept `--write` except
`ray94.mjs`, whose JSON output is its report. Writing generation outputs
requires making new receipts and a new manifest; do not alter a review copy.

Computations use integer or rational arithmetic and a limit of
27,500,000,000 bytes. The driver runs its child jobs sequentially, using a
4096 MiB Node old-space limit. The two 120,653,379,891-byte logical streams
are hashed in bounded buffers and are not saved. Full stream verification
does not require space for the expanded stream. No file over 400 MB is
included or intended for a Google Drive copy.

`critical144.py` constructs the reduced polynomial and certifies all positive
roots by Descartes' rule and strict adjacent integer signs. Its JSON stores
each pair, degree, tail numerator, variation count, change blocks, tie count
and a SHA-256 of all ordinary coefficients in increasing order, as comma-
separated decimal integers followed by a newline. The 24 additional cases
include five duplicates of window pairs. `recheck144.py` uses the original
catalogue and a binomial convolution, sharing the definitions but not the
polynomial recurrence; its digest covers every signed integer value.
`analytic144.py` checks finite algebra. None of these replaces the inherited
analytic proof of uniform C2 convergence.

The rank grids and timing method continue v2.143 with updated parameters.
Both stream reports include the full digest and 25 contiguous tail-label
parts, nine labels per part except the last (216–222). The header is included
only in the first part. Part byte counts sum to the full size.

## Verification status

All ten generation stages passed and their receipts are included. The full
verification driver was not executed end to end in this preparation. Quick
verification is recorded on a staged archive extraction; its inventory and
run log identify that exact stage. The final archive adds those records and
the packaging note, and regenerates the manifest. This distinction avoids
claiming that a log inside an archive records a test of that same final ZIP.

All computations and the separate implementation check are author-side
work. External independent verification remains open. The supplied v2144a
author-side review reported no mathematical error and requested an explicit
continuity argument in the moving position. Section 4 now gives that argument
through two rho-derivatives and the C2 triangle inequality, also used in
Section 5. The English and Japanese proofs agree on this addition. See
`REVISION144.md` for the change scope and the source of the review summary.

## PDF and distribution

`build_pdf.py` uses Pandoc and pdfLaTeX with standard TeX packages (including
Palatino, Helvetica, Latin Modern, AMS, microtype, booktabs and hyperref).
Typesetting is separate from mathematical verification. A saved PDF may
contain delivery provenance metadata; `checks/pdf_delivery144.json` records
the comparison with the typeset PDF. Content and rendered pages are checked.
The PDF inside the ZIP is byte-for-byte the separately delivered PDF.

Please place this draft in `V2\v2.144\work\02\`. After final designation,
copy the ZIP and English PDF to `L:\…\V2\v2.144\` and
`G:\マイドライブ\AI\V2\v2.144\`, then read back size, SHA-256 and MD5.
The author performs the Zenodo upload.

## Licence

This distribution is released under Creative Commons Attribution 4.0
International (CC BY 4.0): https://creativecommons.org/licenses/by/4.0/

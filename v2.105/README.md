# Generative Structural Theory v2.105 — final distribution

Koji Okino · SD Lab LLC · 5 December 2026 · CC BY 4.0  
DOI 10.5281/zenodo.24784789

The English paper is GST_v2.105_EN.pdf. Both proof texts, the source,
the data and the reproduction programs are included. PROOF_ja.md is the
Japanese proof. ZENODO.txt contains the deposit fields. The author handles
the deposit. This distribution contains one PDF.

## Which PDF to use

For deposit and exact comparison, extract GST_v2.105_EN.pdf from this ZIP.
The archive member has 113,114 bytes, 12 pages and no embedded files.
Its SHA-256 is
ac942ef0b181064f90ec2147fbb0405acaa734b72b76d0eaaca789271ebe1723.

The separate viewing copy of 154,779 bytes carries an embedded provenance
file. Its text and document information agree with the archive member.
All 12 pages rendered identically at 75 dpi in paired comparisons.
The two PDF byte streams differ. The manifest covers the archive member.

## Changes since prepublication check 02

Only README.md and SHA256SUMS.txt changed. The other 41 members, including
the paper PDF, both proof texts, the figure, TeX, deposit fields, all numerical
data, all programs and the original transcript, match the reviewed archive
byte for byte. GST_v2.105_precheck02.zip has SHA-256
edb31d62baa788787841f44962b9263c3df00886b6589e4971802419f4d96d11.

The previous revision fixed two Markdown labels in Section 3.3. It also
added tests for those labels and for the seven cited DOIs. The PDF was
unchanged. REPLAY.txt retains the original calculation record. The extended
checks and complete replay of the reviewed calculation files passed in the
second comparison package. Its component ZIPs and working records are
separate from this distribution.

## Scope of the checks

The reported author-side comparison v2105c recorded 136 passes, zero
failures and seven open items in 143 checks. All 21 perturbation groups
with passing checks reacted. The remaining group contained only open items.
All ten input controls triggered a response. One message-line check examined
the program and its result without testing the actual wording of the line.
These counts describe the comparison of prepublication check 02.

The seven open items concerned the external reference in two respects, the
maximum scan, mathematical proof review, execution of the supplied programs,
read-back of delivered archives and generation of 75 dpi images inside the
comparison program. These limits on that program's coverage remain recorded.
No independent mathematical review is claimed.

The preparing side checked the publisher's bibliographic record and the
inequality and theorem on printed pages 1 and 2 of reference [3]. It used
two exact-integer scans of 10,153,450 candidate upper bounds, one by
successive addition and one by interval sums. Both gave the same unique
maximizer and cumulative count. The author-side replay covered the rank
certificate, previous tables and expanded streams. At release the two input
archives were read back and compared, the scans and input checks were run
again, and the proofs, figure data and PDF copies were checked for consistency.

## Main result and scope

For the fixed GST slope, A(H) has growth exponent 2. The normalized cumulative
count has lower limit L between 1 and 3/2. Its upper limit U is at least
L + 7/26. The finite cluster set fills the interval between the limits.
Finiteness of U and optimality of 7/26 are unresolved here.

The proposal gave 1/4. Section 3.3 now keeps the digit preceding a transition
from 1 to 2. The two resulting bounds are 781/2880 and 1937/7056. Both exceed
7/26, the bound in Section 3.2. The exponent uses the approximation theorem of
Roth, K. F. (1955). Rational approximations to algebraic numbers. Mathematika,
2(1), 1–20. [https://doi.org/10.1112/S0025579300000644](https://doi.org/10.1112/S0025579300000644)

The maximum at 1125630 refers only to 1000 through 10154449, inclusive. The
plot is sampled. The finite maximum is checked at every integer in the range.
The Japanese proof treats growth after the oscillation argument and uses
local equation numbers. The two versions give the same theorems and tables.

This package includes author-side calculations and consistency checks using
previous GST results and code. It makes no claim of independent third-party
validation. The separate paths for computing errors and decoding timing data
are tests of the stated formulas. They share mathematical inputs.

## Reproduction

Extract to a fresh folder. Use 64-bit Python 3.10 or later with assertions
enabled and Node.js 18 or later on PATH. The numerical checks need no
third-party packages. Run the following command in the extracted directory.

    python -B scripts/verify.py

The launcher verifies all listed hashes, runs the calculations sequentially
and checks selected printed values, source data for Figure 1, and metadata.
On Windows it sets a 27,500,000,000-byte job memory limit on the process tree.
The archived run used Linux. The Windows mechanism was not exercised there.
Use the launcher for the complete run, including the Node.js programs.

    python -B scripts/verify.py --documents-only
    python -B scripts/verify.py --calculations-only --previous-data "PATH_TO_V2_104/data"

The second command also compares the regenerated 143-arm tables with actual
v2.104 files. Without that option the two reference hashes are still checked.
REPLAY.txt records this numerical run, with the previous directory abbreviated.
Its first 31 hashes cover the calculation programs and data then present.
The complete archive manifest additionally covers the text, PDF, plot, source,
comparison programs and transcript. Document and input checks are appended.
No verification requires storing the expanded timing table.

The optional source comparison takes both input ZIPs in the order below.

    python -B scripts/check_inputs.py "GST_v2.105_proposal.zip" "GST_v2.104_distribution.zip"

It verifies both ZIP hashes, every internal manifest entry, the eleven inherited
files, all six signed rank margins, the 145-arm summary and three tables. Neither
input ZIP is needed for the ordinary verification.

## Queries

    python -B scripts/support.py --at 1125630
    python -B scripts/support.py --at 1000000000000
    python -B scripts/verify_timing.py --pool pool.tsv --start 0

The first two commands return p, q, Q, S(H) and A(H) for 1 <= H <= 10^12.
The initial interval uses the special convention p = q = 1, Q = 5.
A pool file is UTF-8 TSV with tail and head columns, one optional arc per
row. Labels run from 0 through 144. A header alone gives an empty pool.
Duplicates are ignored. Loops and directed rim arcs are excluded. The given
start is subtracted modulo 145 before lookup. The empty pool gives 3C, and
the singleton b to b+2 gives 3C+C/10296 with C=144!/2^72.

## Evidence

- data/classification.tsv contains 1,000 reference rows from v2.103 via
  v2.104. The point law and mass formula are in classify.py. The direct scan
  in process.py uses overlapping binary words. waiting.py supplies exact
  arithmetic. The short bracket for those words cannot certify the longer
  continued-fraction prefix. The latter uses 32 decimal places as in Section 8.
- data/block_sums.tsv contains 76 prior rows. data/denominator_blocks.tsv
  records 23 whole intervals, including the last interval beyond 10^12.
  data/examples.tsv gives 86 examples with both normalizations. In the first
  interval p=1 is a sentinel. data/oscillation_checks.json records the modular
  calculation, generic parameters, word scans and prefix comparisons.
- scripts/scan.py accumulates the unsimplified point formula through 10154449
  and compares ratios by integer cross products. data/scan.json contains five
  witnesses. scripts/figure.py reproduces source/curve.tex from exact sums.
- data/rank_windows.tsv gives reduced rational margins. exact_rows.py uses
  moments and direct_rows.py uses binomial sums. ray55.mjs regenerates all
  coefficient tests summarized in data/ray55.json. Its q is the offset 54.
  The threshold combines failure at 1983, success at 1985 and the certificate
  for m >= 993. The two largest scanned sizes overlap the certificate.
- data/arcs.tsv gives weights for start zero. For incident arcs the span is
  v for 0 to v and 145-u for u to 0. Otherwise take the absolute difference.
  data/families.tsv counts bins with arc multiplicity. data/pools.json gives
  exact totals and data/timing_checks.json records the coverage.
- data/timing_profiles.tsv encodes profiles by their gcd and signed base-36
  first differences. A dash denotes an all-zero field. The first row is
  explicit. Later rows start at T(i,i+1). For 2 <= i < j < 73, add
  change(j)+(i-2)*slope(j) to T(i,j) for the next entry. The Python decoder
  compares every integer with the Node.js formula. The five-arm enumeration
  and six rejected coverage controls are additional finite checks.

## Expanded stream

data/expanded.json describes 54,491,580 data rows in lexicographic arc and
time-pair order. The ASCII stream with header and LF endings has 12,536,220,085
bytes. The default checks stream it without saving it. To write it deliberately,
select a new path on local PC storage with enough space.

    python -B scripts/verify_timing.py --timing timing_145.tsv

Keep this optional file on the PC. It exceeds 400 MB and must not be copied
or uploaded to Google Drive.

## Source and attribution

The numerical routines and rank and pool proof sections adapt Koji Okino's
earlier GST work under CC BY 4.0, chiefly v2.88, v2.90 and v2.102–v2.104.
The current changes concern normalized cumulative counts, exact scans,
rank 55 and 145-arm tables. See the paper for references. Tectonic built
source/paper.tex with source/curve.tex, P052, Open Sans, DejaVu Sans Mono
and Latin Modern Math. Adjust the P052 path for another installation.

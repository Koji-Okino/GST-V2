# Generative Structural Theory v2.104 — final distribution

Koji Okino · SD Lab LLC · 5 December 2026 · CC BY 4.0  
Reserved DOI [10.5281/zenodo.24763604](https://doi.org/10.5281/zenodo.24763604)

The English paper is GST_v2.104_EN.pdf. PROOF_en.md and PROOF_ja.md contain
the English and Japanese proof texts. ZENODO.txt contains the deposit fields.
The release archive contains one PDF. The author handles the Zenodo deposit.

## What changed since preliminary check 01

Only README.md and SHA256SUMS.txt changed. The remaining 33 files are
byte-identical to the reviewed package, including the English PDF, both proof
texts, the TeX source, the deposit fields, the replay record, all data and
all programs. The reference package is GST_v2.104_precheck01.zip, SHA-256
c8d8624bf0f25880007b7a413a510c7d599017df005c653c373cdc13c6797032.

For deposit and archival comparison, extract the English PDF from this ZIP.
Its size is 105454 bytes and its SHA-256 is
11e24f88d8f3f56d456a57abdacf89047f6903779bd6fb4b5b058c8963ac28c8.
The recipient reported that a standalone viewing copy contained an embedded
file and rendered identically on all eleven pages. Use the archive member
for byte comparisons. Figure 1 has a graphical reading guide in the PDF and
a numerical description in the English Markdown. Both give the same example.

## Scope of the review

Two author-side matching records were reported. Record v2104b covered
preliminary check 01 with 73 passes, zero failures and five open items.
Record v2104a covered the proposal with 42 passes, zero failures and four
open items in its 46-item text check. Its corrected arithmetic test passed
seven checks and the derivation-note test passed six. The later proposal
comparison matched the reviewed package, including the six rank rows and
the compressed profiles. The original verdicts are preserved separately.

The four open items in v2104a concerned the lost message's original bytes,
review of the proofs and accompanying notes, execution of the supplied
programs by the recipient, and external references. The author-side replay
of the complete preliminary archive passed all numerical checks, including
the comparisons with the preceding release. Its transcript differs from
REPLAY.txt only in the number of hashed files and the previous-data path.
Both interval sums agreed at every upper bound through one million and
on all 76 reported block rows. These checks do not establish independent
verification or byte identity of the lost message.

The author-side source check confirmed the publication details of
[3, Morse and Hedlund](https://doi.org/10.2307/2371431) and
[8, Rotondo and Vallée](https://doi.org/10.1137/1.9781611974775.10).
The recurrence formula and quotient were checked in equations (1.1) and
(1.2) of the [public manuscript of reference 8](https://arxiv.org/pdf/1610.01479).
The original passage in the 1940 article was not checked directly.

## Precision of the continued-fraction inputs

Section 8 uses two rational brackets for different tasks. The endpoints
3799337236384/(2*10^13) and 3799337236385/(2*10^13) suffice for the tested
finite word scans. They give different partial quotients, 16 and 23,
immediately after denominator 591161. The longer prefix for cumulative
counts uses the 32-decimal-place bounds on alpha in Section 8. Both give
partial quotient 17, next denominator 10154450 and the same convergents
through denominator 1121419311431. The shorter bracket was not used to
certify the large cumulative totals.

## Reproduce the results

Extract into a new folder. From that folder use 64-bit Python 3.10 or later
with assertions enabled and Node.js 18 or later. No additional packages are
needed to run the mathematical verification.

    python scripts/verify.py

The launcher verifies every listed SHA-256, checks the two support formulas
and cumulative sums, scans actual words, verifies the rank and infinite-domain
certificate, regenerates the pool data and hashes both expanded streams.
It also compares selected printed witnesses in the TeX and Japanese text with
the stored results. Any failed assertion or subprocess stops the replay.
For a fast check of member hashes and document witnesses only, run

    python scripts/verify.py --documents-only

On Windows the launcher first applies a Job Object memory ceiling of
27,500,000,000 bytes to its process tree. Failure to apply it stops the run.
Use the launcher for a sequential PC replay. Direct Node invocations do not
install this limit. The archived execution ran under Linux with Python 3.12.16
and Node.js v24.22.3. The Windows-specific mechanism was not exercised there.

The standard replay regenerates the two 141-arm tables and checks their stored
v2.103 hashes. For actual file comparisons, supply the preceding data directory.

    python scripts/verify.py --previous-data "PATH_TO_V2_103/data"

The v2.103 package is optional. Its two large tables are not duplicated here.
The archived replay had access to both and records BYTE_EQUAL for each.

## Query one length or one pool

    python scripts/support.py --at 178
    python scripts/support.py --at 1000000000000

These queries return p, q, Q, S(H) and A(H) for 1 <= H <= 10^12. The prefix
is certified by the two rational bounds in Section 8. The first interval
uses the special convention p = q = 1, Q = 5. The pointwise count at 178 is
357. The cumulative count through 278 is 89309.

    python scripts/verify_timing.py --pool pool.tsv --start 0

Use a UTF-8 tab-separated file with columns tail and head. List one optional
arc per line using labels 0 through 142. Duplicates are ignored. The header
alone gives an empty pool. Loops and directed rim arcs are invalid. The
starting leaf is subtracted modulo 143 before looking up the weights.
The count for the empty pool is 3C. The singleton from b to b+2 gives
3C+C/10011, where C=142!/2^71.

## Evidence and scope

- data/classification.tsv is the original 1,000-row v2.103 reference table.
  The inherited count and positive joint masses are in scripts/classify.py.
  The direct scan in scripts/process.py uses overlapping binary substrings.
  scripts/waiting.py supplies exact arithmetic and the two rational bounds.
- data/support_checks.json lists the 27 direct lengths and all convergents.
  The direct test compares the complete map of masses as integer pairs in
  the basis 1, alpha. The generic tests use coprime p < q <= 60 and partial
  quotients 1 through 6. They compare the unsimplified expression with the
  interval shape, two prefix sums, and the stated extrema when p >= 2.
- data/block_sums.tsv records each full or truncated block for five targets.
  Each total is obtained by summing intervals. The separate loop through
  10^6 checks every prefix against an accumulated pointwise formula.
  The enumeration flag describes the computation of the aggregate itself.
  The separate small-length atom test visits all positive pairs through 1000.
- data/rank_windows.tsv gives exact signed differences of absolute errors.
  scripts/exact_rows.py uses moments and scripts/direct_rows.py uses the
  binomial sum. scripts/ray54.mjs regenerates every coefficient test for
  m >= 975. data/ray54.json is a summary of that executable certificate.
  Its q is the offset 53. Sections 2 and 3 use q for a denominator.
- data/arcs.tsv lists every labelled optional arc at start zero. The weight
  is the sum over its timing profile. The incident span is v for 0 to v and
  143-u for u to 0. For other families use the absolute difference of labels.
  data/families.tsv counts bins with arc multiplicities. data/pools.json
  records exact totals. data/timing_checks.json records the tested scope.
- data/timing_profiles.tsv encodes each profile using its gcd and signed
  base-36 first differences. A dash is an all-zero field. The first row
  is explicit. Each later row starts with T(i,i+1). For 2 <= i < j < 72
  the next value adds change(j)+(i-2)*slope(j) to T(i,j). The encoder checks
  every reconstruction. The Python decoder compares all 1,433,916 integers
  with the uncompressed Node.js formulas. These paths share the underlying
  mathematical formulas. The five-arm state enumeration is a separate test.

## Expanded timing data

Default verification streams 51,536,628 data rows in label order, then in
lexicographic time-pair order. data/expanded.json gives the SHA-256 and the
size of 11,650,757,500 bytes, including the ASCII header and LF line endings.
No expanded file is required. Only if a local copy is needed, select a new
path on the PC with enough space.

    python scripts/verify_timing.py --timing timing_143.tsv

Keep the expanded TSV on local PC storage. It exceeds 400 MB and must not
be uploaded or copied to Google Drive.

## Provenance and review

The timing, ranking, and word routines adapt Koji Okino's earlier GST work
under CC BY 4.0, especially v2.88, v2.90, v2.102 and v2.103. This edition
changes the target rank, arm count and tests and adds the two interval
sums, extremum checks, boundary scans and supporting proof. For the direct
inputs the SHA-256 values are

    b5bd3c756d6617e9b7094db9c14500a0a252c7baf363edac968927aadb6bea0f  GST_v2.103_distribution.zip
    f092034f7dd52b53cdc3c7b7a1792ea60f41ed372b5bf77284cc9aa363c2eaeb  GST_v2.104_proposal.zip

REPLAY.txt records the sequential calculation run. The 26 entries checked
at its start were the calculation files and data then available. The local
path to the previous data folder is shortened in the transcript. The final
archive manifest also covers the paper, supporting texts, document checker
and transcript. A separate extraction check covers that complete manifest
and the printed witnesses. The normalized-extrema qualification in the
abstract and two editorial clarifications were checked in the final PDF.

The source in source/paper.tex was built with Tectonic, P052, Open Sans
and Latin Modern Math. Adapt the P052 font path for a different installation.
No TeX installation is needed to read the PDF or replay the calculations.
The archived English PDF is the copy covered by the SHA-256 manifest.

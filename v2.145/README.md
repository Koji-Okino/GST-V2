# Generative Structural Theory v2.145 — v2145c formatting revision draft

**Eventually Exact Quadratic Return Blocks, Sharp Periods of the Rounding
Corrections, and Shortest-Chain Counts for Every 225-Arm Pool**

Koji Okino / SD Lab LLC / ORCID 0009-0003-9273-9813.
Date: 2026-12-10. DOI 10.5281/zenodo.25003449. Licence: CC BY 4.0.

## Results

For fixed integer c≥3, j=3x−c and t=2c−5, the return block is eventually
exactly ceil(Q_c(j)), where Q_c is the rational quadratic in Section 2.
The real return is Q_c(j)+o(1). Its rational phase cannot be an integer,
which settles rounding for all sufficiently large x. The least period of
the rounding correction is 4t²/gcd(3,t) in x. At c=3, j=3n, the return is
eventually n²+floor(3n/4).

A complete finite census for c=3, n=9..512 has 504 pairs. Exactly ten
predictions are one block early; the last is n=41. All other n in that
range agree, as do seven listed larger cases. This proves a necessary
onset of at least 42, not that 42 is sufficient. No explicit sufficient
onset for fixed c is proved. All twenty c=4..8 examples in the separate
grid still disagree with the eventual formula; none is filtered out.
There are 531 exact polynomial certificates and 3,233 original-definition
value checks. The fixed-interval onset problem from v2.144 remains open.

K(95)=3,441, with 24,059 span comparisons and 738,112 Newton coefficients:
616,302 positive, 121,810 zero, none negative. Every pool on 225 arms has
shortest length 113. There are 50,175 arcs, 889 timing profiles and
5,625,592 profile entries. Both 126,531,826,450-byte logical streams agree
in full and in 25 contiguous parts; the expanded bytes are not saved.

## Files and provenance

PROOF_en.md and GST_v2.145_EN.pdf give the English paper. PROOF_ja.md gives
the Japanese proof; no Japanese PDF is supplied. ZENODO.md contains the
registration metadata. REVIEW145.md lists the review priorities.
RANK95.md and TIMING225.md provide the continuation details.
SOURCE145.json records inherited/adapted files against the final v2144b
archive. Earlier proofs and the exact reduction retain their old names
under inherited/. They are inputs, not new v2.145 results.

The endpoint formulas and all exact certificates are under data/. All
pre-existing checks/ files are retained unchanged. New 145c records apply
to the current formatting revision. REVISION145.md describes its four
source edits; checks/revision145b.md and checks/packaging145b.txt preserve
the preceding revision and packaging notes. PACKAGING145.txt describes
the current package.

## Reproduction

Use Python 3.10 or later and Node.js with BigInt support. Generation used
Python 3.12.16 and Node.js v24.22.3. No third-party Python package is needed
for the computation checks. Do not use Python's -O option.

```text
python -B -X utf8 verify145.py --quick
python -B -X utf8 verify145.py
python -B -X utf8 verify145.py --manifest-only
```

The driver is read-only and runs child jobs sequentially. Quick mode
regenerates algebra, endpoint audits, phase tables, seven rank windows,
parity edges, timing profiles, weights and rotations; it checks saved
large-run evidence and cross-file invariants. Full mode also regenerates
the reduced-polynomial certificates, the original-definition values,
all four rank grids and both complete logical streams.

Computations have a 27,500,000,000-byte limit; Node uses a 4096 MiB old-space
limit. Streams are hashed in bounded buffers. Their large byte counts do
not indicate stored files. No file over 400 MB is supplied or intended
for a Google Drive copy. Generation programs accept --write, except that
ray95.mjs prints its complete JSON report to stdout. Changing generation
outputs requires new receipts and a new manifest.

Ten generation stages passed individually during v2145a preparation.
The retained v2145b staged quick run passed. The current v2145c revision
changes only four math-delimiter locations in the English source, its PDF
and accompanying revision records. It reruns the saved-evidence checker
and final manifest checks, but no numerical quick or full computation.
The historical quick logs are not relabelled as v2145c executions.

## Scope of mathematical review

The supplied record 02 reports that the two proof clarifications are
correct, with PASS 20, FAIL 0 and OPEN 3. It describes author-side review
without executing the distribution programs. Its original records are
not included or independently inspected here. This formatting revision
does not close an OPEN item or provide independent external verification.

## PDF and handoff

build_pdf.py uses Pandoc and pdfLaTeX with standard TeX packages. The
English PDF is checked visually. The saved standalone PDF is read back,
compared with the typeset PDF and embedded byte-for-byte in the ZIP.
The current PDF checks are in checks/pdf_layout145c.json and
checks/pdf_delivery145c.json. The similarly named 145 and 145b files
describe the earlier PDFs only.

Place the two draft files in V2\v2.145\work\03\. After final designation,
copy the ZIP and English PDF to L:\…\V2\v2.145\ and
G:\マイドライブ\AI\V2\v2.145\, then read back size, SHA-256 and MD5.
The author performs the Zenodo upload.

## Licence

Creative Commons Attribution 4.0 International (CC BY 4.0):
https://creativecommons.org/licenses/by/4.0/

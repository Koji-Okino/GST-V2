# Generative Structural Theory v2.147 — v2147b review draft

**Exactly Two Order Reversals, Sharp Return Thresholds at 42, 8 and 5, and Shortest-Chain Counts for Every 229-Arm Pool**

Koji Okino / SD Lab LLC / ORCID 0009-0003-9273-9813  
2026-12-11 / DOI 10.5281/zenodo.25003548 / CC BY 4.0

## Revision from v2147a

Section 5 now derives the initial upper bound at l=y-8. Substitution
gives r_l/n <= 7633/400 < 26. All 16 derivative boxes, the calculation
programs and the data are unchanged. The PDF builder keeps each of
the five reference DOIs on its own line. The source map and the
staging and delivery records reflect this revision.

## Paper and data

Start with GST_v2.147_EN.pdf or PROOF_en.md. PROOF_ja.md contains
the Japanese proof. ZENODO.md supplies the proposed metadata.
RANK97.md and TIMING229.md detail the two continuing calculations.

For j=3n, x=n+1, compare 10420 at x with 10120 at x-2. From n=4
there are exactly two simple real zeros on m>=j+1. Deleting integer
ties gives two reversals. The final zero is never integral, but the
integrality of the first one remains open for n>=16.

The quadratic ceiling is exact for every n>=42 and fails at 41.
For n>=4 the following integer expression returns the final block.
Here div denotes floor division of positive integers.

    d = 256*n**3
    a = 256*n**5 + 192*n**4 - 208*n**3 + 648*n**2 + 2463*n + 32768
    k = (a+d-1) div d

This uses a chosen last coefficient 128 for integer prediction.
The real asymptotic coefficient at that order is 18291/512.
Only the specified critical sequence is covered.

## Evidence

- proof147.py and first147.py produce the sparse sign certificates
  and the 16 exact derivative boxes. In first147.json the last column
  of each box is a downward rounding, never the bound used for a test.
- grid147.py propagates unit vectors and checks 3,480 exact values.
- finite147.py certifies the short prefix and the optimal windows.
  cross147.py checks 2,044 pairs of signs in 518 cases. Its digest
  uses LF-terminated ASCII rows, tab-separated n, numerator,
  denominator, scaled catalogue value and scaled reduced value.
- boundary147.py and ray97.mjs give K(97)=3513. The first tests seven
  sizes. The second regenerates four complete Newton grids and the
  fixed-span and adjacent tests. The saved grids are sign summaries.
- pool229.mjs, weights229.py and rotation147.py check the 229-arm
  timing and rotation data. expanded229.mjs and decode229.py hash
  138,694,884,802 bytes in separate passes. No expanded stream is stored.
- SOURCE147.json identifies 22 identical files and 13 adaptations
  against the v2146b archive. PROOF146_en.md was moved under inherited/.
  The unresolved-onset label in data/tail146.json belongs to that
  earlier work. Only its 511 cases at c=3 enter the regression check.

## Reproduction

Use Python 3.10 or later with assertions enabled and a recent Node.js
with BigInt. No third-party arithmetic package is required. Generation
used Python 3.12.16 and Node.js v24.22.3. From a fresh extraction run

    python -B -X utf8 verify147.py --manifest-only
    python -B -X utf8 verify147.py --quick
    python -B -X utf8 verify147.py

The third command includes the four expensive stages omitted by the
second. The verifier runs stages sequentially. Keep the 27,500,000,000
byte calculation limit. Node uses a 4096 MiB old-space limit. The
generation recorder is a Linux utility and writes files. Do not run
it or generation switches on the reference copy.

The PDF builder requires Pandoc, pdfLaTeX and the listed TeX packages
and fonts. Run it in a separate copy. Delivery rewrites the PDF
container. See checks/pdf_delivery147.json for the before and after
hashes and comparison scope. A locally rebuilt PDF need not have
the distributed hash.

CHECKS.txt describes the computation and packaging records.
REVIEW147.md lists open questions for mathematical review.
All checks are on the drafting side. No independent verification
is claimed.

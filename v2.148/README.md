# Generative Structural Theory v2.148 — v2148c revised review draft

**Two Order Reversals Without Integer Ties, a Prime-Power Test for Adjacent Coefficients, and Shortest-Chain Counts for Every 231-Arm Pool**

Koji Okino / SD Lab LLC / ORCID 0009-0003-9273-9813  
2026-12-11 / DOI 10.5281/zenodo.25003589 / CC BY 4.0

## Reading the paper

The English paper is GST_v2.148_EN.pdf. Its source is PROOF_en.md.
PROOF_ja.md gives the Japanese proof. ZENODO.md contains the record text.
RANK98.md and TIMING231.md detail the continuing calculations.

At x=n+1 compare 10420 with 10120 at x-2, using j=x+y and m>j.
The new exclusion covers n>=2, 2y>=3n and 10m<=43n.
On j=3n, combining it with v2.147 rules out every admissible integer
tie. For j=3x-c with any fixed integer c, the conclusion holds for
all sufficiently large x. The onset in this last result depends on c.

The proof uses [1] for the earlier root locations, [2] for the
large-block limit and [3] for the first-crossing limit. Relevant
earlier texts are in inherited/. The current proof resolves the
question left open in the archived v2.147 text. File references
within earlier texts refer to their original distributions.

## Reproduction

Use Python 3.10 or later with assertions enabled and a recent Node.js
with BigInt. Generation used Python 3.12.16 and Node.js v24.22.3. The
arithmetic checks use only their standard libraries. Extract into a
clean directory, keeping the file names and contents unchanged.

    python -B -X utf8 verify148.py --manifest-only
    python -B -X utf8 verify148.py --quick
    python -B -X utf8 verify148.py

The verifier runs sequentially. The second command repeats the new
arithmetic, earlier root certificates, rank boundary, parity tests,
profiles, weights, rotations and record checks. The third also repeats
the four rank grids, adjacent tests and the two complete stream passes.
No expanded stream is stored. The calculation limit is 27,500,000,000
bytes. The Node old-space setting is 4096 MiB.

The Linux generation recorder capture148.py and switches such as
--write modify output files. Use them only on a separate working copy.
The optional build_pdf.py requires Pandoc, pdfLaTeX and the packages
and fonts listed in its source. In v2148b, the freshly generated PDF
and the delivered PDF differed in internal container format. The
comparison between those two v2148b PDFs found identical text and
rendering; this statement does not compare v2148b with v2148a.
Relative to v2148a, v2148b changed page 7. The v2148c PDF is
byte-identical to the delivered v2148b PDF. A new build need not
have the same file digest.

## Revision v2148c

The README now names the two PDFs compared above. The supplementary
Section 6 check for 720<=n<=1500 is supplied as tail148.py, with
data/tail148.json, checks/tail148.log and checks/tail148.json.
Run it alone with:

    python -B -X utf8 tail148.py

Both quick and full verification also run it. It uses exact integer
cross-products and records all 781 rows (391 even and 390 odd),
their arithmetic digests and the execution receipt. It supplements
the proof for all n>=720. The paper, both proof sources and every
pre-existing data file are byte-identical to v2148b.

## Revision v2148b

Section 6 now retains the odd-n floor correction explicitly. Its
exponential lower bound uses 120*n^2 in place of 40*n^2 and the final
integer comparison uses 2^23 in place of 2^21. The onset n=720 and
all theorem statements are unchanged. height148.py checks the revised
constants exactly; at v2148b every data/ file was unchanged from v2148a.
See CHECKS.txt for the rerun scope and REVIEW148.md for review points.

## Evidence guide

- gcd148.py checks prime powers for five families of binomial products.
- strip148.py checks the 4,222 small cases by the catalogue, the
  factorial recurrence and the two adjacent coefficients.
- height148.py proves the finite inequalities by rows. The digest
  uses LF-terminated ASCII, tab-separated n, b, V and 49152*n^5*L_b.
- tail148.py checks both mode indices, binomial and modal bounds,
  the displayed bound to the tenth power and the final comparison
  to the fifteenth power for all 781 integers from 720 through 1500.
  Its source specifies the exact binary row-digest format.
- audit148.py traverses the same region by columns and rechecks both
  signs at 531 earlier first reversals. The earlier file tail146.json
  retains historical labels about the return formula.
- proof147.py, first147.py and finite147.py regenerate the earlier
  polynomial tables, derivative boxes and small degrees.
- boundary148.py and ray98.mjs cover rank 98. The saved grid entries
  are sign summaries. The full verifier regenerates all differences.
- pool231.mjs, weights231.py and rotation148.py cover profiles and
  labelled counts. For a particular pool see TIMING231.md.
  expanded231.mjs and decode231.py compute separate SHA-256 digests.
- SOURCE148.json maps 23 unchanged and 13 adapted program, supplement
  and data files to the v2147b ZIP. CHECKS.txt describes the retained
  receipts, test scope and corrections during preparation.

These are author-side checks. Independent verification is outstanding.

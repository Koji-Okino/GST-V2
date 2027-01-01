# GST v2.128 revised review distribution (v2128b)

Koji Okino · SD Lab LLC · 2026-12-08 · DOI 10.5281/zenodo.24891476  
CC BY 4.0. All checks are author-side. Independent verification remains pending.

This revision corrects the thousands-separator spacing in the arc-count
formula in both proof sources and rebuilds the English PDF. REVISION128b.md
describes the change, the supplied review report, the fresh verification
scope and the remaining limitations. REVISION128b.patch contains the two
proof-source edits. Logs with a 128b suffix record this revision; the
original logs remain as historical records of the received proposal.

For a given number of price vectors, how many irredundant fixed interval
designs can minimize at least one of the corresponding costs? At distance
three, choosing two vectors optimally covers 1,114,560 designs. A third
adds 336,000 and a fourth adds the last 180,000. In this experiment one
can add a vector at each step while remaining optimal at every step.

The four products and the need for four settings come from v2.127. The
single-family size comparison already occurs in v2.126. The new results
determine the intermediate maxima, equality cases including all proper
subfamilies at distance one, and counts of actual maximizing integer price
sets for every price bound. The best choice for a given number of vectors
can depend on distance. The universal binary count concerns four vectors.

## Reading guide

- PROOF_en.md, GST_v2.128_EN.pdf and PROOF_ja.md contain the two proof texts and the English PDF. Section 3 gives the coverage table, Section 4 proves uniqueness and counts exceptional choices, and Section 5 counts price vectors.
- ZENODO.txt, REFERENCES.txt, REFERENCE_CHECK128.txt and paper/metadata128.json supply the proposed publication fields and their source record.
- coverage128.py generates data/coverage128.json. Each series row has a distance k, price cap H, local factors, the four maxima, losses, winning maximal products and collection counts. The indices 00, 01, 10 and 11 refer to Lemma 1. Each row stores all 15 nonempty unions. The price table uses k = 1, 2, 4, 13 to represent the four regimes and H = 1 through 20.
- check_coverage128.py records its separate class-pair and finite enumeration checks in data/verification128.json. The class answers come from mix116.py and the inherited inputs in data/. The two coverage programs do not import one another.
- rank78.py and ray78.mjs give the finite comparison and the all-larger-odd-count certificate. Data are in data/rank78.json, spans78.json and ray78.json under data/.
- TIMING191.md, pool191.mjs, weights191.py, expanded191.mjs, decode191.py and rotation128.py give the 191-arm calculation and endpoint checks. In data/, pool191.json summarizes the computation, timing191_profiles.tsv encodes the profiles, arcs.tsv lists each weight, families.tsv gives subtotals and expanded191.json and decoded191.json record stream hashes.
- INHERITED128.json identifies the v2.127 source archive, 20 unchanged files and 14 specializations. SOURCE_DIFF128.patch records those changes. The new proof texts, catalogue logic and document checks are separate. The baseline107 tree supplies the inherited rank and timing routines.
- verify128.py coordinates the checks. generate128.py regenerates the numerical series. budget_check128.py checks the resource settings. copycheck128.py can verify matching records and compare complete copies. document128.py checks paired displays, metadata, residues and PDF navigation. paper/build_pdf.py, paper/preamble.tex and paper/compare_pdf.py support the PDF.
- CHECKS.txt, checks/ and REVIEW128.md describe the runs, development corrections, limitations and questions for review. SHA256SUMS.txt lists every other file.

## Reproduction

Use a clean extraction. Keep assertions enabled. Use Python 3.10 or later
and Node.js 18 or later for the mathematical checks. Tested versions are
recorded in checks/environment128.json. Run these commands separately
from the package directory. Keep redirected output outside that directory.

~~~text
python -B -X utf8 verify128.py --manifest-only
python -B -X utf8 verify128.py --quick
python -B -X utf8 verify128.py
python -B -X utf8 document128.py
~~~

The quick run verifies the inventory, catalogue, finite search, timed
weights, rotations, budget configuration and parity edges. The full mode
also recomputes the seven boundary cases, profiles, all Newton tables
and both streams sequentially. The document check requires PyMuPDF.
Use --skip-manifest only while preparing a working copy. For example,
to query k = 3 at price bound two, run

~~~text
python -B -X utf8 coverage128.py --distance 3 --price-bound 2
~~~

The maxima are always the unrestricted real-price maxima. The integer
counts tell how many price sets meet those targets. At H = 1 all counts
are zero. For a pool TSV with tail and head columns, use

~~~text
python -B -X utf8 weights191.py --pool pool.tsv --start 190
~~~

The leaf labels are 0 through 190. Repeated arcs count once. Rebuilding
overwrites outputs, so use a separate working copy. Run coverage128.py
--write, then check_coverage128.py --write, then generate128.py, all
with Python -B -X utf8. Compare the two stream reports afterwards.
PDF rebuilding uses Pandoc, XeLaTeX, DejaVu and Latin Modern Math. Run
python -B -X utf8 paper/build_pdf.py in a working copy. Delivery metadata
can change PDF bytes. Compare content with paper/compare_pdf.py BEFORE AFTER.

## Resource limit and disposition

The calculation budget is 27,500,000,000 bytes. Use the sequential Python
driver so its child processes inherit the configured limit. The logical
timing stream is hashed incrementally and never saved as a single file.
Keep any locally generated files above 400 MB on the PC only.

This is a proposal for review. After approval, copy the agreed distribution
ZIP and standalone English PDF to both …\V2\v2.128\ and
G:\マイドライブ\AI\V2\v2.128\ and read each destination back to compare byte
counts and SHA-256 against the approved files. The author handles Zenodo
submission. No placement or publication is implied by this package.

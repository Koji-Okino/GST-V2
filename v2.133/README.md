# Generative Structural Theory v2.133

**Final distribution v2133b** · Koji Okino · SD Lab LLC · 2026-12-09  
DOI 10.5281/zenodo.24938456 · CC BY 4.0

## Using the lottery

Draw one of N equally likely tickets before learning either the target or the
distance. Each ticket gives a permutation of A=00, B=01, C=10 and D=11.
The first r symbols specify the settings at stage r. Repeated permutations
are allowed. The benchmark may use arbitrary probabilities and knows the
target. Neither parameter responds to the realized draw.

Run this example from the extracted directory.

    python -B -X utf8 tickets133.py --tickets 32

The allocation on ABCD, ACBD, CABD, CADB, CBAD is (9,2,4,11,6).
The four factors are 21/32, 17/32, 21/32 and 1. Replace 32 by any positive
ticket count. For N at least 47, the support histogram uses a residue
polynomial. The program computes all counts without listing every law in
that range. Integer conversion limits of the Python installation may apply
to extremely long decimal inputs.

## Reading the proof and data

- GST_v2.133_EN.pdf is the nine-page paper. PROOF_en.md is its source.
  PROOF_ja.md is the only Japanese text. ZENODO.txt and REFERENCES.txt
  give the submission fields.
- Sections 1–3 establish the sharp factors, the 33-ticket divisibility
  condition and an allocation. Sections 4–6 give the bijection, the sharp
  quasipolynomial thresholds and the unique set of five orders.
  Uniqueness concerns the set of available maximal-family permutations.
  Allocations for an individual N can differ.
- data/tickets133.json contains the order signatures, 57 base allocations,
  33 residue reports, small counts, and examples. data/dp133.json gives
  separate dynamic-programming counts through 132. Support arrays use the
  support size as index, including a zero at index zero.
- data/templates133.csv gives the 1,081 cases at N=r for 1 through 33.
  The outside column is a space-separated multiset, possibly empty.
  Its number of distinct members is h. The seven e columns record excess
  counts. Add m times (9,2,5,9,4) to the last five columns at N=33m+r.
  Some cases have no nonnegative solutions at small N.
- data/quasipolynomials133.csv uses c0+c1*m+c2*m^2 with r in 1 through 33.
  A multiple 33t therefore uses r=33, m=t-1. The valid_from_N column gives
  the common threshold across residues. data/small133.csv lists the exact
  counts through 46 with an allocation on the five universal orders.
- data/distance133.json contains all seven witness tests, forward differences
  for the maxima and triple threshold, and the intermediate Q values.
  The inherited English proof is in inherited/PROOF132_en.md.
- Section 7 and RANK83.md describe the error, coefficient recurrence and
  normalization. data/ray83.json records sign totals. Full verification
  regenerates the triangular tables in memory. Section 8 and TIMING201.md
  give the graph conventions and all timing formulas. data/arcs.tsv gives
  each arc weight at starting leaf zero. The two logical-stream reports
  include part sizes and SHA-256 digests.
- CHECKS.txt separates calculations performed for this version from inherited
  assumptions. REVIEW133.md summarizes the v2133a review, gives the exact
  coordinate minima and separates the two steps in the uniqueness proof.
  INHERITED133.json identifies both source archives.
  Paths beginning with prev/ and init/ in SOURCE_DIFF133.patch refer to
  the predecessor and initial study respectively. The six unchanged files
  retain historical names or comments. Use the top-level drivers below.

## Reproducing the calculations

Use Python 3.10 or later and Node.js 18 or later with assertions enabled.
Start with a clean extraction. Keep new logs outside it. The manifest covers
every other distributed file. The numerical checks use standard libraries.

    python -B -X utf8 verify133.py --manifest-only
    python -B -X utf8 verify133.py --quick
    python -B -X utf8 verify133.py
    python -B -X utf8 document133.py
    python -B -X utf8 check_finalization133b.py

The finalization check enumerates all 42,504 five-element sets, checks the
coordinate minima and compares the retained files with the reviewed hashes.
Optional arguments --reviewed-zip PATH and --study-zip PATH also check the
original archives. Keep these archives outside the extraction. The document
check additionally needs PyMuPDF. Quick mode recomputes the
ticket, distance, weight, rotation and parity checks and compares the stored
reports. Full mode also reruns the boundary sums, pool generation, Newton
tables and both complete streams. It can take several minutes.

For a fixed pool, supply a TSV with tail and head columns, using labels
0 through 200. Duplicate arcs count once. Loops, rim arcs and invalid
labels are rejected. The following command uses starting leaf 200.

    python -B -X utf8 weights201.py --pool pool.tsv --start 200

To regenerate data, use a separate working copy and run these commands in
order. Regeneration can change logs, line endings or timestamps.

    python -B -X utf8 tickets133.py --write
    python -B -X utf8 check_tickets133.py --write
    python -B -X utf8 tables133.py --write
    python -B -X utf8 distance133.py --write
    python -B -X utf8 generate133.py

For typesetting use a configured XeLaTeX installation with Latin Modern
and the packages listed in paper/build_pdf.py. In a separate copy run
python -B paper/build_pdf.py --work-dir EXTERNAL_DIRECTORY.
The distribution PDF is the reference for typography. PDF bytes depend
on the typesetting environment and timestamps.

## Resources and status

The PC calculation limit is 27,500,000,000 bytes. Use the sequential
verification driver. It applies a Windows Job Object memory limit or
a Linux address-space limit. Both expansions consume the stream one arc
at a time. No complete 69,920,465,439-byte file is required. All distributed
files are under 400 MB. Any larger local output stays on the PC.

The author-side review of v2133a reported 82 PASS, 0 FAIL and 5 OPEN
among 87 items. All five review items remain open. The PDF, proofs,
submission fields, numerical data and existing programs are unchanged.
REVISION133b.json records the changes relative to the reviewed archive.
INHERITED133.json describes the original build v2133a. Independent
verification remains pending.

# Generative Structural Theory v2.124

Koji Okino · SD Lab LLC · 7 December 2026 · Confirmation distribution · DOI 10.5281/zenodo.24891378

Start with GST_v2.124_EN.pdf, PROOF_en.md or PROOF_ja.md. This version
resolves the positive-substitution boundary of v2.123 in the fixed
experiment. It contains proofs, executable checkers, exact data and
run logs. These are author-side checks, not independent validation.
Only the English paper is supplied as a PDF. The Japanese companion
is PROOF_ja.md. ZENODO.txt contains the publication metadata.

## Reproduction

Extract the ZIP into a fresh directory and keep additional outputs outside
that directory. Use 64-bit Python 3.10 or later with assertions enabled,
and Node.js 18 or later. No external Python modules are needed.

~~~text
python -B verify124.py --manifest-only
python -B verify124.py --quick
python -B verify124.py
~~~

The quick check includes all finite strategies through e=5, all three
infinite induction tables, the separate type-91 table, previous central
lower tests, incidence totals, all arc weights, and the horizontal orders
of the rank certificate. It compares the saved numerical summaries.
Full mode also recomputes the seven boundary rows, timing profiles,
the complete infinite rank comparison and both labelled streams.
The normal launcher is sequential. Windows applies the 27,500,000,000
byte limit to a Job Object. Linux uses a per-process address-space
limit up to that value. Each 42,685,454,434-byte stream is cumulative.
No such file is materialized. Both streams use 21 parts.

## What each check does

* repertoires123.py and classify123.py retain the previous experiment,
  group counts and lower tests. Their printed totals concern v2.123.
  verify_lower.py replays the mixed lower certificates.
* count124.py applies the rule to all repertoires and separately to
  those requiring 81. data/counts124.json includes the exact distribution
  of all-budget common starts. Inherited allowed(p,e) is used only for
  its rule. Separation must be checked before evaluating that rule.
* verify_joint124.py reads the 36-label finite strategies. In each
  compressed JSON file a group gives the permitted extra ternary types,
  the list of physical starts and its decision table. A row has remaining
  depth, e+1 masks on A, e+1 masks on B and an action code. Masks are
  in increasing order of credit. Negative codes denote cuts on A,
  1 to 22 are cuts on B with the actual crossing for code 9. Higher
  codes specify a central ternary type, with A merged. The verifier
  reconstructs the root from physical replies and walks all live answers.
* verify_boxes124.py checks all 35 ordered cuts, the maximal blocks,
  the physical actions, signed budgets and strict rational inequalities.
  A compressed TSV row gives least deadline, action and 36 normalized
  entries. Codes -1 through -12 and 1 through 22 have the same meanings
  as above. The ten named physical types keep their full J partitions.
  Code 200+2j+s denotes pivot j, left first for s=0 and right for s=1.
  The two indices in a box filename are half-open bounds. The proof
  displays closed intervals. The initial deadlines are 11 for the
  three boxes and 2 for start91. The normalization floor is -21.
* rank74.py and ray74.mjs compute the finite and infinite comparisons.
  The degreeBound field in ray74.json is the parameter nu=158. The
  triangular tables use the bivariate degree 3*158+6=480.
* TIMING183.md gives the time formulas. pool183.mjs, weights183.py,
  expanded183.mjs and decode183.py build and check the arc data.
  For a chosen pool with tail and head columns use the following
  command with an external input file.

~~~text
python -B weights183.py --pool pool.tsv --start 0
~~~

## Optional generation

Use a separate working copy for generation. The supplied verification
requires no C++ compiler. build124.py 5 regenerates all finite tables.
build_boxes124.cpp is optional search code for the unbounded tables.
Compile with GNU C++17 at -O3 and allow adequate recursion stack on
Linux (128 MiB was used). Run the executable separately with a single
argument A, B, C or 91. Redirect standard output to a temporary TSV
outside the distribution. These modes correspond to box124_0_22,
box124_13_33, box124_16_36 and start91. Compare against decompressed
rows. Search order can depend on the compiler. Heuristic floating-point
scores are used only to find candidate actions. Only exact replay
establishes a certificate. Filenames carrying earlier version numbers
supply inherited dependencies.

See CHECKS.txt, REVIEW124.md, REVISION124.txt, REFERENCES.txt and checks/
for details. The prescribed copy locations and read-back procedure are
in PROOF_ja.md. Upload to Zenodo is performed by Koji Okino.
SHA256SUMS.txt lists all files except itself.

## Optional paper build

The PDF is built from PROOF_en.md. In a separate working copy, install
Pandoc, XeLaTeX, the DejaVu text fonts and Latin Modern Math, then run
`python -B paper/build_pdf.py --output GST_v2.124_EN.pdf`.
These typesetting tools are not required for the numerical checks.
The builder uses a temporary directory and rejects missing-glyph and
overflow warnings. Inspect the rendered pages after rebuilding.

Copyright 2026 Koji Okino. Creative Commons Attribution 4.0 International.

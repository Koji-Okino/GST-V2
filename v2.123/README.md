# Generative Structural Theory v2.123

Koji Okino · SD Lab LLC · 7 December 2026 · DOI 10.5281/zenodo.24863839

Start with GST_v2.123_EN.pdf. The TeX source is GST_v2.123_EN.tex.
PROOF_en.md gives a compact English proof. PROOF_ja.md is the Japanese
proof. The deposit title, description, keywords and references are in
ZENODO.txt. The numbered references are also in REFERENCES.txt.

## Results and scope

All 302,818,560 separating interval repertoires are described by 22
irredundant conditions. There are 1,080 inclusion-minimal repertoires,
including 14 of minimum size 17. The zero-substitution prescribed-start
rule applies to all separating repertoires and every erasure budget.

For every substitution and erasure budget, the prescribed-start rule
applies to the 289,259,520 repertoires whose non-81 types still separate
the classes. This strictly extends the 81,788,928-set domain of v2.122.
At two errors, start 96 needs 104 AND (113 OR 114); start 99 needs
104 OR 116 OR 117. These necessity statements concern intervals only.
The 13,559,040 repertoires that require 81 for separation are deliberately
excluded from the positive-error theorem. Their zero-error rule is proved.

K(73)=2639, an increment of 36. Every fixed pool on 181 arms has shortest
length 91, with its shortest-chain count given by an exact sum of arc
weights. There are 2^32399 such pools.

## Reproduction

Use 64-bit Python 3.10 or later with assertions enabled; both quick and full
modes also need Node.js 18 or later. No external Python packages are required.
Keep extra files and redirected logs outside the extracted package.

~~~text
python -B verify123.py --manifest-only
python -B verify123.py --quick
python -B audit123.py
python -B verify123.py
~~~

Quick mode reconstructs all 861 pair constraints, the 1,080 minimal
supports, size polynomials by two recurrences, cut witnesses, exact
finite start tests, inherited lower and type-81 upper certificates,
arc weights, profile entries and saved rank/stream summaries. It also
rechecks the consecutive horizontal differences needed for the parity
witnesses at rank 73.

Full mode additionally recomputes every boundary row, the infinite-ray
certificate, timing profiles and both entire timing streams. The complete
replay is in checks/full123.log. The supplementary audit123.py checks
the five cut exceptions, all 22 adjacent witnesses, the boundary count,
the two example improvements and endpoint rotation at all starting leaves.
For these author-side checks see CHECKS.txt and REVIEW_NOTES.md.

The Windows launcher caps its process tree at 27,500,000,000 bytes with
a Job Object. On Linux it sets that address-space limit or a tighter
inherited limit per process. Standard replay is sequential. The
40,309,895,694 bytes per timing stream are cumulative processed bytes,
not simultaneous memory. No expanded stream file is created. All
21 part hashes are compared; the last part consists only of tail 180.

## Files

- repertoires123.py: all pair-separators, component enumeration,
  deletion–contraction polynomials, minimal-support enumeration and
  available-cut witnesses. data/repertoires123.json records each clause's
  class-pair witness, every minimal support and every size coefficient.
- classify123.py and game122.py: prescribed-start rules, finite minimax
  and incidence counts. data/starts123.json records all finite tests,
  positive-tree diagnostics, full-universe lists and two counterexamples
  to extending the old two-error rules without extra conditions.
- allowed(p,e) in classify123.py assumes a valid repertoire in the
  all-budget theorem's domain. At e=0 the rule also applies to every
  separating repertoire. It is not an input-validation function.
- verify_lower.py and verify81.py replay unchanged v2.122 certificates.
  All earlier support files needed for the experiment are included.
- rank73.py, ray73.mjs and data/rank73.json, data/spans73.json,
  data/ray73.json: the boundary and infinite comparison. Use the main
  launcher to apply the resource cap to Node stages.
- TIMING181.md and weights181.py: exact timing formulas and chosen-pool
  evaluation. Both endpoint residues rotate modulo 181.
- pool181.mjs, expanded181.mjs, decode181.py: profile encoding, direct
  stream generation and separate decoding. baseline107 supplies inherited
  exact arithmetic and graph routines.
- REVIEW_NOTES.md records review findings, changes and scope limitations.
- REFERENCES.txt: numbered sources used by both proofs.
- CHECKS.txt and checks/: actual calculation and resource records.
- SHA256SUMS.txt: every distributed file except the manifest itself.

For a pool TSV with tail and head columns, kept outside the package:

~~~text
python -B weights181.py --pool pool.tsv --start 0
~~~

Duplicate arcs are counted once; invalid arcs are rejected. Files named
with earlier versions are inherited support, not alternative launchers
for the new rank or pool. Optional search programs are unnecessary for
verification and should only be run in a separate working copy.

To typeset the English paper, run pdflatex twice on GST_v2.123_EN.tex
in a separate directory. The numerical verification requires no TeX tools.

Copyright 2026 Koji Okino. Creative Commons Attribution 4.0 International.

# Generative Structural Theory v2.122

**Optimal First Queries in 81,788,928 Interval Repertoires, Necessary and Sufficient Additional Types at Three Errors, and Shortest-Chain Counts for Every 179-Arm Pool**

Koji Okino · SD Lab LLC · 7 December 2026 · DOI 10.5281/zenodo.24860251

Start with GST_v2.122_EN.pdf. GST_v2.122_EN.tex is its source.
PROOF_ja.md is the Japanese proof. The PDF includes the complete timing
formulas as Appendix A; TIMING179.md is the same formula reference in
plain text. Only the English PDF is supplied separately.

## Scope and main result

The theorem classifies prescribed interval starts in the 81,788,928
interval repertoires containing one of the 14 minimum 17-type sets.
These give 2,320,498,688 repertoire-and-start pairs. With all 41 types,
the optimal-start counts are 30, 4, 39, 38 and 36 for substitution
budgets 0, 1, 2, 3 and at least 4. Marked erasures add their budget
to the minimum cost. The classifying rules are in Theorem 1.

The proof invokes earlier results for the experiment, representative
reduction, unrestricted depths and ordinary 23-label cut strategies.
REFERENCES.txt identifies these sources. The full-set corollary allows
all mixed continuations after an interval start. Helper-type necessity
in a restricted repertoire concerns interval continuations only.

## Reproduction

Use a clean extraction, 64-bit Python 3.10 or later with assertions
enabled, and Node.js 18 or later for full mode. No external Python
packages are needed. Keep extra files and redirected output outside
the extraction.

~~~text
python -B verify122.py --manifest-only
python -B verify122.py --quick
python -B verify122.py
~~~

Quick mode checks the exact classification, two lower certificates,
both roots after 81 and 94, the inherited 13-label table, arc weights,
profile entries and saved summaries. Full mode also recomputes all
seven boundary rows, the infinite comparison, timing profiles and both
entire streams. Allow several minutes. See checks/full122.log and
CHECKS.txt for the unchanged-source full replay, release quick replay and resource record.

The Windows launcher uses a Job Object to cap the process tree at
27,500,000,000 bytes. On Linux it applies that address-space limit or
a tighter inherited limit to each process. Standard replay is sequential.
The 38,033,595,604 bytes per timing stream are cumulative processed
bytes, not simultaneous memory use. No expanded stream file is created.

## Files

- classify122.py and game122.py: exact classification, finite minimax
  and incidence counts. allowed(set_of_type_numbers,e) assumes a
  repertoire in the theorem's scope. data/starts122.json records all
  representatives and full-set start lists in order 0, 1, 2, 3, at least 4.
- mix116.py and earlier support modules: input reconstruction from
  data/changes115.json and data/design115.json. The 14 minimum menus
  appear in data/optimal119.json.
- verify81.py, certify120.py, data/after81.tsv and data/rules13.tsv:
  exact upper-certificate replay, including both unequal-credit roots.
- verify_lower.py and data/lower_3_0.json, data/lower_4_0.json:
  lower replay separately from the optional search. Masks are local
  to the middle range, in increasing credit order. Suffix 0 means
  no mixed type has been removed.
- rank72.py and ray72.mjs: boundary and infinite comparisons.
- TIMING179.md and weights179.py: formulas and chosen-pool evaluation.
- pool179.mjs, expanded179.mjs and decode179.py: profiles, direct
  expansion and separate decoding. baseline107 supplies inherited
  arithmetic and graph routines.
- CHECKS.txt, REVIEW_NOTES.md and checks/: actual execution record,
  disposition of the supplied review summary and stage transcripts.
- ZENODO.txt and REFERENCES.txt: deposit metadata and sources.
- SHA256SUMS.txt: every distributed file except the manifest itself.

For a TSV with tail and head columns, run the following with the pool
outside the extraction:

~~~text
python -B weights179.py --pool pool.tsv --start 0
~~~

Duplicate arcs count once. Invalid arcs are rejected. Both endpoints
are rotated modulo 179 for a different starting leaf.

## Optional search and PDF build

Search is unnecessary for verification. Run it only in a separate
working copy. lower122.py rewrites its certificates. To try the
heuristic for the new upper table, compile build81.cpp with a C++17
compiler and run the executable from the package root, redirecting
its output outside that root. The exact integer verifier is authoritative
for the supplied rows.

The English source builds with pdfLaTeX (two passes) or Tectonic.
It uses the standard Latin Modern, MathPazo, AMS, microtype, booktabs,
xcolor, fancyhdr, geometry, hyperref, longtable, array and etoolbox
packages. Compile into a separate directory. Neither LaTeX nor C++
is needed to replay the mathematical checks.

## Placement after confirmation

Keep the confirmed distribution and English PDF, and extract a matching
copy under the existing PC project path ...\V2\v2.122\. Also copy the
same confirmed files to the existing Google Drive project path ...\AI\V2\v2.122\ and verify their
SHA-256 values. Files over 400,000,000 bytes stay on the PC; do not copy
those to Google Drive. The expanded timing streams are never saved.
The author uploads the final ZIP and English PDF to Zenodo.

Copyright 2026 Koji Okino. Creative Commons Attribution 4.0 International.

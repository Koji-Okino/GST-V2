# GST v2.127 checked release

DOI 10.5281/zenodo.24891458. Koji Okino, SD Lab LLC. December 8, 2026.
CC BY 4.0. Author-side checks; independent verification remains pending.

The new result enumerates all irredundant fixed interval designs, not only
the shortest or the optima under a previously specified price vector.
Four full-repertoire price vectors using only one and two cover all such
designs by their optimum sets. Four vectors and the price bound two are
sharp. The generating polynomial counts every reading length from 17k to
21k. The total has degree fourteen and equals 1,630,560 at distance three.
The rank-77 and 189-arm computations continue the separate numerical series.

The pool-count formula in TIMING189.md now rotates both endpoints modulo
189, as in Theorem 6 and the program. All numerical data are unchanged.
See CONFIRMATION127.txt and FINAL_CHANGES127.json for the correction,
the checks run on this release and the comparison with the proposal.

## Contents

- PROOF_en.md and GST_v2.127_EN.pdf: English proof and English PDF.
- PROOF_ja.md: Japanese proof; no Japanese PDF is included.
- minimal127.py: exact generating-polynomial catalogue and distance query.
- verify_minimal127.py: separate bounded-vector enumeration and class-pair reconstruction.
- data/minimal127.json: four price vectors, four incompatibility witnesses,
  their six pair certificates, Newton coefficients, and all length spectra
  at k=0,...,40. A list entry at offset h counts length 17k+h.
- data/verification127.json: independent-implementation finite check details.
  This is an author-side separate implementation, not independent verification.
- rank77.py, ray77.mjs: boundary rows, infinite certificates and parity edges.
- pool189.mjs, weights189.py, expanded189.mjs, decode189.py: timing profiles,
  direct formula checks, the labelled stream and separate decoder.
- TIMING189.md, data/arcs.tsv: specialized formulas and labelled weights.
- INHERITED127.json, SOURCE_DIFF127.patch: inherited-source provenance.
- CHECKS.txt and checks/: executed checks, environment and development events.
- REVIEW127.md: topics for further review and reproduction.
- ZENODO.txt, REFERENCES.txt, REFERENCE_CHECK127.txt: publication information.
- SHA256SUMS.txt: SHA-256 for every other file in this package.

## Reproduction

Use Python 3.10 or later and Node.js 18 or later. The mathematical programs
use only standard libraries. Keep assertions enabled; do not use Python -O.
From the package directory, run:

```
python -B verify127.py --quick
python -B rotation127.py
python -B verify127.py
```

Run python -B document127.py with pdftotext installed to check the release
text, including both moduli. The rotation127.py check tests wraparound and
all 189 starting leaves. It uses the standard library.

Quick verification checks the manifest and saved summaries, then recomputes
the new catalogue, all 2,699,703 bounded local vectors, the global designs
at k=1 and k=2, all timing integers, parity edges, and the memory-limit test.
It does not recompute the full Newton tables or the labelled timing stream.
The full mode additionally recomputes these expensive stages sequentially.
Finite enumeration supplements the proofs; it does not prove arbitrary k
by extrapolation. The supplied original history answers are inherited input.

To query a distance, with k=2e+u+1 for the observation problem:

```
python -B minimal127.py --distance 3
```

The output gives minimum_length, counts_by_excess_length and total. Offset h
means minimum_length+h calls. k=0 is the mathematical zero-vector convention.
The query does not enumerate or choose a particular design. Large k produces
large integers and a long coefficient list; the standard launcher limit applies.

To regenerate in a separate working copy:

```
python -B minimal127.py --write
python -B verify_minimal127.py --write
python -B generate127.py
```

These commands rewrite data and logs and can invalidate the original manifest.
Check a delivered manifest in an unmodified copy. Numerical outputs can be
compared exactly; timing and memory values depend on the environment.

For a 189-arm pool, the TSV has tail and head columns. Duplicate arcs are
counted once, invalid arcs are rejected, and both endpoints rotate modulo 189:

```
python -B weights189.py --pool pool.tsv --start 0
```

## Memory and PDF

The numerical launcher uses 27,500,000,000 bytes for the Windows job memory
limit or the inherited Linux address-space limit. A stricter existing Linux
limit is preserved. The numerical stages run sequentially; direct Node
invocation bypasses the launcher. budget_check127.py checks configuration
and Linux inheritance without making near-limit allocations. Windows runtime
behavior must be checked on Windows. Expanded timing records are processed
incrementally and discarded after hashing, not written as a giant file.

paper/build_pdf.py builds the English source with Pandoc, XeLaTeX, DejaVu
fonts and Latin Modern Math. Use --work-dir outside this directory. The
Markdown is authoritative for text. Rebuilt PDF bytes may differ. The
delivered standalone PDF and the PDF inside the ZIP are byte-identical;
paper/compare_pdf.py can compare text, links and rendered pixels.

## Delivery after review

After finalization, copy the ZIP and English PDF to both
`…\V2\v2.127\` and `G:\マイドライブ\AI\V2\v2.127\`, then read them back
and compare file sizes and SHA-256. Use GST_v2.127_distribution.zip and
GST_v2.127_EN.pdf for the English PDF. copycheck127.py supports file-pair
comparisons. Files over 400 MB remain on the PC and must not be copied to
Google Drive. Both deliverables are much smaller. Koji Okino performs the
Zenodo upload. No PC drive was accessed and no upload was performed here.

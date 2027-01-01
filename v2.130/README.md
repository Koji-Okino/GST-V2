# GST v2.130 - finalized distribution

DOI 10.5281/zenodo.24891524 · December 8, 2026.

A lottery over price settings is chosen before the distance is known.
The distance is independent of the realized draw. The sharp expected coverage
guarantees are 54/73, 855372/943577, 59153123/60106283 and one, normalized
by the best distance-aware coverage using the same number of settings.
The induced family lotteries are unique. All four optima can be coupled
in a nested lottery; its laws form a one-parameter interval and need at
least four addition orders. The continuation gives K(80)=2895 and the
shortest length 98 for every fixed pool on 195 arms.

This finalized distribution incorporates the supplied proposal-review summary: 
60 items, PASS 54, FAIL 1, OPEN 5. No mathematical or computational discrepancy
was reported. The single editorial finding concerned the apostrophe in the
accompanying message; the canonical description uses ASCII U+0027. The
published fields inside this archive already had that character and are
unchanged. The five OPEN items remain in REVIEW130.md. All checks remain
author-side; independent verification is pending. See REVISION130b.md.

The proof sources and English PDF are retained byte for byte from the reviewed
proposal, including their proposal-stage wording. Current distribution and
review status is recorded here and in REVIEW130.md.

## Contents

- PROOF_en.md and GST_v2.130_EN.pdf: English paper. PROOF_ja.md: Japanese proof source; no Japanese PDF.
- random130.py and data/random130.json: exact randomized coverage, dual witnesses, Newton coefficients and nested laws.
- check_random130.py and data/check_random130.json: separate author-side checker without importing random130.py; inherited class inputs, direct local enumeration and membership-cell reconstruction.
- mutation130.py and checks/mutation130.json: twelve detected single-field corruptions; limited fault coverage.
- rank80.py and data/rank80.json, spans80.json: direct-versus-moment comparison around the boundary.
- ray80.mjs and data/ray80.json: all-larger-count proof certificate, including the odd-q parity witnesses.
- pool195.mjs, weights195.py, TIMING195.md and data/arcs.tsv: complete exact timing profiles and optional-arc weights.
- expanded195.mjs and decode195.py: direct and separate-decoder hashes for the full logical stream. data/expanded195.json and decoded195.json must agree.
- rotation130.py: all starting leaves and both endpoint residues, including duplicate handling and wraparound queries.
- verify130.py: reproduction driver, full by default. generate130.py: sequential continuation data regeneration in a working copy.
- INHERITED130.json and SOURCE_DIFF130.patch: source lineage. inherited/ contains the predecessor English proof and references. The baseline107 tree and observation modules are unchanged dependencies.
- document130.py: document, metadata, numeric-anchor and PDF-bound checks. paper/ contains the builder and comparison utility.
- ZENODO.txt and REFERENCES.txt: publication fields. CHECKS.txt, REVIEW130.md and checks/ record executed and pending scope. SHA256SUMS.txt lists every other member.

## Reproduce

Python 3.10 or later and Node.js 18 or later are required. Keep assertions enabled.
The document check additionally requires PyMuPDF. Run each command separately
from a clean extraction, and redirect logs outside the extraction:

```text
python -B -X utf8 verify130.py --manifest-only
python -B -X utf8 verify130.py --quick
python -B -X utf8 verify130.py
python -B -X utf8 document130.py
```

Quick mode checks the manifest and lineage, new randomization certificates,
separate local enumeration, all timing profiles and weights, endpoint rotations,
and parity edges. It compares stored full-stream reports. It does not recompute
large rank tables, boundary direct sums or full timing streams. Full mode does.
Written proof dependencies remain even when every executable check passes.

```text
python -B -X utf8 random130.py --distance 15
python -B -X utf8 weights195.py --pool pool.tsv --start 194
```

The pool TSV has tail and head columns with leaf labels 0 through 194.
Repeated arcs count once. Invalid arcs are rejected.

Regeneration overwrites data: use a separate working copy. Run random130.py
--write, check_random130.py --write, then generate130.py. The latter accepts
--from-stage to resume from a named continuation stage. PDF rebuilding uses
Pandoc, a compatible TeX engine, DejaVu and Latin Modern Math. Use
paper/build_pdf.py --work-dir EXTERNAL_BUILD_DIRECTORY. Rebuilt bytes may
vary with metadata; compare text, geometry, links and bookmarks using
paper/compare_pdf.py BEFORE AFTER.

## Resource limit and placement

The PC calculation limit is 27,500,000,000 bytes. Use the sequential Python
driver so child calculations inherit the limit. The full logical timing
stream is hashed incrementally; it is never saved as one huge file.
Keep any generated file exceeding 400 MB on the PC only, without copying
or uploading it to Google Drive.

Copy the finalized distribution ZIP and unchanged standalone English
PDF to both the existing project directory ending in V2/v2.130/ and
G:/マイドライブ/AI/V2/v2.130/. Read back each destination and compare file size,
SHA-256 and MD5. The omitted local parent is the existing project location.
The author performs the Zenodo upload. No device-side placement or publication
is claimed here.

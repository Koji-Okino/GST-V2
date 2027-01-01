# Generative Structural Theory v2.135

Revision v2135b. Review manuscript dated 2026-12-09.
DOI 10.5281/zenodo.24938466. Koji Okino, SD Lab LLC.

## Results and scope

At N=33m, all optimal ticket allocations are parametrized by a lattice triangle.
All 24 permutations are allowed at batch endpoints. Two-ticket exchanges connect
the triangle; three-ticket exchanges attain every unrestricted rewrite distance.
The serial model allows all 24 permutations at intermediate sizes, keeps every
allocation optimal at its own size, and requires exactly two spare tickets for
nontrivial changes. A minimum-cost change uses D additions and D removals.
The support-six Pareto result is for m>=2, with the explicit m=1 exception.
Path counts distinguish allocation sequences, not physical ticket identities.

The separate continuation establishes K(85)=3077 and shortest-chain counts for
every optional-arc pool on 205 arms. All calculations and comparisons are
author-side. Independent verification remains pending. This package is ready
for review; it is not a record of external review approval.

## Files

- PROOF_en.md and GST_v2.135_EN.pdf: English manuscript.
- PROOF_ja.md: Japanese proof and review notes; the only Japanese text file.
- RANK85.md, TIMING205.md: detailed continuation formulas and degree proof.
- reconfigure135.py: exact ticket formulas and serial constructions.
- check_reconfigure135.py: full-law enumeration and exchange graph searches.
- check_serial135.py: full 24-order serial graphs, without serial templates.
- rank85.py, ray85.mjs: boundary comparisons and global coefficient certificate.
- pool205.mjs, weights205.py: profile generation and all-entry comparison.
- expanded205.mjs, decode205.py: two full labelled-stream digest calculations.
- rotation135.py: cyclic relabelling and pool-reader checks.
- document135.py, controls135.py: evidence checks and eight rejection controls.
- data/: exact tables, paths and compact comparison reports.
- checks/: execution evidence, the full default run in full135b.log, and environment record.
- REVISION135b.json and REVISION_DIFF135b.patch: correction scope and source hashes.
- provenance/: supplied initial-study source record and boundary-only report.
- SOURCE135.json, SOURCE_DIFF135.patch: lineage and all adapted-source changes.
- REVIEW135.md: review checklist and disposition of initial-review comments.
- ZENODO.txt, REFERENCES.txt: publication metadata and references.
- SHA256SUMS.txt: all other packaged files.
- paper/build_pdf.py: English PDF build source; requires XeLaTeX and fonts.

## Verification

Use Python 3.10+ and Node.js 18+, with assertions enabled. From a clean
extraction, run sequentially and redirect logs outside the extracted tree:

    python -B -X utf8 verify135.py
    python -B -X utf8 verify135.py --quick
    python -B -X utf8 verify135.py --manifest-only

The default includes the all-larger rank certificate and both complete stream
expansions. Quick mode omits those large reruns, but checks the stored evidence
for consistency, plus the boundary, full profile integers and ticket graphs.
Manifest-only verifies bytes, not mathematical claims. The document checker
uses the pypdf Python package (install if missing with python -m pip install pypdf). PDF building additionally needs XeLaTeX,
fontspec, unicode-math, booktabs, tabularx, geometry, fancyhdr, hyperref,
needspace and the Latin Modern fonts. Building is not required to rerun the
mathematical calculations.

The process-tree calculation limit is 27,500,000,000 bytes. budget.py applies
the inherited Windows job limit and the Linux address-space limit. The drivers
run sequentially; Node children inherit the limit. No expanded stream file is
written. The full logical stream exceeds the limit as a byte count, but is
generated one arc at a time and hashed incrementally. Every one of its 23
parts is smaller than the limit.

The rotation checker derives the total from the actual labelled arc table and
compares the enumeration report, log, both proofs, CHECKS and PDF. Six new
negative controls restore the old typo separately and jointly.

The graph comparison imports formulas and witness paths only as comparison
targets. Its law enumerator and the shared seven-count specification are
inherited. The separate serial search does not import the serial constructions.
Separate implementations sharing inputs and specifications are not independent
verification.

To regenerate data, use a separate generation copy and run generate135.py,
then check_serial135.py --write. Never regenerate over a received release when
checking its manifest. Rebuilding documents or data invalidates the manifest;
do not regard such a working copy as the received artifact.

## Placement and review

Stage this revision in a new work/02 directory of the v2.135 PC project.
Check receipt hashes, manifest, source reuse, proof scope, all numerical
evidence and the delivered English PDF. Record any findings before accepting
the revision. See REVIEW135.md for precise review targets.

After confirmation, copy the distribution ZIP and English PDF to both the
PC V2/v2.135 project root and the corresponding V2/v2.135 folder on the
author's Google Drive. Do not copy any file larger than 400 MB to Google Drive.
Zenodo uploading is performed by the author. No Japanese PDF is supplied.

# GST v2.131 - finalized distribution

DOI 10.5281/zenodo.24938380 · December 8, 2026.

The target fraction is chosen before a lottery over price settings; the
unknown distance does not depend on the draw. Coverage is normalized by
the distance-aware maximum using the same number of settings.
The optimal success probabilities are one or one half for one setting,
one / one half / one third for two settings, one or one half for three
settings, and always one for four settings. The thresholds are 35/54,
7/8, 35/36 and 2464793/2512451. The success event includes equality.

Five target intervals admit simultaneous nested optima with minimum order
counts 1,2,2,4,4. The maximal-family order laws in intervals IV and V are
both unique. Uniqueness of numerical prices or all proper-family lotteries
is not asserted. The continuation gives K(81)=2931 and shortest length 99
for every fixed optional-arc pool on 197 arms.

This finalized distribution incorporates the supplied v2131a review report:
56 items, PASS 49, FAIL 2, OPEN 5. Both reported failures concern wording
or distribution content; no mathematical or computational discrepancy was
reported. The two issues are addressed in REVISION131b.md. The historical
review counts are preserved, and its five OPEN items remain open.
All checks remain author-side; independent verification remains pending.

The English proof and PDF are unchanged from the reviewed confirmation
draft, including their draft-stage wording. This README and REVIEW131.md
record the current distribution status. The Japanese proof adds the same
three witness tables as the English paper and corrects a wording error.
Device-side final placement and publication have not been performed here.

## Contents

- PROOF_en.md and GST_v2.131_EN.pdf: English paper. PROOF_ja.md is the only Japanese proof document; no Japanese PDF.
- success131.py and data/success131.json: all success thresholds, finite upper witnesses, deterministic tail certificate, five nested laws and computed uniqueness/support certificates.
- check_success131.py: separate checker that does not import success131.py. It reconstructs local separation rows and price faces using the current English proof table, counts unions by membership cells, and verifies the exact data. Its result is data/check_success131.json.
- mutation131.py and checks/mutation131.json: fourteen selected corruptions detected, a limited fault check.
- rank81.py, ray81.mjs and associated data: boundary and all-larger-count rank certificates.
- pool197.mjs, weights197.py, TIMING197.md, data/arcs.tsv and timing197_profiles.tsv: exact weights and timing profiles.
- expanded197.mjs and decode197.py: direct formula and separate-decoder logical stream reports. Both full streams are recomputed and incrementally hashed without saving them in full.
- rotation131.py: both endpoint residues for all 197 starting leaves, duplicate handling and wraparound queries.
- verify131.py: full verification by default. generate131.py: sequential regeneration in a working copy.
- INHERITED131.json and SOURCE_DIFF131.patch: unchanged source hashes and specialization provenance. inherited/ contains the predecessor English proofs for v2.130 and v2.129. The original initial study is retained in inherited/initial_study/.
- check_finalization131b.py: editorial negative controls; optionally compare --reviewed-zip with the earlier confirmation archive.
- REVISION131b.md and checks/finalization131b.json: review responses and exact change scope.
- ZENODO.txt, REFERENCES.txt, CHECKS.txt and REVIEW131.md: publication fields, executed scope and review questions. paper/ contains PDF build and comparison support. SHA256SUMS.txt lists every other file.

## Reproduce

Python 3.10 or later and Node.js 18 or later. Assertions must stay enabled.
Run from a clean extraction, sending output logs outside that extraction:

```text
python -B -X utf8 verify131.py --manifest-only
python -B -X utf8 verify131.py --quick
python -B -X utf8 verify131.py
python -B -X utf8 document131.py
```

Quick mode verifies the source manifest and lineage, the new success data,
separate local enumeration, profiles/weights, rotations and parity edges.
It compares stored stream reports but does not regenerate the large rank
tables, boundary direct sums or complete timing streams. Full mode does.
The document check requires PyMuPDF. The offline PDF builder uses Pandoc,
ReportLab, Matplotlib, Pillow and DejaVu fonts. It renders formulas from
the proof source; no network service is used for typesetting.

```text
python -B -X utf8 weights197.py --pool pool.tsv --start 196
```

The TSV has tail and head columns, with labels 0 through 196. Repeated arcs
count once; invalid optional arcs are rejected. Regeneration overwrites
data, so use a separate working copy. Run success131.py --write,
check_success131.py --write and generate131.py. The last supports --from-stage.
Build the paper using paper/build_pdf.py --work-dir EXTERNAL_BUILD_DIRECTORY.
Rebuilt PDF bytes can vary; compare text, geometry and rendering using
paper/compare_pdf.py BEFORE AFTER.

## Resources and final placement

The PC calculation ceiling is 27,500,000,000 bytes. The sequential driver
applies the limit to its process tree on Windows and child address spaces
on Linux. Large logical streams are hashed incrementally, never saved whole.
Files larger than 400 MB must remain on the PC, with no Google Drive upload
or copy. The delivered ZIP and standalone English PDF are below this threshold.

Copy the final ZIP and unchanged English PDF to the
existing project folder ending in V2/v2.131/ and also to
G:/マイドライブ/AI/V2/v2.131/. Read back both destinations and compare size,
SHA-256 and MD5. The omitted local parent is the existing project location.
The author performs the Zenodo upload. This record does not assert those
copies or that upload have been completed.

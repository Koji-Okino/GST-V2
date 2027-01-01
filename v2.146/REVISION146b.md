# v2146b editorial revision

2026-12-10 / DOI 10.5281/zenodo.25003469

## Baseline

The v2146a ZIP and standalone English PDF matched their supplied sizes,
SHA-256 and MD5. The ZIP has 87 files and 86 manifest entries.

| File | Bytes | SHA-256 | MD5 |
|:--|--:|:--|:--|
| v2146a ZIP | 11108594 | cf3912c5fb78d26c093ca95cf04909bef6522a02ca4b87f662e3359ed26262d4 | 6e2fcb2a4b6a38885fbc238f9887bd2d |
| v2146a PDF | 247736 | 7a597bde38f434589226cbd7e9934322377d27088ca72615479dc99a7a03362b | ad2275923af482115c6ef94cf0498705 |

## Changes

Remove the sentence identifying a reviewer from REVIEW146.md. Typeset
exactly seven inline Greek-symbol occurrences in PROOF_en.md:

| PDF page | Original text | Corrected notation | Occurrences |
|--:|:--|:--|--:|
| 3 | rho=0 | `\(\rho=0\)` | 1 |
| 3 | alpha | `\(\alpha\)` | 2 |
| 5 | rho | `\(\rho\)` | 1 |
| 6 | epsilon>0 | `\(\epsilon>0\)` | 1 |
| 9 | nu=202 | `\(\nu=202\)` | 1 |
| 9 | 3nu+6=612 | `\(3\nu+6=612\)` | 1 |

The exact source diff is checks/proof_diff146b.patch. Reversing these
seven substitutions recovers the original English source byte for byte.
The PDF build program is unchanged.

README.md and REVIEW146.md identify this revision and the work/02 handoff.
PACKAGING146.txt and both current PDF check records are updated. Original
packaging and PDF records are retained under explicit v2146a names in
checks/. SHA256SUMS.txt covers the new package.

## Checks and scope

All numerical programs, data, original generation receipts and logs,
inherited inputs, SOURCE146.json, CHECKS.txt, PROOF_ja.md, ZENODO.md,
RANK96.md and TIMING227.md are byte-identical to v2146a. The archived quick
receipt and stage inventory describe the original v2146a stage. No
numerical quick run, large regeneration or full-driver run was repeated
for this editorial revision.

The original English source was rebuilt in the present environment. All
11 pages match the supplied v2146a PDF in extracted text and rendered
pixels at 108 dpi. The revised PDF changes only pages 3, 5, 6 and 9; the
other seven pages match in both respects. All 11 revised pages were
rendered with Poppler and visually inspected. All fonts are embedded;
the final build reports no overfull boxes or warnings.

The saved revised PDF was read back: all page text, rendered pixels at
108 dpi, link targets and link rectangles match the typeset PDF. The
exact saved bytes are embedded in the ZIP.

The unchanged evidence146.py passes against this revision. It checks
saved evidence and cross-file consistency; its 531-certificate,
29-interval, 2182-value and 462-identity messages are not fresh generation
of those objects. The output is checks/evidence146b.log. The final ZIP
is freshly extracted for manifest and evidence checks before delivery.

The reviewer report supplied in the conversation found no mathematical
error and described a separate implementation using the same method.
That report is not relabelled as external independent verification. Its
matching programs and operation records were not supplied in this ZIP,
so their reported execution was not re-audited here. No new theorem,
numerical onset or higher correction coefficient is added.

## Handoff

Place the draft files in V2\v2.146\work\02\ with the canonical names
GST_v2.146_distribution.zip and GST_v2.146_EN.pdf. Check size, SHA-256 and
MD5 after reading them back. Compare v2146b with v2146a using this note,
the source diff and checks/revision146b.json. Keep the original review
record as history.

After final designation, copy both canonical files to L:\…\V2\v2.146\
and G:\マイドライブ\AI\V2\v2.146\ and repeat the readback checks.
Final designation and Zenodo upload remain with the author.

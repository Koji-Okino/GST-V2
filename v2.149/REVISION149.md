# GST v2.149 revision v2149b

Date: 2026-12-11. DOI: 10.5281/zenodo.25003628.
This is a review draft, following the review of v2149a.

## Changes

1. The public review heading is now reviewer-neutral. The next placement is
   work/02 and the requested review record is 02.
2. Two occurrences of the malformed exponent in PROOF_en.md and one in
   PROOF_ja.md were corrected from `\overline F^{,Q}` to
   `\overline F^{\,Q}`. The English source has no other changes.
3. Inline mathematics in PROOF_ja.md now uses `\( ... \)` delimiters.
   Subscripts, superscripts, inequalities and tuples are rendered as math.
   Pandoc recognizes all 266 inline and 27 display mathematics elements.
   The Japanese statements and proof arguments are unchanged.

The observation that the lower bound of Theorem 2 does not require the
nonexceptional-prime assumption is valid. Its proof uses the original
exponent remainders, not distinctness or invertibility of the bases modulo p.
The upper bound and the exact valuation formula retain their stated
hypothesis. This revision keeps the existing theorem statement.

## Checks and limits

The source ZIP had 81 members and 80 manifest entries. Its SHA-256 is
342f05c45b1f5d60c27f1caa0a2ca81fe4a3ab05d2cb03994b8a51a095d33467.
The separate input PDF was byte-identical to its ZIP member.
All 36 program and data files are byte-identical to v2149a. The rank and
timing supplements, inherited source texts and registration text are unchanged.

The English PDF was rebuilt with the supplied build program. The original
source also rebuilt to the exact original generated hash, establishing the
same build environment. All 11 revised pages were visually reviewed. Only
page 3 changes in the 108 dpi comparison with the supplied v2149a PDF.
The other ten pages are pixel-identical. The PDF retains 13 bookmarks and
18 hyperlinks. There are no overfull-box warnings in the revised build.

The saved delivery PDF was read back and compared with the new generated
PDF. Extracted text, text geometry, bookmarks, links and all 22 page renders
at 108 and 144 dpi agree. The delivered bytes are included in the ZIP.

The current quick rerun is recorded separately in checks/final149b.json and
checks/final149b.log. Historical generation and v2149a quick/final records
are retained. The current rerun omits the complete rank grids and the two
full timing streams; their generation inputs and receipts are unchanged.
The four altered-input control results are inherited from v2149a and are
not claimed as newly executed controls. No new exhaustive literature search
was performed. All checking remains on the drafting side; independent
verification and the previously stated open questions remain open.

After the author's adoption, copy the ZIP and English PDF to both final
v2.149 locations specified in REVIEW149.md and check the readback hashes.
Zenodo upload is performed by Koji Okino.

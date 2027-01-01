# GST v2.128 revision v2128b

December 8, 2026 (Asia/Tokyo). DOI 10.5281/zenodo.24891476.
Revised review distribution. Author-side checks; independent verification
remains pending.

## Received proposal

The supplied archive has 81 members. Its CRC test passed and all 80 entries
in SHA256SUMS.txt matched. The standalone English PDF was byte-identical to
the archive member.

- ZIP: 6,431,891 bytes; SHA-256
  4b31302957c9a8b5d66226cb47ca2235d801daaa83959470539245653ff17dab.
- PDF: 121,139 bytes; SHA-256
  112adc9f9d0794964af3c5eb14b0ba2cc0f9877a3c588259eb92cfaf739658e4.

The accompanying review report states PASS 60, FAIL 0 and OPEN 3 for its
63-item checker. It also reports 17 detected perturbation families and six
detected input substitutions. Those statements are attributed to the
supplied report. Its separate checker and matching-record directory were
not attached and were not rerun in this revision.

## Changes

The sole proof-source change is `191\cdot189=36,099` to
`191\cdot189=36{,}099` in PROOF_en.md and PROOF_ja.md. It suppresses the
punctuation space after the mathematical comma. The mathematical value,
theorems, program sources and numerical data are unchanged. The exact
two-file diff is REVISION128b.patch.

The English PDF was rebuilt in two XeLaTeX passes. Pages 1 through 5 and
page 7 are identical to the received PDF in extracted text and rendered
pixels at 108 dpi. Page 6 differs only in the comma spacing; its extracted
text agrees after replacing `36, 099` with `36,099`. All URI links and
11 bookmark destinations are unchanged. All seven page renders were
inspected. The document check passes, including 16 paired English/Japanese
displays, the coverage tables, references, metadata and eight single-endpoint
negative controls.

The initial build could not find the host's xelatex.fmt. A local format was
generated from the installed xelatex.ini in an external temporary directory.
The unchanged build program then completed. This was a host-setup failure,
not a mathematical or document-source failure.

The delivered PDF includes delivery metadata. Its seven pages have the
same extracted text, rendered pixels and URI links as the local typeset
PDF; checks/pdf_delivery128b.log records the comparison. The ZIP contains
the exact delivered standalone PDF bytes, with no Japanese PDF.

## Fresh verification

See CHECKS.txt and checks/full_recompute128b.log for the full sequential
run on the unmodified received extraction. The driver checks the original
80-entry manifest before recomputing. Every Python/Node program and every
data file is identical in this revision, as recorded in
checks/revision_inventory128b.json. The revised documents are checked
separately in checks/document128b.log.

The fresh run addresses the earlier report's lack of a new computation of
the large Newton tables and the timing-stream summaries. Repeating the
supplied implementations is an author-side reproduction; it does not
constitute a new independent derivation or a proof-assistant formalization.
The logical timing stream is processed incrementally, not saved as a
53,465,468,204-byte file. The configured calculation limit remains
27,500,000,000 bytes.

## Remaining scope and disposition

- The all-distance and arbitrary-positive-real-price claims rest on the
  mathematical proofs. Enumeration does not establish them by itself.
- The original history inputs and general rank/timing constructions are
  inherited. Reproduction does not independently establish their derivation.
- The supplied matching checker's OPEN labels are not renumbered here.
  The fresh recomputation and PDF review address specified parts of their
  scope only. No Windows runtime, PC copy or external publication is asserted.

After this revision is agreed, save the two delivery files as
GST_v2.128_distribution.zip and GST_v2.128_EN.pdf. Copy them to both
the local ...\V2\v2.128\ directory and G:\マイドライブ\AI\V2\v2.128\.
Read every destination back and compare byte counts and SHA-256 with the
delivery values. If the downloaded names carry a parenthesized suffix,
rename them to those two delivery names before copying. Keep files larger
than 400 MB on the PC only. The author
performs the Zenodo upload. This package itself does not perform those
copies or the upload.

# GST v2.144 / v2144b revision record

Date: 2026-12-10. DOI 10.5281/zenodo.25003361.
Status: revised review draft; no final designation or publication is recorded.

## Received inputs

The two supplied files match the reported v2144a sizes, SHA-256 and MD5.
The original archive passes its 78-entry manifest; it has 79 files, and its
English PDF is byte-identical to the separately supplied English PDF.

- ZIP: 10,495,621 bytes; SHA-256
  443357ae25dca5bc887c8c011c8a8261832945e94df442489ab2a744192418ba;
  MD5 0a878e95e4c1d2aca574d075859eb952.
- English PDF: 234,761 bytes; SHA-256
  84e3736f33d86abe5765edfdb9ca41ab0bf7919327324a573dcb14a5a0e9db26;
  MD5 f9ac13f790d3118bf3c1c6e67793b37d.

## Mathematical change

Section 4 of PROOF_en.md and PROOF_ja.md now explicitly justifies the
moving-position use of the inherited uniform C2 estimate. The mean equation
in v2.143 Section 3 has positive v-derivative. The denominators defining t
and z remain nonzero in a compact neighborhood of position ratio 1/3 for
rho in [0,1]. The implicit function theorem and the rational code formulas
therefore make the limiting comparison and its first two rho-derivatives
jointly continuous in the parameters, including rho=0. The C2 triangle
inequality combines that continuity with the uniform inherited estimate.
The same convergence supports the Taylor argument in Section 5.

No theorem statement, numerical result, computational source, input data,
or exact certificate is changed. This addition explains an inherited step;
it does not replace or independently reprove the analytic estimate.
The English PDF is rebuilt from the revised English source.

## Supplied review and limits

The author supplied a review summary for v2144a: 53 checks, FAIL 0, OPEN 4;
a separate recomputation of 1,575 interval pairs, 24 additional cases and
1,594 distinct pairs / 8,730 original-definition values; and no mathematical
error found in Sections 3–5, with the continuity omission above identified
as minor. The review also says that the rank-94 Newton tables and the full
stream digests were not regenerated. These are statements from the supplied
review message. The review's programs and 67-file record tree were not
attached and were not inspected or executed in this revision.

All verification in this distribution remains author-side. No independent
external verification is claimed. The full verification driver is not run
end to end for this revision. Large computations retain their original
receipts. The revised archive receives a new staged quick run and packaging
checks; the precise tested inventory and result are saved under checks/.

The sufficient fixed-interval onset (including whether 1001 suffices) and
explicit fixed-c onsets remain open. No O(1) return remainder is asserted.

## Records and handoff

The old PDF and staged-quick receipts and packaging note are preserved in
checks/v2144a/. They describe v2144a only. The original ten generation
receipts remain at checks/ and still bind unchanged computation files.
The current PDF and staged-quick receipts are newly generated.

Place the revised ZIP and English PDF in V2\v2.144\work\02\ and keep
review records separately. After the author's final designation, copy both
to L:\…\V2\v2.144\ and G:\マイドライブ\AI\V2\v2.144\, then read back
size, SHA-256 and MD5. Publication on Zenodo is performed by the author.
No Japanese PDF or file over 400 MB is delivered.

## Typesetting environment

The first PDF build stopped because this environment had no initialized
pdfLaTeX format. A local format and font map were built from the installed
TeX files, including embedded Helvetica-compatible fonts; build_pdf.py was
not changed. The final build produced ten pages without overfull-box or
warning messages. All ten rendered pages were inspected. After normalizing
line hyphenation and whitespace, the nine pages outside Section 4 retain
their previous text; page 5 changes only the line hyphenation of "unbounded".

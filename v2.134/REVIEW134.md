# Final distribution handoff: v2.134 / v2134c

DOI 10.5281/zenodo.24981736; manuscript date 2026-12-09.
This is the final distribution after the v2134b review response. The word
final designates this release, not independent mathematical verification.
Upload to Zenodo is reserved to the author.

## Response to the v2134b review

1. The four metadata exclusion terms are constructed from integer character
   codes. The assertion retains its original whole-word matching semantics.
   A separate release check verifies all four negative controls and confirms
   that the terms do not occur literally in any distributed UTF-8 text file.
   The compressed numerical data are unchanged.
2. document134.py now logs its own SHA-256 and explicit PASS lines for the
   title separator, Language English, date, 66-ticket path counts and 1433
   translated rows. checks/document134c.log is the new execution record;
   older document logs are retained as historical evidence.
3. README and the Japanese proof now identify final distribution v2134c.
4. PROOF_en.md, the nine-page English PDF, publication metadata, references
   and every mathematical data file remain byte-identical to v2134b.

## Scope of the reported review

The supplied v2134b report records 84 items: 78 PASS, one FAIL, five OPEN.
It reports PASS on all six revision checks, including all 627 catalogue costs,
patch scope, title/language fields and the 56 unchanged files from v2134a.
The one reported failure concerns literal terms in a checker's source.
This package addresses that failure; it does not claim to have rerun the
reviewer's program or to supply a new result for its 84-item table.

The five reported OPEN items remain OPEN:

1. Inherited identities.
2. Written arguments for every horizon.
3. The 586,444 individual coefficients and 4,788 rows.
4. Stream hashes.
5. Author-side execution records.

Existing author-side calculations and their logs remain available. They are
not relabelled as independent confirmation. No heavy rank or stream rerun
is claimed for v2134c.

## Release check and placement

Check the corrected source, the four exclusion controls, the new document
log, the source-v2134b equality record and the final manifest. The standalone
English PDF is unchanged and must equal the PDF inside the new ZIP.

Stage this release under work/03 of the v2.134 PC project, retaining work/01
and work/02. After this release check passes, copy this ZIP and the unchanged
English PDF into both project-level v2.134 directories on the PC and Google
Drive, then read them back against the supplied byte counts and hashes.
Do not upload or copy files over 400 MB to Google Drive. The distributed
files are below that limit. Do not create or synchronize the expanded stream.

# v2145c revision record

Date: 2026-12-10. DOI 10.5281/zenodo.25003449.
This is a formatting-only revision of the v2145b review draft.

## Base and reported review

The input ZIP is 10,772,945 bytes, SHA-256
ae0b3c3344bc2b7b19e360dca4b0e8a6d53972a43945a2432812cce36620d7e2,
MD5 afb7b8a04dab4cb0923f7e209b885d2a. The input English PDF is
248,738 bytes, SHA-256
a5ec0eea49496d88ec67a28bd3f9266c7be055fd680b46898773f71e27dd6213,
MD5 c819124ee12426eafe6f8c0c0ecd7617. The input ZIP's 92 members,
91 manifest rows and embedded-PDF equality were verified.

The user-supplied record 02 reports PASS 20, FAIL 0 and OPEN 3. It reports
that both proof clarifications are correct and resolve the two previously
identified explanatory gaps. That review was on the author's side, did
not execute the distribution programs and is not independent verification.
Its 52 original record files are not included or independently inspected
here. The report also discloses a corrected search-term typo in its own
checker; no change to a distribution program follows from that issue.

## Exactly four source changes

In PROOF_en.md, math delimiters are added on four existing lines:

- Line 84: v,t_0,z,w.
- Line 115: a_0>0.
- Line 144: R_m.
- Line 165: R_m.

Removing inline math delimiters from both source versions gives identical
text. A scan after excluding math and inline code finds no remaining bare
subscript identifiers. The English PDF remains 11 pages; only pages 3, 4
and 5 change in text or rendered pixels. All link targets are unchanged.
Those three pages were visually inspected; the other eight pages have
pixels identical to the reviewed v2145b PDF at 108 dpi.

PROOF_ja.md, ZENODO.md, all 15 data files, all 24 Python/Node programs
(including evidence145.py), the inherited proofs and all pre-existing
checks/ files retain their v2145b bytes. The title, date, DOI, keywords,
references, mathematical statements and numerical results are unchanged.

## Execution scope

The PDF was rebuilt. The cross-file saved-evidence checker evidence145.py
was executed, with its selected input hashes and stdout recorded in
checks/evidence145c.json and checks/evidence145c.log. Manifest-only and
saved-evidence checks were then run on a fresh extraction of the final ZIP.
There is no new quick or full numerical run. All quick logs with suffix
145 or 145b retain their original scope. No OPEN item is closed here.
The numerical claims still do not prove a sufficient onset of 42.

checks/revision145c.json records the source and byte comparisons.
checks/diff145c.patch gives the changed existing text files relative to
v2145b, excluding the regenerated manifest. The binary PDF and added
records are covered by the manifest and the package comparison. The previous revision and packaging notes are preserved as
checks/revision145b.md and checks/packaging145b.txt; their relative paths
describe the historical v2145b archive. PACKAGING145.txt describes the
current archive. The PDF checks have suffix 145c.

The saved PDF was read back and its page text, pixels and links were
compared with the typeset copy. The saved standalone bytes are embedded
exactly in the ZIP. This remains a review draft; the author performs
final designation and the Zenodo upload.

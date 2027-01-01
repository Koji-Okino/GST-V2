# Review record and scope

Version v2.130 · DOI 10.5281/zenodo.24891524.
Status: finalized distribution following the supplied proposal-review summary.
All checks remain author-side; independent verification remains pending.

## Supplied v2.130 proposal-review summary

The supplied report records 60 items: PASS 54, FAIL 1, OPEN 5. It reports no
mathematical or computational discrepancy. The one FAIL is an apostrophe
difference in paragraph three of the accompanying description: U+2019 in
the message versus ASCII U+0027 in ZENODO.txt and paper/metadata130.json.
The canonical spelling is "stage's". Both archive fields already use it
and remain unchanged. The corrected accompanying description follows those
fields. The historical 54 / 1 / 5 counts are not rewritten as a new result.

The 55 review-record files and reviewer checker source were not supplied in
this session, and that checker has not been rerun here. The supplied report
confirms the three mixture probabilities, guarantees and witness weights,
14 collection scores, 22 Newton coefficients and finite gaps, the five allowed
nested orders and their parameter interval, and 40 binary-price face checks.
It reports recalculation of K(80)=2895, all 769 timing profiles, 3655057
profile integers and 37635 weights, including the logical stream size.
It also reports detection in 18 perturbation systems (one OPEN-only system
excluded) and six substituted-input trials on the PC. These are supplied
review statements, not new executions of that checker here.

The report notes that an initial binary-price test used a cached table and
did not detect a changed input. Its recorded second revision reads the current
proof table; the earlier revision and outputs remain in the working records.
The differing 12/17 display-equation layouts of the Japanese/English sources
were observations without a failure judgment. The paper has 13 bookmarks.

## Retained OPEN items for v2.130

1. Lemma 1 and U_r are inherited from earlier versions.
2. The extension to arbitrary positive prices in Theorem 1 and the written
   arguments of Theorems 2 and 3 were checked by reading, not formal proof.
3. The reviewer did not recompute the ray80 Newton tables.
4. The reviewer did not recompute the complete timing stream, its hashes
   or the endpoint rotations.
5. The reviewer did not reproduce the author-side execution records.

Author-side quick checks at finalization do not close these items on the
reviewer's behalf. Earlier full-generation records retain their original scope.


## Principal review questions

1. Confirm the quantifier order: choose a lottery before learning k; k does
   not depend on its outcome; take expected coverage and then the infimum.
   Normalize by the distance-aware maximum using the same r settings.
2. Check the three mixture probabilities and the two-witness upper scores.
   The first row uses an infinite-distance limit, not an allowed infinite k.
   Check the strict slack for every competing maximal collection and the
   distance-independent enlargement for arbitrary positive-price lotteries.
3. Check both all-distance lower certificates. The new two-setting comparison
   is a degree-ten polynomial at base 15, with zero constant and ten positive
   coefficients; the finite range starts at 4. The three-setting certificate
   at 26 is regenerated from the predecessor; its finite range starts at 13.
4. Check Theorem 2, especially equality almost surely, elimination of repeated
   containing indices, and the private-point argument at k*=3,15,2 (and 2
   for four settings). Uniqueness is of induced family laws, not real prices.
5. Check all five nested orders, their one-parameter probabilities, the exact
   interval and the necessity of four positive orders. Only family-order laws
   are classified; the theorem does not enumerate numerical price vectors.
6. Check rank 80: boundary 2893/2895, q=79, base 1447, and the changed parity
   witnesses. Review the inherited coefficient construction as well as its
   new nonnegativity calculations.
7. Check the 195-arm formulas, length 98, the C/18721 singleton, all 769
   profiles, the 22 stream partitions and both endpoint residues. Distinguish
   recomputing full streams from merely comparing stored reports.

## Dependencies that computation alone does not close

- The four-maximal-family reduction and distance-aware U_r formulas are
  inherited from the predecessor work.
- The all-distance, arbitrary-price, uniqueness and nested-law proofs have
  author-side mathematical review, not a formal proof-assistant certificate.
- The rank polynomial and timing-chain constructions are inherited; numeric
  nonnegativity and stream agreement do not replace reviewing the construction.
- Independent reproduction and public publication metadata checks remain
  pending. The supplied report confirms proposal receipt and review-record
  copies; placement of this finalized distribution remains to be performed.

## Supplied predecessor report

The supplied v2.129 final review summary reports 75 items: PASS 69, FAIL 1,
OPEN 5. It reports no mathematical or computational discrepancy. The one
FAIL concerns an environment-specific executable path in a newly added
run-record file; a similar path occurs in a non-public readback supplement.
Those prior run records are not imported into this distribution. Current
public records use portable command names and omit executable locations.
The predecessor archive itself is retained unchanged as the provenance
source; no correction or replacement of its delivered files is claimed.

The predecessor's five OPEN items remain its reported scope: inherited
reduction and U_r, proof reading without formal verification, reviewer-side
rank-table recomputation, reviewer-side full-stream recomputation, and
reproduction of the author execution records. New author-side calculations
do not close those items on the reviewer's behalf. The reported v2.128
status is OPEN 4 supplemented, OPEN 1 through 3 retained.

## Corrections during construction

An initial 195-arm timing specialization retained the old value in L_t.
The separate profile/formula comparison rejected it at the one-boundary
family. L_t was corrected to 196-2t in both code and timing source; the
unchanged comparison then passed all 3,655,057 profile integers. No data
from that failed comparison is used as an accepted result.

The first PDF build could not find the local TeX initialization format.
The build support was adjusted to use the available compatible engine.
This was a typesetting-environment issue, not a change in the mathematics.
Proof-end symbols, literal multiplication markers and table/page breaks were
adjusted after rendering. The document scanner also initially matched its own
literal path vocabulary; encoding that vocabulary removed the self match.
The final text, geometry and visual checks passed.

Twelve single-field corruption trials are detected. These cover selected
probabilities, ratios, witnesses, coefficients, counts and nested masses;
they do not claim exhaustive defect detection.

## PDF delivery identity

The delivery pipeline rewrote the PDF container from 100296 to 135931 bytes.
All eight pages have identical text, rendered pixels at 108 dpi, geometry,
links and bookmarks. The delivered bytes are now the canonical PDF inside
the distribution, so the standalone and archived paper match byte for byte.
No mathematical or visible document content changed.

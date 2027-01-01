# Review record and scope - v2.131

DOI 10.5281/zenodo.24938380. Finalized distribution after supplied v2131a review.
All current checks are author-side; independent verification remains pending.

## Supplied initial-study review and responses

The supplied review reports receipt of the 9,083-byte initial ZIP with
SHA-256 b16286a3c20c87f2c069413fe284200a0fbbfcaf1de96dd432f2258513e516a9
and MD5 7e5c4205f426a3c60108a15445643b8a. That exact archive was read here.
The report describes reading the files and integer comparisons with jq/awk;
it expressly does not report running the study's Python program. No PASS
item total or independent-review result is invented from that narrative.

1. The lower-bound proof now explicitly includes both diagonal pairs
   {00,11} and {01,10} as maximizing U2 at distance one.
2. The endpoint argument is explicit. Success probability is NONINCREASING
   in the target. The supplied wording used the opposite monotonic direction;
   the new sources use the correct direction. Each P_r is constant within
   each of the five intervals, so the included right endpoint suffices for
   that interval's target comparison. Infinite distance coverage still uses
   the written formula proof, not the scan.
3. Minimum order counts are now derived: the first three from deterministic
   impossibility and displayed support, the last two from exact enumerated
   supports, a nonnegative zero-expectation identity and full-rank rational
   linear systems. A separate checker uses determinants and substitution.
4. Uniqueness is claimed and proved for BOTH intervals IV and V, expressly
   restricted to orders of the four full maximal families.
5. The arbitrary-positive-price enlargement and U_r formulas remain
   inherited mathematical dependencies. They are not closed by the scan.
6. Both new proof sources use rho as the target symbol. Source variables
   and archived initial files retain their original conventions as provenance.

The initial source files are preserved in inherited/initial_study/ with
an explicit initial-study status. Their pending statements are historical.
The new current proof, README and CHECKS records take precedence for the current distribution.

## Proposed review questions

1. Check the quantifiers: target before draw, law independent of distance,
   distance independent of realized outcome, normalization by the same r.
2. Check all twenty finite witness rows, strict thresholds and included
   equality endpoints. The two-setting regimes use 7/8 and 35/36 separately.
3. Check all-distance lower bounds from U_r and the degree-ten Q certificate.
   Check the statement about both diagonal pairs at distance one.
4. Check the five laws, minimal support derivation and the interval-IV
   uniqueness proof, which is stronger than the initial announced claim.
5. For interval V enumerate all seven allowed orders, verify Delta>=0,
   E Delta=0, and solve the remaining four positive masses.
6. Check the scope limitation: maximal-family orders, not unique prices or
   a classification of every proper subfamily at a partial target.
7. Check the rank-81 boundary at 2929/2931, q=80, base=1465 and the even-q
   parity witnesses. Separate the inherited polynomial construction from
   the newly computed coefficient signs.
8. Check 197 arms, shortest length 99, 38,415 optional arcs, 777 profiles,
   3,769,227 profile entries and w(0,2)=C/19110 with C=196!/2^98.
9. Check the direct and decoder stream hashes, 22 partitions, both endpoint
   residues, and all-start rotations. Comparing stored reports alone is
   distinct from recomputing either stream.
10. Verify the executable scope, resource ceiling, manifest and identical
    standalone/archived English PDF. No Japanese PDF is provided.

## Dependencies left open for review

- Four-family containment, the distance-independent enlargement and U_r
  formulas inherited from v2.126 through v2.130.
- Written all-distance, optimality, uniqueness and nested-law arguments;
  exact executable checks are not proof-assistant formalization.
- Inherited rank polynomial construction and graph-chain timing derivation.
- External recomputation of the large tables and full logical streams.
- Independent reproduction of the author-side run records.

The supplied v2.130 final record reports 74 items, PASS 69, FAIL 0, OPEN 5.
Its OPEN items remain the predecessor reviewer's scope; present author-side
calculations do not close them on that reviewer's behalf. The supplied
v2131a confirmation-draft review is recorded below. Final device placement
and Zenodo publication remain pending.

## Document construction notes

The rank specialization text initially changed a small-range endpoint while
substituting arm-count literals. Comparison with ray81.mjs restored the
unchanged 2398 large-range start and 2397 small-range end before delivery.
The PDF uses an offline ReportLab/Matplotlib builder after an external TeX
bundle request was unavailable. Falling factorials in the English source
are written as fall(x,n), defined explicitly, with unchanged mathematical
meaning. Typesetting was visually checked after table widths and page breaks
were adjusted. The delivered PDF container was normalized; comparison of
all eight pages verified identical text, pixels, geometry, links and bookmarks.
The distribution includes the exact delivered PDF bytes.

## Supplied v2131a confirmation-draft report

The supplied report records 56 items: PASS 49, FAIL 2, OPEN 5. It reports
no mathematical or computational discrepancy. These counts describe that
review, before the changes in this finalized distribution; they are not
rewritten as a new external result.

The two FAIL items concern (1) a typographic apostrophe in the accompanying
message versus the ASCII character in the two publication-field files, and
(2) excluded literal names in current review/check records, the Japanese
proof and the document checker. The publication sentence now avoids the
possessive form. Literal names are removed from the records, and the checker
constructs its exclusions from character codes. Its existing description
check is retained and extended to the text members of the distribution.
That original check was of the description, not of PDF text.

The report confirms receipt of the 7,947,285-byte, 85-member ZIP, its CRCs
and 84 manifest lines, and the matching 888,154-byte eight-page PDF. It
reports exact checks at distances 1..1000 of the fifteen union counts,
maxima, twenty witness rows, lower-bound collections and eleven degree-ten
Newton coefficients. All five nested laws and the minimum order counts
agree. Interval IV has four allowed orders with unique positive masses.
Interval V has seven orders, Delta values 0,2,1,0,1,0,0, and a unique law
on the four zero-Delta orders. Its unreduced seven-order system has rank
five and free directions; uniqueness also uses nonnegative mass constraints.
The producer's stored rank four concerns the reduced four-order system.

The supplied report also describes recalculating the boundary spans at
2923..2935 arms, checking the ray table entry count 548,104, the 777 timing
profiles, 38,415 weights, 186,351,165 bins and logical stream size. It says
the distributed programs were not run by that reviewer. It reports fifteen
detected perturbation systems out of sixteen, with the OPEN-only system
outside the judged scope, and seven substituted-input controls. Detection
limits and earlier checker corrections are disclosed in that report.

The 66 review-record files and the review checker have not been supplied
in this session. Their execution and PC/G-drive placement are supplied
statements, not new actions performed here. The report says those records
were copied to the two stated destinations and all 65 checksum lines read
back successfully. This does not establish placement of this final ZIP.

## Five retained OPEN items from v2131a

1. Inherited Lemma 1 and the U_r formulas.
2. The all-distance arguments, reviewed by reading the English proof.
3. Recalculation of the rank-81 certificate tables by the reviewer.
4. Recalculation of the complete timing streams and their hashes by the reviewer.
5. Reproduction of the author-side execution records.

Current author-side quick checks do not close these items for the reviewer.
Independent verification remains pending.

## Non-failure observations and finalization choices

The Japanese wording now says positive probability without the omitted
particle, and its three witness-ratio tables match the English tables.
The English source and PDF are retained byte for byte to preserve the
reviewed content and rendering. Their draft-stage status is superseded by
this record and the current README.

The last PDF trailer omits /Info; pdfinfo does not display Title or Author.
A reader following the previous-trailer chain can recover the earlier
information dictionary. This parser difference does not alter the pages.
Helvetica is an unembedded resource, but a content-operator check found
no text-showing operation using it on any page. The fonts actually used
for text are embedded. Formula images remain images, without a searchable
formula text layer. The supplied image count is left as that review's
counting convention. The outline root reports /Count 14 while traversal
finds twelve entries. These observations remain documented; the PDF has
not been re-typeset or repaired as part of finalization.

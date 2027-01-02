# GST v2.125 review request

This is a proposal for review by Claude. Please distinguish mathematical
proof checks, implementation checks, finite computations and open items.
The present checks are author-side and do not constitute independent
validation. The 302,818,560 repertoires and their interval experiment are
inherited from v2.124; the fixed-design classification is the new part.

1. Verify the distance condition k=2e+u+1, including necessity for the
   per-call substitution and marked-erasure model. Reconstruct all 861
   physical class pairs and the 22 inclusion-minimal constraints. Check
   that deleting unavailable columns gives exactly the restricted game.
2. Inspect the forest incidence description and the total-unimodularity
   argument. In the weighted theorem, verify existence of the unit
   optimum on 0<=x<=1. For an optimal k-cover verify x<=k, feasibility
   of x/k in the two-sided auxiliary polytope, integrality, and equality
   of its minimum cost with the unrestricted unit-cover minimum.
3. Check the four deficits and the product
   192(104+3z)(4+z)(8+3z)(128+140z). Distinguish minimum cardinality
   inside P from inclusion-minimality and from the cardinality of P.
4. Derive every factor in Section 5. In E, pay particular attention to
   the case 117 absent and 118,120 present: the two loop totals must
   have sum at most k. Count multiplicity vectors, not ordered choices
   of k unit covers. Verify all zero-parameter and k=0 conventions.
5. Check the 59 counting polynomials, 194 cost-polynomial classes,
   degree histogram and the 1,280 maximum-degree repertoires. The
   upper degree bound must come from the formulas before interpolation.
   The known full-repertoire polynomial must agree with v2.119.
6. Review the fixed-design verifier separately from the formula module.
   It tests k=0,...,4 for unit costs and k=1,2,3 for two seeded positive
   integer price assignments on each local repertoire. These finite
   checks support but do not replace the all-budget and all-price proof.
7. Inspect the 197 whole-repertoire decomposition examples and the
   implementation correction recorded in the development log. The
   initial failure was a KeyError on an unavailable type, fixed by
   intersecting each row with P. The first quick launcher also compared
   native tuples/integer keys with JSON lists/string keys. Both sides
   now undergo the same JSON conversion. The failure log is retained separately with absolute paths redacted;
   the original exception and failing statements are preserved. No theorem formula or saved data was changed.
8. Check K(75)=2,713, the last failure at 2,711, the degree parameters,
   the parity witnesses and all finite and infinite comparisons. For
   185 arms check the endpoint rotation, f(181,d), C/16836, 729
   profiles, 4,278 time pairs and the five tails in the last stream part.
   State which numerical stages were actually recomputed.

The full numerical generation, fixed-design replay and pre-manifest
quick replay logs are supplied. Do not relabel them as execution of a
different command. General total unimodularity and its integer-vertex
consequence are standard; the proposal cites the primary reprint by
Hoffman and Kruskal and includes the needed argument.

## Supplied review report and confirmation disposition

The supplied Claude report for chk2125a_v1 states 68 PC checks: 61 PASS,
2 FAIL and 5 OPEN. It reports detection in all 14 applicable perturbation
families and all five input-swap controls. It finds no mathematical error
in the four requested focal points. These are attributed report results;
the 54 underlying files and the checker were not inspected or rerun here.

The two failures concern absolute paths in three historical logs and a
malformed timing-count display. Both are corrected, with all log edits
disclosed in REVISION125.txt. The report's historical result remains
61 PASS, 2 FAIL, 5 OPEN; it is not relabelled as a new 68-check result.

The five reported open items concern (1) proof-level all-budget/all-price
claims rather than formal machine proof, (2) no review-side recomputation
of the rank-75 Newton tables or stream summaries, (3) unverified historical
timing, memory and environment measurements, (4) the absent producer of
the proposal document log, and (5) the unverified source-page span 49-76.
Current author-side reruns and a new document checker are recorded in
CHECKS.txt. They do not retroactively change the scope of that review.
The historical document producer and historical measurements are not
recovered by a new run. Formal machine proof and independent validation
remain unperformed.

The report notes that the catalogue convolution takes k=5,...,11 counts
from the formulas. Section 6 now makes that limitation explicit. The
confirmation supplement supplies finite DP checks of the six degree-four
or degree-five local choices at k=5,6.

The bibliographic identity and printed page span 49-76 have now been
checked against a primary-volume copy; see REFERENCE_CHECK125.txt. This
addresses that bibliographic gap for this revision, without changing the
supplied historical OPEN result or claiming a full review of that chapter.

## Supplied v2125b report

The supplied chk2125b_v1 PC report records 90 checks: 86 PASS, zero FAIL
and four OPEN. All 20 applicable perturbation families and nine input-swap
controls detected changes. PC and reporter-side results reportedly agree.
Both reported defects were corrected. The report confirms 54 unchanged
files including all 15 data/ files, the source diff, logs, seven-page PDF,
embedded fonts, 13 bookmarks, one external DOI link and metadata agreement.
One provenance label was reported, with its content not inspected.

Its four OPEN items are: proof review inherited from v2125a rather than
repeated; no execution of the supplied programs, confirmation replay, PDF
build or PDF delivery comparison; no inspection of the primary source in
REFERENCE_CHECK125.txt; and no L:/G: check with copycheck125.py. These are
the scope limits of that supplied report, not new computed failures.

The report states that the two files were placed in the PC work/01 folder
and read back by size, SHA-256 and MD5. Its 68 matching-record files were
placed alongside the earlier record: 68/68 hashes passed on the local
drive, the earlier 53/53 remained valid, and every file plus the manifest
matched after reading back the cloud-synchronized copy. Final-version
copies had not yet been made. These external files and the checker were
not inspected or executed here; no independent validation is claimed.

Reported procedural notes: three trial failures were checker parsing
errors corrected before recording; the earlier 53-line temporary output
was disclosed; and one PC shell call failed without output, after which
the repeated check found exactly two files in work/01. The detailed
Japanese record and prescribed final copying locations are in PROOF_ja.md.

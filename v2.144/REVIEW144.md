# v2144b — revised review request

Date: 2026-12-10. DOI 10.5281/zenodo.25003361.
Please check the following eight points. These are author-side computations;
no external independent verification is claimed.

1. Exact final-order boundary (Sections 2–3). Reconstruct the two catalogue
   expressions, the leading ratio 4x(x−1)/((y+1)(y+2)), the nonvanishing
   integer boundary 3x−j≥3, and the sign-preserving reduction S(m).
2. Analytic inheritance (Section 4). In particular, review the new joint
   continuity argument for the limit and its first two rho-derivatives, and
   the C2 triangle inequality at alpha_j=x/j tending to 1/3. Check that
   v2.143 Lemma 1 applies to
   the moving positions j=3x−c, after dividing by R_m(x,y), including the
   endpoint rho=0. Check the limit factorization, two simple zeros,
   uniform derivative neighborhoods and detection by integer samples.
3. Endpoint coefficients (Section 5). In particular check the term 17/8,
   F'_j(0), F_*''(0)=−1/18 and the expansion in fixed c. The separate
   small-degree audit reconstructs 231 leading-coefficient pairs from the
   original definition; it is not a proof of uniform C2 convergence.
4. Return asymptotics. Check the passage from rho_j=O(1/j) to the second
   coefficient using uniform C2 convergence, inversion and integer rounding.
   The asserted error is o(j), not O(1). Check the cubic for kappa and
   the special formula j²/9+j/4+o(j) at c=3.
5. Fixed-interval scope. Verify the first positive tail at (273,92), the
   sharp all-positive-tail cutoff 1001 and the last negative tail (1000,334).
   The latter pair actually reverses once. We do not claim that 1001 is a
   sufficient cutoff for all double reversals. Fixed c and the fixed interval
   I_j are different asymptotic regimes.
6. Finite certificates. Recompute all 1,575 pairs in I_j through 1024 and
   the 24 additional ray cases. Check Descartes' root count with multiplicity,
   the adjacent strict signs, no integer ties, and the 1,594 distinct-pair,
   8,730-value original-formula check. For j=3000,x=1001, check blocks 4201
   and 1000750 and the negative duration 996549. This is not a census of all
   catalogue pairs through 1024.
7. Rank 94. Check the seven windows (23,793 fractions), K(94)=3403,
   adjacent comparisons, four Newton tables (723,604 entries; no negative
   values), small-row coverage and the even/odd horizontal choices.
8. 223-arm continuation and package. Check all five families, 881 profiles,
   49,283 arcs, shortest length 112, both complete streams and all 25 parts.
   Check the source provenance, ten receipts, quick-run scope, manifest,
   and equality of the embedded and standalone English PDF.

The supplied v2144a review reported 53 checks, FAIL 0 and OPEN 4, and
one minor exposition issue. This revision addresses that issue; its
acceptance is not presumed. Computational sources and certificates are
unchanged. Review record files were not supplied here; see REVISION144.md.

## Reproduction

`python -B -X utf8 verify144.py --quick` checks the smaller computations,
inventory and saved evidence. `python -B -X utf8 verify144.py` also repeats
the selected polynomial census, original-formula evaluation, four rank grids
and both full logical streams. Run sequentially with the supplied 27.5 GB cap.
Python and Node.js are required; no nonstandard computation modules are used.
PDF typesetting is separate and requires Pandoc and a complete TeX installation.

## Remaining open matters

- The inherited definitions and analytic estimate require mathematical review.
- Explicit sufficient onset for each fixed c has not been determined.
- The fixed-interval uniform double-reversal onset is at least 1001;
  sufficiency of 1001 remains open.
- No general endpoint-position reversal bound is proved here.
- Ten generation stages were executed and recorded. The supplied full
  verification driver has not been run end to end; staged quick execution
  is separately recorded. External independent verification remains open.

## Placement

Place the two received files in `V2\v2.144\work\02\`, preserving the
delivery sizes, SHA-256 and MD5. Keep review records separately.
After the author's final designation, copy the distribution ZIP and English
PDF to both `L:\…\V2\v2.144\` and `G:\マイドライブ\AI\V2\v2.144\`.
Read back both copies and compare size, SHA-256 and MD5.
There is no Japanese PDF. The large logical stream is not a stored deliverable.
Zenodo publication is performed by the author.

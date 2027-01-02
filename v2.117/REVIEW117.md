# v2.117 review record

DOI 10.5281/zenodo.24850361. Version date: 2026-12-06.

## Supplied comparison report

The user supplied the report labelled chk2117a_v2 / v2117a. It reports 51 PASS, 0 FAIL and 3 OPEN out of 54 items, 13 of 14 perturbation families detected (the remaining family modifies OPEN rows only), and failure of all five controls. It describes independently written comparison routines, but explicitly labels the work author-side checking, not independent validation. The report's underlying 64 record files and the claimed copies on L: and G: were not available in this session; their bytes and placement have not been asserted as verified here.

The report confirms the 496-row lower witness, all seven winning graphs, the two example transcripts, rational upper-bound conditions, all 39 local cuts, boundary ranks and all decoded profile values. It leaves the general proofs, infinite rank differences, expanded streams, source replay and literature comparison unjudged. The original comparison v1 contained two errors subsequently corrected in v2: the limiting ratios were incorrectly said to straddle 32/3, and a document-derived title affected uniform-family perturbation accounting.

## Work on the confirmation version

- Re-read the two-/three-class adversary and uniform budget-lifting induction, including the two-survivor child with a newly surviving third class after lifting.
- Made explicit why a truthful constant-question branch can be contracted in a shortest successful strategy.
- Checked both completed and unfinished weighted-comparison episodes, the exact rational inequalities, the three central initial paths, and the range-switching count.
- Made explicit that a feasible candidate's range occurs at least 2e+9 times among 3e+9 replies, so two feasible ranges cannot coexist.
- Added the two correct rational bounds for the fixed/adaptive ratio. Both approach 32/3 from below.
- Added the inherited block law and binomial coefficient rows to the English exposition for traceability. The numerical claims and six theorem statements are unchanged.
- Added the assigned DOI to the manuscript, Japanese proofs, README and publication metadata.
- Checked the original Rivest et al. paper from the author's MIT copy and the Spencer-Winkler full text from the author's Dartmouth PostScript file. The total-budget adaptive threshold is classical. Spencer-Winkler note that constants in the logarithmic bound depend on the error fraction.
- Added the relevant comparison-query result of Dhagat, Gacs and Winkler from the author's full BU report, Section 3.2. Its fixed-fraction bound does not by itself provide the constants 6 and 9 for this GST instance. A DOI for that conference item was not verified; the report's genuine URL is retained. The guessed DOI 10.5555/139404.139409 returned HTTP 404 and is not used.

## Limits and completion evidence

The exact formula for all e >= 7 remains open. General proof review is mathematical checking, not formal proof verification. Computational replay is documented separately in CHECKS.txt and checks/. No new independent-validation claim is made. Public posting is left to the author.

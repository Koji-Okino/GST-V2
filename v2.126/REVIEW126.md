# Follow-up review request: GST v2.126 checked release

The supplied v2126a report is author-side checking, not independent
verification. Its single FAIL identified the Linux memory limit mismatch.
This release restores 27,500,000,000 bytes, updates lineage and hashes, and
records new checks in CONFIRMATION126.txt. Please recheck the corrected
package, including the executable limit and the final delivery hashes.
Do not treat recorded PASS messages as independent verification.
The original mathematical review topics remain below.

1. Check the exact equivalence being classified: families of labelled unit
   optimum subsets, with all-budget vector sets determined by decomposition.
   Numerical costs, price vectors and repertoire-price pairs are not counted.
2. Review necessity in Lemma 2, including the average-point decrease and the
   opposite feasible direction. Check that bounded integral optimum faces
   have only the asserted minimal 0/1 vertices.
3. Review the price formula using all common tight rows. Check positivity,
   the bound three, extension from restricted repertoires, and sharpness in C.
4. Recreate the minimal-cover lists and all 1,547 nonempty subfamily tests.
   Compare with the separate 26,361 ternary price vectors. Review whether
   taking products really counts 498,015 distinct labelled global families.
5. Check the Ehrhart application in the affine lattice, the rank calculation,
   distinct-vector counting rather than decomposition counting, and the 245
   exact polynomial products. Confirm that the degree bound is established
   before interpolation and that every local family is checked through d+2.
6. Review the maximal-family lists, the E difference identity and B crossover.
   In particular check M(3)=725,760 at cost 60, the distinct degree-14 example
   at cost 63, and why these costs are not call counts.
7. Inspect the rank-76 parameter changes and parity witnesses. Recompute the
   four Newton tables and boundary witnesses, not merely their summaries.
8. Inspect the 187-arm specialization, all timing formulas, full stream and
   decoder equality, source diff, manifest, and delivered-PDF equality.

Open status: independent verification, execution on the user's PC, and final
L:/G: placement have not been performed here. The primary source check is
limited to what REFERENCE_CHECK126.txt states. The DOI was supplied by the
author; this release does not assert that Zenodo publication has occurred.

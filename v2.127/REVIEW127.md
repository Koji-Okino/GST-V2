# Further review request: GST v2.127

This release includes author-side checks. Please inspect the
proofs and reproduce the checks in a separate copy. Recorded PASS messages
are not independent verification.

1. Check the definition of irredundancy and its equivalence to the tight-row
   criterion. Verify that restricting to coordinates 0,...,k is justified.
2. Review the B and E classifications directly from the minimal row table.
   In E, check why rows one and four are tight, and why slack in row two
   forces c=d=0 and equality in row three. Verify both parametrizations and
   their intersection, including k=1 and boundary zero coordinates.
3. Check the four price vectors, their exact optimum sets, and costs 20k or
   21k. They cover a union; they do not reproduce every individual family
   from the previous version. Check the precise full-repertoire scope of
   the sharp integer price bound two.
4. Review the four scaled unit witnesses for each positive k. The average
   argument needs agreement of continuous and integral optima; check the
   total-unimodularity argument. Verify the six coordinate certificates.
5. Check every length factor, especially the removal of the h=0 B overlap
   and the E intersection. Confirm that multiplicity vectors, rather than
   decompositions or query orders, are counted. Verify the degree bound
   directly from the closed formula, before any interpolation.
6. Review the proof that every positive-cost optimum family lies inside
   one of the four product faces. Check overlap counts 1,2,4, the exact
   R/M identity and its asymptotic expansion. Exact coverage still requires
   four vectors for every finite positive k.
7. Recompute the rank-77 Newton tables and both parity witnesses. Inspect
   the parameter changes, all timing formulas for 189 arms, the complete
   stream and 21 partition digests, source lineage and manifest.
   Compare both residues in TIMING189.md with Theorem 6 and weights189.py.
   The previous formula used 187 twice. Test each endpoint separately.
8. Check the delivered English PDF against the source, the Japanese proof,
   publication metadata, memory budget and final delivery hashes. Search
   publication text for unwanted reviewing-system attribution; provenance
   attached by the delivery service is distinct from the paper's text.

The original 70-history enumeration is inherited. Arbitrary budgets rest
on the written proofs plus finite exact certificates, not on finite tests
alone. Independent verification, Windows runtime testing, PC placement and
Zenodo upload remain outside the work performed in this execution.

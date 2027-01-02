# GST v2.123 review record

7 December 2026 · DOI 10.5281/zenodo.24863839

The supplied summary of the v2123a author-side comparison reports
64 items, of which 59 passed, one failed and four were open. The
original PC comparison has not been rerun here. This distribution
does not reclassify those four open items or claim independent verification.

## Corrections and clarifications

1. Both endpoint residues in the last displayed formula of TIMING181.md
   now use modulus 181. The executable already used 181 on both endpoints.
   This changes the documentation only. The numerical inputs, tables,
   and conclusions are unchanged.
2. Section 5a of the paper explicitly lists 82, 83, 87, 96 and 99 as the
   five range-separating types that refine no middle cut from 3 through 20.
   The proof notes make the same distinction in Section 5.
3. Section 1 cites reference [5] for interval-only identification through
   eight substitutions. All six numbered sources are cited in the paper.
4. The paper includes the 22 witnessing class pairs and the two example
   repertoires. The helper conditions apply to available interval starts
   with interval continuations in the domain of Theorem 3.
5. Theorem 2 applies to all separating repertoires for zero substitutions
   and any number of marked erasures. The 13,559,040 repertoires requiring
   81 remain outside Theorem 3 at positive substitution budgets.

See checks/audit123.log for the targeted tests and checks/full123.log for
the numerical replay, including the two complete timing streams.

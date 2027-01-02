# GST v2.122 review disposition

7 December 2026. DOI 10.5281/zenodo.24860251.

The user supplied a Claude v2122a review summary reporting 55 checks:
51 PASS, 0 FAIL and 4 OPEN. Its underlying PC files were not supplied
in this release session. The review itself is described as author-side
checking, not independent verification. This record distinguishes that
supplied summary from the fresh computations in CHECKS.txt.

## Changes after the proposal

1. The assigned DOI is included in the English paper, Japanese proof,
   metadata and release documentation. Proposal status has been removed.
2. Section 4 explains that 3,026 and 3,048 are search-order-dependent
   diagnostics, not theorem invariants. The review's alternative counts
   of 2,961 and 2,985 therefore do not contradict the classification.
3. Section 5 explicitly implements a pending virtual root on returning
   to a range: type 120 (index 63011), merged to cut 9 on the middle
   range; type 94, merged to a constant on an outer range. Both belong
   to every minimum repertoire. The classification checker now asserts
   the common witnesses and middle refinement.
4. Full replay recalculates the infinite-ray differences and both
   complete timing streams, which the supplied review did not rerun.
   See checks/full122.log for the actual fresh execution.

The classification, necessary-and-sufficient helper types and all
numerical results remain those of the proposal. No inference is made
that every OPEN item in the unavailable detailed PC report is closed.

The 116 necessity claim is limited to interval continuations. The mixed
lower bound at four or more errors and the full-set corollary have their
separate stated scopes. The initial type-81 reply is charged once in the
residual credits; the common-start assembly begins at type 94.

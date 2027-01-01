# Review of v2143b

Record separately what was read, rerun and reconstructed. Please identify any open questions. These materials document author-side work.

1. Compare the two external files with the inventory and the internal PDF. Match the previous archive digest to SOURCE143.json, then check 15 inherited and 14 adapted members. Check ten receipts and six repeated stdout hashes. The quick log precedes the inventory and the separate evidence audit.
2. Derive the mean equation, z and the ratio prefactor including negative s. Check compactness in alpha, the removable endpoint at rho=0, real tail interpolation, two uniform derivatives, and the use of Rolle's theorem at both endpoints. In the unbounded-gap argument check the lower bound on each adjacent log derivative.
3. Check all 18 G polynomials and the elasticity estimates on the rectangle, including v=0. Verify the domain for z at least two. Inspect the two upper-bound iterations for the four gap-five comparisons, both projective substitutions, split points and counting the root at zero. Reproduce 2,763 comparisons and 36,837 terminal intervals. Check how each region covers a continuum of h.
4. Reconstruct the two selected codes, the three rational sign witnesses and the rounding argument. Check the linear count for every sufficiently large degree and the zero limiting proportion over all positions. Watch the order of the limits. No explicit cutoff or global all-degree claim is made.
5. Verify the bit-set update independently, the 128 vector digests, the 1,139 two-variation candidates, 18 with no reversal and 1,121 with two. Check the degree-12 figure and the degree-117 interval from 141 through 207,236. Distinguish ties among candidates from all ties.
6. Verify the seven windows and the threshold 3,367, degree bound 594, four triangular grids and parity witnesses 92,94 at even s and 93,93 at odd s. State whether the complete grids were regenerated.
7. Check 221 arms, the deletion budget, singleton 1/24,090 in units of C, all rotations, the profile decoder and both stream digests including the 25 parts. Last tails are 216 through 220. State which full streams were regenerated.
8. Compare both proofs and the rendered English paper with ZENODO.md. Check the DOI, date, title, affiliation, eight keywords and five references. Keep review records outside the distribution.

## Revision-specific checks

- Check the added paragraph in Section 6 against finite_window143.py and
  data/finite_window143.json. The interval selects 13 pairs through degree
  128, at degrees 92, 95, ..., 128. Every pair has one reversal.
- Check that the corresponding clarification is present in both proof
  sources, the English PDF, README.md and ZENODO.md. The theorems,
  census totals, date and DOI are unchanged.
- Inspect the full author-side rerun receipt and log for the received
  v2143a archive. That run covers the four rank grids and both full
  streams as well as the census. The original computational files
  remain byte-identical in this revision.
- Distinguish the recorded v2143b staged quick run from the previously
  reported 109.102-second final v2143a run. No historical log for that
  109.102-second run has been reconstructed.
- The analytic convergence proof, inherited results and an explicit
  onset degree still require mathematical review. Author-side execution
  does not constitute independent external verification.

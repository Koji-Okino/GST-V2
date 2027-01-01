# Initial review scope: v2.136

DOI 10.5281/zenodo.24938496. Date: 2026-12-09.

The proposed main results concern all positive ticket counts and all 24 orders.
The source is the finalized v2135b distribution, not an earlier v2135a copy.
The supplied verification is author-side. No independent external verification
has been completed.

Priority mathematical review points:

1. The affine description of every optimal law and the three-translate cover
   from N=83. Check both the coverage and the pairwise intersections, since
   both are used to lift finite connectivity certificates to every count.
2. The distinction between batch rewrites at a fixed count and serial additions
   and removals that never fall below that count.
3. The serial lower-bound construction. The affine graphs relax nonnegativity;
   all real paths are represented, and a component's potential must satisfy
   every edge equation, not merely a chosen tree.
4. The twenty impossible residue classes. N congruent to 23 is a two-layer trap,
   whereas the other nineteen classes have a state with no first addition.
5. The two singleton exceptions, N=3 and N=6, in both sharp classifications.
6. The N=33m+14 example: distance two for a direct rewrite, but twelve serial
   operations even if no upper count is prescribed.

Finite evidence and proof certificates:

- All 72,363 laws at N=1..132 agree between the inherited enumerator and a raw
  24-column search; complete sorted state digests are recorded.
- The second calculation also constructs layers through N=138 for serial paths.
- Connectivity bases through N=82 use 27,870 rewrite edges and 1,914 serial edges.
- All 33 induction residue rows and all 472 affine edges of the thirteen
  lower-bound certificates are checked.
- The twelve-step example has thirteen states, all checked at their own count.
- The local rank window has 21,763 exact direct-sum/moment comparisons.

Still pending:

- External review of the all-count proofs and computational certificates.
- The global persistence certificate for the candidate K(86)=3,113.
- Complete generation, streaming hashes and separate reconstruction of the
  207-arm timing stream.
- Final manuscript, English PDF, complete publication metadata and final package.

The source files imported unchanged are identified in SOURCE136.json. The second
checker imports only the resource-limit helper from this package; it does not
import either construction module or the inherited ticket enumerator. It still
uses the same mathematical constraints and is not an independent research team.

Do not label this archive a finalized distribution or treat the candidate rank
as globally certified. It is suitable for the initial work/00 review stage.

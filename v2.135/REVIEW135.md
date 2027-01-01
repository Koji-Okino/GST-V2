# Review handoff: v2135b

This revision corrects the rotation-count transcription found in the v2135a review.
All execution records here are author-side. No external reviewer result is
created or implied by this package.

## Disposition of the four initial-review comments

1. The current title consistently specifies a fixed ticket count. The full
   English title includes the separate 205-arm continuation.
2. Current references consistently use the long dash before subtitles.
   Unchanged inherited proofs retain their original bytes and typography.
3. The graph checker uses the inherited full-law enumerator and imports the
   closed formulas as comparison targets. This dependency is explicit in
   the manuscript and README. The new serial graph search imports no serial
   construction.
4. The support theorem explicitly assumes m>=2 for (2,7) and (3,6), and states
   the m=1 minimal pair (2,6). It is a connectivity claim, not a claim that
   every unconstrained minimum cost is achievable under support six.

## Mathematical review targets

- Check the seven-count criterion and forced seven-order support at 33m.
- Check the solved allocation vector, its support census and its L1 distance.
- Distinguish batch count, cumulative rewrite cost and serial operation count.
- Check the completeness of the eight directed small moves and the feasibility
  of every ordering counted by the minimum-cost capacity-three formula.
- Check reflection at the first excess h+1, including out-of-range binomials.
- In the serial theorem, check the lower bound with all 24 intermediate orders,
  the count-dependent requirements, all template prefixes and availability of
  every removed ticket. The spare count is simultaneous excess, not total adds.
- For rank 85, check the exact error convention, the degree bound 546, coverage
  of both quadrants, parity witnesses, positivity at p=84 and strictness beyond.
- For 205 arms, check the one-unused-deletion-slot argument and the inherited
  timing identities, then all profile integers, full and part stream digests,
  both rotated endpoints and set semantics for pool input.

## Evidence and reproducibility

The original initial-study ZIP had 59,514 bytes and SHA-256
d76efb568480fb639ab457c79e46ddd81dacbc0127d049ed6ea16b4e8c730cab.
The exact v2134c source archive is identified in SOURCE135.json. Reused source
members are hashed individually; adapted sources have full diffs.

The first generation attempt stopped at the 205-arm profile comparison because
one inherited exclusive loop endpoint was still 103 instead of 104. The
comparison rejected it at incident span two before any weight table was
accepted. Both affected Python ranges were corrected. The continued generation
log records the successful recomputation. A labelled derivative of the failed initial attempt is retained as execution
history. Two working-directory prefixes are replaced by <WORKDIR>/; the original
archive and both log hashes are recorded in provenance/log_changes135b.json.
It is not counted as a successful full run.

Read checks/generation135.log together with checks/generation135_continued.log.
The latter begins with corrected weights and proceeds through the entire
global certificate and both streams. The historical quick record does not claim
a second large rerun. The new checks/full135b.log records the default verify135.py
run, including the global rank certificate and both complete stream expansions.
Its output is captured outside the checked tree and then added as evidence; the
manifest is refreshed and checked afterward.

## Tasks remaining after this package

- Review on the receiving PC and retain its own receipt and findings.
- Independent mathematical and computational verification, not claimed here.
- After confirmation, final project placement and author upload to Zenodo.

## Correction and stronger validation

The correct number of start-arc pairs is 205 * 41,615 = 8,531,075.
The previous text used 8,530,075. The actual rotation enumeration was correct.
The English and Japanese proof, CHECKS.txt and PDF now use the derived product.
The checker derives leaf and arc counts from the full labelled arc table,
compares a machine-readable enumeration report and its log, and then checks
all three documents and the PDF. Six new negative controls restore the old
number individually or in all textual reports together. Shared agreement on
the old number must fail against the derived product.

The old checks/final_delivery135.log contains rejection-control output. It is
renamed to checks/controls_delivery135a.log with its bytes preserved. Actual
PDF delivery data are in checks/pdf_delivery135.json. The corrected PDF and
its delivered copy must agree in all page text and rendered pixels.

The receiving reviewer reported five open areas: the rank coefficient tables,
full stream hashes, inherited results, all-m proof and author execution records.
This revision does not represent those as closed by that reviewer. The full
rerun supplied here remains author-side, not independent verification.

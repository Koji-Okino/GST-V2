# Review record

Version v2.129 · DOI 10.5281/zenodo.24891520.
This finalized distribution incorporates the supplied proposal-review summary
and corrects two editorial findings. All checks remain author-side, not
independent verification. The five reported OPEN items remain explicit.

## Supplied review summary

The report records 62 items: PASS 55, FAIL 2, OPEN 5. It states that no
mathematical or computational discrepancy was found. The two FAIL items
concerned a named-service heading and an external file link in this file.
Both have been removed from this finalized distribution.

Those counts are preserved as the results reported for the original
proposal. The 65 matching-record files and the reviewer's checker source
were not supplied in this session, and that checker has not been rerun
here. A fresh local editorial check confirms that both cited strings are
absent. It is not a replacement 62-item checker result.

The report confirms the guarantee ratios, the unique family selections,
the finite and Newton certificates, the integer-price counts, the rank-79
boundary calculations and the 193-arm timing profiles and weights. It also
reports detection in 17 perturbation families and eight substituted-input
controls, with the same recorded result on the user's PC. These are
statements from the supplied review summary, not new executions here.

## Retained OPEN items

1. Lemma 1 and the distance-aware maxima U_r are inherited from v2.128.
2. Theorem 2 was checked by reading its all-distance argument, not by a formal machine proof.
3. The reviewer did not recompute the ray79 Newton tables.
4. The reviewer did not recompute the complete timing-stream hashes.
5. The reviewer did not reproduce the author's environment execution records.

The retained author-side generation logs do not close these items on the
reviewer's behalf. Finalization changes the delivery status and editorial
records; it does not turn the work into independently verified research.

## Main proof questions

1. Check that the numerator fixes the price vectors before k is known while allowing designs to depend on k, and that the denominator uses the same r settings with k-dependent optimal prices.
2. Check the all-integer-distance bound for three settings: the thirteen positive gaps for k=13 through 25, equality at 26, degree ten, and the positive forward differences of orders one through ten at 26.
3. Check the dimension argument that any positive uniform guarantee requires full F10. This is also needed to eliminate proper F10 subfamilies in the two-setting case.
4. Check the private-unit-point argument at k=3,26,2 for one, three and four settings, including duplicate containing indices. For two settings, check that equality at k=1 forces the four private B0 choices, and tying them forces full B0.
5. Check the contrast between unique induced family collections and many actual price collections. Counts have labelled coordinates, count scaling changes, ignore order, and have no extra unit-distance exceptions.
6. Check the finite exclusion ratios, especially 55/64 at k=4 for {01,10}, and 2737/3022 at k=3 for {00,10,11}.

## Numerical continuation

- Rank 79: last failure 2855, first persistent success 2857; compare all 19,957 boundary spans, 78 adjacent comparisons, 523,264 large-domain coefficients and 4,788 signed small-domain rows.
- For the even q=78, the plus parity witnesses use a=78 for even s and 79 for odd s. Minus uses 80 for even s and 79 for odd s. This differs from the previous odd-q specialization.
- 193 arms: 36,863 optional arcs, length 97, 761 profiles, 4,656 bins per profile, 171,634,128 expanded bins. Verify the two endpoint residues and the last partition, tails 189 through 192.
- Confirm the two expanded-stream reports agree; report separately if the full streams or Newton tables have not been rerun.

## Inherited scope and v2.128 open items

The revised v2128b archive supplied the mathematical inputs. Its identity
and SHA-256 remain recorded in INHERITED129.json.

The supplied review summary states that the v2.128 readback supplement
was already checked at stage v2128e: OPEN 4 is treated as supplemented,
and OPEN 1 through 3 remain open. This corrects the earlier handoff's
outdated implication that the supplement still awaited that check.
No external file link is needed in this publication record.

## Delivery evidence

The main archive includes pre-delivery execution logs and the manifest.
The separately supplied readback-evidence ZIP records fresh checks on the
actual delivered archive and PDF after they are saved. Its records are
later than, and outside, the sealed main archive. It is not a replacement
for the full numerical generation logs or external review.

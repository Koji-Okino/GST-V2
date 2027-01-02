# GST v2.124 review questions

Please distinguish proof checks, implementation checks and open items.
These questions were issued with the proposal. The confirmation
revision records the supplied review report below. All numerical tests
remain author-side checks.

1. Reconstruct the 36 and 6 label ranges from physical replies. Confirm
   that all queries, including 81, distinguish the two ranges. Check
   the common-first proof when a return is immediately followed by a
   query of the still-pending local root.
2. Reconstruct the 216 minimal supports requiring 81. Verify all
   ordered cuts and the ten fixed physical actions on J. In particular,
   code 9 keeps A with B's first nine labels. Code 9 never names the
   old range from the ambiguous reply.
3. Reconstruct the 33 types and the maximal blocks [0,21], [13,32] and
   [16,35]. Check the direction of the credit enlargement. The witnesses
   85 and 101 need not belong to an individual repertoire.
4. Replay the 307,564 induction rows and 647,083 explicit edges. Check
   the 11+3h entry, congruence, rounding toward greater credits, expiry,
   pivot restart, odd-case transfer and the exact weighted criterion.
   Check the additional 17,969 type-91 rows separately. Row counts are
   diagnostics for these certificates, not lower bounds on their size.
5. Check the finite helpers for budgets one to three, including the
   equality of 113 and 114 after merging A. Inspect the live-response
   reduction and the central lower bounds. The listed necessary helper
   types apply to interval continuations only. Check the physical
   first-call interpretation with erasures.
6. Recount the five full-family incidence totals and the four sizes of
   the common optimal-start sets without using the output totals.
   Distinguish a common first type from a strategy fixed before the
   budgets are known.
7. Check the rank-74 parity witnesses, translated rows and the last
   failure at 2,675. Verify the 183-arm endpoint rotation, f(179,d),
   C/16471 and the three tails in the last stream part. State which
   numerical stages were actually recomputed.

The next paper PDF should preserve both ASCII hyphens in command-line
options. Inspect the extracted text as well as the typeset page.


## Confirmation disposition

The supplied review report for chk2124a_v1 records 63 PC checks:
60 PASS, zero FAIL and three OPEN, in 90.8 seconds with approximately
504 MB peak resident memory. It reports detection in all 14 applicable
perturbation families; the fifteenth is OPEN-only. All five controls
reported failures. The report describes separate implementation and
replay, but explicitly does not claim independent validation. The
54 underlying review files are not bundled here and were not inspected
in preparing this confirmation revision. No OPEN item is reclassified.

For questions 1 through 5, the supplied report found no mathematical
error. It reports 2,150,264 answer sequences for Lemma 2 at e=1,2,3,
with no failures, and confirms the maximal-block enlargement, the
induction argument, type-91 uniqueness and the inherited lower bounds.
Those review-specific counts are attributed to the report, not to the
confirmation rerun. CHECKS.txt distinguishes the computations executed
for this distribution from these reported checks.

The confirmation text explicitly counts returns and permits repeating
the pending local root in Lemma 2. It obtains the F-side upper bound
directly from 6(151/200)^5 < 7/4, and explains the rational choice of x.
verify_boxes124.py now checks these two auxiliary rational inequalities.
No theorem value or certificate row has changed. Independent validation
remains unperformed.

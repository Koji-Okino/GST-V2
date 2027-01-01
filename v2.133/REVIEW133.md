# Review of v2133a and disposition in v2133b

Koji Okino · SD Lab LLC · 2026-12-09 · DOI 10.5281/zenodo.24938456

The author-side review of v2133a reported **87 items, 82 PASS, 0 FAIL,
5 OPEN**. These numbers refer to the reviewed draft. Independent verification
remains pending. This summary uses the author's report and the accompanying
review README. The external review programs and private work records are
outside this distribution.

## What was recalculated

The reviewer recomputed 15,000 coverage ratios, seven witness tests, the
seven-count formula for 4,097 laws, the 165 and 11 Newton coefficients for
the distance comparisons, and the prefix map on all 256 label sequences.
The allocation rule was checked through 400 tickets. Without the special
choices at four and seven tickets, the factors are still optimal, but four
orders would be used where three suffice.

The review enumerated 72,363 optimal laws through 132 tickets by a separate
method, with an exhaustive check through six. It recovered all 1,081 cases
and 363 coefficient rows, the 14 rejections at 13 tickets and the extra
five-order law at 46. It recomputed the 20,993 boundary errors and ranks,
4,004,650 timing entries, 39,999 weights and the stream and part lengths.
The reported program ran on two systems, including seven input-substitution
controls. The reported perturbation result was 16 of 17 groups. The remaining
group consisted of OPEN items. The reviewer ran their own code and did not
execute the distributed programs.

## Five items left open in that review

1. The inherited reduction to four maximal families, benchmark and conventions
   for the error and timing calculations were used as inputs.
2. The extension beyond the finite checks, including translation by 33, sharp
   thresholds, the least quasiperiod and uniqueness for all ticket counts,
   was assessed by reading the proofs.
3. The reviewer checked degree arithmetic and parity choices. The derivation
   of the degree bound, all 573,520 Newton entries, 4,788 small signed rows,
   adjacent differences and edge signs were outside that recomputation.
4. The reviewer compared recorded stream digests, all 23 part digests and
   the rotation report. The separate DP and 8,000 inclusion tests were also
   checked against records.
5. The author's program runs, environment, resource measurements, typesetting
   and PDF delivery were outside that reproduction. The reviewer visually
   inspected the first page.

## Clarification of Section 5

The paper states sufficient coordinatewise bounds. The exact minima across
the 1,081 cases in each window are given here. The five minima in one row
can come from different cases.

| Ticket window | y | S | L | J | R0 |
|---|---:|---:|---:|---:|---:|
| 14–46 | 2 | −1 | 0 | 2 | 0 |
| 25–57 | 5 | 0 | 2 | 6 | 2 |
| 47–79 | 11 | 1 | 5 | 11 | 4 |

For window start t and residue r in 1 through 33, choose m=floor((t+32−r)/33).
Add m times (9,2,5,9,4) to the five base values. This gives the first
representative in the window. The strictly positive increments preserve
each lower bound in every subsequent window displaced by 33.

## Necessity and existence in Section 6

Let C(N) be the collection of five-element sets that contain the support of
at least one minimum-support, simultaneously optimal law for N tickets.
A universal set belongs to every C(N), hence to C(8) and C(33).
The added checker solves the seven exact count equations at those two
zero-slack sizes and tests all 42,504 five-element subsets of 24 orders.
There are 20 members of C(8) and three of C(33). Their intersection is the
single set U = {ABCD, ACBD, CABD, CADB, CBAD}. This proves at most one
universal set without any extrapolation from N=132.

To prove existence, the allocation in Section 3 meets the minimum through
24. In the 33 base cases from 25 through 57, it has five positive entries.
The increment for another 33 tickets is (9,2,5,11,6), which preserves the
constraints and positivity. The minima above force four positive rows from
25 onward. If S is positive at least one additional row is positive. If S
vanishes an outside order is required, as checked in the base window.
After translation S increases by two. Thus the support is minimal for
every N, and the intersection of all C(N) is exactly {U}. The conclusion
concerns the available set of orders. The allocation itself can vary.

## Other observations

The study counted zero bins inside its timing summary. The distribution
stores that same value, 5,268,351, beside the summary. The review corrected
its trial comparison to account for this difference. The numerical data
were unchanged. Incidental letter sequences within base-36 encoded columns
are numerical data. The English paper already has ten outline destinations,
including Section 1 and the title.

The added checks and these clarifications preserve the reported OPEN statuses.

# GST v2.131: initial study, not a completed paper

Proposed topic: Optimal Success Probabilities at Every Coverage Target and
Minimum Nested Lotteries.
DOI supplied for this version: 10.5281/zenodo.24938380.

The predecessor is the finalized v2.130 distribution, 6908420 bytes, SHA-256
d2b51681f1eb2f49423ff2a1122d94e42dc38de9464b64878c0f6cb05d2554de.
Its four-family reduction, count formulas, U_r cases and deterministic
uniform guarantees are inherited mathematical dependencies.

## Objective

Fix a target 0 < z <= 1 before drawing the lottery. Define
P_r(z) = sup_mu inf_{integer k>=1} Pr_mu(C_T(k)/U_r(k) >= z).
The law may depend on r and z, but not on k. The distance is independent of
the realized draw. The denominator uses the same number of settings.
This is a success probability at a target, not expected coverage. The law
is allowed to change when the target changes.

Write g1=35/54, g2=7/8, h=35/36 and g3=2464793/2512451.
The initial all-distance derivation gives:

- P1(z)=1 for z<=g1, and 1/2 otherwise.
- P2(z)=1 for z<=g2, 1/2 for g2<z<=h, and 1/3 for h<z<=1.
- P3(z)=1 for z<=g3, and 1/2 otherwise.
- P4(z)=1 throughout.

## Lower bounds at all distances

Below g1, g2 and g3, use the corresponding deterministic winning family
collections from v2.129/v2.130. These inherited uniform bounds are not
proved by the finite scan in this study.

For r=1, mix {00} and {10} equally. At every k one attains U1.
For r=2 and z<=h, mix {00,01} and {00,10} equally. At k=1 the former has
ratio 35/36; at k=2,3 it attains U2; at k>=4 the latter attains U2.
For r=2 and any z<=1, mix {00,01}, {00,10} and {01,10} equally. These
attain U2 respectively at k=2,3, k>=4 and k=1.
For r=3, mix {00,01,10} and {00,10,11} equally. The first attains U3
through k=12 and the second at all k>=13. Four settings cover everything.
These statements follow directly from the inherited formulas for U_r;
they cover every positive integer k, rather than only a scanned range.

## Finite-distance upper bounds

For each row below, every action has ratio strictly greater than the stated
threshold at at most one listed witness. Therefore for a target strictly
above that threshold, the sum of its success probabilities at the witnesses
is at most one, and their minimum is at most the reciprocal witness count.

| r | Strict threshold | Witness distances | Probability upper bound |
|---|---|---|---|
| 1 | 35/54 | 3,24 | 1/2 |
| 2 | 7/8 | 1,6 | 1/2 |
| 2 | 35/36 | 1,2,6 | 1/3 |
| 3 | 2464793/2512451 | 2,26 | 1/2 |

All action ratios and exact inequalities are in success131_initial.json.
The threshold endpoints themselves belong to the preceding regime because
the success event uses >=. Arbitrary positive-price families may be enlarged
to maximal products using the inherited distance-independent reduction.
Fill repeated containing indices with unused products to obtain r distinct
products. This increases each success probability, so the same upper bounds
hold for arbitrary price lotteries.

## Simultaneously optimal nested lotteries

Use fixed binary representatives of the four maximal families. A permutation
is drawn once, and stage r uses its first r settings. In each target interval,
the following law attains all four P_r(z) simultaneously:

1. 0<z<=g1: order (10,00,01,11) with probability one.
2. g1<z<=g2: (00,10,01,11) and (10,00,01,11), each with probability 1/2.
3. g2<z<=h: (00,01,10,11) and (10,00,01,11), each with probability 1/2.
4. h<z<=g3: (00,01,10,11) and (10,01,00,11), each 1/3;
   (00,10,01,11) and (10,00,01,11), each 1/6.
5. g3<z<=1: (00,01,10,11) and (10,00,11,01), each 1/3;
   (00,11,10,01) and (10,01,00,11), each 1/6.

The least number of positive-probability family orders is respectively
1,2,2,4,4. This order classification concerns the four full maximal family
representatives. It does not assert uniqueness among all possible numerical
price vectors or proper subfamilies at a partial-coverage target.

For intervals two and three, a single order is impossible since a deterministic
lottery has worst success probability zero or one and the required optimum
is strictly between them. For interval four, the singleton marginal must
place 1/2 on each of 00 and 10. Success probability one at stage three forces
{00,01,10}: the other triples fail at distance 2 or 26. Hence the three
stage-two pairs {00,01}, {00,10}, {01,10} each have mass 1/3. The first pair
must start with 00 and the third with 10. The middle pair must split its first
index equally, giving two distinct orders of mass 1/6 in addition to the
other two orders. Thus four are necessary and sufficient.

For interval five the finite witnesses force singleton masses 1/2 on 00 and
10; pair masses 1/3 on {00,01}, 1/3 on {00,10}, and combined mass 1/3 on
{00,11} and {01,10}; triple masses 1/2 on {00,01,10} and {00,10,11}.
Seven family orders meet these support restrictions. For each such order let
D be indicator(first=00) + indicator(triple={00,01,10})
- 2*indicator(pair={00,01}) - indicator(pair in {{00,11},{01,10}}).
Its seven values are nonnegative, namely 0,0,0,0,1,1,2, and its expectation
is 1/2+1/2-2/3-1/3=0. Three orders must therefore have zero mass. The four
remaining masses are forced to be the ones displayed in interval five.
This proves uniqueness at the level of full maximal-family orders and
necessity of four orders throughout this interval, including target one.

## Executed scope and pending work

check_success131.py uses standard-library integer and rational arithmetic.
It checks all finite witness inequalities exactly, the U_r maximizing cases,
the five nested laws at distances 1 through 1000, and the nonnegative identity
for the high-target regime. The finite scan supplements the written proof.
An initial development assertion counted six structurally allowed orders in
the last regime; enumeration gave seven. That assertion was corrected before
the recorded exact check. The four positive orders and their masses agree
with the written nonnegative identity.

Run: python -B check_success131.py
The program writes success131_initial.json beside itself. The new calculation
is small; the PC calculation ceiling remains 27500000000 bytes.

The floating-point exploratory optimizer is not part of this certificate.
No full v2.131 manuscript, English PDF, final distribution, independent review
or public upload is claimed. The proposed numerical continuation is rank 81
and 197 arms; K(81), its all-larger-count proof and the 197-arm counts have
not been computed in this initial study. The author performs publication.

## Reference

Okino, K. (2026). Generative Structural Theory v2.130 — Budget-Oblivious
Randomized Price Settings: Optimal Expected Coverage, Nested Lotteries,
and Shortest-Chain Counts for Every 195-Arm Pool. Zenodo.
DOI 10.5281/zenodo.24891524

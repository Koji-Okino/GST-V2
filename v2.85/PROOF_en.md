# The Exact 1,257-Arm Threshold for the Thirty-Fifth-Largest Interior Backward-Chord Error and Shortest-Chain Counts for Every 105-Arm Pool

Generative Structural Theory v2.85  ·  1 December 2026

Koji Okino  ·  SD Lab LLC  ·  ORCID 0009-0003-9273-9813

DOI 10.5281/zenodo.24699796

## 1. The change at rank 35

Let k = 2m + 1. For a directed cycle on k unit leaves, the start includes both hub spokes at one specified leaf. The target has both spokes at every leaf. A move deletes at most two arcs and may add allowed arcs. Every intermediate digraph is spanning and inclusion-minimal strongly connected. A fixed pool selects additional non-rim arcs between distinct leaves.

Rotate the start to 0. An interior backward chord u → v has 2 ≤ v < u ≤ k − 2, span d = u − v, shifted span s = d + 3, and t = s/(2m). The largest possible span is D = 2m − 3. Let R be the single-chord weight divided by C = (2m)!/2ᵐ. In the notation of [1, 2], define

F = 2/3 − 4/[(d+2)(d+3)] + (d+4)/[4m(d+2)],     Z = 2m(F − R),

A = t²/(2−t)² − {t(48−44t+6t²−t³)/[4(2−t)⁴] + 1{s=4}/2}/m,     E = A − Z.

Theorem 1. For every odd k ≥ 1,257 the strict order of the 35 largest values of |E| is D, D−1, …, D−34, counting each span once. For k = 1,255 the last two candidates are reversed.

1,255 arms   ·   ranks 34, 35, 36       1,218     2     1,217

1,257 arms   ·   ranks 34, 35, 36       1,220     1,219     2

The 1,257 prediction appears explicitly in the v2.84 forecast record. The finite v2.84 table was reported to agree through 1,895 arms. The proof below covers arbitrarily large odd stars.

## 2. An exact certificate for the rank endpoint

Put p = D−d, K = E(m,D−34), w = 4m−s, B = s(s−1)(s−2) binom(2m,s), N = BZ and U = 4mw⁴A. We use the exact binomial expansion of N from [1, §2]. In the basis binom(m,j), set a = 2j−s, h = s−j and q = h−2. The coefficient of B is s(s−1)(s−2)2ᵃ binom(j,h). For s ≥ 9 the coefficient of N is

2ᵃ j(s−2) Σₑ wₑ binom(j−4, q−e),     (w₀,w₁,w₂) = (a+5q, 8q, 4q−3).

Sum over e = 0,1,2, with out-of-support binomials zero. For s = 4,5,6,7,8 respectively, the nonzero (j, coefficient) entries of N are (2,−12),(3,−48) | (3,54) | (3,12),(4,128) | (4,320),(5,600) | (4,120),(5,1800),(6,2304).

At p = 34, binom(2m,s) = binom(2m,34). Complement the binomial indices as in [1] to obtain K = P/(4mL), where L is the product below. The numerator P has degree 38, leading coefficient 1,179,648 and constant −6584433374790475545278079119577600000000. In particular m²K tends to 9/8.

L = (m+17)⁴ · ∏ᵢ₌₁¹⁷(m−i) · ∏ᵢ₌₁¹⁸(2m−2i+1).

Write (x)ᵣ for a falling factorial and X = (2m−s)₃₄. Multiplication by 4mLw⁴BX is positive on 4 ≤ s ≤ 2m−34 and m ≥ 628. The signs of K ± E therefore equal the signs of the following integer-valued polynomials in m at fixed s.

V± = X [Pw⁴B ± L(UB − 4mw⁴N)].

Write cⱼ for the binomial-basis coefficients of either V. Multiplication by αm+β sends cⱼ to (αj+β)cⱼ + αj cⱼ₋₁. The factor multiplying B or N has total degree ≤ n = 39+5+34 = 78 in m,s. This gives the row recurrence used throughout the rank certificate.

## 3. How the certificate covers every span

Large spans. By the shifted-factorial cancellation of [1, §3], multiplying cⱼ by M = 2²ⁿ(h+n)!a!(j−1)ₙ₊₃/(2ᵃj!) gives a polynomial of total degree at most 3n+6 = 240 in a,h on each quadrant below. Indeed a row shift by ℓ contributes (j)ℓ times a polynomial of degree at most n−ℓ. The only residual denominators from N are (j−ℓ−1)(j−ℓ−2)(j−ℓ−3), which cancel in (j−1)ₙ₊₃. Falling factorials give zero on the unused binomial support. Here M is positive.

Support requires a ≥ 0 and h ≥ −78. At s ≥ 2,398, either h ≥ 600 or a = s−2h ≥ 1,200. At each base below we evaluated the triangle of nonnegative offsets with coordinate sum at most 240. Mixed forward differences give the coefficients of the product-binomial expansion, and higher total orders vanish by the degree bound. Each triangle contains 29,161 coefficients.

Base (a,h)        sign          positive        zero        negative

(0, 600)            +             21,112       8,049              0
(0, 600)            −             20,907       8,254              0
(1,200, −78)     +             27,608       1,553              0
(1,200, −78)     −             27,573       1,588              0

At the first base the (34,0) plus and (35,0) minus coefficients are positive. For odd s choose a = 35 for both signs. For even s choose 34 for plus and, below the endpoint, 36 for minus. Then h = (s−a)/2 ≥ 600 and j = (s+a)/2 ≤ m. These terms prove strictness and plus gives 2K > 0 at the endpoint.

Small spans. For 4 ≤ s ≤ 2,397 put m₀ = max(628,⌈(s+34)/2⌉). Among 4,788 sign rows, 4,202 already have nonnegative coefficients. Their first positive binomial term determines positivity at m₀ or m₀+1. Translate the other 586 rows by m = m₀+y, using bᵢ = Σⱼ cⱼ binom(m₀,j−i). All translated coefficients are nonnegative. The only zero base values are the 588 minus endpoints s = 2m₀−34, and every such row is strictly positive at m₀+1 and thereafter. Thus K > |E| at every shorter span. The 34 preceding spans have strict priority by [1].

## 4. The last two gaps and their forecast

Put Eⱼ = E(m,D−j), gᵢ = Eᵢ₋₁−Eᵢ and Δgᵢ = gᵢ₊₁−gᵢ. Theorem 2. In the rank-35 regime the 34 gaps first satisfy g₁ < ⋯ < g₃₄ at 1,953 arms. They satisfy these inequalities at every larger odd size.

The difference H = g₃₄−g₃₃ = 2E₃₃−E₃₂−E₃₄ is negative at every integer m = 628,…,975 (348 sizes). At m = 976+y the reduced H has 44 numerator and 48 denominator coefficients in the ordinary power basis. Every coefficient is strictly positive. Their leading coefficients are 32,505,856 and 8,388,608. Thus H > 0 for y ≥ 0. The preceding 33 gaps already increase strictly from 1,895 arms [1].

To reproduce the reduction, clear the denominator with 4m times the product of 2m−i for i = 0,…,36 and of (2m+p)⁴ for p = 32,33,34. The identity B = ∏ᵢ₌₀ᵖ⁺²(2m−i)/p! makes the clearing exact. Interpolate the cleared polynomial with consecutive integer nodes up to the degree of this denominator and cancel its primitive linear factors. The fixed-offset sum gives deg N ≤ p+3, so the degree bound holds before cancellation.

For higher differences use Q = 4m times ∏ᵢ₌₁¹⁸(2m−2i+1) times ∏ᵢ₌₁¹⁷(m−i)(m+i)⁴(2m+2i−1)⁴. It clears all 35 endpoint denominators, has degree 172 and is positive for m ≥ 628. Exact Newton coefficients of Qg₃₄, of Q(g₃₄−gᵢ) at their first positive integers in the regime (i = 1,…,33), and of the 32 rightmost signed differences at 628 are positive, 10,627 coefficients altogether. Tᵣ,ᵢ = (−1)ʳ⁻¹Δʳgᵢ satisfies Tᵣ,ᵢ = Tᵣ,ᵢ₊₁+Tᵣ₊₁,ᵢ. This proves all 528 signs for 2 ≤ r ≤ 33. The last crossing sizes are 1,895, 1,923 and 1,953 arms.

The forecasts for g = 34 all gave 1,953 arms. Across g = 13,…,34 the rule m = floor((88g−63)/3) agrees in 22 of 22 cases. The alternative rules floor((293g−200)/10) and floor((323g−239)/11) agree in 18 and 19 cases. At g = 35 they predict, respectively, 2,011 and 2,013 arms, against 2,011 for the main rule. These are forecasts for the next comparison.

## 5. Counts for every 105-arm pool

Theorem 3. Every one of the 2¹⁰⁸¹⁵ fixed pools has distance 53 from each prescribed starting leaf b. All 105 rim arcs must be removed, giving the lower bound. The empty-pool construction [6] attains it. A shortest chain has 106 deletion slots, so any optional arc it introduces is its only optional arc and is eventually removed. Chains partition by that arc and its unique pair of introduction and removal times.

N_b(S) = 3C + Σ_{(u,v)∈S} w((u−b) mod 105, (v−b) mod 105),     C = 104!/2⁵².

Each weight w is the sum of its 1,378 bins. We evaluated the interior, single-boundary, incident, forward and double-boundary formulas of [3–5]. There are 206 incident arcs, 5,253 forward arcs, 5,151 interior backward arcs, 204 with one boundary contact, and one with both. Sharing equal timing profiles leaves 409 family-and-span profiles. All 10,815 arcs are assigned a profile. Of the 14,903,070 bins after expansion, 14,170,727 are positive and 732,343 are zero.

For the empty pool N = 3C. For the full pool the ratio N/C is

10608065875369085311343486139347915300192096551
/ 1496652988204934237976886950254396923923504.

The same formulas recover the full-pool counts for 5, 7, 9, 11, 13 and 15 arms in [5] and the 103-arm full-pool ratio in [1]. These are replay checks of published values. They do not constitute an independent graph-state enumeration of the 105-arm data.

### References

[1] Okino, K. (2026). Generative Structural Theory v2.84 — The Exact 1,221-Arm Threshold for the Thirty-Fourth-Largest Interior Backward-Chord Error and Shortest-Chain Counts for Every 103-Arm Pool. Zenodo. 10.5281/zenodo.24699787.

[2] Okino, K. (2026). Generative Structural Theory v2.49 — A Sharp Uniform Correction for Interior Backward-Chord Errors and Shortest-Chain Counts for Every Thirty-Three-Arm Pool. Zenodo. 10.5281/zenodo.24584642.

[3] Okino, K. (2026). Generative Structural Theory v2.42 — A Single Sum and a Mixed-Difference Formula for Interior Backward Chords, with Counts for Every Nineteen-Arm Pool. Zenodo. 10.5281/zenodo.24581466.

[4] Okino, K. (2026). Generative Structural Theory v2.41 — Timing Formulas for Backward Chords with One Boundary Contact and Shortest-Chain Counts for Every Seventeen-Arm Pool. Zenodo. 10.5281/zenodo.24581213.

[5] Okino, K. (2026). Generative Structural Theory v2.40 — A Finite Sum for Backward-Chord Weights and Shortest-Chain Counts for Every Pool on Odd Unit-Arm Stars. Zenodo. 10.5281/zenodo.24579558.

[6] Okino, K. (2026). Generative Structural Theory v2.37 — Counting Shortest Chains on Odd Unit-Arm Stars, with Exact Weights for Seven and Nine Arms. Zenodo. 10.5281/zenodo.24575476.

© 2026 Koji Okino. CC BY 4.0.

# Generative Structural Theory v2.145

## Eventually Exact Quadratic Return Blocks, Sharp Periods of the Rounding Corrections, and Shortest-Chain Counts for Every 225-Arm Pool

Koji Okino · SD Lab LLC  
ORCID 0009-0003-9273-9813 · December 10, 2026  
DOI 10.5281/zenodo.25003449 · Preprint · CC BY 4.0

### Abstract

Two shortest restart counts may reverse order and later return. For the critical-position sequences of v2.144, we sharpen the return estimate from an error of o(j) to an eventually exact integer formula. Fix an integer c≥3, put j=3x−c and t=2c−5, and compare code 10420 at x with code 10120 at x−2. The return block is eventually the ceiling of an explicit rational quadratic in j. Its rounding correction has least period \(4t^2/\gcd(3,t)\) in x. At c=3, writing j=3n, the exact formula is \(n^2+\lfloor3n/4\rfloor\) for all sufficiently large n. The proof combines a local coefficient estimate with three derivatives, exact endpoint coefficients and a nonintegral rational phase. Finite certificates distinguish the eventual theorem from its unresolved explicit onset. We also establish K(95)=3,441 and count shortest chains for every optional-arc pool on 225 arms.

## 1. An integer formula behind the quadratic return

At degree j=3000, the comparison in [1] returns to its original order at block 1,000,750. The present formula gives this integer directly:
\[
 n=1000,\qquad n^2+\left\lfloor\frac{3n}{4}\right\rfloor=1{,}000{,}750.
\]
The earlier approximation \(j^2/9+j/4+o(j)\) did not determine the integer block. We identify the constant term in a real return position and then control the rounding. At c=3 the real return is
\[
 \mu_{3n}=n^2+\frac{3n}{4}-\frac{13}{16}+o(1).
\]
The four fractional parts stay away from integers. Thus an asymptotic expansion becomes an exact integer formula beyond some finite, unspecified point.

The period here is measured in x (or in n at c=3). One block represents an increment of 33 tickets in the underlying families. It is not elapsed computation time. This work does not establish a sufficient explicit onset, either for this formula or for the fixed interval studied in [1].

\newpage

## 2. Counts, notation and the exact return theorem

Use the normalization and catalogue of [1–3]. Put
\[
 H=(1+L)(1+3L+2P),\quad R_m(x,y)=[P^xL^y]H^m,\quad x+y=j.
\]
Negative indices give zero. A catalogue term (i,k,a) contributes
\(aR_m(x-i-k,y+k)\). The two counts are
\[
 A=Q_{10420}(x;m)=R_{m+1}(x,y),\qquad
 B=Q_{10120}(x-2;m)=[P^{x-2}L^{y+2}](1+L)(1+2P)H^m.
\]
Assume x≥3 and y≥1. Compare D=B−A on integer m>j. A reversal is a change of sign after zero values are deleted. For fixed integer c≥3 along j=3x−c, [1] proves that there are exactly two reversals for all sufficiently large x. Let \(m_+\) be the first positive block after the intervening negative interval.

Define
\[
\begin{aligned}
 t&=2c-5,\\
 P_2(c)&=122c^2-680c+933,\\
 P_4(c)&=27932c^4-290404c^3+1130246c^2-1952184c+1262871,\\
 Q_c(j)&=\frac{j^2}{9t}-\frac{P_2(c)}{36t^2}j-\frac{P_4(c)}{144t^3}.
\end{aligned}
\]

**Theorem 1 (eventually exact return).** For each fixed integer c≥3, there is a finite \(X_c\) such that every admissible \(x\ge X_c\) satisfies
\[
 \boxed{\ m_+=\lceil Q_c(3x-c)\rceil\ }.
\]
The real polynomial D has a unique zero \(\mu_j\) in the sufficiently large-block region used in the proof, and
\[
 \mu_j=Q_c(j)+o(1).
\]
No numerical value of \(X_c\) is asserted. The first reversal retains the asymptotic relation from [1]:
\[
 m_-/j\longrightarrow1.400087287347\ldots.
\]

**Corollary 1.** At c=3 and j=3n, for all sufficiently large n,
\[
 \boxed{\ m_+=n^2+\lfloor3n/4\rfloor\ }.
\]
In particular, the o(j) error in the earlier return formula can be replaced by a bounded error, and the rounding can be settled exactly.

\newpage

## 3. Three derivatives near the infinite-block endpoint

Put \(\alpha=x/j\), \(\rho=j/m\). Only a fixed neighborhood of rho=0 is needed for the new expansion. The C2 result in [2] and its moving-position clarification in [1] supply the global reversal count. Here we prove the additional local regularity for the actual polynomial ratio, not an arbitrary interpolation of integer samples.

**Lemma 1 (local smooth coefficient limit).** Fix a compact interval of alpha values inside (0,1) and a nonnegative integer r. There is a fixed delta>0 such that each fixed catalogue-shift ratio, continued by its polynomial definition for real m=j/rho, converges to its limiting expression in \(C^r[0,\delta]\), uniformly in the admissible positions. The limiting functions and their rho-derivatives depend continuously on alpha. We use r=3.

**Proof.** Extract P first:
\[
 R_m(x,y)=2^x\binom mx[L^y](1+L)^m(1+3L)^{m-x}.
\]
Define \(v,t_0,z,w\) by
\[
 (1-\alpha)\rho=v+(1-\alpha\rho)\frac{3v}{1+2v},\quad
 t_0=\frac{v}{1-v},\quad h=\frac{1-\alpha}{\alpha},\quad
 z=\frac{2+v}{h-v},\quad w=\frac{3v}{1+2v}.
\]
The mean equation has v-derivative \(1+3(1-\alpha\rho)/(1+2v)^2>0\). Choose delta so that v,w<1/4 uniformly. The parameters are smooth, v/rho extends to a positive function, and all displayed denominators stay nonzero.

For a shift with indices a=d+i+k and b=d+k, the coefficient ratio has the finite prefactor
\[
 t_0^{a-b}z^a\prod_{\ell=1}^a
 \frac{1-(\ell-1)/x}{1+\ell\rho/[j(1-\alpha\rho)]}
\]
and a ratio of Cauchy integrals. The finite product tends to one with r derivatives. Since \(t_0<1/3\), both binomial factors are analytic inside the contour, also for real m. Thus these integrals represent the actual polynomial coefficients throughout this neighborhood.

Write \(b_p(\theta)=1+p(e^{i\theta}-1)\). After normalization the common exponential is \(e^{j\phi}\), with
\[
 \phi=\frac{\log b_v+(1-\alpha\rho)\log b_w}{\rho}
      -i(1-\alpha)\theta.
\]
The logarithms are single-valued on the whole circle here. Division by rho is removable at zero. The numerator integral has multiplier \(b_w^a e^{-ib\theta}\).

\newpage

### Uniform derivative bounds

Near theta=0 the mean condition removes the linear term, and
\[
 \phi=-\frac12 V\theta^2+O(|\theta|^3),\qquad
 V=\frac{v(1-v)+(1-\alpha\rho)w(1-w)}{\rho}.
\]
V is smooth and uniformly positive. Each of the first r rho-derivatives of phi is \(O(\theta^2)\), uniformly. For a small fixed central arc, \(\Re\phi\le-a_0\theta^2\) with \(a_0>0\). After u=\(\sqrt j\theta\), the differentiated integrands are bounded by
\[
 C_r(1+|u|^{2r})e^{-a_0u^2}.
\]
Taylor expansion and dominated convergence therefore give convergence with r derivatives of both integrals multiplied by \(\sqrt j\). Their common limit is \(\sqrt{2\pi/V}\); the multiplier tends to one at the rescaled origin.

Outside the central arc, use
\[
 |b_v(\theta)|^2=1-4v(1-v)\sin^2(\theta/2).
\]
The full-circle logarithms and the positive limit of v/rho give a bound
\(C_r(1+j^r)e^{-a_1j}\) for the tails and their first r derivatives. Their contributions vanish uniformly. The denominator integral, after multiplication by \(\sqrt j\), stays away from zero. Taking the ratio proves convergence on \((0,\delta]\). At rho=0 the actual polynomial ratio is analytic after removing its singularity, since the normalized denominator has a nonzero constant term. Its derivatives and those of the limit are continuous there; taking \(\rho\downarrow0\) in the uniform derivative bounds extends the convergence to \([0,\delta]\). The smooth parameter formulas and compactness give continuity in alpha. \(\square\)

### Applying the lemma to a moving position

For \(F_j(\rho)=D/R_m(x,y)\) and \(\alpha_j=x/j\to1/3\), the triangle inequality in C3 combines Lemma 1 with continuity of the limit in alpha. Hence
\[
 F_j\longrightarrow F_*\quad\text{in }C^3[0,\delta].
\]
At alpha=1/3, [1] gives
\[
 \rho=\frac{12v+6v^2}{2+7v},\qquad
 F_*(\rho)=\frac{v(3v^3+6v^2+44v-8)}{(1-v)^2(2-v)^3}.
\]
Expansion at zero yields
\[
 F_*(\rho)=-\frac\rho6-\frac{\rho^2}{36}
                 +\frac{17\rho^3}{216}+O(\rho^4).
\]
In particular the derivative is strictly negative on a sufficiently small interval. Since \(F_j\)(0)>0 for c≥3, the tail zero is unique and simple for all sufficiently large j. All ratios here are the actual real polynomial ratios; \(R_m\) is positive for real m>j.

\newpage

## 4. Exact endpoint coefficients and the constant term

Write \(F_j(\rho)=\sum_{k=0}^3 f_{j,k}\rho^k+o(\rho^3)\) at zero. These are Taylor coefficients, so \(f_{j,k}=F_j^{(k)}(0)/k!\). Along x=(j+c)/3 with fixed c, exact coefficient calculation gives
\[
\begin{aligned}
 f_{j,0}={}&\frac{3c-15/2}{j}
  +\frac{15c^2-87c+117}{4j^2}
  +\frac{3c^3-30c^2+387c/4-783/8}{j^3}+O(j^{-4}),\\
 f_{j,1}={}&-\frac16+\frac{17c/6-67/8}{j}
  +\frac{33c^2/8-27c+645/16}{j^2}+O(j^{-3}),\\
 f_{j,2}={}&-\frac1{36}+\frac{215c/72-881/96}{j}+O(j^{-2}),\\
 f_{j,3}={}&\frac{17}{216}+O(j^{-1}).
\end{aligned}
\]

### A finite algebraic derivation

Let \((a)_k\) be falling and \(a^{\overline k}\) rising factorials. Normalize \(R_m\) by its leading coefficient \(2^x4^y/(x!y!)\). The top four coefficients are obtained by multiplying the first four coefficients of \((m)_x/m^x\) by the following loss-k expression, for 0≤k≤3:
\[
 \sum_{\ell+n_2+2n_3+3n_4=k}
 \frac{(y)_{\ell+2n_2+3n_3+4n_4}}{4^{\ell+2n_2+3n_3+4n_4}}
 \frac{(-3)^\ell x^{\overline\ell}}{\ell!}
 \frac{(-5)^{n_2}}{n_2!}
 \frac{(28/3)^{n_3}}{n_3!}
 \frac{(-41/2)^{n_4}}{n_4!}.
\]
This follows by expanding
\((1+3L)^{-x}\exp(m[4L-5L^2+(28/3)L^3-(41/2)L^4+\cdots])\).
For the falling-factorial factor, use
\[
 1,\quad -S_1,\quad(S_1^2-S_2)/2,\quad
 (-S_1^3+3S_1S_2-2S_3)/6,
\]
where \(S_r=\sum_{a=0}^{x-1}a^r\). Apply the catalogue shifts and divide formal series to obtain the displayed coefficients.

The exact formulas in `data/endpoint_formulas145.json` are coefficients of \(m^{-k}\), before substituting \(m=j/\rho\). To justify their degree bound, denote the catalogue index by \(\kappa\) and put \(a=d+i+\kappa\), \(b=d+\kappa\). Code 10420 has \(d=0\), \(b\in\{0,-1,-2\}\); code 10120 at x−2 has \(d=2\), \(b\in\{1,2\}\). Thus \(b\le2\) in every term. Multiplying its leading-coefficient ratio by \((y+1)(y+2)\) gives a polynomial of degree \(i+2\). The normalized loss-h coefficients and their formal reciprocal have degree at most \(2h\). A term of degree deficit i therefore contributes at loss k≥i with degree at most
\[
 (i+2)+2(k-i)=2k+2-i\le2k+2\le8.
\]
The 9 by 9 integer grid determines these polynomial identities. Separately, original-definition values reconstruct the top four coefficients for 231 small-degree pairs. Neither finite check proves Lemma 1.

\newpage

## 5. From a real zero to an exact integer block

Let \(\rho_j=j/\mu_j\) be the small positive zero of \(F_j\). Its derivative stays away from zero, so first \(\rho_j=O(1/j)\). Uniform C3 convergence gives a uniform third-order Taylor remainder o(\(\rho_j^3\)). Substituting Section 4 and solving successive powers of 1/j gives
\[
\begin{aligned}
 \rho_j={}&\frac{A_c}{j}+\frac{B_c}{j^2}+\frac{C_c}{j^3}+o(j^{-3}),\\
 A_c={}&9(2c-5),\\
 B_c={}&\frac94(122c^2-680c+933),\\
 C_c={}&\frac{27}{8}(3568c^3-29107c^2+78924c-71112).
\end{aligned}
\]
These coefficients may also be checked by substituting the proposed expansion: its residual is o(\(j^{-3}\)), and the derivative lower bound makes the root error of the same order. Inverting gives
\[
 \mu_j=\frac{j^2}{A_c}-\frac{B_c}{A_c^2}j
       +\frac{B_c^2}{A_c^3}-\frac{C_c}{A_c^2}+o(1)=Q_c(j)+o(1).
\]

### Why no rounding ambiguity remains

With denominator \(144t^3\), the numerator of \(Q_c(j)\) is
\[
 16t^2j^2-4tP_2(c)j-P_4(c).
\]
\(P_4(c)\) is odd for integer c, so this numerator is odd. The denominator is even. Thus \(Q_c(j)\) is never an integer, and its distance from the integers is at least \(1/(144t^3)\). For fixed c this is a positive constant. Eventually the o(1) root error is smaller than this distance, giving
\[
 \lfloor\mu_j\rfloor=\lfloor Q_c(j)\rfloor.
\]
As m increases through the simple tail root, D changes from negative to positive. The first positive integer block is therefore \(\lfloor\mu_j\rfloor+1=\lceil Q_c(j)\rceil\). The global two-reversal statement from [1] identifies this as \(m_+\). This proves Theorem 1.

For c=3, \(Q_3(3n)=n^2+3n/4-13/16\). Its fractional parts for n=0,1,2,3 modulo four are 3/16,15/16,11/16,7/16. Taking the ceiling gives Corollary 1. This argument proves eventual exactness; it does not produce a numerical sufficient onset.

\newpage

## 6. The least period of the rounding correction

Put \(q_c(x)=Q_c(3x-c)\) and
\(e_c(x)=\lceil q_c(x)\rceil-q_c(x)\). It is a rational-valued periodic sequence. Theorem 1 says that eventually \(m_+=q_c(x)+e_c(x)\), a quadratic quasipolynomial.

**Theorem 2 (sharp period).** For each fixed integer c≥3, the least positive period of \(e_c\), and the least eventual quasipolynomial period of \(m_+\) as a function of x, is
\[
 T_c=\frac{4(2c-5)^2}{\gcd(3,2c-5)}.
\]

**Proof.** The coefficient of x² in \(q_c\) is 1/t and that of x is
\(-U/(4t^2)\), where \(U=46c^2-240c+311\) is odd. Since the ceiling correction determines the fractional part, T is a period exactly when \(q_c\)(x+T)−\(q_c(x)\) is integer for every integer x. Its x coefficient is 2T/t. As t is odd, this forces T=ts for an integer s. The remaining constant condition is
\[
 4t\mid Us.
\]
Now \(2U=23t^2-10t-3\), so \(\gcd(U,t)=\gcd(3,t)\). Together with odd U, this gives the stated least T. Conversely that T makes both coefficients integral, so it is a period.

For completeness, any eventual quasipolynomial representation has the same quadratic and linear coefficients as \(q_c\) on each residue class: their difference is bounded. Its remaining constants would make \(e_c\) eventually periodic with the proposed period. A periodic sequence that acquires a period on a tail has that period everywhere. Thus no smaller eventual quasipolynomial period is possible. \(\square\)

| c | t | Least period in x |
|--:|--:|--:|
| 3 | 1 | 4 |
| 4 | 3 | 12 |
| 5 | 5 | 100 |
| 6 | 7 | 196 |
| 7 | 9 | 108 |
| 8 | 11 | 484 |

The algebra certificate checks all 904 phases in this table, including minimality. These examples corroborate the general divisibility proof.

\newpage

## 7. Finite certificates and the unresolved onset

The exact reduction in [1] writes D as a positive factor times S(m). With y=j−x and
\(C_\ell=[L^\ell](1+L)^{m+1}(1+3L)^{m+1-x}\), it gives
\[
\begin{aligned}
 S={}&x(x-1)[(m+1)C_{y+2}+3(m+x-1)C_{y+1}+9(x-2)C_y]\\
 &-4(m+1)(m+3-x)(m+2-x)C_y.
\end{aligned}
\]
The recurrence for \(P_\ell=\ell!C_\ell\) is
\[
 P_{\ell+1}=(4m+4-3x-4\ell)P_\ell
       +\ell(6m+9-3x-3\ell)P_{\ell-1}.
\]
For each selected pair, the ordinary coefficients of \((y+2)!S(j+1+b)\) have two sign variations. Strict adjacent integer signs isolate two roots in disjoint open unit intervals. Descartes' rule counts multiplicity, so these exhaust all positive roots, and no integer block is tied. The code hashes every coefficient, not merely its sign.

The complete c=3 range n=9 through 512 contains 504 pairs. The predicted integer \(n^2+\lfloor3n/4\rfloor\) is one block too early exactly at
\[
 n=9,10,13,17,21,25,29,33,37,41.
\]
It agrees at all other n in this range. In particular, any onset after which the formula always holds must be at least 42. We do not prove that 42 suffices. The separately listed n=513,514,515,516,1000,1024,2000 also agree.

Twenty additional pairs use c=4,5,6,7,8 and x=301,501,701,1001. All twenty still differ from the eventual formula, and none is excluded. The actual return minus the predicted return ranges from −44 to −1 blocks; at c=8,x=1001 the difference is −10. The convergence is for each fixed c, with no error bound or onset uniform in c, so these discrepancies do not contradict eventual exactness. These finite examples do not determine an onset for general c. The exact lists and discrepancies are in `data/rounding145.json`.

The separate evaluator `original145.py` uses the original catalogue and the binomial convolution
\[
 R_m(a,b)=2^a\binom ma\sum_{\ell=0}^b
                  \binom m\ell\binom{m-a}{b-\ell}3^{b-\ell}.
\]
`recheck145.py` evaluates the first block, the intermediate negative sample, both sides of each actual reversal, and both sides of the predicted return. Duplicate blocks are checked once. It imports neither the reduced-polynomial builder nor its recurrence. All 3,233 values for 531 distinct pairs agree in sign. This is author-side corroboration sharing the mathematical definitions, not independent external verification.

\newpage

## 8. Persistence of rank 95

For \(2m+1\) arms, order the interior backward spans by decreasing absolute error as in [1]. Let K(r) be the least odd size from which the last r spans, in reverse order, strictly occupy the first r ranks at every odd size.

**Theorem 3.** K(95)=3,441, an increase of 38 from K(94)=3,403.

Direct summation and binomial moments agree on 24,059 signed fractions at seven odd sizes from 3,435 through 3,447. At 3,439 arms, span 3,341 ranks 96th and span 2 ranks 95th. At 3,441 arms, span 3,343 ranks 95th and span 2 ranks 96th.

Use the exact error definitions in `RANK95.md`, inherited from [1]. Put s=d+3, p=2m−s, q=94 and w=4m−s. With falling factorials,
\[
 B_s=(s)_3\binom{2m}s,\quad
 E_p=\frac{U_s}{4mw^4}-\frac{N_s}{B_s},\quad
 L_p=(2m+p)^4(2m)_{p+3},\quad P_p=4mL_pE_p.
\]
The adjacent cleared numerators and denominators have nonnegative coefficients in m−1720 and positive constants, proving
\[
 E_0>E_1>\cdots>E_{94}\qquad(m\ge1720).
\]
For p≥q, the positive multiples
\[
 (2m-s)_q[P_qw^4B_s\ \pm\ L_q(U_sB_s-4mw^4N_s)]
\]
have the signs of \(E_q\)±\(E_p\). Their fixed-s binomial-basis coefficients use a=2j−s, b=s−j and shift bound nu=200. On quadrants (0,600) and (1200,−200), multiply by
\[
 \frac{2^{2\nu}(b+\nu)!a!(j-1)_{\nu+3}}{2^a j!}.
\]
The scaled polynomial has total degree at most 3nu+6=606. Each triangular Newton table has 184,528 entries, hence four tables have 738,112 entries. There are 616,302 positive entries, 121,810 zero entries and no negative entries. The full regeneration program is supplied. The 4,788 signed small rows have positive base values and no failed coefficient test; 1,623 are explicitly translated.

\newpage

### Covering every larger size

Outside the two quadrants, s=a+2b≤2397. The small-row calculation covers this range. At larger s, the required horizontal orders for plus and minus are (94,96) at even s and (95,95) at odd s. Their vertical-order-zero coefficients in the first quadrant are positive. The orders have the parity of s and are at most p, with p>94 required for minus; consequently b≥600 and the contributing j is at most m.

Plus at p=q proves \(E_{94}\)>0. Both signs for p>q prove \(E_{94}>|E_p|\). Together with the adjacent comparisons and the failure at 3,439, this proves Theorem 3. The supplement derives the total-degree bound, small-row coverage and parity choices; the finite grid is used through that degree bound, not extrapolated numerically.

## 9. Shortest chains for every 225-arm pool

Number the leaves 0 through 224 around a directed rim, with both center arcs available at each leaf. A pool S is any subset of the 50,175 non-rim arcs between distinct leaves. A state is an inclusion-minimal strongly connected spanning subgraph. Each move deletes at most two arcs and may add arcs simultaneously. Start with the rim and both center arcs at leaf b, and end at the bidirectional star.

**Theorem 4.** Every pool and every start have shortest length 113. With \(C=224!/2^{112}\), the number of shortest chains is
\[
 N_b(S)=3C+\sum_{(u,v)\in S}
       w((u-b)\bmod225,(v-b)\bmod225).
\]
Deleting 225 rim arcs requires at least 113 moves. The empty pool attains this with 3C chains [4]. The 226-deletion allowance permits at most one use interval of an optional arc. Inclusion minimality depends on the present arcs, so the singleton-pool contributions are disjoint and rotate to the chosen start as in [1].

There are 889 exact timing profiles, each with 6,328 pairs 1≤i<j≤113. All 5,625,592 entries are checked against the five formulas in `TIMING225.md`. The singleton at (0,2) has weight \(C/\binom{224}{2}=C/24{,}976\). The rotation audit covers 11,289,375 start-arc pairs. Both complete logical streams have 317,507,400 data rows and 126,531,826,450 bytes. Their full digests and all 25 contiguous part digests agree. The expanded bytes are hashed in bounded buffers and are not stored as a large file.

\newpage

## 10. Verification and limits

Run `python -B -X utf8 verify145.py --quick` on a fresh extraction for the algebra, endpoint audits, phase table, seven rank windows, parity edges, profiles, weights, rotations and saved-evidence checks. The full mode additionally regenerates the reduced-polynomial certificates, original-definition boundary values, all four rank grids and both complete streams. Computation uses a 27,500,000,000-byte limit.

The archive records the exact execution scope. The coefficient limit and the passage to eventual exactness require mathematical review. The finite range does not certify a sufficient infinite onset of 42 at c=3, and no explicit onset is given for general c. The fixed-interval onset question from [1] remains open. All computations are author-side; independent external verification remains open.

### References

1. Okino, K. (2026). Generative Structural Theory v2.144 — A Critical Position Boundary for Double Order Reversals, Quadratic Return Times, and Shortest-Chain Counts for Every 223-Arm Pool. Zenodo. DOI 10.5281/zenodo.25003361

2. Okino, K. (2026). Generative Structural Theory v2.143 — Double Order Reversals in Shortest Restart Counts, an Eventual Two-Reversal Bound in the Interior, and Shortest-Chain Counts for Every 221-Arm Pool. Zenodo. DOI 10.5281/zenodo.25003345

3. Okino, K. (2026). Generative Structural Theory v2.141 — Counting Shortest Restarts of Optimal Coverage Lotteries, 18j+7 Polynomials at Every Degree j ≥ 2, Identification by Three Leading Coefficients, and Shortest-Chain Counts for Every 217-Arm Pool. Zenodo. DOI 10.5281/zenodo.24975451

4. Okino, K. (2026). Generative Structural Theory v2.37 — Counting Shortest Chains on Odd Unit-Arm Stars, with Exact Weights for Seven and Nine Arms. Zenodo. DOI 10.5281/zenodo.24575476

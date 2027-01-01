# Generative Structural Theory v2.146

## All-Orders Return-Root Expansions, Opposite Error Signs, and Shortest-Chain Counts for Every 227-Arm Pool

Koji Okino · SD Lab LLC  
ORCID 0009-0003-9273-9813 · December 10, 2026  
DOI 10.5281/zenodo.25003469 · Preprint · CC BY 4.0

### Abstract

The quadratic return formula of v2.145 becomes exact after rounding at sufficiently large degrees, yet its finite errors point in opposite directions on neighboring critical sequences. We determine the first omitted real-root term and explain that distinction. For fixed integer c≥3 and j=3x−c, the real return root has an asymptotic expansion to every finite order in 1/j, with rational coefficients computable from a finite loss formula. Its first correction to the quadratic is \(E_c/j\), where \(E_3=243/32>0\) and \(E_c<0\) for every integer c≥4. The quadratic therefore approaches the return root from below at c=3 and from above at each fixed c≥4. This is a fixed-parameter asymptotic statement, with no explicit sufficient onset or claim of convergence of the infinite series. We regenerate 531 exact reversal certificates, retain all corrected-ceiling discrepancies, and enclose 29 real roots by exact rational arithmetic. We also establish K(96)=3,477 and count shortest chains for every optional-arc pool on 227 arms.

## 1. The direction of the missing term

For c=3, writing j=3n, the real return position satisfies
\[
 \mu_{3n}=n^2+\frac{3n}{4}-\frac{13}{16}
             +\frac{81}{32n}+o(n^{-1}).
\]
The positive new term explains why the quadratic can predict a block too early. At c=4 the corresponding coefficient in 1/j is instead
\[
 E_4=-\frac{21177}{16}=-1323.5625.
\]
The difference in sign is not inferred from these two examples: we prove it for every fixed integer c≥3.

Adding the new term reduces the discrepancies in the complete c=3 range n=9 through 512 from ten to two, at n=10 and n=41. It also improves the reported c=4 through 8 examples, but twelve of twenty still disagree after rounding. These finite outcomes are included in full. Neither the asymptotic expansion nor these computations prove that n=42 is a sufficient onset for the original exact integer formula.

\newpage

## 2. Definitions and the return expansion

Use the normalization and catalogue of [1–3]. Set
\[
 H=(1+L)(1+3L+2P),\qquad
 R_m(x,y)=[P^xL^y]H^m,\qquad x+y=j.
\]
Negative indices give zero. A catalogue term (i,k,a) contributes \(aR_m(x-i-k,y+k)\). Compare
\[
 A=Q_{10420}(x;m)=R_{m+1}(x,y),\qquad
 B=Q_{10120}(x-2;m)=[P^{x-2}L^{y+2}](1+L)(1+2P)H^m.
\]
Assume x≥3, y≥1, and put D=B−A. Along j=3x−c with fixed integer c≥3, [1,2] give two reversals for all sufficiently large x. The real polynomial D has a unique simple zero \(\mu_j\) in the large-block region; its integer return is \(m_+=\lfloor\mu_j\rfloor+1\).

Write t=2c−5 and retain the quadratic from [1]:
\[
\begin{aligned}
 P_2(c)&=122c^2-680c+933,\\
 P_4(c)&=27932c^4-290404c^3+1130246c^2-1952184c+1262871,\\
 Q_c(j)&=\frac{j^2}{9t}-\frac{P_2(c)}{36t^2}j-\frac{P_4(c)}{144t^3}.
\end{aligned}
\]

**Theorem 1 (all finite orders).** There are rational functions \(\gamma_\ell(c)\), finite at every integer c≥3, such that for every fixed such c and every N≥1,
\[
 \mu_j=Q_c(j)+\sum_{\ell=1}^N\frac{\gamma_\ell(c)}{j^\ell}
                    +o(j^{-N}),\qquad j=3x-c.
\]
The coefficients are determined recursively by the finite recipe in Sections 3–4. In particular,
\[
 \gamma_1(c)=E_c=-\frac{9P_6(c)}{32(2c-5)^4},
\]
where
\[
\begin{aligned}
 P_6(c)={}&56244c^6-880424c^5+5736298c^4-19912700c^3\\
          &+38844861c^2-40377468c+17472546.
\end{aligned}
\]
The theorem does not assert convergence of the infinite formal series, an error bound uniform in c, or a numerical sufficient onset.

\newpage

## 3. A finite recipe at every order

Put \(\rho=j/m\), \(\alpha=x/j\), and
\[
 F_j(\rho)=D/R_m(x,y),\qquad
 f_{j,k}=F_j^{(k)}(0)/k!.
\]
These are the actual polynomial ratios, analytically continued through \(\rho=0\) after cancellation. Lemma 1 of [1] applies for every fixed derivative order r: on a fixed small interval \([0,\delta]\), the shifted ratios converge in \(C^r\), uniformly for \(\alpha\) in a compact subset of (0,1). Its endpoint extension and dependence on \(\alpha\) apply to \(\alpha_j=(j+c)/(3j)\). We use this analytic lemma as an inherited input, not as a consequence of finite checks.

Let \((u)_s\) and \(u^{\overline s}\) denote falling and rising factorials. Normalize \(R_m(x,y)\) by its leading coefficient \(2^x4^y/(x!y!)\). Extracting P gives
\[
 R_m(x,y)=2^x\binom mx[L^y](1+L)^m(1+3L)^{m-x}.
\]
For every fixed loss k, the coefficient multiplying \(m^{y-k}\) in the L-extraction, after its leading normalization, is
\[
 \sum_{\ell+\sum_{r=2}^{k+1}(r-1)n_r=k}
 \frac{(y)_{\ell+\sum r n_r}}{4^{\ell+\sum r n_r}}
 \frac{(-3)^\ell x^{\overline\ell}}{\ell!}
 \prod_{r=2}^{k+1}\frac{g_r^{n_r}}{n_r!},
 \qquad g_r=\frac{(-1)^{r+1}(1+3^r)}r.
\]
This is the coefficient expansion of
\((1+3L)^{-x}\exp(m\sum_{r\ge1}g_rL^r)\), with \(g_1=4\). Only finitely many nonnegative indices occur at a fixed k.

Multiply by the coefficients \(u_k\) of \((m)_x/m^x\). They satisfy
\[
 u_0=1,\qquad
 ku_k=-\sum_{r=1}^k\left(\sum_{a=0}^{x-1}a^r\right)u_{k-r}.
\]
The resulting normalized loss-k coefficient has total degree at most 2k in x,y. In the displayed finite sum, this follows from
\(2\ell+\sum r n_r\le2k\); the falling-factorial factor obeys the same bound.

For catalogue index \(\kappa\), let \(a=d+i+\kappa\), \(b=d+\kappa\). Code 10420 uses d=0 and \(b\in\{0,-1,-2\}\); code 10120 uses d=2 and \(b\in\{1,2\}\). Thus b≤2. Clearing \((y+1)(y+2)\) in the leading-coefficient ratio gives a polynomial of degree i+2. Formal division by the unshifted normalized series therefore gives
\[
 f_{j,k}=\frac{N_k(x,y)}{j^k(y+1)(y+2)},\qquad
 \deg N_k\le2k+2,
\]
with rational polynomial \(N_k\). A term of degree deficit i contributes at most \(i+2+2(k-i)\); reciprocal-series coefficients preserve the bound.

\newpage

## 4. Why the formal coefficients describe the real root

Set h=1/j. Substitution of x=(j+c)/3 and y=(2j−c)/3 in the preceding formula makes each \(f_{j,k}\) a rational function of h,c. For each fixed c≥3 it is bounded as h tends to zero along admissible degrees, by the inherited \(C^k\) convergence. Any possible pole at h=0 is therefore removable. Its power-series coefficients are rational functions of c. The potential negative-power coefficients vanish identically: after clearing fixed denominators they are polynomials in c vanishing at every integer c≥3.

The first terms are
\[
 f_{j,0}=\frac{3t}{2}h+O(h^2),\qquad
 f_{j,1}=-\frac16+O(h).
\]
There is a unique formal solution
\[
 \rho(h)=\sum_{n\ge1}r_n(c)h^n,\qquad r_1(c)=9t,
\]
of \(\sum_{k\ge0}f_k(h,c)\rho(h)^k=0\). At order n, the unknown \(r_n\) occurs only with coefficient −1/6; all other terms depend on earlier coefficients. This is an explicit recursion using finitely many k≤n. It proves uniqueness without asserting convergence of the formal series.

To identify it with the actual root, fix M≥1 and let
\(T_M(h)=\sum_{n=1}^M r_n(c)h^n\). The local derivative tends to −1/6 and stays away from zero on a sufficiently small interval. Since \(F_j(0)=O(h)\), its small positive zero \(\rho_j=j/\mu_j\) is O(h).

Uniform \(C^M\) convergence gives an equicontinuous family of Mth derivatives and hence the uniform Taylor estimate
\[
 F_j(\rho)=\sum_{k=0}^M f_{j,k}\rho^k+o(\rho^M)
 \quad\text{as }j\to\infty,\ \rho\to0.
\]
The finitely many rational coefficient series, and the formal cancellation through order M, imply
\(F_j(T_M(h))=o(h^M)\). Both \(T_M\) and \(\rho_j\) lie in the derivative-controlled interval for all sufficiently large j. The mean value theorem gives
\[
 \rho_j=T_M(h)+o(h^M).
\]

Finally \(\mu_j=1/(h\rho_j)\). Since \(r_1=9t>0\), reciprocal-series division is valid and its coefficients are rational functions with no pole at the stated integer parameters. Choosing M=N+3 determines \(\mu_j\) through \(h^N\) with remainder o(\(h^N\)). Its first three terms are \(Q_c(j)\) by [1]. This proves the all-orders assertion in Theorem 1. \(\square\)

The argument treats c as fixed at every step. It supplies neither a uniform estimate as c grows nor an effective bound for the first degree at which a rounding formula holds.

\newpage

## 5. Computing the first omitted term

The new terms needed at total order four in h and \(\rho\) are listed below. Lower-order terms are those of [1, Section 4].

| k | Coefficient of \(h^{4-k}\) in \(f_{j,k}\) |
|--:|:--|
| 0 | \(3(11c^4-158c^3+846c^2-1971c+1647)/16\) |
| 1 | \(3(40c^3-429c^2+1457c-1533)/32\) |
| 2 | \((2753c^2-19785c+32481)/576\) |
| 3 | \((3224c-10507)/1152\) |
| 4 | \(79/576\) |

The five exact rational formulas are stored in `data/endpoint_formulas146.json`. After clearing \((y+1)(y+2)\), the degree bound is at most ten. An 11 by 11 integer grid determines the five polynomial identities. Their actual numerator degrees are 2,3,4,5,6. A separate original-definition interpolation checks five coefficients at each of 231 small-degree pairs, giving 1,155 comparisons.

As an additional check, [1] gives the rational limit through the parameter v:
\[
 \rho=\frac{12v+6v^2}{2+7v},\qquad
 F_*(\rho)=\frac{v(3v^3+6v^2+44v-8)}{(1-v)^2(2-v)^3}.
\]
Its expansion is
\[
 F_*(\rho)=-\frac\rho6-\frac{\rho^2}{36}
       +\frac{17\rho^3}{216}+\frac{79\rho^4}{576}+O(\rho^5),
\]
agreeing with the fourth endpoint limit.

Write the first four root coefficients as
\[
 \rho_j=\frac{A_c}{j}+\frac{B_c}{j^2}+\frac{C_c}{j^3}
                   +\frac{D_c}{j^4}+o(j^{-4}).
\]
Here
\[
\begin{aligned}
 A_c&=9(2c-5),\\
 B_c&=9(122c^2-680c+933)/4,\\
 C_c&=27(3568c^3-29107c^2+78924c-71112)/8,\\
 D_c&=\frac9{64}(4435696c^4-48281056c^3+196629012c^2\\
    &\hspace{26mm}-355113540c+239969439).
\end{aligned}
\]
Reciprocal division gives the next real-root coefficient
\[
 E_c=-\frac{B_c^3}{A_c^4}+\frac{2B_cC_c}{A_c^3}-\frac{D_c}{A_c^2}
       =-\frac{9P_6(c)}{32t^4}.
\]
This proves the explicit part of Theorem 1. All arithmetic in the identity checks is exact.

\newpage

## 6. Opposite sides of the quadratic

**Theorem 2 (eventual side).** For c=3, \(\mu_j>Q_3(j)\) for all sufficiently large admissible j. For each fixed integer c≥4, \(\mu_j<Q_c(j)\) for all sufficiently large admissible j. More precisely,
\[
 j(\mu_j-Q_c(j))\longrightarrow E_c,
 \qquad E_3=243/32>0,\quad E_c<0\ (c\ge4).
\]

**Proof.** The limit follows from Theorem 1. Direct evaluation gives \(P_6(3)=-27\). For u=c−4≥0,
\[
\begin{aligned}
 P_6(4+u)={}&56244u^6+469432u^5+1626378u^4\\
 &+2992548u^3+3082669u^2+1684524u+381186.
\end{aligned}
\]
Every coefficient is positive. Since the denominator of \(E_c\) is positive, the stated signs follow. Each limit is nonzero, so it determines the eventual sign of the error. \(\square\)

| c | Exact \(E_c\) |
|--:|:--|
| 3 | \(243/32\) |
| 4 | \(-21177/16\) |
| 5 | \(-92636829/20000\) |
| 6 | \(-380991519/38416\) |
| 7 | \(-44532005/2592\) |
| 8 | \(-6189262281/234256\) |

For any fixed c and any \(\epsilon>0\), eventually the real error lies between \((E_c-\epsilon)/j\) and \((E_c+\epsilon)/j\). This is an asymptotic enclosure with an unspecified onset.

### What the correction does and does not change

Define \(\widehat m_+=\lceil Q_c(j)+E_c/j\rceil\). For each fixed c it too is eventually equal to the true return. Indeed [1] shows that \(Q_c(j)\) stays at distance at least \(1/(144t^3)\) from every integer, while both the root error and \(E_c/j\) tend to zero. Eventually all three ceilings agree.

This does not give a new explicit onset for either rounded formula. A smaller asymptotic error need not improve every finite rounded prediction. The errors for every selected pair are reported in Section 7, including the cases where the corrected ceiling still fails.

\newpage

## 7. Finite corrected ceilings and exact real roots

We retain every one of the 531 pairs of [1] and regenerate their complete reduced-polynomial certificates. The c=3 sequence contains every n=9 through 512 and the seven additional n=513,514,515,516,1000,1024,2000. The remaining twenty pairs use c=4 through 8 and x=301,501,701,1001.

For all 531 pairs, the coefficients in the shifted block variable have two sign variations. Strict adjacent signs isolate two roots and exhaust the Descartes bound, including multiplicities. Thus the roots are simple, the certified integer changes are exact, and no integer block is tied. Every coefficient digest agrees with the v2.145 certificate.

| Set | Pairs | Quadratic ceiling mismatches | Corrected ceiling mismatches |
|:--|--:|--:|--:|
| c=3, n=9 through 512 | 504 | 10 | 2 |
| Seven larger c=3 cases | 7 | 0 | 0 |
| c=4 through 8 grid | 20 | 20 | 12 |

The two remaining c=3 errors are n=10 and n=41, each one block early. The twelve remaining errors in the other grid are actual minus predicted values from −14 through −1. No case is dropped or selected after its outcome. The complete lists are in `data/tail146.json`. A sufficient infinite onset of 42 remains unproved.

### Rational evaluation without floating-point root decisions

With \(C_\ell=[L^\ell](1+L)^{m+1}(1+3L)^{m+1-x}\), the reduced comparison of [2] is
\[
\begin{aligned}
 S(m)={}&x(x-1)[(m+1)C_{y+2}+3(m+x-1)C_{y+1}+9(x-2)C_y]\\
       &-4(m+1)(m+3-x)(m+2-x)C_y.
\end{aligned}
\]
It has the sign of D for real m>j. At m=M/B with B>0, put \(U_\ell=B^\ell\ell!C_\ell\). These are integers and satisfy
\[
 U_{\ell+1}=[4M+B(4-3x-4\ell)]U_\ell
       +\ell B[6M+B(9-3x-3\ell)]U_{\ell-1},
 \quad U_{-1}=0,\quad U_0=1.
\]
Substitution computes \((y+2)!B^{y+3}S(M/B)\) as an integer. We evaluate both rational approximations for every pair: all 511 c=3 roots are above Q, and all twenty c≥4 roots are below Q. These are finite exact observations, separate from Theorem 2.

\newpage

## 8. Certified scaled errors and original-definition checks

For c=3 we preselect n=9,10,41,42,45,100,512,1000,2000; for c=4 through 8 we use all twenty existing pairs. Starting from each certified unit interval, rational bisection encloses \(j(\mu_j-Q_c(j))\) to width at most \(2^{-20}\). Every endpoint sign is evaluated with integers. A rational root encountered exactly is retained as a singleton enclosure.

The following endpoints are rounded outward to six decimal places from the exact rational enclosures. They are not floating-point estimates used to decide signs.

| c | j | Enclosure of \(j(\mu_j-Q_c(j))\) |
|--:|--:|:--|
| 3 | 123 | [8.367619, 8.367621] |
| 3 | 126 | [8.347418, 8.347420] |
| 3 | 3,000 | [7.622720, 7.622722] |
| 3 | 6,000 | [7.608208, 7.608209] |
| 4 | 2,999 | [-1353.014003, -1353.014001] |
| 8 | 2,995 | [-29083.662018, -29083.662016] |

The limit for c=3 is 7.59375. The limit for c=4 is −1323.5625; for c=8 it is approximately −26420.933854. The exact fractions appear in Section 6. These selected intervals illustrate convergence without certifying a uniform error bound or an onset.

### A separate original-definition evaluator

`original146.py` uses the catalogue and the binomial convolution
\[
 R_m(a,b)=2^a\binom ma\sum_{\ell=0}^b
                \binom m\ell\binom{m-a}{b-\ell}3^{b-\ell}.
\]
At rational m=M/B it returns the integer \(j!B^jD(M/B)\), using falling products with step B. It imports neither the reduced recurrence nor the endpoint formulas. For every pair it checks the actual return's two integer boundaries and both rational approximations; it also checks the endpoints of all 29 real-root enclosures. Duplicate points are evaluated once. All 2,182 values agree in sign. The digest covers the complete scaled signed values.

A separate 462-point small-degree audit checks the exact scale relation, not only the sign. Let \(T=(y+2)!B^{y+3}S(M/B)\), \(V=j!B^jD(M/B)\), and \((z)_{r,B}=\prod_{h=0}^{r-1}(z-hB)\). The identity is
\[
 Vx!(y+2)!(M+B)=2^{x-2}j!(M+B)_{x-2,B}T.
\]
The points are the 231 pairs with 4≤j≤24 and 3≤x<j, each at m=j+1+2/3 and m=j+1+5/7. This verifies the rational scaling used by the new evaluator. These are author-side cross-checks sharing the catalogue and definitions, not independent external verification.

\newpage

## 9. Persistence of rank 96

For \(2m+1\) arms, use the signed span errors and ranking convention of [1]. Let K(r) be the least odd size from which the last r interior backward spans, in reverse order, strictly occupy the first r ranks at every odd size.

**Theorem 3.** K(96)=3,477, an increase of 36 from K(95)=3,441.

Direct summation and binomial moments agree on 24,311 signed fractions at seven odd sizes from 3,471 through 3,483. At 3,475 arms, span 3,376 ranks 97th and span 2 ranks 96th. At 3,477 arms, span 3,378 ranks 96th and span 2 ranks 97th.

Use the exact definitions in `RANK96.md`. Put s=d+3, p=2m−s, q=95, w=4m−s, and
\[
 B_s=(s)_3\binom{2m}s,\quad
 E_p=\frac{U_s}{4mw^4}-\frac{N_s}{B_s},\quad
 L_p=(2m+p)^4(2m)_{p+3},\quad P_p=4mL_pE_p.
\]
The adjacent cleared numerators and denominators have nonnegative coefficients in m−1738 and positive constants. Hence
\[
 E_0>E_1>\cdots>E_{95}\qquad(m\ge1738).
\]
The remaining fixed-s comparisons use the positive multiples
\[
 (2m-s)_q[P_qw^4B_s\ \pm\ L_q(U_sB_s-4mw^4N_s)].
\]
For the coefficient of \(\binom mj\), set a=2j−s, b=s−j and \(\nu=202\). On quadrants beginning at (0,600) and (1200,−202), multiply by
\[
 \frac{2^{2\nu}(b+\nu)!a!(j-1)_{\nu+3}}{2^a j!}.
\]
The total degree is at most \(3\nu+6=612\). Each triangular Newton table therefore has 188,191 entries; four tables have 752,764. The full regeneration gives 628,524 positive, 124,240 zero and no negative entries. The 4,788 signed small rows have no failed coefficient test; 1,640 are explicitly translated.

Outside both quadrants, s≤2397, covered by those small rows. At larger s choose horizontal orders (96,96) for plus and minus at even s, and (95,97) at odd s. Their vertical-order-zero coefficients are positive. The common parity ensures that the chosen order is at most p, with p>95 for minus, and that b≥600 and j≤m. Plus at p=q gives \(E_{95}>0\); both signs at p>q give \(E_{95}>|E_p|\). With the adjacent comparisons and the last failure at 3,475, this proves Theorem 3. The supplement supplies the degree bound and strict-positivity coverage.

\newpage

## 10. Shortest chains for every 227-arm pool

Number the leaves 0 through 226 around a directed rim, with both center arcs available at each leaf. A pool S is any subset of the 51,075 non-rim arcs between distinct leaves. A state is an inclusion-minimal strongly connected spanning subgraph. A move deletes at most two arcs and may add arcs simultaneously. Start with the rim and both center arcs at leaf b, and end at the bidirectional star.

**Theorem 4.** Every pool and every start have shortest length 114. With \(C=226!/2^{113}\), the number of shortest chains is
\[
 N_b(S)=3C+\sum_{(u,v)\in S}
          w((u-b)\bmod227,(v-b)\bmod227).
\]
Removing 227 rim arcs takes at least 114 moves; the empty pool attains this bound with 3C chains [4]. The 228-deletion allowance permits at most one use interval of an optional arc. Inclusion minimality depends on the present arcs, so singleton-pool contributions are disjoint and rotate to the chosen start as in [1].

There are 897 timing profiles, each with 6,441 pairs of steps 1≤i<j≤114. All 5,777,577 entries are checked against the five formulas in `TIMING227.md`. The singleton at (0,2) has weight \(C/\binom{226}{2}=C/25{,}425\). The rotation audit covers 11,594,025 start-arc pairs.

| Family | Arcs | Profiles | Positive bins | Zero bins |
|:--|--:|--:|--:|--:|
| Start-incident | 450 | 225 | 25,538 | 2,872,912 |
| Forward | 25,200 | 224 | 162,288,000 | 25,200 |
| Interior backward | 24,976 | 223 | 158,048,128 | 2,822,288 |
| One boundary contact | 448 | 224 | 999,824 | 1,885,744 |
| Both contacts | 1 | 1 | 113 | 6,328 |
| Total | 51,075 | 897 | 321,361,603 | 7,612,472 |

The formula stream and a separate decoder agree on 328,974,075 data rows and 132,515,080,511 bytes, including the header. Their full SHA-256 and all 26 contiguous part digests agree. Each part covers nine tail labels except the last (225 through 226); only the first includes the header. The expanded bytes are hashed in bounded buffers and are not stored as a large file.

\newpage

## 11. Verification and limits

Run `python -B -X utf8 verify146.py --quick` on a fresh extraction for the manifest, endpoint identities, small-degree audits, rank windows, parity edges, profiles, weights, rotations and saved-evidence checks. Full mode additionally regenerates all 531 reduced-polynomial certificates, the rational root enclosures and original-definition values, the four full rank grids and both complete streams.

The ten generation stages were executed individually. A staged archive is tested in quick mode; its exact inventory and log distinguish it from the final package, which adds packaging records. The full driver was not rerun end to end. The computation limit is 27,500,000,000 bytes. Node runs with a 4096 MiB old-space limit; the large streams use bounded buffers.

The local smooth-convergence lemma is inherited from [1]. The new all-orders passage, exact fourth root coefficient, reciprocal expansion and sign classification require mathematical review. The coefficient grids and finite root certificates do not replace that analysis. All computations here are author-side checks; external independent verification remains open.

No sufficient onset for the original or corrected ceiling formula is established. In particular, n=42 at c=3 remains a candidate, not a theorem. The expansion is asserted separately for each fixed c and to each finite order; convergence of its infinite series and estimates uniform in c are not claimed. The earlier fixed-interval onset question in [2] also remains open.

### References

1. Okino, K. (2026). Generative Structural Theory v2.145 — Eventually Exact Quadratic Return Blocks, Sharp Periods of the Rounding Corrections, and Shortest-Chain Counts for Every 225-Arm Pool. Zenodo. DOI 10.5281/zenodo.25003449

2. Okino, K. (2026). Generative Structural Theory v2.144 — A Critical Position Boundary for Double Order Reversals, Quadratic Return Times, and Shortest-Chain Counts for Every 223-Arm Pool. Zenodo. DOI 10.5281/zenodo.25003361

3. Okino, K. (2026). Generative Structural Theory v2.141 — Counting Shortest Restarts of Optimal Coverage Lotteries, 18j+7 Polynomials at Every Degree j ≥ 2, Identification by Three Leading Coefficients, and Shortest-Chain Counts for Every 217-Arm Pool. Zenodo. DOI 10.5281/zenodo.24975451

4. Okino, K. (2026). Generative Structural Theory v2.37 — Counting Shortest Chains on Odd Unit-Arm Stars, with Exact Weights for Seven and Nine Arms. Zenodo. DOI 10.5281/zenodo.24575476

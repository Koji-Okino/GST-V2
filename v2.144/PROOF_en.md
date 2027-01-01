# Generative Structural Theory v2.144

## A Critical Position Boundary for Double Order Reversals, Quadratic Return Times, and Shortest-Chain Counts for Every 223-Arm Pool

Koji Okino · SD Lab LLC  
ORCID 0009-0003-9273-9813 · December 10, 2026  
DOI 10.5281/zenodo.25003361 · Preprint · CC BY 4.0

### Abstract

Two normalized shortest restart counts can reverse order and return much later. For codes 10420 and 10120 at positions x and x−2, respectively, we identify the exact final-order boundary: the second count is eventually larger if and only if \(3x-j\ge3\). Along \(j=3x-c\), with fixed integer c, sufficiently large degrees have one reversal for \(c\le2\) and two for \(c\ge3\). The first occurs at \(\kappa j+o(j)\), where \(48\kappa^3-72\kappa^2+11\kappa-6=0\) and \(\kappa>1\). For \(c\ge3\) we give a second-order expansion for the return block; its leading term is \(j^2/[9(2c-5)]\). At c=3 this is \(j^2/9+j/4+o(j)\). Exact certificates through degree 1024 classify all 1,575 pairs in the fixed interval used in v2.143. Its first double reversal is at degree 273, while a single reversal remains at degree 1000. We also establish \(K(94)=3{,}403\) and count shortest chains for every pool on 223 arms.

## 1. A return after one million blocks

At degree 3000, take code 10420 at x=1001 and code 10120 at x−2=999. Denote their counts by A and B. An exact polynomial certificate gives the following signs.

| Integer blocks m | Sign of B minus A |
|:--|:--|
| 3001 through 4200 | positive |
| 4201 through 1,000,749 | negative |
| 1,000,750 onward | positive |

There are no tied integer blocks. The middle interval has 996,549 blocks. The first change occurs on the scale of the degree; the return occurs on its square. The comparison uses the same two codes as the degree-12 example in v2.143 [1], at different positions.

A block increment advances the corresponding families by 33 tickets. “Time” in this paper means this block parameter, not an elapsed computation time.

\newpage

## 2. The two counts and the main results

A ticket specifies an order of four price families. Optimal allocations remain optimal after each permitted one-ticket addition or removal. We count shortest signed order sequences from such an allocation to the empty allocation and divide by the minimum positive count at the same starting size [1–3]. The regional catalogue below its first-boundary cap has 18 codes at each interior position [2]. Its generating expression is
\[
 H=(1+L)(1+3L+2P),\qquad
 R_m(x,y)=[P^xL^y]H^m,\qquad x+y=j.
\]
A negative index gives zero. Comparisons use the same integer block \(m>j\). A code with triples \((i,k,a)\) represents
\[
 Q(x;m)=\sum aR_m(x-i-k,y+k).
\]
The two relevant lists in `data/catalog141.json` give
\[
\begin{aligned}
 A&=Q_{10420}(x;m)=[P^xL^y]H^{m+1}=R_{m+1}(x,y),\\
 B&=Q_{10120}(x-2;m)
   =[P^{x-2}L^{y+2}](1+L)(1+2P)H^m.
\end{aligned}
\]
Throughout, \(x\ge3\) and \(y\ge1\), so both positions are interior. Put \(D=B-A\). A reversal is a sign change of D on the integers m>j after zero values are deleted. Write \(m_-\) for the first positive-to-negative change and, when it exists, \(m_+\) for the subsequent negative-to-positive change.

**Theorem 1 (exact final order).** D has degree j and a nonzero leading coefficient. It is eventually positive if and only if
\[
 3x-j\ge3,\qquad\text{equivalently}\qquad x\ge\lceil j/3\rceil+1.
\]
It is eventually negative at all other admissible integer positions.

**Theorem 2 (critical position sequences).** Fix an integer c and let \(j=3x-c\) with x tending to infinity. For all sufficiently large x, there is exactly one reversal when \(c\le2\), and exactly two when \(c\ge3\). In both cases the first reversal satisfies
\[
 m_-/j\longrightarrow\kappa=1.400087287347\ldots,
 \quad 48\kappa^3-72\kappa^2+11\kappa-6=0,\quad\kappa>1.
\]
For \(c\ge3\), the return satisfies
\[
 m_+=\frac{j^2}{9(2c-5)}
 -\frac{122c^2-680c+933}{36(2c-5)^2}\,j+o(j).
\]
In particular, at c=3 it is \(j^2/9+j/4+o(j)\).

\newpage

## 3. Exact reduction and the position boundary

Extracting P first gives
\[
 R_m(x,y)=2^x\binom mx[L^y](1+L)^m(1+3L)^{m-x}.
\]
Its coefficient of \(m^j\) is \(2^x4^y/(x!y!)\). Only the degree-j term of each selected code contributes to the leading coefficient. Consequently
\[
 \lim_{m\to\infty}\frac{B}{A}
 =r=\frac{4x(x-1)}{(y+1)(y+2)}.
\]
Let \(\Delta=4x(x-1)-(y+1)(y+2)\). At y=2x−3 its value is 2x−2>0, and at y=2x−2 it is −2x<0. It strictly decreases as the nonnegative integer y increases. Thus it never vanishes, and its sign gives Theorem 1.

### A lower-degree polynomial with the same sign

For fixed j,x set
\[
 C_\ell(m)=[L^\ell](1+L)^{m+1}(1+3L)^{m+1-x},\qquad y=j-x.
\]
Extracting P in B and using Pascal's identity yields
\[
 D=\frac{2^{x-2}\binom{m+1}{x-2}}{(m+1)x(x-1)}\,S(m),
\]
where
\[
\begin{aligned}
 S(m)={}&x(x-1)\big[(m+1)C_{y+2}
       +3(m+x-1)C_{y+1}+9(x-2)C_y\big]\\
       &-4(m+1)(m+3-x)(m+2-x)C_y.
\end{aligned}
\]
The prefactor is positive on every admissible integer block. The identity also holds for real m>j, using the polynomial definition of the binomial coefficient.

Write \(P_\ell=\ell!C_\ell\), \(P_{-1}=0\), \(P_0=1\). Logarithmic differentiation of the generating expression gives
\[
 P_{\ell+1}=(4m+4-3x-4\ell)P_\ell
       +\ell(6m+9-3x-3\ell)P_{\ell-1}.
\]
It follows that \((y+2)!S\) is an integer polynomial of exact degree y+3. Its leading coefficient is
\[
 4^{y+1}\Delta.
\]
This reduction supplies the finite certificates in Section 7 without constructing the other catalogue polynomials.

\newpage

## 4. The limiting comparison at the critical position

Put \(\rho=j/m\) and normalize by \(R_m(x,y)>0\). Lemma 1 of [1] provides real extensions of
\[
 F_j(\rho)=D/R_m(x,y)
\]
that agree with every integer sample and converge with two derivatives on \([0,1]\), uniformly when x/j stays in a compact subinterval of (0,1). We use this analytic result as an inherited input; the finite computations here do not prove it.

Write \(F_\alpha\) for the limiting comparison at position ratio \(\alpha\). In [1, Section 3], the implicit mean equation has v-derivative \(1+3(1-\alpha\rho)/(1+2v)^2>0\), and the denominators defining t and z stay nonzero on a compact neighborhood of \(\{1/3\}\times[0,1]\). Thus \(F_\alpha\) and its first two \(\rho\)-derivatives are jointly continuous in \((\alpha,\rho)\), including \(\rho=0\). For \(\alpha_j=x/j\to1/3\), uniformity in Lemma 1 and continuity on this compact parameter set give
\[
 \|F_j-F_{1/3}\|_{C^2}
 \le \|F_j-F_{\alpha_j}\|_{C^2}
       +\|F_{\alpha_j}-F_{1/3}\|_{C^2}\longrightarrow0.
\]
This is the moving-position convergence used here and in Section 5.

For \(j=3x-c\) with fixed c, x/j tends to 1/3. At this limiting position, introduce v by
\[
 \rho=\frac{12v+6v^2}{2+7v},\qquad
 t=\frac{v}{1-v},\qquad z=\frac{2+v}{2-v}.
\]
The variable v increases with rho from zero to
\(v_0=(\sqrt{73}-5)/12\) at rho=1. The limiting comparison is
\[
\begin{aligned}
 F_*(\rho)
  &=(1+t)\big[(z^2-1)(1+2zt)-3t\big]\\
  &=\frac{v(3v^3+6v^2+44v-8)}{(1-v)^2(2-v)^3}.
\end{aligned}
\]
The cubic in the numerator has strictly positive derivative for v≥0. It has exactly one positive root \(v_*\), lying between 0 and 1/4<v_0. Thus F_* has exactly two zeros on the closed parameter interval: a simple zero at rho=0 and a simple zero at \(\rho_*\in(0,1)\). It is negative between them and positive above rho_*.

Set \(\kappa=1/\rho_*\). Substituting the rational relation between rho and v gives
\[
 48\kappa^3-72\kappa^2+11\kappa-6=0.
\]
The derivative of this polynomial is positive for kappa≥1, so its root there is unique. Exact rational signs place it between 1.400087287 and 1.400087288.

### Why one or two reversals persist

Outside disjoint small neighborhoods of the two limiting zeros, F_* is bounded away from zero. Uniform \(C^1\) convergence preserves its sign there and the strict derivative sign near each zero. The interior neighborhood contains exactly one zero of F_j for all large j. Integer samples on both sides exist because their spacing tends to zero; this gives \(m_-/j\to\kappa\).

Near zero the derivatives are uniformly negative. If \(c\le2\), Theorem 1 gives \(F_j(0)<0\), so there is no zero in this neighborhood. If \(c\ge3\), \(F_j(0)>0\), while a fixed small positive rho has negative value for all large j. There is exactly one further zero. Integer blocks tend to rho=0, so they detect its sign change. This proves the reversal counts in Theorem 2.

\newpage

## 5. A second-order return formula

The extensions in Section 4 agree with integer samples accumulating at rho=0. Their value and first derivative there are therefore fixed by the leading two coefficients of the exact count polynomials. With r from Section 3,
\[
 F_j(0)=r-1,\qquad
 F'_j(0)=r\left(\frac{x}{j}+\frac12-\frac{17}{8j}\right)-1.
\]
For completeness, the ratio of the second-leading coefficient of R_m(x,y) to its leading coefficient is
\[
 a_R=-\frac{j(j-1)}2+\frac{xy}{4}+\frac{3y(y-1)}{16}.
\]
For A this ratio is a_R+j. For B it is
\(a_R+x+j/2-17/8\). Dividing B−A by R_m and substituting m=j/rho gives the displayed derivative.

For fixed c and x=(j+c)/3, direct expansion gives
\[
\begin{aligned}
 F_j(0)&=\frac{3c-15/2}{j}
       +\frac{15c^2-87c+117}{4j^2}+O(j^{-3}),\\
 F'_j(0)&=-\frac16+\frac{17c/6-67/8}{j}+O(j^{-2}).
\end{aligned}
\]
The rational expression in Section 4 gives
\[
 v=\frac\rho6+\frac{\rho^2}{12}+O(\rho^3),\qquad
 F_*(\rho)=-\frac\rho6-\frac{\rho^2}{36}+O(\rho^3).
\]
In particular \(F_*''(0)=-1/18\).

Suppose c≥3, and denote the small positive zero of F_j by rho_j. Its derivative is bounded away from zero, so the mean value theorem first gives rho_j=O(1/j). Taylor's theorem and uniform \(C^2\) convergence then give
\[
 \rho_j=\frac{18c-45}{j}
       +\frac{549c^2/2-1530c+8397/4}{j^2}+o(j^{-2}).
\]
Taking j/rho_j and rounding to the first subsequent positive integer block changes the result by at most one. This proves the second-order formula in Theorem 2. Its remainder is o(j); we do not assert a bounded remainder.

At c=3, \(F_j(0)=3/(2j+3)\), and
\[
 \rho_j=\frac9j-\frac{81}{4j^2}+o(j^{-2}),\qquad
 m_+=\frac{j^2}{9}+\frac j4+o(j).
\]
Since \(m_-=O(j)\), the duration between the two reversals is asymptotic to j²/9. It is unbounded even after division by j.

\newpage

## 6. What happens in the earlier fixed interval?

The construction in [1] uses the integer positions
\[
 I_j=\{x:\ 334j/1000\le x\le337j/1000\}.
\]
This interval remains a fixed distance from the critical limiting position 1/3. The fixed-c sequences of Theorem 2 instead approach that position. They are distinct asymptotic regimes.

### Two sharp barriers for the final sign

The first pair in I_j with positive final sign is (j,x)=(273,92). Indeed positive final sign requires x≥j/3+1, and the upper endpoint then gives j≥3000/11. The pair at j=273 satisfies both the interval and the strict sign condition.

All positions in I_j have positive final sign for every j≥1001, and 1001 is the least such cutoff. To see this, write j=3n+r. The lower endpoint is
\[
 n+r/3+j/1500.
\]
For r=0 its ceiling exceeds n for every j>0. For r=1 it exceeds n+1 when j>1000; for r=2 it exceeds n+1 when j>500. These are exactly the required strict inequalities above ceil(j/3). At j=1000, the position x=334 lies in I_j and has negative final sign.

**Theorem 3 (finite construction census).** For 1≤j≤1024, the sets I_j select 1,575 pairs. Exactly 410 reverse once and 1,165 reverse twice. None has a tied integer block or more reversals. The first double reversal is at (273,92), with change blocks 383 and 8,349. The last single reversal in this finite range is at (1000,334). Every pair tested at degrees 1001 through 1024 reverses twice.

This is a census of the selected two-code construction, not of all catalogue pairs through degree 1024. Section 7 gives exact certificates for every selected pair.

### Scope of the onset question

The single reversal at degree 1000 proves that any cutoff after which every pair in I_j reverses twice must be at least 1001. We do not prove that 1001 is sufficient. Positive final sign alone does not establish a negative intermediate value, nor does it bound all intervening reversals. The eventual existence theorem of [1] still supplies an unspecified sufficient cutoff. The global question for positions approaching either endpoint also remains open.

\newpage

## 7. Exact certificates for every integer block

Substitute m=j+1+b into the recurrence of Section 3 and form the ordinary power coefficients of
\[
 T(b)=(y+2)!S(j+1+b).
\]
There are y+4 coefficients. Every step uses integer polynomial addition and multiplication by a linear polynomial. The calculation checks the exact degree and leading coefficient \(4^{y+1}\Delta\), and compares the constant coefficient with a separate numerical recurrence.

For every pair in Theorem 3, T(0)>0 and T(2j−1)<0. After zero coefficients are deleted, the coefficient list has one sign variation when Delta<0 and two when Delta>0. Descartes' rule bounds the number of positive real roots, counted with multiplicity, by this variation count.

Exact evaluations find adjacent integer blocks with opposite signs. Bisection is used only to locate the brackets; every bracket is then checked directly. For a positive leading coefficient, exponential search first finds a positive tail value. The resulting one or two disjoint open unit intervals contain as many sign-changing roots as Descartes permits. Hence every such root is simple, there are no other positive roots, and no integer block is a zero. This certifies the complete infinite sequence of integer signs, rather than a finite scan of blocks.

### Additional critical-position examples

The same certificate is supplied for c=1,2,3,4,5,8 and x=301,501,701,1001, giving 24 examples along the sequences in Theorem 2. Five also belong to the construction census. At c=3,x=1001, it certifies the degree-3000 interval in Section 1. These examples illustrate the asymptotic theorem; they do not determine its onset for every c.

### A separate evaluation of the original definition

`recheck144.py` imports neither the reduced-polynomial builder nor its recurrence. It evaluates the original catalogue sums using
\[
 R_m(a,b)=2^a\binom ma\sum_{\ell=0}^b
                \binom m\ell\binom{m-a}{b-\ell}3^{b-\ell}.
\]
Adjacent summands are updated by exact integer division. Every certified change is checked at both adjacent blocks, together with the first admissible block and m=3j. Duplicate pairs are checked once. There are 1,594 distinct pairs and 8,730 evaluations. All signs agree. The output includes a digest of the complete signed values.

`analytic144.py` checks exact algebraic identities, rational root brackets and the final-sign barriers. It does not replace the analytic convergence argument. The computation records and `REVIEW144.md` distinguish these tasks.

\newpage

## 8. Persistence of rank 94

For \(2m+1\) arms, order the interior backward spans \(d=1,\ldots,2m-3\) by decreasing absolute error as in [1]. Let K(r) be the least odd size from which the last r spans, in reverse order, strictly occupy the first r ranks at every odd size.

**Theorem 4.** \(K(94)=3{,}403\), an increase of 36 from \(K(93)=3{,}367\). Direct summation and binomial moments agree on 23,793 signed fractions over seven odd sizes from 3,397 through 3,409. At 3,401 arms, span 3,304 ranks 95th and span 2 ranks 94th. At 3,403 arms, span 3,306 ranks 94th and span 2 ranks 95th.

Set \(s=d+3,\ p=2m-s,\ q=93,\ w=4m-s\). The exact signed error and numerator definitions are in `RANK94.md`. With falling factorials, write
\[
 B_s=(s)_3\binom{2m}s,\quad
 E_p=\frac{U_s}{4mw^4}-\frac{N_s}{B_s},\quad
 L_p=(2m+p)^4(2m)_{p+3},\quad P_p=4mL_pE_p.
\]
For p=0 through 92, clear denominators in E_p−E_{p+1} and cancel common factors. The resulting numerators and denominators have nonnegative coefficients in m−1701 and positive constants. Thus
\[
 E_0>E_1>\cdots>E_{93}\qquad(m\ge1701).
\]
For p≥q, the remaining comparisons use the positive multiples
\[
 (2m-s)_q\left[P_qw^4B_s\ \pm\ L_q(U_sB_s-4mw^4N_s)\right].
\]
They have the signs of E_q±E_p on the stated domain. The all-larger-size calculation uses the same exact coefficient method as [1], instantiated at q=93.

\newpage

### All larger odd sizes

For the coefficient of \(\binom mj\), put a=2j−s and b=s−j. The shift bound is nu=198. On the quadrants beginning at (0,600) and (1200,−198), multiply the coefficient by
\[
 \frac{2^{2\nu}(b+\nu)!a!(j-1)_{\nu+3}}{2^a j!}.
\]
The resulting polynomial has total degree at most \(3\nu+6=600\). Each triangular Newton table therefore has 180,901 entries. Four tables contain 723,604 entries in total.

Across the four tables, 604,200 entries are positive, 119,404 are zero and none is negative. The 4,788 signed small rows have nonnegative coefficients about 1701 and positive constants; 1,606 rows are explicitly translated.

Outside the two quadrants s=a+2b≤2397. The finite small-row calculation covers that range. For larger s, take horizontal orders (94,94) for plus and minus at even s, and (93,95) at odd s. The corresponding vertical-order-zero coefficients in the first quadrant are positive. The common parity of p and s ensures that the chosen order is at most p; minus requires p>93. Also b≥600 and j≤m, so a positive term contributes.

Plus at p=q proves E_93>0. For p>q, both signs give E_93>|E_p|. Together with the adjacent comparisons and the failure at 3,401, this proves Theorem 4. The full program regenerates the four tables; the quick mode checks the required parity-edge coefficients.

## 9. Shortest chains for every 223-arm pool

Number the leaves 0 through 222 around a directed rim, with both center arcs available at each leaf. A pool S is any subset of the 49,283 non-rim arcs between distinct leaves. A state is an inclusion-minimal strongly connected spanning subgraph. A move deletes at most two arcs and may add arcs simultaneously. Start with the rim and both center arcs at leaf b, and end at the bidirectional star.

**Theorem 5.** Every pool and every start have shortest length 112. With \(C=222!/2^{111}\), the number of shortest chains is
\[
 N_b(S)=3C+\sum_{(u,v)\in S}
      w((u-b)\bmod223,(v-b)\bmod223).
\]
Removing 223 rim arcs needs at least 112 moves. The empty pool attains this bound with 3C chains [4]. At most 224 deletions are available, so at most one use interval of an optional arc can occur. Minimality depends on the arcs present. The contributions are therefore the disjoint singleton-pool contributions, rotated to the chosen start, as in [1].

\newpage

### Timing profiles and complete streams

The five exact formulas are specialized in `TIMING223.md`. The singleton at (0,2) satisfies
\[
 w(0,2)=2\cdot220!/2^{111}=C/\binom{222}{2}=C/24{,}531.
\]
There are 881 profiles, each containing the 6,216 pairs of steps 1≤i<j≤112. Their 5,476,296 entries are checked against the formulas. The rotation check covers 10,990,109 start-arc pairs.

| Family | Arcs | Profiles | Positive bins | Zero bins |
|:--|--:|--:|--:|--:|
| Start-incident | 442 | 221 | 24,642 | 2,722,830 |
| Forward | 24,310 | 220 | 151,086,650 | 24,310 |
| Interior backward | 24,090 | 219 | 147,069,450 | 2,673,990 |
| One boundary contact | 440 | 220 | 948,310 | 1,786,730 |
| Both contacts | 1 | 1 | 111 | 6,105 |
| Total | 49,283 | 881 | 299,129,163 | 7,213,965 |

Two methods generate the same logical stream of 306,343,128 data rows and a header, totaling 120,653,379,891 bytes. Its full SHA-256 and all 25 contiguous part digests agree. Parts cover nine consecutive tail labels, except the last part (216 through 222); only the first part includes the header. The stream is hashed in bounded buffers and is not stored as a large file.

### Verification and limits

Use a clean extraction and run `python -B -X utf8 verify144.py`. Quick mode checks the inventory, the algebraic certificates, seven rank windows, parity edges, profiles, weights, rotations and the saved evidence. Full mode also regenerates the selected-pair power certificates, all original-formula boundary evaluations, the four rank grids and both complete logical streams. Computation uses a limit of 27,500,000,000 bytes and bounded stream buffers.

The calculations are author-side checks. Independent external verification remains open. The analytic use of the inherited uniform \(C^2\) estimate, the critical-position expansion and the distinction between a final-sign cutoff and a double-reversal cutoff require mathematical review. No explicit onset for Theorem 2, or sufficient fixed-interval onset, is claimed.

### References

1. Okino, K. (2026). Generative Structural Theory v2.143 — Double Order Reversals in Shortest Restart Counts, an Eventual Two-Reversal Bound in the Interior, and Shortest-Chain Counts for Every 221-Arm Pool. Zenodo. DOI 10.5281/zenodo.25003345

2. Okino, K. (2026). Generative Structural Theory v2.141 — Counting Shortest Restarts of Optimal Coverage Lotteries, 18j+7 Polynomials at Every Degree j ≥ 2, Identification by Three Leading Coefficients, and Shortest-Chain Counts for Every 217-Arm Pool. Zenodo. DOI 10.5281/zenodo.24975451

3. Okino, K. (2026). Generative Structural Theory v2.139 — Counting Shortest Restarts of Optimal Coverage Lotteries, a Sharp Factor of 64 Every 33 Tickets, Ten Patterns of Spare Use, and Shortest-Chain Counts for Every 213-Arm Pool. Zenodo. DOI 10.5281/zenodo.24975370

4. Okino, K. (2026). Generative Structural Theory v2.37 — Counting Shortest Chains on Odd Unit-Arm Stars, with Exact Weights for Seven and Nine Arms. Zenodo. DOI 10.5281/zenodo.24575476

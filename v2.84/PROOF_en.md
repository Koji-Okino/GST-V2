# The Exact 1,221-Arm Threshold for the Thirty-Fourth-Largest Interior Backward-Chord Error and Shortest-Chain Counts for Every 103-Arm Pool

Koji Okino · SD Lab LLC · GST v2.84  
2026-12-01 · ORCID 0009-0003-9273-9813 · DOI 10.5281/zenodo.24699787

## 1. The change at rank 34

**Theorem 1.** For every odd unit-arm star with $k=2m+1\ge1221$ arms, the 34 largest absolute interior backward-chord errors occur in strict order at $D,D-1,\ldots,D-33$, where $D=2m-3$. At 1,219 arms span two still precedes the endpoint.

| Arms | Ranks 1–33 | Rank 34 | Rank 35 |
|---:|:---|---:|---:|
| 1,219 | 1,215 down to 1,183 | 2 | 1,182 |
| 1,221 | 1,217 down to 1,185 | 1,184 | 2 |

Label the leaves cyclically. Initially a directed leaf cycle and both spokes at a prescribed leaf are present. The target has both spokes at every leaf. Each state is spanning and inclusion-minimal strongly connected. A move deletes at most two arcs and may add allowed arcs. All spokes and cycle arcs are allowed. A fixed pool selects extra directed arcs between distinct leaves.

Rotate the start to zero. For an interior backward chord $u\to v$ with $2\le v<u\le k-2$, let $d=u-v$, $s=d+3$, $t=s/(2m)$ and $C=(2m)!/2^m$. Let $R$ be the number of shortest chains using this chord in its single-arc pool, divided by $C$. The first-order formula [3] and uniform correction [2] define

$$F=\frac23-\frac4{(d+2)(d+3)}+\frac{d+4}{4m(d+2)},\qquad Z=2m(F-R),$$

$$A=\frac{t^2}{(2-t)^2}-\frac1m\left[\frac{t(48-44t+6t^2-t^3)}{4(2-t)^4}+\frac12\mathbf1_{s=4}\right],\qquad E=A-Z.$$

Rank each distinct span once by $|E|$. The 34 leading entries agree with the final v2.83 table [1] at all 308 odd sizes from 1,221 to 1,835. The new calculation also resolves rank 35. Sections 2 and 3 establish persistence beyond the table.

![Figure 1. Left, the rank-34 endpoint minus the absolute error at span two. Right, the difference of the last two gaps. Each point is an odd arm count.](figures/crossover.png)

## 2. The endpoint and the cleared comparison

Let $K=E(m,D-33)$, $B=s(s-1)(s-2)\binom{2m}{s}$ and $N=BZ$. Write $(x)_r$ for a falling factorial. In the fixed-offset expansion [1, §2], set $s=2m-p\ge9$, $j=m-i$, $a=p-2i$, $q=s-2-j$ and $(w_0,w_1,w_2)=(a+5q,8q,4q-3)$. Complementing the binomial indices gives

$$N=\sum_{i=0}^{\lfloor p/2\rfloor}\binom mi2^a j(s-2)\sum_{e=0}^2 w_e\binom{j-4}{a-2+e}.$$

Binomials outside their support vanish. Substituting $p=33$ and $m\ge21$ in these 17 terms yields

$$K=\frac{P(m)}{4mL(m)},\qquad L=(2m+33)^4\prod_{i=1}^{17}(m-i)(2m-2i+1).$$

The reduced numerator has degree 37, leading coefficient 9,437,184 and constant term

$$P(0)=2671224794539233263535680459343360000000.$$

Hence $m^2K\to9/8$. **endpoint.py** derives the rational function and checks the coefficients of $P$ used in the certificate. At $m=610+y$, the numerator and denominator of $K+E(m,2)$ have 42 and 44 strictly positive coefficients. Those of $K-E(m,2)$ have 41 and 43.

For $4\le s\le2m-33$ put $w=4m-s$, $U=4mw^4 A$ and $X=(2m-s)_{33}$. The multiplier $4mLw^4BX$ is positive at $m\ge610$. Thus the signs of $K\pm E$ are those of

$$V_\pm=X\{Pw^4B\ \pm L(UB-4mw^4 N)\}.$$

For fixed $s$ expand $V_\pm=\sum_j c_j^\pm\binom mj$. Write $a=2j-s$, $h=s-j$, $q=h-2$. The coefficient of $B$ is $s(s-1)(s-2)2^a\binom jh$ on its support. For $s\ge9$, the coefficient of $N$ is $2^a j(s-2)\sum_e w_e\binom{j-4}{q-e}$. The small cases have the following nonzero entries.

| $s$ | $(j,N_j)$ |
|---:|:---|
| 4 | $(2,-12),(3,-48)$ |
| 5 | $(3,54)$ |
| 6 | $(3,12),(4,128)$ |
| 7 | $(4,320),(5,600)$ |
| 8 | $(4,120),(5,1800),(6,2304)$ |

Multiplication by $\alpha m+\beta$ replaces a coefficient $b_j$ by $(\alpha j+\beta)b_j+\alpha j b_{j-1}$. The resulting integer rows include the exceptional term of $A$ at $s=4$.

## 3. Strict dominance over every shorter span

The factors multiplying $B,N$ have total degree at most $n=38+5+33=76$ in $m,s$. The summands are the degree of $L$, the degree bound on $U,4mw^4$, and the degree of $X$. By induction in the row rule, a shift by $\ell$ contributes $(j)_\ell$ times a polynomial of degree at most $n-\ell$. Scale each coefficient by

$$M=\frac{2^{2n}(h+n)!\,a!\,(j-1)_{n+3}}{2^a j!}.$$

After absorbing $(j)_\ell$, the shifted $B$ and $N$ terms have the following respective factors, up to constant powers of two:

$$s(s-1)(s-2)(h+n)_{n-\ell}(a)_{2\ell}(j-1)_{n+3},$$

$$(s-2)w'_e(h+n)_{n+2-\ell+e}(a)_{2\ell+2-e}
\frac{(j-1)_{n+3}}{(j-\ell-1)(j-\ell-2)(j-\ell-3)}.$$

Here $w'_e$ uses $j-\ell$. The three denominator factors cancel for $0\le\ell\le n$. The falling factorials vanish outside the binomial support. On the quadrants below $Mc_j^\pm$ therefore agrees with a polynomial of total degree at most $3n+6=234$ in $a,h$.

**Large spans.** The support has $a\ge0,\ h\ge-76$. If $s\ge2238$ and $h\le559$, then $a=s-2h\ge1120$. Thus the northeast quadrants based at $(0,560)$ and $(1120,-76)$ cover the support, and $M>0$ on each. For each base and sign, mixed forward differences on a $235\times235$ grid give the product-binomial coefficients of the polynomial. Across the four grids 92,430 coefficients are positive and 128,470 are zero. The basis functions are nonnegative at all integer points in a quadrant.

At the first base, the coefficients of orders $(33,0)$ for plus and $(34,0)$ for minus are positive. For even $s$ choose $a=34$ for both signs. For odd $s$ take $a=33$ for plus and, strictly below the endpoint, $a=35$ for minus. Then $h=(s-a)/2\ge560$ and $j=(s+a)/2\le m$, giving a positive summand. At the odd endpoint plus gives $2K>0$.

**Small spans.** For $4\le s\le2237$ set $m_0=\max(610,\lceil(s+33)/2\rceil)$. At $m=m_0+y$ the coefficient of $\binom yi$ is $\sum_{j\ge i}c_j^\pm\binom{m_0}{j-i}$. The 4,468 rows have 5,340,968 positive coefficients and 9,462 zeros. Only the 526 minus rows at $s=2m_0-33$ have zero constant term. Their linear coefficients are positive and equal $V_-(m_0+1)-V_-(m_0)$ by direct evaluation. Thus $K>|E(m,d)|$ for every $d<D-33$. The preceding 33 spans have strict priority by [1]. The 1,219-arm row proves sharpness.

## 4. The 33 adjacent gaps and their forecast

Write $E_j=E(m,D-j)$, $g_i=E_{i-1}-E_i$ for $1\le i\le33$ and $\Delta g_i=g_{i+1}-g_i$.

**Theorem 2.** In the rank-34 regime the 33 gaps first increase strictly at 1,895 arms and continue to do so. Throughout this regime all 496 quantities $T_{r,i}=(-1)^{r-1}\Delta^r g_i$ are positive for $2\le r\le32$, $1\le i\le33-r$.

Exact evaluation gives $g_{33}<g_{32}$ at every integer $610\le m\le946$ (337 sizes). At $m=947+y$ the reduced difference $2E_{32}-E_{31}-E_{33}$ has 43 positive numerator coefficients and 47 positive denominator coefficients in ascending powers of $y$. Their leading coefficients are 260,046,848 and 67,108,864. Hence $g_{33}>g_{32}$ for $y\ge0$. The preceding 32 gaps already increase strictly from 1,835 arms by [1].

**Forecast comparison.** The recorded law $m=\lfloor(88g-63)/3\rfloor$ predicted 1,895 arms after matching all 20 listed sizes for $g=13,\ldots,32$. It now matches 21 of 21. The $293/10$ alternative predicted 1,893 (17/21 overall), and the $323/11$ alternative predicted 1,895 (18/21). The separate prediction of 43 and 47 coefficients also holds. All three rank laws predicted 1,221, so this rank does not distinguish their slopes. These are finite comparisons.

For the higher differences use the least common denominator of $E_0,\ldots,E_{33}$,

$$Q=4m\prod_{i=1}^{17}(m-i)(2m-2i+1)(2m+2i-1)^4\prod_{i=1}^{16}(m+i)^4.$$

It is positive for $m\ge610$, of degree 167 and leading coefficient $2^{87}$. For each $i<33$, **spacings.tsv** gives the first base in this regime with $g_{33}>g_i$. Each $Q(g_{33}-g_i)$ is negative at all earlier integers in the regime and has positive Newton coefficients at its base. For $i=1,\ldots,9$ the base is 610. For $i=30,31,32$ the corresponding sizes are 1,835, 1,865 and 1,895 arms.

The full set of crossing sizes is as follows.

| $i$ | 1–9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 |
|:---|---:|---:|---:|---:|---:|---:|---:|---:|
| Arms | 1,221 | 1,229 | 1,261 | 1,293 | 1,323 | 1,355 | 1,385 | 1,415 |
| $i$ | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 |
| Arms | 1,447 | 1,477 | 1,507 | 1,537 | 1,567 | 1,597 | 1,627 | 1,657 |
| $i$ | 25 | 26 | 27 | 28 | 29 | 30 | 31 | 32 |
| Arms | 1,687 | 1,717 | 1,747 | 1,777 | 1,807 | 1,835 | 1,865 | 1,895 |

The Newton coefficients of $Qg_{33}$ and the rightmost $QT_{r,33-r}$ at 610 are positive. The 64 polynomials have 10,001 positive coefficients altogether. The identity $T_{r,i}=T_{r,i+1}+T_{r+1,i}$ extends the right-edge signs to every index. The polynomial $QT_{32,1}$ has degree 132, giving

$$\Delta^{32}g_1\sim-\frac{86244584373530664054745740171328125}{4m^{35}}.$$

## 5. Counting shortest chains on 103 arms

**Theorem 3.** Every one of the $2^{10403}$ fixed pools $S$, with any specified starting leaf $b$, has distance 52. Put $C=102!/2^{51}$. In terms of the weights $w$ for start zero, the shortest-chain count is

$$N_b(S)=3C+\sum_{(u,v)\in S}w\big((u-b)\bmod103,(v-b)\bmod103\big).$$

All 103 cycle arcs must be removed. At most two deletions per move give the lower bound of 52 moves. The empty-pool construction [5] attains it at each start and remains available in every pool. A shortest chain has 104 deletion slots. Since any introduced optional arc must also be removed, a shortest chain can use at most one. The empty-pool class contributes $3C$ [5]. The remaining classes are disjoint and indexed by their unique optional arc, giving the sum after rotation.

The 10,403 arcs comprise 202 incident with the start, 5,050 forward, 4,950 interior backward, 200 backward with one boundary contact and one with two contacts. Each arc has $\binom{52}{2}=1326$ introduction–removal pairs. All 13,794,378 integer counts, including zeros, are in **timing.tsv**. Their per-arc sums give **weights.tsv**. The paired-slot formula [4] agrees on every backward profile. The extreme pools satisfy

$$N_b(\varnothing)=3C,\qquad \frac{N_b(S_{\rm full})}{C}=\frac{611931749128843525594971080518036254236339915071}{89782413202062242468628412456448418905269200}.$$

**Checks from graph states and first cuts.** Strong connectivity and arc minimality give a separate enumeration for the first bin of every arc, the full profiles of $0\to x$ and $(103-x)\to0$ for $2\le x\le12$, and three bins of eight other arcs. All $10403+22(1326-1)+8(3-1)=39569$ distinct bins agree, as do all 2,370 bins on 5, 7, 9 and 11 arms. First-cut weights reconstruct all 6,212 span errors on the four boundary stars with 1,219, 1,221, 1,893 and 1,895 arms.

## References

[1] Okino, K. (2026). Generative Structural Theory v2.83 — The Exact 1,185-Arm Threshold for the Thirty-Third-Largest Interior Backward-Chord Error and Shortest-Chain Counts for Every 101-Arm Pool. Zenodo. <https://doi.org/10.5281/zenodo.24699779>

[2] Okino, K. (2026). Generative Structural Theory v2.49 — A Sharp Uniform Correction for Interior Backward-Chord Errors and Shortest-Chain Counts for Every Thirty-Three-Arm Pool. Zenodo. <https://doi.org/10.5281/zenodo.24584642>

[3] Okino, K. (2026). Generative Structural Theory v2.46 — A Uniform Sign Theorem for the First-Order Error of Interior Backward Chords and Shortest-Chain Counts for Every Twenty-Seven-Arm Pool. Zenodo. <https://doi.org/10.5281/zenodo.24583212>

[4] Okino, K. (2026). Generative Structural Theory v2.40 — A Finite Sum for Backward-Chord Weights and Shortest-Chain Counts for Every Pool on Odd Unit-Arm Stars. Zenodo. <https://doi.org/10.5281/zenodo.24579558>

[5] Okino, K. (2026). Generative Structural Theory v2.37 — Counting Shortest Chains on Odd Unit-Arm Stars, with Exact Weights for Seven and Nine Arms. Zenodo. <https://doi.org/10.5281/zenodo.24575476>

© 2026 Koji Okino · CC BY 4.0.

# The Exact 1,149-Arm Threshold for the Thirty-Second-Largest Interior Backward-Chord Error and Shortest-Chain Counts for Every Ninety-Nine-Arm Pool

Koji Okino · SD Lab LLC · GST v2.82  
2026-12-01 · ORCID 0009-0003-9273-9813 · DOI 10.5281/zenodo.24699765

## 1. The change at rank 32

**Theorem 1.** Let an odd unit-arm star have $k=2m+1$ arms and put $D=2m-3$. For every $k\ge1149$, the 32 largest absolute interior backward-chord discrepancies occur at $D,D-1,\ldots,D-31$, in this strict order. The threshold is sharp.

| Arms | Spans at ranks 1–31 | Rank 32 | Rank 33 |
|---:|:---|---:|---:|
| 1,147 | 1,143 down to 1,113 | 2 | 1,112 |
| 1,149 | 1,145 down to 1,115 | 1,114 | 2 |

Label the leaves cyclically. Initially the graph consists of the directed leaf cycle and the two spokes at one prescribed leaf. The target consists of the two spokes at every leaf. Each state is spanning and inclusion-minimal strongly connected. One move may delete at most two arcs and add allowed arcs. The initial cycle arcs and all spokes are allowed. A fixed pool selects additional directed arcs between distinct leaves.

Rotate the prescribed leaf to zero. An interior backward chord $u\to v$ has $2\le v<u\le k-2$ and span $d=u-v$. Write $s=d+3$, $t=s/(2m)$ and $C=(2m)!/2^m$. Write $R$ for the number of shortest chains using the chord in its single-arc pool divided by $C$. The first-order formula [3] and uniform correction [2] give

$$F=\frac23-\frac4{(d+2)(d+3)}+\frac{d+4}{4m(d+2)},\qquad Z=2m(F-R),$$

$$A=\frac{t^2}{(2-t)^2}-\frac1m\left[\frac{t(48-44t+6t^2-t^3)}{4(2-t)^4}+\frac12\mathbf1_{s=4}\right],\qquad E=A-Z.$$

Each span occurs once in the ranking of $|E|$. Exact comparison of every admissible span gives the two boundary rows above. The v2.81 ranking table also agrees on the leading 32 spans at all 286 odd sizes from 1,149 through 1,719.

![Figure 1. Rank-32 endpoint versus span two (left) and the last two gaps (right). Each point represents an odd arm count.](figures/crossover.png)

## 2. Clearing the comparison

Put $K=E(m,D-31)$, $B=s(s-1)(s-2)\binom{2m}{s}$ and $N=BZ$. Write $(x)_r$ for the falling factorial. For $s=2m-p\ge9$, complementing the binomial indices in the expansion of $N$ [1, §2] gives, with $j=m-i$, $a=p-2i$, $q=s-2-j$ and $(w_0,w_1,w_2)=(a+5q,8q,4q-3)$,

$$N=\sum_{i=0}^{\lfloor p/2\rfloor}\binom mi2^a j(s-2)\sum_{e=0}^2w_e\binom{j-4}{a-2+e}.$$

An index outside the binomial support contributes zero. For $p=31$ and $m\ge21$ the 16 terms give

$$K=\frac{P(m)}{4mL(m)},\qquad L=(2m+31)^4\prod_{i=1}^{16}(m-i)(2m-2i+1).$$

The reduced numerator $P$ has degree 35 and leading coefficient $4\,718\,592$, with $\lim_{m\to\infty}m^2K=9/8$. The supplement gives every coefficient and verifies the identity symbolically. As a separate check at span two, substitute $m=574+y$ in $K+E(m,2)$ and $K-E(m,2)$. The reduced fractions respectively have 40 and 39 positive numerator coefficients, and 42 and 41 positive denominator coefficients.

For $4\le s\le2m-31$ let $w=4m-s$, $U=4mw^4A$, $X=(2m-s)_{31}$. At $m\ge574$, all factors of $4mLw^4BX$ are positive. The two comparisons reduce to the signs of

$$V_\pm=X\{Pw^4B\ \pm L(UB-4mw^4N)\}=4mLw^4BX(K\pm E).$$

For fixed $s$, write $V_\pm=\sum_j c_j^\pm\binom mj$. Set $a=2j-s$, $h=s-j$, $q=h-2$. The coefficient of $B$ is $s(s-1)(s-2)2^a\binom jh$ on its support. For $s\ge9$ that of $N$ is $2^a j(s-2)\sum_e w_e\binom{j-4}{q-e}$. For $s=4,\ldots,8$, the respective nonzero $(j,N_j)$ pairs are

| $s$ | Coefficients of $N$ |
|---:|:---|
| 4 | $(2,-12),(3,-48)$ |
| 5 | $(3,54)$ |
| 6 | $(3,12),(4,128)$ |
| 7 | $(4,320),(5,600)$ |
| 8 | $(4,120),(5,1800),(6,2304)$ |

Multiplication by $\alpha m+\beta$ replaces a row $b_j$ by $(\alpha j+\beta)b_j+\alpha j b_{j-1}$. This constructs $c_j^\pm$ directly, including the exceptional term of $A$ at $s=4$.

## 3. A strict bound for every shorter span

The polynomial multipliers of $B,N$ have total degree at most $n=36+5+31=72$ in $m,s$. Induction in the row rule of §2 shows that a shift by $\ell$ indices contributes $(j)_\ell$ times a polynomial of degree at most $n-\ell$. Scale the resulting coefficient by

$$M=\frac{2^{2n}(h+n)!\,a!\,(j-1)_{n+3}}{2^a j!}.$$

For shifted $B$ and $N$ terms, respectively, the remaining factors after absorbing $(j)_\ell$ are, up to constant powers of two,

$$s(s-1)(s-2)(h+n)_{n-\ell}(a)_{2\ell}(j-1)_{n+3},$$

$$(s-2)w'_e(h+n)_{n+2-\ell+e}(a)_{2\ell+2-e}
\frac{(j-1)_{n+3}}{(j-\ell-1)(j-\ell-2)(j-\ell-3)}.$$

Here $w'_e$ uses $j-\ell$. The three denominator factors cancel for $0\le\ell\le n$. A falling factorial vanishes when the original binomial falls outside its support. Consequently $Mc_j^\pm$ agrees on the quadrants below with a polynomial of total degree at most $3n+6=222$ in $a,h$.

**Large spans.** The support has $a\ge0$ and $h\ge-72$. If $s\ge1878$ and $h\le469$ then $a=s-2h\ge940$. Thus the northeast quadrants at $(0,470)$ and $(940,-72)$ cover the support. Both have $M>0$. On each quadrant and for each sign, mixed forward differences on a $223\times223$ grid determine the coefficients in the product-binomial basis. Across the four grids 83,250 coefficients are positive and 115,666 vanish. Every basis function is nonnegative at integer points in its quadrant.

At $(0,470)$ the coefficients of orders $(31,0)$ for plus and $(32,0)$ for minus are positive. For even $s$ take $a=32$ for both signs. For odd $s$ use $a=31$ for plus and, strictly below the endpoint, $a=33$ for minus. Then $h=(s-a)/2\ge470$ and $j=(s+a)/2\le m$. This supplies a positive summand in each required comparison. At the odd endpoint $s=2m-31$ the plus sign gives $2K>0$.

**Small spans.** For $4\le s\le1877$ set $m_0=\max(574,\lceil(s+31)/2\rceil)$. In $m=m_0+y$ the coefficient of $\binom yi$ is $\sum_{j\ge i}c_j^\pm\binom{m_0}{j-i}$. Among the 1,874 spans, 3,790,721 coefficients are positive and 7,877 vanish. A constant term vanishes only for minus at $s=2m_0-31$. Each of these 381 rows has positive linear coefficient, equal to $V_-(m_0+1)-V_-(m_0)$. Thus $K>|E(m,d)|$ for every $d<D-31$. The other 31 ranks and their strict order follow from [1]. The 1,147-arm row in §1 proves sharpness.

## 4. The 31 adjacent gaps

Put $E_j=E(m,D-j)$ and $g_i=E_{i-1}-E_i$ for $1\le i\le31$. Let $\Delta g_i=g_{i+1}-g_i$.

**Theorem 2.** Among odd $k\ge1149$, the first star with $g_1<\cdots<g_{31}$ has 1,777 arms, and the order persists. Throughout the 32-span regime, all 435 quantities $T_{r,i}=(-1)^{r-1}\Delta^r g_i$ are positive for $2\le r\le30$, $1\le i\le31-r$.

At all 314 integers $574\le m\le887$, $g_{31}<g_{30}$. In $g_{31}-g_{30}=2E_{30}-E_{29}-E_{31}$ set $m=888+y$. The reduced numerator and denominator have 41 and 45 positive coefficients, respectively, in ordinary powers of $y$. Their leading coefficients are $130\,023\,424$ and $33\,554\,432$. Thus the difference is positive for $y\ge0$. The first 30 gaps already increase strictly from 1,719 arms by [1].

For the higher differences take the least common denominator $Q$ over $\mathbb Z[m]$ of $E_0,\ldots,E_{31}$, choosing its sign positive on the range under consideration. Its degree is 157 and its leading coefficient is $2^{82}$. Explicitly,

$$Q=4m\prod_{i=1}^{16}(m-i)(2m-2i+1)(2m+2i-1)^4\prod_{i=1}^{15}(m+i)^4.$$

The first persistent sizes within $k\ge1149$ for $g_{31}>g_i$ are as follows.

| $i$ | 1–9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 |
|:---|---:|---:|---:|---:|---:|---:|---:|---:|
| Arms | 1,149 | 1,173 | 1,205 | 1,235 | 1,267 | 1,297 | 1,329 | 1,359 |
| $i$ | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 |
| Arms | 1,389 | 1,419 | 1,449 | 1,481 | 1,511 | 1,541 | 1,569 | 1,599 |
| $i$ | 25 | 26 | 27 | 28 | 29 | 30 | | |
| Arms | 1,629 | 1,659 | 1,689 | 1,719 | 1,747 | 1,777 | | |

All earlier evaluations of $Q(g_{31}-g_i)$ from $m=574$ are negative, and every Newton coefficient at the indicated base is positive. The coefficients of $Qg_{31}$ and each rightmost $QT_{r,31-r}$ are positive at base 574. The 60 polynomials have 8,806 positive coefficients in total. The identity $T_{r,i}=T_{r,i+1}+T_{r+1,i}$ now propagates strict positivity from the right boundary down through the orders. In particular the degree-124 numerator $QT_{30,1}$ gives

$$\Delta^{30} g_1\sim -\frac{60059596050498085947406516640625}{m^{33}}.$$

## 5. Counting shortest chains on 99 arms

**Theorem 3.** Every prescribed starting leaf $b$ and every one of the $2^{9603}$ fixed pools $S$ have shortest distance 50. Put $C=98!/2^{49}$. Using the arc weights $w(u,v)$ at start zero, the number of shortest chains is

$$N_b(S)=3C+\sum_{(u,v)\in S} w\big((u-b)\bmod99,(v-b)\bmod99\big).$$

All 99 cycle arcs must be removed. The limit of two deletions per move gives the lower bound 50, attained at every start by the empty-pool construction [5]. Any pool permits that construction. A shortest chain has 100 deletion slots. Every optional arc it introduces must be removed before the target. Thus the $3C$ empty-pool chains [5] and the disjoint single-arc classes exhaust the count. Cyclic rotation gives the displayed formula.

The 9,603 optional arcs comprise 194 start-incident arcs, 4,656 forward arcs, 4,560 interior backward arcs, 192 backward arcs touching one boundary, and one touching both. Each has $\binom{50}{2}=1225$ introduction–removal pairs. **timing.tsv** records all 11,763,675 integer counts, including zeros. Summation for each arc gives its entry in **weights.tsv**. For every backward arc the paired-slot formula [4] reproduces the entire timing profile. For example,

$$N_b(\varnothing)=3C,\qquad \frac{N_b(S_{\rm full})}{C}=\frac{317203724563757708253684985036277522872229}{50450386707069398385346987976701265200}.$$

**Graph-state check.** Enumeration using strong connectivity and arc minimality covers the first bin $(1,2)$ at every arc, every bin at $0\to x$ and $(99-x)\to0$ for $2\le x\le12$, and the first three bins at eight further arcs. All $9603+22(1225-1)+8(3-1)=36547$ distinct bins agree, as do all 2,370 bins at 5, 7, 9 and 11 arms. Direct first-cut weights reconstruct all 5,832 span discrepancies at the four boundary stars with 1,147, 1,149, 1,775 and 1,777 arms.

## References

[1] Okino, K. (2026). Generative Structural Theory v2.81 — The Exact 1,111-Arm Threshold for the Thirty-First-Largest Interior Backward-Chord Error and Shortest-Chain Counts for Every Ninety-Seven-Arm Pool. Zenodo. <https://doi.org/10.5281/zenodo.24650796>

[2] Okino, K. (2026). Generative Structural Theory v2.49 — A Sharp Uniform Correction for Interior Backward-Chord Errors and Shortest-Chain Counts for Every Thirty-Three-Arm Pool. Zenodo. <https://doi.org/10.5281/zenodo.24584642>

[3] Okino, K. (2026). Generative Structural Theory v2.46 — A Uniform Sign Theorem for the First-Order Error of Interior Backward Chords and Shortest-Chain Counts for Every Twenty-Seven-Arm Pool. Zenodo. <https://doi.org/10.5281/zenodo.24583212>

[4] Okino, K. (2026). Generative Structural Theory v2.40 — A Finite Sum for Backward-Chord Weights and Shortest-Chain Counts for Every Pool on Odd Unit-Arm Stars. Zenodo. <https://doi.org/10.5281/zenodo.24579558>

[5] Okino, K. (2026). Generative Structural Theory v2.37 — Counting Shortest Chains on Odd Unit-Arm Stars, with Exact Weights for Seven and Nine Arms. Zenodo. <https://doi.org/10.5281/zenodo.24575476>

© 2026 Koji Okino · CC BY 4.0.

# The Exact 1,111-Arm Threshold for the Thirty-First-Largest Interior Backward-Chord Error and Shortest-Chain Counts for Every Ninety-Seven-Arm Pool

Koji Okino · SD Lab LLC · GST v2.81  
2026-12-01 · ORCID 0009-0003-9273-9813 · DOI 10.5281/zenodo.24650796

## 1. The change at thirty-first place

**Theorem 1.** On an odd unit-arm star with $k=2m+1\ge1111$ arms, put $D=2m-3$. The 31 largest absolute discrepancies for interior backward chords occur at $D,D-1,\ldots,D-30$, in that order, with strict inequalities. The threshold is sharp.

| Arms | Spans at ranks 1–30 | Rank 31 | Rank 32 |
|---:|:---|---:|---:|
| 1,109 | 1,105 down to 1,076 | 2 | 1,075 |
| 1,111 | 1,107 down to 1,078 | 1,077 | 2 |

Label the leaves in cyclic order. Start with the directed leaf cycle and both spokes at a prescribed leaf. The target contains both spokes at every leaf. Every state spans the vertices and is inclusion-minimal strongly connected. A move deletes at most two arcs and may add allowed arcs. The spokes and initial cycle arcs are always allowed. A fixed pool selects the remaining directed arcs between distinct leaves.

Rotate the start to zero. An interior backward chord $u\to v$ satisfies $2\le v<u\le k-2$. Its span is $d=u-v$. Write $s=d+3$, $t=s/(2m)$ and $C=(2m)!/2^m$. Its weight divided by $C$ is $R$, where its weight counts shortest chains using the chord. With the first-order formula [3] and uniform correction [2], define

$$F=\frac23-\frac4{(d+2)(d+3)}+\frac{d+4}{4m(d+2)},\qquad Z=2m(F-R),$$

$$A=\frac{t^2}{(2-t)^2}-\frac1m\left(\frac{t(48-44t+6t^2-t^3)}{4(2-t)^4}+\tfrac12\mathbf1_{s=4}\right),\qquad E=A-Z.$$

Each span contributes once. Comparing $|E|$ as rational numbers at every admissible span gives the two boundary rows. The graph shows the change of sign in each of the two comparisons.

![Figure 1. Rank-31 endpoint versus span two (left) and the last two gaps (right). Each point represents an odd arm count.](figures/crossover.png)

## 2. The endpoint and the two polynomial inequalities

Put $K=E(m,D-30)$, $B=s(s-1)(s-2)\binom{2m}{s}$ and $N=BZ$. For a fixed offset $p$, set $s=2m-p$. In the following sum let $j=m-i$, $a=p-2i$, $q=s-2-j$ and $(w_0,w_1,w_2)=(a+5q,8q,4q-3)$. Complement the lower index in the binomial expansion of $N$ [1, §2] to obtain

$$N=\sum_{i=0}^{\lfloor p/2\rfloor}\binom mi2^aj(s-2)\sum_{e=0}^2w_e\binom{j-4}{p-2-2i+e}.$$

An out-of-range index contributes zero. At $p=30$ and $m\ge20$ the 16 terms give

$$K=\frac{P(m)}{4mL(m)},\qquad L=(m+15)^4\prod_{i=1}^{15}(m-i)\prod_{i=1}^{16}(2m-2i+1).$$

The reduced numerator $P$ has degree 34 and leading coefficient 294,912. Its constant term and the endpoint limit are

$$P(0)=-12703894252556071247783100000000000,\qquad \lim_{m\to\infty}m^2K=\frac98.$$

The 35 coefficients in **runner.py** are checked symbolically against the sum by **endpoint.py**.

Let $4\le s\le2m-30$, $w=4m-s$, $U=4mw^4A$ and $X=(2m-s)_{30}$, where $(x)_r$ denotes a falling factorial. The following common multiplier is positive for $m\ge555$:

$$V_\pm=X\{Pw^4B\ \pm L(UB-4mw^4N)\}=4mLw^4BX(K\pm E).$$

For fixed $s$, write $V_\pm=\sum_j c_j^\pm\binom mj$. Now let $a=2j-s$, $h=s-j$ and $q=h-2$. On its support, $B$ has coefficient $s(s-1)(s-2)2^a\binom jh$. For $s\ge9$, $N$ has coefficient $2^aj(s-2)\sum_{e=0}^2w_e\binom{j-4}{q-e}$, with the same functions $w_e$ of $a,q$. For $4\le s\le8$ its nonzero coefficients are:

| $s$ | Pairs $(j,\text{coefficient})$ |
|---:|:---|
| 4 | $(2,-12),(3,-48)$ |
| 5 | $(3,54)$ |
| 6 | $(3,12),(4,128)$ |
| 7 | $(4,320),(5,600)$ |
| 8 | $(4,120),(5,1800),(6,2304)$ |

Multiplying a row $b_j$ by $\alpha m+\beta$ gives the new row $(\alpha j+\beta)b_j+\alpha j b_{j-1}$. Iteration constructs both signs, with the $s=4$ term of $A$ included.

## 3. Strict comparison with every shorter span

The multipliers of $B,N$ have total degree at most $n=35+5+30=70$ in $m,s$. Induction in the multiplication rule shows that a shift by $\ell$ indices contributes $(j)_\ell$ times a polynomial of degree at most $n-\ell$. Set

$$M=\frac{2^{2n}(h+n)!\,a!\,(j-1)_{n+3}}{2^a j!}.$$

After scaling by $M$, the remaining factors from the shifted $B$ and $N$ coefficients, up to constant powers of two, are respectively

$$s(s-1)(s-2)(h+n)_{n-\ell}(a)_{2\ell}(j-1)_{n+3},$$

$$(s-2)w'_e(h+n)_{n+2-\ell+e}(a)_{2\ell+2-e}
\frac{(j-1)_{n+3}}{(j-\ell-1)(j-\ell-2)(j-\ell-3)},$$

with $w'_e$ evaluated at $j-\ell$. The three denominator factors cancel for $0\le\ell\le n$. Outside the binomial support the corresponding falling factorial vanishes. Thus on the following quadrants $Mc_j^\pm$ agrees with a polynomial of total degree at most $3n+6=216$ in $a,h$.

**Large spans.** The support satisfies $a\ge0$ and $h\ge-70$. If $s\ge1718$ and $h\le429$, then $a=s-2h\ge860$. The northeast quadrants based at $(0,430)$ and $(860,-70)$ therefore cover the support and have $M>0$. Mixed differences on a $217\times217$ grid at each corner and sign give every product-binomial coefficient. In the four grids 78,840 coefficients are positive and 109,516 are zero. The binomial factors take nonnegative values throughout the integer quadrants.

At $(0,430)$ the coefficients of orders $(30,0)$ for plus and $(31,0)$ for minus are positive. If $s$ is odd, take $a=31$ for both signs. If $s$ is even, take $a=30$ for plus and $a=32$ for minus strictly below the endpoint. In each case $h=(s-a)/2\ge430$ and $j=(s+a)/2\le m$, giving a positive summand. At the even endpoint $s=2m-30$, plus gives $2K>0$.

**Small spans.** For $4\le s\le1717$ put $m_0=\max(555,\lceil(s+30)/2\rceil)$. The coefficient at $\binom yi$ after setting $m=m_0+y$ is $\sum_{j\ge i}c_j^\pm\binom{m_0}{j-i}$. Across these 1,714 spans 3,186,007 coefficients are positive and 7,175 vanish. Only minus at $s=2m_0-30$ has zero constant term, and its linear coefficient is positive. This proves strictness away from equality. For all 319 such rows, verification/bounded.txt lists the exact linear coefficient at the translated base. Each equals the first difference of the cleared comparison.

Consequently $K>0$ and $|E(m,d)|<K$ for every $d<D-30$. The 30 longer spans already occupy the first 30 positions by [1]. At 1,109 arms span two still ranks thirty-first, proving sharpness. The leading 31 spans agree with the v2.80 table at all 275 odd sizes from 1,111 through 1,659.

## 4. The 30 adjacent gaps

Set $E_j=E(m,D-j)$, $g_i=E_{i-1}-E_i$ for $1\le i\le30$, and $\Delta g_i=g_{i+1}-g_i$. These endpoint errors are positive.

**Theorem 2.** Among odd $k\ge1111$, the first size with $g_1<\cdots<g_{30}$ is 1,719. The order persists. On the same domain all 406 quantities $T_{r,i}=(-1)^{r-1}\Delta^r g_i$ are positive for $2\le r\le29$, $1\le i\le30-r$.

For each of the 304 integers $555\le m\le858$, exact evaluation gives $g_{30}<g_{29}$. Set $m=859+y$ in $g_{30}-g_{29}=2E_{29}-E_{28}-E_{30}$. In the reduced fraction all 40 numerator and 44 denominator coefficients in ordinary powers of $y$ are positive. Their leading coefficients are 8,126,464 and 2,097,152. Thus $g_{30}>g_{29}$ for $y\ge0$. The preceding 29 gaps increase strictly from 1,659 arms [1].

The positive common least denominator of $E_0,\ldots,E_{30}$ over $\mathbb Z[m]$ has degree 152 and leading coefficient $2^{78}$. Its factorization is

$$Q=4m\prod_{i=1}^{15}(m-i)(m+i)^4(2m+2i-1)^4\prod_{i=1}^{16}(2m-2i+1).$$

Within the domain $k\ge1111$, the first persistent size for $g_{30}>g_i$ is given below.

| $i$ | 1–8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
|:---|---:|---:|---:|---:|---:|---:|---:|---:|
| Arms | 1,111 | 1,113 | 1,145 | 1,177 | 1,207 | 1,239 | 1,269 | 1,299 |
| $i$ | 16 | 17 | 18 | 19 | 20 | 21 | 22 | 23 |
| Arms | 1,331 | 1,361 | 1,391 | 1,421 | 1,451 | 1,481 | 1,511 | 1,541 |
| $i$ | 24 | 25 | 26 | 27 | 28 | 29 |  |  |
| Arms | 1,571 | 1,601 | 1,631 | 1,659 | 1,689 | 1,719 |  |  |

At each listed base $m=(k-1)/2$, every Newton coefficient of $Q(g_{30}-g_i)$ is positive. Evaluations at every earlier integer back to 555 are negative. The base for $Qg_{30}$ and each rightmost $QT_{r,30-r}$ is 555. All 8,237 coefficients of these 58 polynomials are positive. Starting from the rightmost values, $T_{r,i}=T_{r,i+1}+T_{r+1,i}$ propagates positivity down the orders and across each row. The degree-120 numerator $QT_{29,1}$ yields

$$\Delta^{29}g_1\sim\frac{211092577738134753130902854296875}{64m^{32}}.$$

## 5. Counting shortest chains on 97 arms

**Theorem 3.** For every prescribed starting leaf and each of the $2^{9215}$ fixed pools on 97 arms the shortest distance is 49. Put $C=96!/2^{48}$. For a starting leaf $b$ and a fixed pool $S$, the number of shortest chains is

$$N_b(S)=3C+\sum_{(u,v)\in S} w\big((u-b)\bmod97,(v-b)\bmod97\big).$$

Every chain removes all 97 initial cycle arcs. At two deletions per move this requires at least 49 moves. The empty-pool construction attains 49 at every start [5] and is allowed in every larger pool. A shortest chain has only 98 deletion slots. Each optional arc used must be removed by the end. Hence each chain uses at most one such arc, and the $3C$ zero-arc chains [5] and the single-arc classes exhaust the count. Rotation gives the stated formula from the weights at start zero.

The 9,215 optional arcs comprise 190 start-incident arcs, 4,465 forward arcs, 4,371 interior backward arcs, 188 backward arcs touching one boundary, and one touching both. Each arc has $\binom{49}{2}=1176$ introduction–removal pairs. **timing.tsv** gives all 10,836,840 counts, including zeros. For each arc their sum equals its entry in **weights.tsv**. All backward timing profiles agree with the paired-slot formula [4]. In particular,

$$N_b(\varnothing)=3C,\qquad \frac{N_b(S_{\rm full})}{C}=\frac{3251322392156373513467157131943387358954709}{539075066209117091478354192798806470800}.$$

**Graph-state check.** A separate enumeration tests strong connectivity and arc minimality. It covers $(1,2)$ at every arc, every bin at $0\to x$ and $(97-x)\to0$ for $2\le x\le12$, and the first three bins at eight other arcs. All $9215+22(1176-1)+8(3-1)=35081$ distinct bins agree, as do all 2,370 bins on 5, 7, 9 and 11 arms. A first-cut reconstruction independently recovers the 5,640 span discrepancies at 1,109, 1,111, 1,717 and 1,719 arms. The supplement supplies six pool totals and the SHA-256 comparisons of all eleven regenerated tables.

## References

[1] Okino, K. (2026). Generative Structural Theory v2.80 — The Exact 1,075-Arm Threshold for the Thirtieth-Largest Interior Backward-Chord Error and Shortest-Chain Counts for Every Ninety-Five-Arm Pool. Zenodo. <https://doi.org/10.5281/zenodo.24650777>

[2] Okino, K. (2026). Generative Structural Theory v2.49 — A Sharp Uniform Correction for Interior Backward-Chord Errors and Shortest-Chain Counts for Every Thirty-Three-Arm Pool. Zenodo. <https://doi.org/10.5281/zenodo.24584642>

[3] Okino, K. (2026). Generative Structural Theory v2.46 — A Uniform Sign Theorem for the First-Order Error of Interior Backward Chords and Shortest-Chain Counts for Every Twenty-Seven-Arm Pool. Zenodo. <https://doi.org/10.5281/zenodo.24583212>

[4] Okino, K. (2026). Generative Structural Theory v2.40 — A Finite Sum for Backward-Chord Weights and Shortest-Chain Counts for Every Pool on Odd Unit-Arm Stars. Zenodo. <https://doi.org/10.5281/zenodo.24579558>

[5] Okino, K. (2026). Generative Structural Theory v2.37 — Counting Shortest Chains on Odd Unit-Arm Stars, with Exact Weights for Seven and Nine Arms. Zenodo. <https://doi.org/10.5281/zenodo.24575476>

© 2026 Koji Okino · CC BY 4.0.

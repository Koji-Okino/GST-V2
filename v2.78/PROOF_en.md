# The Exact 1,003-Arm Threshold for the Twenty-Eighth-Largest Interior Backward-Chord Error and Shortest-Chain Counts for Every Ninety-One-Arm Pool

Koji Okino · SD Lab LLC · Generative Structural Theory v2.78  
2026-12-01 · ORCID 0009-0003-9273-9813 · DOI 10.5281/zenodo.24629463

## 1. The change at twenty-eighth place

**Theorem 1.** For every odd $k=2m+1\ge1003$, the 28 largest absolute errors of distinct interior spans occur uniquely at $D,D-1,\ldots,D-27$, in this order, where $D=2m-3$. The threshold is sharp.

| Arms | Spans at ranks 1–27 | Rank 28 | Rank 29 |
|---:|:---|---:|---:|
| 1,001 | 997 down to 971 | 2 | 970 |
| 1,003 | 999 down to 973 | 972 | 2 |

The star has unit arms and cyclically labelled leaves. The initial state consists of the directed leaf cycle and both spokes at a prescribed starting leaf. The target consists of both spokes at every leaf. A move deletes at most two arcs and adds allowed arcs. Every intermediate state is spanning and inclusion-minimal strongly connected. All spokes and original cycle arcs are allowed. A fixed pool selects the additional allowed arcs between distinct leaves.

Rotate the starting leaf to zero. For an interior backward chord $u\to v$ with $2\le v<u\le k-2$, put $d=u-v$, $s=d+3$ and $t=s/(2m)$. Let $R$ be the number of shortest chains using that chord divided by $C=(2m)!/2^m$. The first-order approximation $F$ [3], exact scaled error $Z$, corrected approximation $A$ [2] and signed discrepancy $E$ are

$$F=\frac23-\frac4{(d+2)(d+3)}+\frac{d+4}{4m(d+2)},\qquad Z=2m(F-R),$$

$$A=\frac{t^2}{(2-t)^2}-\frac1m\left(\frac{t(48-44t+6t^2-t^3)}{4(2-t)^4}+\tfrac12\mathbf1_{s=4}\right),\qquad E=A-Z.$$

The table compares all admissible spans by $|E|$. The endpoint named in each row changes with $D$. At 1,001 arms the candidate $D-27$ has width 970. At 1,003 arms it has width 972.

![Figure 1. The signed margin over span two (left) and the difference of the final gaps (right). Each point represents one odd arm count.](figures/crossover.png)

## 2. The endpoint and the two signed comparisons

Write $K=E(m,D-27)$, $B=s(s-1)(s-2)\binom{2m}{s}$ and $N=BZ$. For a fixed offset $p$, set $s=2m-p$. In the following sum, put $j=m-i$, $a=p-2i$, $q=s-2-j$ and $(w_0,w_1,w_2)=(a+5q,8q,4q-3)$. Complementing the lower binomial index in [1, §2] gives

$$N=\sum_{i=0}^{\lfloor p/2\rfloor}\binom mi 2^a j(s-2)\sum_{e=0}^2w_e\binom{j-4}{p-2-2i+e}.$$

An out-of-range binomial index contributes zero. At $p=27$, the 14 terms give, for $m\ge18$,

$$K=\frac{P(m)}{4mL(m)},\qquad L(m)=(2m+27)^4\prod_{i=1}^{14}(m-i)(2m-2i+1).$$

The polynomial $P$ has degree 31 and leading coefficient 1,179,648. Its constant term and the endpoint limit are

$$P(0)=9889536544726185653001696000000,\qquad \lim_{m\to\infty}m^2K=\frac98.$$

The supplement derives $P$ from the sum and checks all 32 coefficients against the comparison code.

For $4\le s\le 2m-27$, put $w=4m-s$, $U=4mw^4 A$ and $X=(2m-s)_{27}$, using falling factorials. Both signs have the same positive multiplier on $m\ge501$:

$$V_\pm=X\{Pw^4B\ \pm L(UB-4mw^4N)\}=4mLw^4BX(K\pm E).$$

Write $V_\pm=\sum_j c_j^\pm\binom mj$ at fixed $s$. Set $a=2j-s$, $h=s-j$ and $q=h-2$. On its support the $j$th coefficient of $B$ is $s(s-1)(s-2)2^a\binom jh$. For $s\ge9$, that of $N$ is $2^a j(s-2)\sum_{e=0}^2 w_e\binom{j-4}{q-e}$. The exceptional coefficients of $N$ are listed by $(j,\text{coefficient})$.

| $s$ | Nonzero pairs |
|---:|:---|
| 4 | $(2,-12),\ (3,-48)$ |
| 5 | $(3,54)$ |
| 6 | $(3,12),\ (4,128)$ |
| 7 | $(4,320),\ (5,600)$ |
| 8 | $(4,120),\ (5,1800),\ (6,2304)$ |

Multiplication by $\alpha m+\beta$ sends a row $b_j$ to $(\alpha j+\beta)b_j+\alpha j b_{j-1}$. This recurrence constructs both integer rows from $B$ and $N$ and includes the correction at $s=4$.

## 3. Positivity for all larger odd stars

The multipliers of $B,N$ in $V_\pm$ have total degree at most $n=32+5+27=64$ in $m,s$. A shift by $\ell$ in the recurrence contributes $(j)_\ell$ times a polynomial of degree at most $n-\ell$, by induction on the linear factors. Set

$$M=\frac{2^{2n}(h+n)!\,a!\,(j-1)_{n+3}}{2^a j!}.$$

After multiplication by $M$, the shifted $B$ and $N$ terms have the following factors in addition to the shift polynomial and powers of two. In the second line $w'_e$ is evaluated at $j-\ell$.

$$s(s-1)(s-2)(h+n)_{n-\ell}(a)_{2\ell}(j-1)_{n+3},$$

$$(s-2)w'_e(h+n)_{n+2-\ell+e}(a)_{2\ell+2-e}\frac{(j-1)_{n+3}}{(j-\ell-1)(j-\ell-2)(j-\ell-3)}.$$

The three denominator factors cancel since $0\le\ell\le n$. Falling factorials give zero outside the binomial support. Thus on the quadrants below $Mc_j^\pm$ agrees with a polynomial of total degree at most $3n+6=198$ in $a,h$.

**Large spans.** On the support $a\ge0$ and $h\ge-64$. If $s\ge1598$ and $h\le399$, then $a=s-2h\ge800$. The northeast quadrants with corners $(0,400)$ and $(800,-64)$ cover the support, and $M>0$ there. On each quadrant and for each sign, mixed forward differences on a $199\times199$ grid give every coefficient in the product-binomial basis. Of the 158,404 coefficients, 66,330 are positive and 92,074 vanish. This proves nonnegativity throughout both integer quadrants.

At $(0,400)$ the coefficients of orders $(27,0)$ for plus and $(28,0)$ for minus are positive. At even $s$ take $a=28$ for both signs. At odd $s$ take $a=27$ for plus, and $a=29$ for minus below the endpoint. Then $h=(s-a)/2\ge400$ and $j=(s+a)/2\le m$. The corresponding positive term has $\binom mj>0$. At the odd endpoint the plus witness gives $2K>0$.

**Small spans.** For $4\le s\le1597$ put $m_0=\max(501,\lceil(s+27)/2\rceil)$. At $m=m_0+y$, the coefficient of $\binom yi$ is $\sum_{j\ge i}c_j^\pm\binom{m_0}{j-i}$. Over the 1,594 spans, 2,752,526 coefficients are positive and 6,688 vanish. Only the minus sign at $s=2m_0-27$ has zero constant term, and there the linear coefficient is positive.

Therefore $K>0$ and every shorter span satisfies $|E|<K$. The 27 longer spans already occupy the first 27 places by [1]. The two exact boundary rankings in Section 1 establish minimality. The top 28 agree with the v2.77 table at all 241 common odd sizes from 1,003 through 1,483.

## 4. When the 27 adjacent gaps become increasing

Let $E_j=E(m,D-j)$, $g_i=E_{i-1}-E_i$ for $1\le i\le27$, and $\Delta g_i=g_{i+1}-g_i$. The ranked endpoint errors are positive.

**Theorem 2.** Among odd $k\ge1003$, the 27 gaps first satisfy $g_1<\cdots<g_{27}$ at $k=1543$ and retain that order thereafter. At every such $k\ge1003$, all 325 quantities $T_{r,i}=(-1)^{r-1}\Delta^r g_i$ are positive for $2\le r\le26$ and $1\le i\le27-r$.

For every integer $501\le m\le770$, direct rational comparison gives $g_{27}<g_{26}$. At $m=771+y$, the reduced fraction for $g_{27}-g_{26}=2E_{26}-E_{25}-E_{27}$ has 37 positive numerator coefficients and 41 positive denominator coefficients in ordinary powers of $y$. The leading coefficients are 32,505,856 and 8,388,608. This proves $g_{27}>g_{26}$ for all $y\ge0$. The preceding 26 gaps already increase from 1,483 arms [1].

Let $Q$ be the least common denominator over $\mathbb Z[m]$ of $E_0,\ldots,E_{27}$. It has degree 137, leading coefficient $2^{72}$, and is positive on the domain, since

$$Q=4m\prod_{i=1}^{14}(m-i)(2m-2i+1)(2m+2i-1)^4\prod_{i=1}^{13}(m+i)^4.$$

For each $i$ the table gives the first odd size from which $g_{27}>g_i$ persists within $k\ge1003$.

| $i$ | 1–8 | 9 | 10 | 11 | 12 | 13 | 14 |
|:---|---:|---:|---:|---:|---:|---:|---:|
| Arms | 1,003 | 1,029 | 1,061 | 1,091 | 1,123 | 1,153 | 1,183 |
| $i$ | 15 | 16 | 17 | 18 | 19 | 20 | 21 |
| Arms | 1,215 | 1,245 | 1,275 | 1,305 | 1,335 | 1,365 | 1,395 |
| $i$ | 22 | 23 | 24 | 25 | 26 | | |
| Arms | 1,425 | 1,453 | 1,483 | 1,513 | 1,543 | | |

All Newton coefficients of $Q(g_{27}-g_i)$ are positive at the listed bases $m=(k-1)/2$. All earlier integer evaluations down to 501 are negative. At base 501, all coefficients of $Qg_{27}$ and of each rightmost $QT_{r,27-r}$ are also positive. The 52 polynomials give 6,644 positive Newton coefficients. Descending in $r$ and then in $i$, use $T_{r,i}=T_{r,i+1}+T_{r+1,i}$ to propagate strict positivity. The degree-108 numerator $QT_{26,1}$ gives the signed asymptotic

$$\Delta^{26} g_1\sim-\frac{1291801663193188543130109375}{2m^{29}}.$$

## 5. Counting shortest chains on 91 arms

**Theorem 3.** On 91 arms every prescribed starting leaf $b$ and every fixed pool $S$ have shortest distance 46. With $C=90!/2^{45}$, the number of shortest chains is

$$N_b(S)=3C+\sum_{(u,v)\in S} w\big((u-b)\bmod91,(v-b)\bmod91\big),$$

where **weights.tsv** gives $w$ for start zero. All 91 original cycle arcs must be deleted. The bound of two deletions per move forces at least 46 moves, and the empty-pool construction [5] attains it from each start. A shortest chain has only 92 deletion slots. Every optional arc that appears requires a deletion before the target. Hence there are the $3C$ empty-pool chains [5] and disjoint classes indexed by one optional arc. Rotating the labels proves the formula for all $2^{8099}$ pools.

At start zero the 8,099 optional arcs comprise 178 incident to the start, 3,916 forward, 3,828 interior backward, 176 backward with one boundary contact, and one backward with both. Each arc has $\binom{46}{2}=1035$ introduction–removal pairs. **timing.tsv** records all 8,382,465 labelled counts, including zeros. Summing each arc's bins recovers its weight. Every backward-arc bin agrees with the paired-slot enumeration [4]. The full-pool and empty-pool counts are related by

$$\frac{N_b(S_{\rm full})}{C}=\frac{470494622360064096997174537847154229653137}{88858527397107212881047394417385682000},\qquad N_b(\varnothing)=3C.$$

**Graph-state check.** A separate reachability and arc-minimality computation checks the $(1,2)$ bin for every arc, all bins of $0\to x$ and $(91-x)\to0$ for $2\le x\le12$, and the first three bins for eight other arcs. This gives $8099+22(1035-1)+8(3-1)=30863$ distinct bins. All agree, as do all 2,370 bins on 5, 7, 9 and 11 arms. First-cut chord weights recover the discrepancies at all 5,072 size/span pairs on the four boundary stars. The supplement includes the six pool totals, the eleven exact tables and their regeneration checks.

## References

[1] Okino, K. (2026). Generative Structural Theory v2.77 — The Exact 967-Arm Threshold for the Twenty-Seventh-Largest Interior Backward-Chord Error and Shortest-Chain Counts for Every Eighty-Nine-Arm Pool. Zenodo. <https://doi.org/10.5281/zenodo.24629458>

[2] Okino, K. (2026). Generative Structural Theory v2.49 — A Sharp Uniform Correction for Interior Backward-Chord Errors and Shortest-Chain Counts for Every Thirty-Three-Arm Pool. Zenodo. <https://doi.org/10.5281/zenodo.24584642>

[3] Okino, K. (2026). Generative Structural Theory v2.46 — A Uniform Sign Theorem for the First-Order Error of Interior Backward Chords and Shortest-Chain Counts for Every Twenty-Seven-Arm Pool. Zenodo. <https://doi.org/10.5281/zenodo.24583212>

[4] Okino, K. (2026). Generative Structural Theory v2.40 — A Finite Sum for Backward-Chord Weights and Shortest-Chain Counts for Every Pool on Odd Unit-Arm Stars. Zenodo. <https://doi.org/10.5281/zenodo.24579558>

[5] Okino, K. (2026). Generative Structural Theory v2.37 — Counting Shortest Chains on Odd Unit-Arm Stars, with Exact Weights for Seven and Nine Arms. Zenodo. <https://doi.org/10.5281/zenodo.24575476>

© 2026 Koji Okino · CC BY 4.0.

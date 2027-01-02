# The Exact 1,075-Arm Threshold for the Thirtieth-Largest Interior Backward-Chord Error and Shortest-Chain Counts for Every Ninety-Five-Arm Pool

Koji Okino · SD Lab LLC · Generative Structural Theory v2.80  
2026-12-01 · ORCID 0009-0003-9273-9813 · DOI 10.5281/zenodo.24650777

## 1. The change at thirtieth place

**Theorem 1.** On an odd unit-arm star with $k=2m+1\ge1075$ arms, put $D=2m-3$. The 30 largest absolute discrepancies for interior backward chords occur at $D,D-1,\ldots,D-29$, in that order, with strict inequalities. The threshold is sharp.

| Arms | Spans at ranks 1–29 | Rank 30 | Rank 31 |
|---:|:---|---:|---:|
| 1,073 | 1,069 down to 1,041 | 2 | 1,040 |
| 1,075 | 1,071 down to 1,043 | 1,042 | 2 |

Label the leaves in cyclic order. Start with the directed leaf cycle and both spokes at a prescribed leaf. The target contains both spokes at every leaf. Every state spans the vertices and is inclusion-minimal strongly connected. A move deletes at most two arcs and may add allowed arcs. The spokes and initial cycle arcs are always allowed. A fixed pool selects the remaining directed arcs between distinct leaves.

Rotate the start to zero. An interior backward chord $u\to v$ satisfies $2\le v<u\le k-2$. Its span is $d=u-v$. Write $s=d+3$, $t=s/(2m)$ and $C=(2m)!/2^m$. Its weight divided by $C$ is $R$, where its weight counts shortest chains using the chord. With the first-order formula [3] and uniform correction [2], define

$$F=\frac23-\frac4{(d+2)(d+3)}+\frac{d+4}{4m(d+2)},\qquad Z=2m(F-R),$$

$$A=\frac{t^2}{(2-t)^2}-\frac1m\left(\frac{t(48-44t+6t^2-t^3)}{4(2-t)^4}+\tfrac12\mathbf1_{s=4}\right),\qquad E=A-Z.$$

Each span contributes once. Comparing $|E|$ as rational numbers at every admissible span gives the two boundary rows. The graph shows the change of sign in each of the two comparisons.

![Figure 1. The rank-30 candidate against span two (left) and the last adjacent gap against its predecessor (right). Each point is an odd arm count.](figures/crossover.png)

## 2. The endpoint and the two polynomial inequalities

Put $K=E(m,D-29)$, $B=s(s-1)(s-2)\binom{2m}{s}$ and $N=BZ$. For a fixed offset $p$, set $s=2m-p$. In the following sum let $j=m-i$, $a=p-2i$, $q=s-2-j$ and $(w_0,w_1,w_2)=(a+5q,8q,4q-3)$. Complement the lower index in the binomial expansion of $N$ [1, §2] to obtain

$$N=\sum_{i=0}^{\lfloor p/2\rfloor}\binom mi2^aj(s-2)\sum_{e=0}^2w_e\binom{j-4}{p-2-2i+e}.$$

An out-of-range index contributes zero. At $p=29$ and $m\ge19$ the 15 terms give

$$K=\frac{P(m)}{4mL(m)},\qquad L=(2m+29)^4\prod_{i=1}^{15}(m-i)(2m-2i+1).$$

The reduced numerator $P$ has degree 33 and leading coefficient 2,359,296. Its constant term and the endpoint limit are

$$P(0)=5725351194483224613749600160000000,\qquad \lim_{m\to\infty}m^2K=\frac98.$$

The 34 coefficients in **runner.py** are checked symbolically against the sum by **endpoint.py**.

Let $4\le s\le2m-29$, $w=4m-s$, $U=4mw^4A$ and $X=(2m-s)_{29}$, where $(x)_r$ denotes a falling factorial. The following common multiplier is positive for $m\ge537$:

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

The multipliers of $B,N$ have total degree at most $n=34+5+29=68$ in $m,s$. Induction in the multiplication rule shows that a shift by $\ell$ indices contributes $(j)_\ell$ times a polynomial of degree at most $n-\ell$. Set

$$M=\frac{2^{2n}(h+n)!\,a!\,(j-1)_{n+3}}{2^a j!}.$$

After scaling by $M$, the remaining factors from the shifted $B$ and $N$ coefficients, up to constant powers of two, are respectively

$$s(s-1)(s-2)(h+n)_{n-\ell}(a)_{2\ell}(j-1)_{n+3},$$

$$(s-2)w'_e(h+n)_{n+2-\ell+e}(a)_{2\ell+2-e}
\frac{(j-1)_{n+3}}{(j-\ell-1)(j-\ell-2)(j-\ell-3)},$$

with $w'_e$ evaluated at $j-\ell$. The three denominator factors cancel for $0\le\ell\le n$. Outside the binomial support the corresponding falling factorial vanishes. Thus on the following quadrants $Mc_j^\pm$ agrees with a polynomial of total degree at most $3n+6=210$ in $a,h$.

**Large spans.** The support satisfies $a\ge0$ and $h\ge-68$. If $s\ge1658$ and $h\le414$, then $a=s-2h\ge830$. The northeast quadrants based at $(0,415)$ and $(830,-68)$ therefore cover the support and have $M>0$. Mixed differences on a $211\times211$ grid at each corner and sign give every product-binomial coefficient. In the four grids 74,550 coefficients are positive and 103,534 are zero. The binomial factors take nonnegative values throughout the integer quadrants.

At $(0,415)$ the coefficients of orders $(29,0)$ for plus and $(30,0)$ for minus are positive. For even $s$ take $a=30$ for both signs. For odd $s$ take $a=29$ for plus and $a=31$ for minus strictly below the endpoint. Then $h=(s-a)/2\ge415$ and $j=(s+a)/2\le m$, giving a positive summand. At the odd endpoint the plus witness gives $2K>0$.

**Small spans.** For $4\le s\le1657$ put $m_0=\max(537,\lceil(s+29)/2\rceil)$. The coefficient at $\binom yi$ after setting $m=m_0+y$ is $\sum_{j\ge i}c_j^\pm\binom{m_0}{j-i}$. Across these 1,654 spans 2,968,623 coefficients are positive and 6,923 vanish. Only minus at $s=2m_0-29$ has zero constant term, and its linear coefficient is positive. This proves strictness away from equality.

Consequently $K>0$ and $|E|<K$ for every $d<D-29$. The 29 longer spans occupy the first 29 positions by [1]. The comparison at 1,073 proves sharpness. The leading 30 spans also agree with the v2.79 table at all 264 odd sizes from 1,075 through 1,601.

## 4. The 29 adjacent gaps

Write $E_j=E(m,D-j)$, $g_i=E_{i-1}-E_i$ for $1\le i\le29$, and $\Delta g_i=g_{i+1}-g_i$. All these endpoint errors are positive.

**Theorem 2.** Among odd $k\ge1075$, the first size with $g_1<\cdots<g_{29}$ is 1,659. The order persists. On the same domain all 378 quantities $T_{r,i}=(-1)^{r-1}\Delta^r g_i$ are positive for $2\le r\le28$, $1\le i\le29-r$.

For all 292 integers $537\le m\le828$, exact comparison gives $g_{29}<g_{28}$. Substitute $m=829+y$ in the reduced fraction for $g_{29}-g_{28}=2E_{28}-E_{27}-E_{29}$. All 39 numerator and 43 denominator coefficients in ordinary powers of $y$ are positive. Their leading coefficients are 65,011,712 and 16,777,216. Thus $g_{29}>g_{28}$ for $y\ge0$. The preceding 28 gaps increase strictly from 1,601 arms [1].

The common least denominator of $E_0,\ldots,E_{29}$ over $\mathbb Z[m]$ has degree 147, leading coefficient $2^{77}$ and is positive for $m\ge537$. In fact

$$Q=4m(2m+29)^4\prod_{i=1}^{15}(m-i)(2m-2i+1)\prod_{i=1}^{14}(m+i)^4(2m+2i-1)^4.$$

Within the domain $k\ge1075$, the first persistent size for $g_{29}>g_i$ is as follows.

| $i$ | 1–8 | 9 | 10 | 11 | 12 | 13 | 14 |
|:---|---:|---:|---:|---:|---:|---:|---:|
| Arms | 1,075 | 1,085 | 1,117 | 1,149 | 1,179 | 1,211 | 1,241 |
| $i$ | 15 | 16 | 17 | 18 | 19 | 20 | 21 |
| Arms | 1,271 | 1,301 | 1,333 | 1,363 | 1,393 | 1,423 | 1,453 |
| $i$ | 22 | 23 | 24 | 25 | 26 | 27 | 28 |
| Arms | 1,483 | 1,513 | 1,541 | 1,571 | 1,601 | 1,631 | 1,659 |

At each crossing base $m=(k-1)/2$ every Newton coefficient of $Q(g_{29}-g_i)$ is positive, and its evaluations at all earlier integers down to 537 are negative. For $Qg_{29}$ and each rightmost $QT_{r,29-r}$ the base is 537. The 56 polynomials have 7,687 positive coefficients. From the rightmost values, $T_{r,i}=T_{r,i+1}+T_{r+1,i}$ propagates positivity down the orders and across each row. The degree-116 numerator $QT_{28,1}$ gives

$$\Delta^{28}g_1\sim-\frac{2978722911813918343905221015625}{16m^{31}}.$$

## 5. Counting shortest chains on 95 arms

**Theorem 3.** All $2^{8835}$ fixed pools and all prescribed starting leaves have shortest distance 48. Put $C=94!/2^{47}$. For a starting leaf $b$ and pool $S$, the count is

$$N_b(S)=3C+\sum_{(u,v)\in S}w\big((u-b)\bmod95,(v-b)\bmod95\big).$$

Every chain removes the 95 initial cycle arcs. The budget of two deletions per move gives the lower bound of 48 moves, attained for the empty pool at every start [5]. A shortest chain has only 96 deletion slots. Each optional arc used must be removed by the end, so the chains partition into the $3C$ empty-pool chains [5] and the classes indexed by the unique optional arc used. Rotation gives the displayed formula with weights at start zero.

The 8,835 optional arcs comprise 186 start-incident arcs, 4,278 forward arcs, 4,186 interior backward arcs, 184 backward arcs touching one boundary, and one touching both. Each has $\binom{48}{2}=1128$ introduction–removal time pairs. **timing.tsv** contains all 9,965,880 counts, including zeros. Their sum for each arc gives its entry in **weights.tsv**. Every backward-arc bin agrees with the paired-slot formula [4]. The empty and full pools satisfy

$$N_b(\varnothing)=3C,\qquad \frac{N_b(S_{\rm full})}{C}=\frac{513886141953358970726132688669024614676427}{88900098637994748419237358110680365360}.$$

**Graph-state check.** A separate search tests reachability and arc minimality. It covers the $(1,2)$ bin at every arc, all bins at $0\to x$ and $(95-x)\to0$ for $2\le x\le12$, and the first three bins at eight further arcs. The $8835+22(1128-1)+8(3-1)=33645$ distinct bins agree, as do all 2,370 bins on 5, 7, 9 and 11 arms. A separate first-cut reconstruction recovers all 5,448 discrepancies on 1,073, 1,075, 1,657 and 1,659 arms. The supplement includes six pool totals and SHA-256 comparisons of all eleven regenerated tables.

## References

[1] Okino, K. (2026). Generative Structural Theory v2.79 — The Exact 1,039-Arm Threshold for the Twenty-Ninth-Largest Interior Backward-Chord Error and Shortest-Chain Counts for Every Ninety-Three-Arm Pool. Zenodo. <https://doi.org/10.5281/zenodo.24650758>

[2] Okino, K. (2026). Generative Structural Theory v2.49 — A Sharp Uniform Correction for Interior Backward-Chord Errors and Shortest-Chain Counts for Every Thirty-Three-Arm Pool. Zenodo. <https://doi.org/10.5281/zenodo.24584642>

[3] Okino, K. (2026). Generative Structural Theory v2.46 — A Uniform Sign Theorem for the First-Order Error of Interior Backward Chords and Shortest-Chain Counts for Every Twenty-Seven-Arm Pool. Zenodo. <https://doi.org/10.5281/zenodo.24583212>

[4] Okino, K. (2026). Generative Structural Theory v2.40 — A Finite Sum for Backward-Chord Weights and Shortest-Chain Counts for Every Pool on Odd Unit-Arm Stars. Zenodo. <https://doi.org/10.5281/zenodo.24579558>

[5] Okino, K. (2026). Generative Structural Theory v2.37 — Counting Shortest Chains on Odd Unit-Arm Stars, with Exact Weights for Seven and Nine Arms. Zenodo. <https://doi.org/10.5281/zenodo.24575476>

© 2026 Koji Okino · CC BY 4.0.

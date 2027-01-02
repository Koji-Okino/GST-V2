# The Exact 1,185-Arm Threshold for the Thirty-Third-Largest Interior Backward-Chord Error and Shortest-Chain Counts for Every 101-Arm Pool

Koji Okino · SD Lab LLC · GST v2.83  
2026-12-01 · ORCID 0009-0003-9273-9813 · DOI 10.5281/zenodo.24699779

## 1. The change at rank 33

**Theorem 1.** Put $D=2m-3$ for an odd unit-arm star with $k=2m+1$ arms. At every odd $k\ge1185$, the 33 largest absolute interior backward-chord discrepancies occur at $D,D-1,\ldots,D-32$ in this strict order. The threshold is sharp.

| Arms | Ranks 1–32 | Rank 33 | Rank 34 |
|---:|:---|---:|---:|
| 1,183 | 1,179 down to 1,148 | 2 | 1,147 |
| 1,185 | 1,181 down to 1,150 | 1,149 | 2 |

Label the leaves cyclically. Initially the graph consists of the directed leaf cycle and the two spokes at one prescribed leaf. The target consists of the two spokes at every leaf. Each state is spanning and inclusion-minimal strongly connected. One move may delete at most two arcs and add allowed arcs. The initial cycle arcs and all spokes are allowed. A fixed pool selects additional directed arcs between distinct leaves.

Rotate the prescribed leaf to zero. An interior backward chord $u\to v$ has $2\le v<u\le k-2$ and span $d=u-v$. Write $s=d+3$, $t=s/(2m)$ and $C=(2m)!/2^m$. Write $R$ for the number of shortest chains using the chord in its single-arc pool divided by $C$. The first-order formula [3] and uniform correction [2] give

$$F=\frac23-\frac4{(d+2)(d+3)}+\frac{d+4}{4m(d+2)},\qquad Z=2m(F-R),$$

$$A=\frac{t^2}{(2-t)^2}-\frac1m\left[\frac{t(48-44t+6t^2-t^3)}{4(2-t)^4}+\frac12\mathbf1_{s=4}\right],\qquad E=A-Z.$$

Each distinct span occurs once in the ranking of $|E|$. We compared all spans at both boundaries. The ranking table in [1] records 33 ranks. Its first 33 entries agree at all 297 odd sizes from 1,185 to 1,777. The rank-34 entries above come from the present calculation.

![Figure 1. Rank-33 endpoint versus span two (left) and the last two gaps (right). Each point represents an odd arm count.](figures/crossover.png)

## 2. Clearing the comparison

Put $K=E(m,D-32)$, $B=s(s-1)(s-2)\binom{2m}{s}$ and $N=BZ$. Write $(x)_r$ for the falling factorial. For $s=2m-p\ge9$, complementing the binomial indices in the expansion of $N$ [1, §2] gives, with $j=m-i$, $a=p-2i$, $q=s-2-j$ and $(w_0,w_1,w_2)=(a+5q,8q,4q-3)$,

$$N=\sum_{i=0}^{\lfloor p/2\rfloor}\binom mi2^a j(s-2)\sum_{e=0}^2w_e\binom{j-4}{a-2+e}.$$

An index outside the binomial support contributes zero. With $p=32$ and $m\ge21$, this 17-term expression gives
$$K=\frac{P(m)}{4mL(m)},\qquad L=(m+16)^4\prod_{i=1}^{16}(m-i)\prod_{i=1}^{17}(2m-2i+1).$$

The reduced numerator $P$ has degree 36 and leading coefficient 589,824. Its constant term is

$$P(0)=-8683317618811886495518194401280000000.$$

The leading terms give $m^2K\to9/8$. The script **endpoint.py** derives $P$ from the sum and checks every coefficient. At $m=592+y$, the reduced numerator and denominator of $K+E(m,2)$ have 41 and 43 positive coefficients, respectively. For $K-E(m,2)$ the counts are 40 and 42.

For $4\le s\le2m-32$ let $w=4m-s$, $U=4mw^4A$, $X=(2m-s)_{32}$. At $m\ge592$, all factors of $4mLw^4BX$ are positive. The two comparisons reduce to the signs of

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

The factors multiplying $B,N$ have total degree at most $n=37+5+32=74$ in $m,s$. The three contributions to this bound are the degree of $L$, the maximum degree of $U$ and $4mw^4$, and the degree of $X$. Induction in the row rule of §2 shows that a shift by $\ell$ indices contributes $(j)_\ell$ times a polynomial of degree at most $n-\ell$. Scale the resulting coefficient by

$$M=\frac{2^{2n}(h+n)!\,a!\,(j-1)_{n+3}}{2^a j!}.$$

For shifted $B$ and $N$ terms, respectively, the remaining factors after absorbing $(j)_\ell$ are, up to constant powers of two,

$$s(s-1)(s-2)(h+n)_{n-\ell}(a)_{2\ell}(j-1)_{n+3},$$

$$(s-2)w'_e(h+n)_{n+2-\ell+e}(a)_{2\ell+2-e}
\frac{(j-1)_{n+3}}{(j-\ell-1)(j-\ell-2)(j-\ell-3)}.$$

Here $w'_e$ uses $j-\ell$. The three denominator factors cancel for $0\le\ell\le n$. A falling factorial vanishes when the original binomial falls outside its support. Consequently $Mc_j^\pm$ agrees on the quadrants below with a polynomial of total degree at most $3n+6=228$ in $a,h$.

**Large spans.** Here $a\ge0$ and $h\ge-74$. If $s\ge2078$ and $h\le519$, then $a=s-2h\ge1040$. The northeast quadrants based at $(0,520)$ and $(1040,-74)$ cover the support, with $M>0$ on both. On each quadrant, for each sign, mixed forward differences on a $229\times229$ grid give the product-binomial coefficients. Of these, 87,780 are positive and 121,984 zero. The basis functions are nonnegative on the integer quadrant.

At the first base the coefficients of orders $(32,0)$ for plus and $(33,0)$ for minus are positive. For odd $s$ choose $a=33$ for either sign. For even $s$ choose $a=32$ for plus and, strictly below the endpoint, $a=34$ for minus. In each case $h=(s-a)/2\ge520$ and $j=(s+a)/2\le m$. This gives a positive summand in the original binomial row. At the even endpoint the plus sign gives $2K>0$.

**Small spans.** For $4\le s\le2077$ take $m_0=\max(592,\lceil(s+32)/2\rceil)$. In $m=m_0+y$ the coefficient of $\binom yi$ is $\sum_{j\ge i}c_j^\pm\binom{m_0}{j-i}$. The 4,148 rows contain 4,618,335 positive coefficients and 8,759 zeros. The constant vanishes only in the 463 minus rows at $s=2m_0-32$. Each has a positive linear coefficient, also checked as $V_-(m_0+1)-V_-(m_0)$. This proves $K>|E(m,d)|$ for every $d<D-32$. The strict order of the 32 larger spans follows from [1]. The 1,183-arm row proves sharpness.

## 4. The 32 adjacent gaps

Write $E_j=E(m,D-j)$, $g_i=E_{i-1}-E_i$ for $1\le i\le32$, and $\Delta g_i=g_{i+1}-g_i$.

**Theorem 2.** Among odd stars with at least 1,185 arms, the first with $g_1<\cdots<g_{32}$ has 1,835 arms. This order persists. Throughout the rank-33 regime all 465 quantities $T_{r,i}=(-1)^{r-1}\Delta^r g_i$ are positive for $2\le r\le31$ and $1\le i\le32-r$.

Exact evaluation gives $g_{32}<g_{31}$ at all 325 integers $592\le m\le916$. In $g_{32}-g_{31}=2E_{31}-E_{30}-E_{32}$ put $m=917+y$. In ascending powers of $y$, all 42 reduced numerator coefficients and all 46 denominator coefficients are positive. The leading coefficients are 16,252,928 and 4,194,304. The preceding 31 gaps increase strictly from 1,777 arms by [1].

For the higher differences take the common denominator $Q$ of $E_0,\ldots,E_{32}$:
$$Q=4m(2m-33)\prod_{i=1}^{16}(m-i)(2m-2i+1)(2m+2i-1)^4(m+i)^4.$$
It is positive for $m\ge592$, of degree 162 and leading coefficient $2^{83}$. In the rank-33 regime the first persistent sizes for $g_{32}>g_i$ are as follows.

| $i$ | 1–9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 |
|:---|---:|---:|---:|---:|---:|---:|---:|---:|
| Arms | 1,185 | 1,201 | 1,233 | 1,263 | 1,295 | 1,325 | 1,357 | 1,387 |
| $i$ | 17 | 18 | 19 | 20 | 21 | 22 | 23 | 24 |
| Arms | 1,417 | 1,449 | 1,479 | 1,509 | 1,539 | 1,569 | 1,599 | 1,629 |
| $i$ | 25 | 26 | 27 | 28 | 29 | 30 | 31 | |
| Arms | 1,659 | 1,689 | 1,717 | 1,747 | 1,777 | 1,807 | 1,835 | |

Each $Q(g_{32}-g_i)$ is negative at all earlier integers from $m=592$ and has strictly positive Newton coefficients at its stated base. The Newton coefficients of $Qg_{32}$ and all $QT_{r,32-r}$ at 592 are also positive. There are 9,394 coefficients in the 62 polynomials. The identity $T_{r,i}=T_{r,i+1}+T_{r+1,i}$ propagates the rightmost signs. The last numerator $QT_{31,1}$ has degree 128, giving
$$\Delta^{31}g_1\sim\frac{8985918622965569546142977486015625}{8m^{34}}.$$

## 5. Counting shortest chains on 101 arms

**Theorem 3.** For each of the $2^{9999}$ fixed pools $S$ and each specified starting leaf $b$, the distance is 51. Write $C=100!/2^{50}$ and let $w$ be the weights for starting leaf zero. The number of shortest chains is
$$N_b(S)=3C+\sum_{(u,v)\in S}w\big((u-b)\bmod101,(v-b)\bmod101\big).$$

All 101 cycle arcs must be removed. Two deletions per move give a lower bound of 51 moves, attained by the empty-pool construction at every start [5]. A shortest chain has 102 deletion slots. Every optional arc it introduces must be removed before the target. Thus a chain uses at most one optional arc. The empty-pool class has $3C$ chains [5]. Adding the disjoint classes for the chosen arcs and rotating the labels gives the formula.

The 9,999 arcs comprise 198 incident with the start, 4,851 forward, 4,753 interior backward, 196 backward with one boundary contact and one with two contacts. Each arc has $\binom{51}{2}=1275$ introduction–removal pairs. The 12,748,725 integer counts in **timing.tsv** include zeros. Their per-arc sums give **weights.tsv**. The paired-slot formula [4] agrees for all backward profiles. At the two extremes,
$$N_b(\varnothing)=3C,\qquad \frac{N_b(S_{\rm full})}{C}=\frac{92054970546531765128186090609165292452732677}{14056527264054934912204396962764577330000}.$$

**Graph-state check.** Strong connectivity and arc minimality give a separate enumeration for the first bin of every arc, the full profiles of $0\to x$ and $(101-x)\to0$ for $2\le x\le12$, and three bins of eight other arcs. All $9999+22(1275-1)+8(3-1)=38043$ distinct bins agree, as do all 2,370 bins on 5, 7, 9 and 11 arms. First-cut weights also reproduce all 6,020 span discrepancies on the four boundary stars with 1,183, 1,185, 1,833 and 1,835 arms.

## References

[1] Okino, K. (2026). Generative Structural Theory v2.82 — The Exact 1,149-Arm Threshold for the Thirty-Second-Largest Interior Backward-Chord Error and Shortest-Chain Counts for Every Ninety-Nine-Arm Pool. Zenodo. <https://doi.org/10.5281/zenodo.24699765>

[2] Okino, K. (2026). Generative Structural Theory v2.49 — A Sharp Uniform Correction for Interior Backward-Chord Errors and Shortest-Chain Counts for Every Thirty-Three-Arm Pool. Zenodo. <https://doi.org/10.5281/zenodo.24584642>

[3] Okino, K. (2026). Generative Structural Theory v2.46 — A Uniform Sign Theorem for the First-Order Error of Interior Backward Chords and Shortest-Chain Counts for Every Twenty-Seven-Arm Pool. Zenodo. <https://doi.org/10.5281/zenodo.24583212>

[4] Okino, K. (2026). Generative Structural Theory v2.40 — A Finite Sum for Backward-Chord Weights and Shortest-Chain Counts for Every Pool on Odd Unit-Arm Stars. Zenodo. <https://doi.org/10.5281/zenodo.24579558>

[5] Okino, K. (2026). Generative Structural Theory v2.37 — Counting Shortest Chains on Odd Unit-Arm Stars, with Exact Weights for Seven and Nine Arms. Zenodo. <https://doi.org/10.5281/zenodo.24575476>

© 2026 Koji Okino · CC BY 4.0.

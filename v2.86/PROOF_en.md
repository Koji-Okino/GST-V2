# Generative Structural Theory v2.86 — The Exact 1,293-Arm Threshold for the Thirty-Sixth-Largest Interior Backward-Chord Error and Shortest-Chain Counts for Every 107-Arm Pool

Koji Okino · SD Lab LLC · ORCID 0009-0003-9273-9813  
1 December 2026 · DOI 10.5281/zenodo.24702820

**Abstract.** The thirty-sixth-largest absolute error changes from span two at 1,291 arms to span 1,254 at 1,293 arms. We prove that the 36 longest spans occupy the first 36 places at every subsequent odd size. Their 35 adjacent gaps first increase strictly at 2,011 arms. The proof combines a two-variable binomial certificate for all shorter spans with a reduced rational certificate for the last gap difference. For 107 unit arms, an exact weight for each of 11,235 optional arcs gives the number of shortest chains for any fixed pool and starting leaf.

## 1. Error and ranking convention

Let $k=2m+1$. Label the leaves $0,\ldots,k-1$ in the direction of the rim cycle, rotating the designated starting leaf to zero. An interior backward chord $u\to v$ has $2\le v<u\le k-2$. Put $d=u-v$, $D=2m-3$, $s=d+3$ and $t=s/(2m)$. Each distinct span contributes one value to the ranking. With $R$ the single-chord weight divided by $C=(2m)!/2^m$, the quantities from [1, 2] are

$$F=\frac23-\frac4{(d+2)(d+3)}+\frac{d+4}{4m(d+2)},\qquad Z=2m(F-R),$$

$$A=\frac{t^2}{(2-t)^2}-\frac1m\left(\frac{t(48-44t+6t^2-t^3)}{4(2-t)^4}+\frac{\mathbf 1_{s=4}}2\right),\qquad E=A-Z.$$

**Theorem 1.** For every odd $k\ge1293$, the 36 largest $|E|$ have spans $D,D-1,\ldots,D-35$ in strict order. The immediately preceding odd size fails.

| Arms | Rank 35 | Rank 36 | Rank 37 |
|---:|---:|---:|---:|
| 1,291 | 1,253 | 2 | 1,252 |
| 1,293 | 1,255 | 1,254 | 2 |

The table sorts every span by exact rational comparison. Sections 2 and 3 establish persistence on the unbounded range.

<!-- page -->

## 2. Comparing the endpoint with all shorter spans

Write $p=D-d=2m-s$, $w=4m-s$, $B=s(s-1)(s-2)\binom{2m}{s}$, $N=BZ$ and $U=4mw^4A$. For fixed $s$, expand $B,N$ in the basis $\binom mj$. With $a=2j-s$, $h=s-j$, $q=h-2$, the coefficient of $B$ is $s(s-1)(s-2)2^a\binom jh$. For $s\ge9$ the coefficient of $N$ in this basis is [1]

$$2^a j(s-2)\sum_{e=0}^2 w_e\binom{j-4}{q-e},\qquad(w_0,w_1,w_2)=(a+5q,8q,4q-3).$$

Terms outside binomial support are zero. For $4\le s\le8$ the nonzero coefficients of $N$ are listed as pairs $(j,c_j)$.

| $s$ | Pairs | $s$ | Pairs |
|---:|:---|---:|:---|
| 4 | $(2,-12),(3,-48)$ | 7 | $(4,320),(5,600)$ |
| 5 | $(3,54)$ | 8 | $(4,120),(5,1800),(6,2304)$ |
| 6 | $(3,12),(4,128)$ | | |

For $p=35$, substitute $j=m-i$, $a=p-2i$, $0\le i\le\lfloor p/2\rfloor$. Complementing $\binom{j-4}{q-e}$ gives $\binom{j-4}{a-2+e}$. This makes $N$ a polynomial of degree at most $p+3$ in $m$ at this offset. Reduction gives $K=E(m,D-35)=P/(4mL)$ with

$$L=(2m+35)^4\prod_{i=1}^{18}(m-i)(2m-2i+1).$$

The integer polynomial $P$ has degree 39 and leading coefficient 18,874,368. The exact coefficients of $P$ and the factors of $L$ are in `data/endpoint.json`. The leading terms give $m^2K\to9/8$.

Write $(x)_r$ for a falling factorial and $X=(2m-s)_{35}$. For $m\ge646$ and $4\le s\le2m-35$, the multiplier $4mLw^4BX$ is strictly positive. The signs of $K\pm E$ agree with those of

$$V_\pm=X\{Pw^4 B\ \pm\ L(UB-4mw^4N)\}.$$

The multiplying polynomials in $m,s$ have total degree at most $n=40+5+35=80$. To compute the coefficients $c_j$ of $V_\pm$, multiplication by $\alpha m+\beta$ sends $c_j$ to $(\alpha j+\beta)c_j+\alpha j c_{j-1}$. This recurrence and the initial rows above specify the certificate entirely.

<!-- page -->

## 3. An unbounded certificate for rank 36

**Large spans.** At index $j=a+h$ multiply the row coefficient by

$$M=\frac{2^{2n}(h+n)!\,a!\,(j-1)_{n+3}}{2^a j!}.$$

On the two quadrants below $M>0$. The normalized entry is polynomial in $a,h$ of total degree at most $3n+6=246$. To see this, a shift by $\ell$ in the row recurrence contributes $(j)_\ell$ times a polynomial of degree at most $n-\ell$. The shifted binomial leaves $(h+n)_{n-\ell}(a)_{2\ell}(j-1)_{n+3}$ after normalization, up to a power of two. For the $B$ term multiply by the cubic in $s$. For the $N$ term the extra factors have degree at most six and denominator $(j-\ell-1)(j-\ell-2)(j-\ell-3)$, which divides $(j-1)_{n+3}$. These bounds give 246 in both cases. Falling factorials also vanish on unused support.

Support requires $a\ge0$, $h\ge-80$. If $s=a+2h\ge2398$, either $h\ge600$ or $a\ge1200$. At each base we evaluated the triangle of nonnegative offsets with coordinate sum at most 246. Its mixed forward differences give all 30,628 coefficients in the product-binomial basis. Higher total orders vanish.

| Base $(a,h)$ | Row | Positive | Zero | Negative |
|:---|:---:|---:|---:|---:|
| $(0,600)$ | $+$ | 22,152 | 8,476 | 0 |
| $(0,600)$ | $-$ | 21,942 | 8,686 | 0 |
| $(1200,-80)$ | $+$ | 29,016 | 1,612 | 0 |
| $(1200,-80)$ | $-$ | 28,980 | 1,648 | 0 |

At the first base the $(35,0)$ plus and $(36,0)$ minus coefficients are positive. For even $s$ use $a=36$ for both signs. For odd $s$ use $a=35$ for plus and, strictly below the endpoint, $a=37$ for minus. Each gives $h=(s-a)/2\ge600$, $j=(s+a)/2\le m$ on its stated domain, and a strictly positive term. At the endpoint the plus row gives $2K>0$.

**Remaining spans.** For $4\le s\le2397$ set $m_0=\max(646,\lceil(s+35)/2\rceil)$. Of 4,788 sign rows, 4,184 already have nonnegative coefficients. For the other 604, translate to $m=m_0+y$. Vandermonde's identity gives $b_i=\sum_j c_j\binom{m_0}{j-i}$. Every $b_i$ is nonnegative. The only zero base values are 571 minus rows at $s=2m_0-35$ and each is positive at $m_0+1$. For an untranslated row this follows from the least positive index. Thus $K>|E|$ for every shorter span. The preceding 35 spans have strict priority by [1]. Together with the boundary table this proves Theorem 1.

<!-- page -->

## 4. The last gap changes sign at 2,011 arms

Put $E_j=E(m,D-j)$, $g_i=E_{i-1}-E_i$, and $H=g_{35}-g_{34}=2E_{34}-E_{33}-E_{35}$. **Theorem 2.** In the rank-36 regime, the first occurrence of $g_1<\cdots<g_{35}$ is at 2,011 arms. These inequalities hold for every larger odd size.

| Arms | $m$ | Exact sign of $H$ | $H$ (rounded) |
|---:|---:|:---:|---:|
| 2,009 | 1,004 | $-$ | $-2.954749\times10^{-15}$ |
| 2,011 | 1,005 | $+$ | $+2.956311\times10^{-16}$ |
| 2,013 | 1,006 | $+$ | $+3.514814\times10^{-15}$ |

All 359 integers $646\le m\le1004$ give $H<0$. With $y=m-1005$, reduce $H$ to coprime integer polynomials with positive denominator leading coefficient. The numerator has degree 44 and the denominator degree 48. **All 45 numerator and all 49 denominator coefficients are strictly positive.** Their leading coefficients are 520,093,696 and 134,217,728. Thus $H>0$ for every $y\ge0$. By [1], $g_1<\cdots<g_{34}$ already holds from 1,953 arms. This proves the theorem.

For exact reduction use $B=(2m)_{p+3}/p!$ at fixed offset. Clear $H$ by $4m(2m)_{38}\prod_{p=33}^{35}(2m+p)^4$. Each cleared numerator has degree at most the clearing degree by Section 2 and the definition of $U$. Consecutive integer evaluations therefore determine the polynomial by interpolation. Divide out every shared primitive linear factor and common integer content. The archive contains the resulting power coefficients and the exact reduced fractions for all 361 tested sizes, including the three above.

**Higher differences.** A common denominator for $E_0,\ldots,E_{35}$ is

$$Q=4m\prod_{i=1}^{18}(m-i)(2m-2i+1)(2m+2i-1)^4\prod_{i=1}^{17}(m+i)^4.$$

It is positive in the regime and has degree 177. Exact division verifies it clears each reduced denominator. For $g_{35}-g_i$ ($1\le i\le34$), $g_{35}$, and the 33 right-edge signed differences of orders 2 through 34, the 68 cleared polynomials have 11,272 positive Newton coefficients at their respective first positive integers in the regime. The last three crossing sizes are 1,953, 1,983 and 2,011 arms. All right-edge bases are $m=646$. With $T_{r,i}=(-1)^{r-1}\Delta^rg_i$ and $\Delta g_i=g_{i+1}-g_i$, the identity $T_{r,i}=T_{r,i+1}+T_{r+1,i}$ gives all 561 positive signs of orders 2 through 34.

<!-- page -->

## 5. Shortest chains on 107 unit arms

The allowed arcs comprise the directed rim, all inward and outward hub spokes, and a fixed subset $S$ of the optional leaf-to-leaf arcs. A state is a spanning, inclusion-minimal strongly connected digraph. A move deletes at most two arcs and may add allowed arcs. The start is the rim plus the two spokes at a specified leaf $b$. The target consists of the two spokes at every leaf.

**Theorem 3.** Every one of the $2^{11235}$ fixed pools has distance 54 for every starting leaf. With $C=106!/2^{53}$, its exact number of shortest chains is

$$N_b(S)=3C+\sum_{(u,v)\in S}w\big((u-b)\bmod107,(v-b)\bmod107\big).$$

All 107 rim arcs must be removed. The lower bound $\lceil107/2\rceil=54$ is attained by the empty-pool construction [6]. There are 108 deletion slots, so a shortest chain introducing an optional arc can introduce just one such arc, once. Its eventual removal and its introduction specify a unique pair $1\le i<j\le54$. Chains avoiding every optional arc contribute $3C$ [6]. Rotating the remaining chains to start at zero proves the sum formula.

| Family at start zero | Labelled arcs |
|:---|---:|
| Incident with start leaf | 210 |
| Forward | 5,460 |
| Interior backward | 5,356 |
| Backward with one boundary contact | 208 |
| Backward with two boundary contacts | 1 |
| **Total** | **11,235** |

The timing formulas [3–5] assign each arc a family and span. The 417 resulting profiles each have $\binom{54}{2}=1431$ timing bins. Multiplicities in the labelled arc table give **16,077,285 bins**, with **15,301,523 positive** and **775,762 zero**. The arc weight is the sum of its timing bins. For example $w(0,2)=C/5565$. A pool consisting of $b\to b+2$ (modulo 107) therefore has $16696C/5565$ shortest chains. For the empty pool $N=3C$, and for the full pool

$$\frac{N}{C}=\frac{54073799032708961214447911924960550789439822327}{7341664699442139361527921382880988612829200}.$$

The supplied code decodes every profile, checks its weight against the labelled arc table, and evaluates a chosen pool. Separate checks recover all 103 interior-span weights from $E$, enumerate all 45 single-arc timing bins on the five-arm graph, and replay published full-pool results for odd sizes 5 through 15 and for 105 arms. The 107-arm counts are evaluations of the timing theorems.

<!-- page -->

## 6. Ranking calculation and forecast comparison

The finite table sorts every width at all 361 odd sizes from 1,291 to 2,011 arms. The 36 leading widths agree with the v2.85 table throughout the overlap, including all 331 sizes from 1,293 through 1,953. The distribution contains the first 37 ranks.

For a fast calculation of all $N_s$, write $Y=x(2+x)$ and $M_b=\sum_{j=4}^m\binom mj j^bY^j$ ($b=1,2$). Compute the moments from $mY(1+Y)^{m-1}$ and its sum with $m(m-1)Y^2(1+Y)^{m-2}$, subtracting the terms with $j<4$. Then, for $s\ge9$, $N_s/(s-2)=[x^s]G$, where

$$(2+x)^5G=\sum_{\ell=2}^4 2^{4-\ell}x^\ell\big[(2+x)(A_\ell M_2+(B_\ell\ell+C_\ell)M_1)+B_\ell x(M_2-4M_1)\big].$$

The triples $(A_\ell,B_\ell,C_\ell)$ are $(1,4,-10)$, $(0,8,-16)$ and $(0,4,-11)$ in order of increasing $\ell$. Indeed summing $2^{j-h}\binom{j-4}{h-\ell}x^{j+h}$ over $h$ gives $2^{4-\ell}x^{j+\ell}(2+x)^{j-4}$. The extra linear factor $A_\ell j+B_\ell h+C_\ell$ gives the displayed moments by differentiation of the $h$-generating factor. Since $1+Y=(1+x)^2$, binomial rows and triangular division by $(2+x)^5$ suffice. This calculation also reproduces all 361 exact fractions in the last-gap table. Direct summation in the original binomial basis checks the top 37 at $m=645,646,976,1005$.

**Recorded forecasts.** For rank $r=36$, the rules $\lfloor(91r-42)/5\rfloor$ and $\lfloor(200r-86)/11\rfloor$ give the observed $m=646$. The rule $\lfloor(164r-81)/9\rfloor$ gives 647. For $g=35$ gaps the main rule $\lfloor(88g-63)/3\rfloor$ and $\lfloor(293g-200)/10\rfloor$ give the observed 1,005. The rule $\lfloor(323g-239)/11\rfloor$ gives 1,006. The 45/49 coefficient-count forecast also agrees. Over $g=13,\ldots,35$ the three gap rules score 23/23, 19/23 and 19/23, respectively. These scores describe the stated finite interval. The proof of persistence uses the sign certificates.

## References

[1] K. Okino (2026). GST v2.85. The Exact 1,257-Arm Threshold for the Thirty-Fifth-Largest Interior Backward-Chord Error and Shortest-Chain Counts for Every 105-Arm Pool. Zenodo. DOI 10.5281/zenodo.24699796.

[2] K. Okino (2026). GST v2.49. A Sharp Uniform Correction for Interior Backward-Chord Errors and Shortest-Chain Counts for Every Thirty-Three-Arm Pool. Zenodo. DOI 10.5281/zenodo.24584642.

[3] K. Okino (2026). GST v2.42. A Single Sum and a Mixed-Difference Formula for Interior Backward Chords, with Counts for Every Nineteen-Arm Pool. Zenodo. DOI 10.5281/zenodo.24581466.

[4] K. Okino (2026). GST v2.41. Timing Formulas for Backward Chords with One Boundary Contact and Shortest-Chain Counts for Every Seventeen-Arm Pool. Zenodo. DOI 10.5281/zenodo.24581213.

[5] K. Okino (2026). GST v2.40. A Finite Sum for Backward-Chord Weights and Shortest-Chain Counts for Every Pool on Odd Unit-Arm Stars. Zenodo. DOI 10.5281/zenodo.24579558.

[6] K. Okino (2026). GST v2.37. Counting Shortest Chains on Odd Unit-Arm Stars, with Exact Weights for Seven and Nine Arms. Zenodo. DOI 10.5281/zenodo.24575476.

© 2026 Koji Okino. CC BY 4.0.

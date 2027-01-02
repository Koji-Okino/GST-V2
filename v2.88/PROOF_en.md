# Generative Structural Theory v2.88 — The Exact 1,367-Arm Threshold for the Thirty-Eighth-Largest Interior Backward-Chord Error and Shortest-Chain Counts for Every 111-Arm Pool

Koji Okino · SD Lab LLC · ORCID 0009-0003-9273-9813  
v2.88 Final · 2 December 2026 · DOI 10.5281/zenodo.24707377

**Abstract.** At 1,365 arms, span two ranks thirty-eighth by the absolute error of the corrected approximation for interior backward chords. At 1,367 arms, span 1,326 overtakes it. At every odd size from 1,367 arms onward, the 38 longest spans occupy the first 38 places in descending order. Their 37 adjacent gaps first increase strictly at 2,129 arms. All 47 numerator and 51 denominator coefficients of the translated final gap difference are positive. For each fixed offset from the longest span, we give the first three nonzero terms of the error and deduce eventual ordering within every fixed finite list of offsets. On 111 unit arms, every fixed pool and prescribed starting leaf has distance 56. We give the weights of all 12,099 optional arcs. Of the 18,632,460 introduction–removal bins, 17,764,779 have positive counts and 867,681 have count zero.

## 1. Error and ranking convention

Let $k=2m+1$. Label the leaves $0,\ldots,k-1$ in the direction of the rim cycle, rotating the designated starting leaf to zero. An interior backward chord $u\to v$ has $2\le v<u\le k-2$. Put $d=u-v$, $D=2m-3$, $s=d+3$ and $t=s/(2m)$. Each distinct span contributes one value to the ranking. With $R$ the single-chord weight divided by $C=(2m)!/2^m$, the quantities from [1, 2] are

$$F=\frac23-\frac4{(d+2)(d+3)}+\frac{d+4}{4m(d+2)},\qquad Z=2m(F-R),$$

$$A=\frac{t^2}{(2-t)^2}-\frac1m\left(\frac{t(48-44t+6t^2-t^3)}{4(2-t)^4}+\frac{\mathbf 1_{s=4}}2\right),\qquad E=A-Z.$$

**Theorem 1.** For every odd $k\ge1367$, spans $D,D-1,\ldots,D-37$ occupy the first 38 places in strictly decreasing order of $|E|$. At 1,365 arms, span two takes the last of these places.

| Arms | Rank 37 | Rank 38 | Rank 39 |
|---:|---:|---:|---:|
| 1,365 | 1,325 | 2 | 1,324 |
| 1,367 | 1,327 | 1,326 | 2 |

The table compares every span by exact rational arithmetic. The proof for all larger odd sizes compares the new endpoint against every shorter span and applies the established ordering of the preceding 37 spans [1].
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

For $p=37$, substitute $j=m-i$, $a=p-2i$, $0\le i\le\lfloor p/2\rfloor$. Complementing $\binom{j-4}{q-e}$ gives $\binom{j-4}{a-2+e}$. This makes $N$ a polynomial of degree at most $p+3$ in $m$ at this offset. Here the sum runs over all 19 indices from 0 to 18. Reduction gives $K=E(m,D-37)=P/(4mL)$ with

$$L=(2m+37)^4\prod_{i=1}^{19}(m-i)\prod_{i=1}^{19}(2m-2i+1).$$

The integer polynomial $P$ has degree 41 and leading coefficient 37,748,736. The exact coefficients of $P$ and the factors of $L$ are in `data/endpoint.json`. The leading terms give $m^2K\to9/8$.

Write $(x)_r$ for a falling factorial and $X=(2m-s)_{37}$. For $m\ge683$ and $4\le s\le2m-37$, the multiplier $4mLw^4BX$ is strictly positive. The signs of $K\pm E$ agree with those of

$$V_\pm=X\{Pw^4 B\ \pm\ L(UB-4mw^4N)\}.$$

The multiplying polynomials in $m,s$ have total degree at most $n=42+5+37=84$. To compute the coefficients $c_j$ of $V_\pm$, multiplication by $\alpha m+\beta$ sends $c_j$ to $(\alpha j+\beta)c_j+\alpha j c_{j-1}$. This recurrence and the initial rows above specify the certificate entirely.
<!-- page -->
## 3. An unbounded certificate for rank 38

**Large spans.** At index $j=a+h$ multiply the row coefficient by

$$M=\frac{2^{2n}(h+n)!\,a!\,(j-1)_{n+3}}{2^a j!}.$$

On the two quadrants below $M>0$. The normalized entry is polynomial in $a,h$ of total degree at most $3n+6=258$. To see this, a shift by $\ell$ in the row recurrence contributes $(j)_\ell$ times a polynomial of degree at most $n-\ell$. The shifted binomial leaves $(h+n)_{n-\ell}(a)_{2\ell}(j-1)_{n+3}$ after normalization, up to a power of two. For the $B$ term multiply by the cubic in $s$. For the $N$ term the extra factors have degree at most six and denominator $(j-\ell-1)(j-\ell-2)(j-\ell-3)$, which divides $(j-1)_{n+3}$. These bounds give 258 in both cases. Falling factorials also vanish on unused support.

Support requires $a\ge0$, $h\ge-84$. If $s=a+2h\ge2398$, either $h\ge600$ or $a\ge1200$. At each base we evaluated the triangle of nonnegative offsets with coordinate sum at most 258. Its mixed forward differences give all 33,670 coefficients in the product-binomial basis. Higher total orders vanish.

| Base $(a,h)$ | Row | Positive | Zero | Negative |
|:---|:---:|---:|---:|---:|
| $(0,600)$ | $+$ | 24,307 | 9,363 | 0 |
| $(0,600)$ | $-$ | 24,087 | 9,583 | 0 |
| $(1200,-84)$ | $+$ | 31,937 | 1,733 | 0 |
| $(1200,-84)$ | $-$ | 31,899 | 1,771 | 0 |

At the first base the mixed coefficients of orders $(37,0)$ for plus and $(38,0)$ for minus are positive. If $s$ is even, use $a=38$ for both signs. If $s$ is odd, use $a=37$ for plus and, strictly below the endpoint, $a=39$ for minus. These choices give $h=(s-a)/2\ge600$ and $j=(s+a)/2\le m$ on the respective domains. Each indicated coefficient therefore supplies a strictly positive term. At the endpoint the plus row gives $2K>0$.

**Remaining spans.** For $4\le s\le2397$ set $m_0=\max(683,\lceil(s+37)/2\rceil)$. Of 4,788 sign rows, 4,150 have nonnegative coefficients in the original basis. Translate the other 638 to $m=m_0+y$. Vandermonde's identity gives $b_i=\sum_j c_j\binom{m_0}{j-i}$, all nonnegative. The only zero base values occur in 535 minus rows at $s=2m_0-37$. Each is positive at $m_0+1$. For untranslated rows the least positive index gives the same test. Thus $K>|E|$ for every shorter span. The preceding 37 spans have strict priority by [1]. This proves Theorem 1.
<!-- page -->
## 4. The last gap changes sign at 2,129 arms

Put $E_j=E(m,D-j)$, $g_i=E_{i-1}-E_i$, and $H=g_{37}-g_{36}=2E_{36}-E_{35}-E_{37}$. **Theorem 2.** In the rank-38 regime, the first occurrence of $g_1<\cdots<g_{37}$ is at 2,129 arms. This ordering persists for every larger odd size.

| Arms | $m$ | Exact sign of $H$ | $H$ (rounded) |
|---:|---:|:---:|---:|
| 2,125 | 1,062 | $-$ | $-3.87612745\times10^{-15}$ |
| 2,127 | 1,063 | $-$ | $-1.41489519\times10^{-15}$ |
| 2,129 | 1,064 | $+$ | $+1.02402648\times10^{-15}$ |

At all 381 integers $683\le m\le1063$, exact fractions give $H<0$. With $y=m-1064$, the reduced numerator and denominator have degrees 46 and 50. **All 47 numerator coefficients and all 51 denominator coefficients are positive.** Their leading coefficients are 1,040,187,392 and 268,435,456. Hence $H>0$ for all $y\ge0$. The first 36 gaps are strictly increasing from 2,071 arms by [1].

For fixed offset, $B=(2m)_{p+3}/p!$. Clear $H$ by $4m(2m)_{40}\prod_{p=35}^{37}(2m+p)^4$. The fixed-offset sum and $U$ give a cleared numerator of degree at most the clearing degree. Consecutive integer values therefore determine it by interpolation. Cancel every shared primitive linear factor and divide out the integer content. The archive gives the reduced power coefficients and exact fractions at all 383 integers $683\le m\le1065$.

**Higher differences.** A positive common denominator for $E_0,\ldots,E_{37}$ is

$$Q=4m\prod_{i=1}^{19}(2m-2i+1)(m-i)(2m+2i-1)^4\prod_{i=1}^{18}(m+i)^4.$$

Exact division verifies that this degree-187 polynomial clears each reduced denominator. For the 36 comparisons $g_{37}-g_i$, for $g_{37}$, and for its 35 right-edge signed differences of orders 2 through 36, the 72 cleared polynomials have 12,619 positive Newton coefficients at their respective first positive integers in the regime. The last three comparison thresholds are 2,071, 2,099 and 2,129 arms. All right-edge bases are $m=683$. For $T_{r,i}=(-1)^{r-1}\Delta^r g_i$, $\Delta g_i=g_{i+1}-g_i$, the relation $T_{r,i}=T_{r,i+1}+T_{r+1,i}$ proves positivity of all 630 entries of orders 2 through 36. The top Newton coefficient of $-Q\Delta^{36}g_1$ gives

$$-\Delta^{36}g_1\sim\frac{30011025802088830227226473005545749609375}{8\,m^{39}}.$$
<!-- page -->
## 5. Shortest chains on 111 unit arms

The allowed arcs comprise the directed rim, all inward and outward hub spokes, and a fixed subset $S$ of the optional leaf-to-leaf arcs. A state is a spanning, inclusion-minimal strongly connected digraph. A move deletes at most two arcs and may add allowed arcs. The start is the rim plus the two spokes at a specified leaf $b$. The target consists of the two spokes at every leaf.

**Theorem 3.** Every one of the $2^{12099}$ fixed pools has distance 56 for every starting leaf. With $C=110!/2^{55}$, its exact number of shortest chains is

$$N_b(S)=3C+\sum_{(u,v)\in S}w\big((u-b)\bmod111,(v-b)\bmod111\big).$$

All 111 rim arcs must be removed. The lower bound $\lceil111/2\rceil=56$ is attained by the empty-pool construction [6]. There are 112 deletion slots, so a shortest chain introducing an optional arc can introduce just one such arc, once. Its eventual removal and its introduction specify a unique pair $1\le i<j\le56$. Chains avoiding every optional arc contribute $3C$ [6]. Rotating the remaining chains to start at zero proves the sum formula.

| Family at start zero | Labelled arcs |
|:---|---:|
| Incident with start leaf | 218 |
| Forward | 5,886 |
| Interior backward | 5,778 |
| Backward with one boundary contact | 216 |
| Backward with two boundary contacts | 1 |
| **Total** | **12,099** |

The timing formulas [3–5] assign each arc a family and span. The 433 resulting profiles each have $\binom{56}{2}=1540$ timing bins. Multiplicities in the labelled arc table give **18,632,460 bins**, with **17,764,779 positive** and **867,681 zero**. The arc weight is the sum of its timing bins. For example $w(0,2)=C/5995$. A pool consisting of $b\to b+2$ (modulo 111) therefore has $17986C/5995$ shortest chains. For the empty pool $N=3C$, and for the full pool

$$\frac{N}{C}=\frac{37973532637929006068018500796114421035951745076399}{4784804462415734191572143161232703741941826000}.$$

The supplied code decodes every profile, checks its weight against the labelled arc table, and evaluates a chosen pool. Separate checks recover all 107 interior-span weights from $E$, enumerate all 45 single-arc timing bins on the five-arm graph, and replay published full-pool results for odd sizes 5 through 15 and for 109 arms. The 111-arm counts are evaluations of the timing theorems.
<!-- page -->
## 6. What holds for an arbitrary fixed rank

For $p\ge0$ fixed write $E_p=E(m,D-p)$. As $m\to\infty$,

$$E_p=\frac{9}{8m^2}+\frac{9-72p}{16m^3}
       +\frac{9-342p-62p^2}{32m^4}+O_p(m^{-5}).$$

Consequently any fixed finite list $E_0,\ldots,E_{r-1}$ is eventually positive and strictly decreasing. Each of its gaps has leading term $9/(2m^3)$, and for each fixed $i$,

$$g_{i+1}-g_i=\frac{31}{8m^4}+O_i(m^{-5}).$$

**Proof.** Put $x=1/m$. In the fixed-offset sum of Section 2 use $v=0,1,2$ for the lower binomial indices $a,a-1,a-2$. After cancelling $s-2$ from $N/B$, the contribution of $(i,v)$ to $Z$ is

$$\frac{(p)_{2i+v}}{i!\,2^{2i+2}}\,x^{i+v}(1-ix)(c_v+b_vx)
\frac{\prod_{\ell=0}^{i-1}(1-\ell x)\prod_{\ell=0}^{p-2i-v-1}(1-(i+4+\ell)x)}
     {\prod_{\ell=0}^{p+1}(1-\ell x/2)}.$$

Here $c=(4,8,5)$, $b=(-4p+4i-11,-8p+8i-16,-4p+3i-10)$. Only $2i+v\le p$ contributes. To degree $j$ in $x$ only $i+v\le j$ is needed. A coefficient of order $h$ in each product with an upper limit affine in $p$, or its reciprocal, is a polynomial in $p$ of degree at most $2h$. Indeed its formal logarithm at order $t\ge1$ is a power sum of degree at most $t+1$ in $p$. Exponentiating gives the stated bound. Polynomial continuation also covers the omitted terms because $(p)_{2i+v}=0$ at the excluded nonnegative integers.

Including the prefactor of degree $2i+v$, the order-$j$ coefficient of $Z$ has degree at most $2j$ in $p$. Substitution of $t=1-px/2$ in $A$ gives the same bound. The coefficients through order four are therefore determined by the nine offsets $p=0,\ldots,8$. At these nodes the fixed-offset rational fractions give the coefficients of $32E_p$, in ascending powers of $x$, as $0,0,36,18-144p,9-342p-62p^2$. The script **fixed_offsets.mjs** checks the five identities at each node by cross multiplication. Taking first and second differences proves the two gap estimates.

For span two the $s=5$ row gives $E(m,2)=-7/(8m^2)+O(m^{-3})$. Thus each fixed endpoint offset eventually exceeds span two in absolute error, with margin $1/(4m^2)+O_p(m^{-3})$. A threshold for arbitrary rank also requires uniform control of the other competing spans, including offsets growing with $m$. The fixed-offset expansion alone gives no numerical value for that threshold.
<!-- page -->
## 7. Ranking calculation and forecast comparison

The finite table ranks every span at all 383 odd sizes from 1,365 to 2,129 arms and records the first 39 places. All 38 ranks in the v2.87 table agree on the 354 common sizes, including the 353 from 1,367 to 2,071 arms.

For a fast calculation of all $N_s$, write $Y=x(2+x)$ and $M_b=\sum_{j=4}^m\binom mj j^bY^j$ ($b=1,2$). Compute the moments from $mY(1+Y)^{m-1}$ and its sum with $m(m-1)Y^2(1+Y)^{m-2}$, subtracting the terms with $j<4$. Then, for $s\ge9$, $N_s/(s-2)=[x^s]G$, where

$$(2+x)^5G=\sum_{\ell=2}^4 2^{4-\ell}x^\ell\big[(2+x)(A_\ell M_2+(B_\ell\ell+C_\ell)M_1)+B_\ell x(M_2-4M_1)\big].$$

The triples $(A_\ell,B_\ell,C_\ell)$ are $(1,4,-10)$, $(0,8,-16)$ and $(0,4,-11)$ in order of increasing $\ell$. Indeed summing $2^{j-h}\binom{j-4}{h-\ell}x^{j+h}$ over $h$ gives $2^{4-\ell}x^{j+\ell}(2+x)^{j-4}$. The extra linear factor $A_\ell j+B_\ell h+C_\ell$ gives the displayed moments by differentiation of the $h$-generating factor. Since $1+Y=(1+x)^2$, binomial rows and triangular division by $(2+x)^5$ suffice. This calculation also reproduces all 383 exact fractions in the last-gap table. Direct summation in the original binomial basis checks the top 39 at $m=682,683,1035,1064$.

**Recorded forecasts.** For $r=38$, the three rules $\lfloor(91r-42)/5\rfloor$, $\lfloor(164r-81)/9\rfloor$ and $\lfloor(200r-86)/11\rfloor$ all give $m=683$. For $g=37$, the main rule $\lfloor(88g-63)/3\rfloor$ and the alternatives $\lfloor(293g-200)/10\rfloor$, $\lfloor(323g-239)/11\rfloor$ all give $m=1064$. Across $g=13,\ldots,37$ they score 25/25, 20/25 and 21/25, respectively. The record includes the data used to fit the rules.

## References

[1] K. Okino (2026). GST v2.87. The Exact 1,331-Arm Threshold for the Thirty-Seventh-Largest Interior Backward-Chord Error and Shortest-Chain Counts for Every 109-Arm Pool. Zenodo. DOI 10.5281/zenodo.24702835.

[2] K. Okino (2026). GST v2.49. A Sharp Uniform Correction for Interior Backward-Chord Errors and Shortest-Chain Counts for Every Thirty-Three-Arm Pool. Zenodo. DOI 10.5281/zenodo.24584642.

[3] K. Okino (2026). GST v2.42. A Single Sum and a Mixed-Difference Formula for Interior Backward Chords, with Counts for Every Nineteen-Arm Pool. Zenodo. DOI 10.5281/zenodo.24581466.

[4] K. Okino (2026). GST v2.41. Timing Formulas for Backward Chords with One Boundary Contact and Shortest-Chain Counts for Every Seventeen-Arm Pool. Zenodo. DOI 10.5281/zenodo.24581213.

[5] K. Okino (2026). GST v2.40. A Finite Sum for Backward-Chord Weights and Shortest-Chain Counts for Every Pool on Odd Unit-Arm Stars. Zenodo. DOI 10.5281/zenodo.24579558.

[6] K. Okino (2026). GST v2.37. Counting Shortest Chains on Odd Unit-Arm Stars, with Exact Weights for Seven and Nine Arms. Zenodo. DOI 10.5281/zenodo.24575476.

© 2026 Koji Okino. CC BY 4.0.

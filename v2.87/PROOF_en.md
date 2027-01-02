# Generative Structural Theory v2.87 — The Exact 1,331-Arm Threshold for the Thirty-Seventh-Largest Interior Backward-Chord Error and Shortest-Chain Counts for Every 109-Arm Pool

Koji Okino · SD Lab LLC · ORCID 0009-0003-9273-9813  
1 December 2026 · DOI 10.5281/zenodo.24702835

**Abstract.** At 1,329 arms, span two ranks thirty-seventh by the absolute error of the corrected approximation for interior backward chords. At 1,331 arms, span 1,291 overtakes it. For every odd star with at least 1,331 arms, the 37 longest spans occupy the first 37 places in descending order. Their 36 adjacent gaps first increase strictly at 2,071 arms. On 109 unit arms, weights for 11,663 optional arcs determine the number of shortest chains for any prescribed starting leaf and fixed pool.

## 1. Error and ranking convention

Let $k=2m+1$. Label the leaves $0,\ldots,k-1$ in the direction of the rim cycle, rotating the designated starting leaf to zero. An interior backward chord $u\to v$ has $2\le v<u\le k-2$. Put $d=u-v$, $D=2m-3$, $s=d+3$ and $t=s/(2m)$. Each distinct span contributes one value to the ranking. With $R$ the single-chord weight divided by $C=(2m)!/2^m$, the quantities from [1, 2] are

$$F=\frac23-\frac4{(d+2)(d+3)}+\frac{d+4}{4m(d+2)},\qquad Z=2m(F-R),$$

$$A=\frac{t^2}{(2-t)^2}-\frac1m\left(\frac{t(48-44t+6t^2-t^3)}{4(2-t)^4}+\frac{\mathbf 1_{s=4}}2\right),\qquad E=A-Z.$$

**Theorem 1.** For every odd $k\ge1331$, the 37 largest values of $|E|$ occur at spans $D,D-1,\ldots,D-36$ in strict order. The preceding odd size fails.

| Arms | Rank 36 | Rank 37 | Rank 38 |
|---:|---:|---:|---:|
| 1,329 | 1,290 | 2 | 1,289 |
| 1,331 | 1,292 | 1,291 | 2 |

The table compares every span by exact rational arithmetic. The proof for all larger odd sizes compares the new endpoint against every shorter span and applies the established ordering of the preceding 36 spans [1].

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

For $p=36$, substitute $j=m-i$, $a=p-2i$, $0\le i\le\lfloor p/2\rfloor$. Complementing $\binom{j-4}{q-e}$ gives $\binom{j-4}{a-2+e}$. This makes $N$ a polynomial of degree at most $p+3$ in $m$ at this offset. Here the sum runs over all 19 indices from 0 to 18. Reduction gives $K=E(m,D-36)=P/(4mL)$ with

$$L=(m+18)^4\prod_{i=1}^{18}(m-i)\prod_{i=1}^{19}(2m-2i+1).$$

The integer polynomial $P$ has degree 40 and leading coefficient 2,359,296. The exact coefficients of $P$ and the factors of $L$ are in `data/endpoint.json`. The leading terms give $m^2K\to9/8$.

Write $(x)_r$ for a falling factorial and $X=(2m-s)_{36}$. For $m\ge665$ and $4\le s\le2m-36$, the multiplier $4mLw^4BX$ is strictly positive. The signs of $K\pm E$ agree with those of

$$V_\pm=X\{Pw^4 B\ \pm\ L(UB-4mw^4N)\}.$$

The multiplying polynomials in $m,s$ have total degree at most $n=41+5+36=82$. To compute the coefficients $c_j$ of $V_\pm$, multiplication by $\alpha m+\beta$ sends $c_j$ to $(\alpha j+\beta)c_j+\alpha j c_{j-1}$. This recurrence and the initial rows above specify the certificate entirely.

<!-- page -->

## 3. An unbounded certificate for rank 37

**Large spans.** At index $j=a+h$ multiply the row coefficient by

$$M=\frac{2^{2n}(h+n)!\,a!\,(j-1)_{n+3}}{2^a j!}.$$

On the two quadrants below $M>0$. The normalized entry is polynomial in $a,h$ of total degree at most $3n+6=252$. To see this, a shift by $\ell$ in the row recurrence contributes $(j)_\ell$ times a polynomial of degree at most $n-\ell$. The shifted binomial leaves $(h+n)_{n-\ell}(a)_{2\ell}(j-1)_{n+3}$ after normalization, up to a power of two. For the $B$ term multiply by the cubic in $s$. For the $N$ term the extra factors have degree at most six and denominator $(j-\ell-1)(j-\ell-2)(j-\ell-3)$, which divides $(j-1)_{n+3}$. These bounds give 252 in both cases. Falling factorials also vanish on unused support.

Support requires $a\ge0$, $h\ge-82$. If $s=a+2h\ge2398$, either $h\ge600$ or $a\ge1200$. At each base we evaluated the triangle of nonnegative offsets with coordinate sum at most 252. Its mixed forward differences give all 32,131 coefficients in the product-binomial basis. Higher total orders vanish.

| Base $(a,h)$ | Row | Positive | Zero | Negative |
|:---|:---:|---:|---:|---:|
| $(0,600)$ | $+$ | 23,217 | 8,914 | 0 |
| $(0,600)$ | $-$ | 23,002 | 9,129 | 0 |
| $(1200,-82)$ | $+$ | 30,459 | 1,672 | 0 |
| $(1200,-82)$ | $-$ | 30,422 | 1,709 | 0 |

At the first base the mixed coefficients of orders $(36,0)$ for plus and $(37,0)$ for minus are positive. If $s$ is odd, use $a=37$ for both signs. If $s$ is even, use $a=36$ for plus and, strictly below the endpoint, $a=38$ for minus. These choices give $h=(s-a)/2\ge600$ and $j=(s+a)/2\le m$ on the respective domains. Each indicated coefficient therefore supplies a strictly positive term. At the endpoint the plus row gives $2K>0$.

**Remaining spans.** For $4\le s\le2397$ set $m_0=\max(665,\lceil(s+36)/2\rceil)$. Of 4,788 sign rows, 4,167 have nonnegative coefficients in the original basis. Translate the other 621 to $m=m_0+y$. Vandermonde's identity gives $b_i=\sum_j c_j\binom{m_0}{j-i}$, all nonnegative. The only zero base values occur in 552 minus rows at $s=2m_0-36$. Each is positive at $m_0+1$. For untranslated rows the least positive index gives the same test. Thus $K>|E|$ for every shorter span. The preceding 36 spans have strict priority by [1]. This proves Theorem 1.

<!-- page -->

## 4. The last gap changes sign at 2,071 arms

Put $E_j=E(m,D-j)$, $g_i=E_{i-1}-E_i$, and $H=g_{36}-g_{35}=2E_{35}-E_{34}-E_{36}$. **Theorem 2.** In the rank-37 regime, the first occurrence of $g_1<\cdots<g_{36}$ is at 2,071 arms. This ordering persists for every larger odd size.

| Arms | $m$ | Exact sign of $H$ | $H$ (rounded) |
|---:|---:|:---:|---:|
| 2,067 | 1,033 | $-$ | $-3.50731018\times10^{-15}$ |
| 2,069 | 1,034 | $-$ | $-6.84353177\times10^{-16}$ |
| 2,071 | 1,035 | $+$ | $+2.11228333\times10^{-15}$ |

At all 370 integers $665\le m\le1034$, exact fractions give $H<0$. With $y=m-1035$, the reduced numerator and denominator have degrees 45 and 49. **All 46 numerator coefficients and all 50 denominator coefficients are positive.** Their leading coefficients are 65,011,712 and 16,777,216. Hence $H>0$ for all $y\ge0$. The first 35 gaps are strictly increasing from 2,011 arms by [1].

For fixed offset, $B=(2m)_{p+3}/p!$. Clear $H$ by $4m(2m)_{39}\prod_{p=34}^{36}(2m+p)^4$. The fixed-offset sum and $U$ give a cleared numerator of degree at most the clearing degree. Consecutive integer values therefore determine it by interpolation. Cancel every shared primitive linear factor and divide out the integer content. The archive gives the reduced power coefficients and exact fractions at all 372 integers $665\le m\le1036$.

**Higher differences.** A positive common denominator for $E_0,\ldots,E_{36}$ is

$$Q=4m\prod_{i=1}^{19}(2m-2i+1)\prod_{i=1}^{18}(m-i)(2m+2i-1)^4(m+i)^4.$$

Exact division verifies that this degree-182 polynomial clears each reduced denominator. For the 35 comparisons $g_{36}-g_i$, for $g_{36}$, and for its 34 right-edge signed differences of orders 2 through 35, the 70 cleared polynomials have 11,936 positive Newton coefficients at their respective first positive integers in the regime. The last three comparison thresholds are 2,011, 2,041 and 2,071 arms. All right-edge bases are $m=665$. For $T_{r,i}=(-1)^{r-1}\Delta^r g_i$, $\Delta g_i=g_{i+1}-g_i$, the relation $T_{r,i}=T_{r,i+1}+T_{r+1,i}$ proves positivity of all 595 entries of orders 2 through 35. The top Newton coefficient of $Q\Delta^{35}g_1$ gives

$$\Delta^{35}g_1\sim\frac{2834847594750497196224846353434619921875}{16\,m^{38}}.$$

<!-- page -->

## 5. Shortest chains on 109 unit arms

The allowed arcs comprise the directed rim, all inward and outward hub spokes, and a fixed subset $S$ of the optional leaf-to-leaf arcs. A state is a spanning, inclusion-minimal strongly connected digraph. A move deletes at most two arcs and may add allowed arcs. The start is the rim plus the two spokes at a specified leaf $b$. The target consists of the two spokes at every leaf.

**Theorem 3.** Every one of the $2^{11663}$ fixed pools has distance 55 for every starting leaf. With $C=108!/2^{54}$, its exact number of shortest chains is

$$N_b(S)=3C+\sum_{(u,v)\in S}w\big((u-b)\bmod109,(v-b)\bmod109\big).$$

All 109 rim arcs must be removed. The lower bound $\lceil109/2\rceil=55$ is attained by the empty-pool construction [6]. There are 110 deletion slots, so a shortest chain introducing an optional arc can introduce just one such arc, once. Its eventual removal and its introduction specify a unique pair $1\le i<j\le55$. Chains avoiding every optional arc contribute $3C$ [6]. Rotating the remaining chains to start at zero proves the sum formula.

| Family at start zero | Labelled arcs |
|:---|---:|
| Incident with start leaf | 214 |
| Forward | 5,671 |
| Interior backward | 5,565 |
| Backward with one boundary contact | 212 |
| Backward with two boundary contacts | 1 |
| **Total** | **11,663** |

The timing formulas [3–5] assign each arc a family and span. The 425 resulting profiles each have $\binom{55}{2}=1485$ timing bins. Multiplicities in the labelled arc table give **17,319,555 bins**, with **16,498,691 positive** and **820,864 zero**. The arc weight is the sum of its timing bins. For example $w(0,2)=C/5778$. A pool consisting of $b\to b+2$ (modulo 109) therefore has $17335C/5778$ shortest chains. For the empty pool $N=3C$, and for the full pool

$$\frac{N}{C}=\frac{4006467075548171841984234109648848775808069381812417}{523848693123491280483575506067215424870279216400}.$$

The supplied code decodes every profile, checks its weight against the labelled arc table, and evaluates a chosen pool. Separate checks recover all 105 interior-span weights from $E$, enumerate all 45 single-arc timing bins on the five-arm graph, and replay published full-pool results for odd sizes 5 through 15 and for 107 arms. The 109-arm counts are evaluations of the timing theorems.

<!-- page -->

## 6. Ranking calculation and forecast comparison

The finite table ranks every span at all 372 odd sizes from 1,329 to 2,071 arms and records the first 38 places. All 37 ranks in the v2.86 table agree on the 342 common sizes, including the 341 from 1,331 to 2,011 arms.

For a fast calculation of all $N_s$, write $Y=x(2+x)$ and $M_b=\sum_{j=4}^m\binom mj j^bY^j$ ($b=1,2$). Compute the moments from $mY(1+Y)^{m-1}$ and its sum with $m(m-1)Y^2(1+Y)^{m-2}$, subtracting the terms with $j<4$. Then, for $s\ge9$, $N_s/(s-2)=[x^s]G$, where

$$(2+x)^5G=\sum_{\ell=2}^4 2^{4-\ell}x^\ell\big[(2+x)(A_\ell M_2+(B_\ell\ell+C_\ell)M_1)+B_\ell x(M_2-4M_1)\big].$$

The triples $(A_\ell,B_\ell,C_\ell)$ are $(1,4,-10)$, $(0,8,-16)$ and $(0,4,-11)$ in order of increasing $\ell$. Indeed summing $2^{j-h}\binom{j-4}{h-\ell}x^{j+h}$ over $h$ gives $2^{4-\ell}x^{j+\ell}(2+x)^{j-4}$. The extra linear factor $A_\ell j+B_\ell h+C_\ell$ gives the displayed moments by differentiation of the $h$-generating factor. Since $1+Y=(1+x)^2$, binomial rows and triangular division by $(2+x)^5$ suffice. This calculation also reproduces all 372 exact fractions in the last-gap table. Direct summation in the original binomial basis checks the top 38 at $m=664,665,1005,1035$.

**Recorded forecasts.** For $r=37$, $\lfloor(91r-42)/5\rfloor$ and $\lfloor(164r-81)/9\rfloor$ give the observed $m=665$. The rule $\lfloor(200r-86)/11\rfloor$ gives 664. For $g=36$, $\lfloor(88g-63)/3\rfloor$ and $\lfloor(323g-239)/11\rfloor$ give the observed 1,035. The rule $\lfloor(293g-200)/10\rfloor$ gives 1,034. Over $g=13,\ldots,36$ the main, $293/10$ and $323/11$ rules score 24/24, 19/24 and 20/24. The 46/50 coefficient-count forecast also agrees. These scores apply to the tested interval.

## References

[1] K. Okino (2026). GST v2.86. The Exact 1,293-Arm Threshold for the Thirty-Sixth-Largest Interior Backward-Chord Error and Shortest-Chain Counts for Every 107-Arm Pool. Zenodo. DOI 10.5281/zenodo.24702820.

[2] K. Okino (2026). GST v2.49. A Sharp Uniform Correction for Interior Backward-Chord Errors and Shortest-Chain Counts for Every Thirty-Three-Arm Pool. Zenodo. DOI 10.5281/zenodo.24584642.

[3] K. Okino (2026). GST v2.42. A Single Sum and a Mixed-Difference Formula for Interior Backward Chords, with Counts for Every Nineteen-Arm Pool. Zenodo. DOI 10.5281/zenodo.24581466.

[4] K. Okino (2026). GST v2.41. Timing Formulas for Backward Chords with One Boundary Contact and Shortest-Chain Counts for Every Seventeen-Arm Pool. Zenodo. DOI 10.5281/zenodo.24581213.

[5] K. Okino (2026). GST v2.40. A Finite Sum for Backward-Chord Weights and Shortest-Chain Counts for Every Pool on Odd Unit-Arm Stars. Zenodo. DOI 10.5281/zenodo.24579558.

[6] K. Okino (2026). GST v2.37. Counting Shortest Chains on Odd Unit-Arm Stars, with Exact Weights for Seven and Nine Arms. Zenodo. DOI 10.5281/zenodo.24575476.

© 2026 Koji Okino. CC BY 4.0.

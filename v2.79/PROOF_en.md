# The Exact 1,039-Arm Threshold for the Twenty-Ninth-Largest Interior Backward-Chord Error and Shortest-Chain Counts for Every Ninety-Three-Arm Pool

Koji Okino · SD Lab LLC · Generative Structural Theory v2.79  
2026-12-01 · ORCID 0009-0003-9273-9813 · DOI 10.5281/zenodo.24650758

## 1. The change at twenty-ninth place

**Theorem 1.** Let $k=2m+1$ be the number of unit arms and $D=2m-3$ the largest interior span. For every odd $k\ge1039$, the 29 largest absolute discrepancies occur uniquely at the spans $D,D-1,\ldots,D-28$, in this order. The threshold is sharp.

| Arms | Spans at ranks 1–28 | Rank 29 | Rank 30 |
|---:|:---|---:|---:|
| 1,037 | 1,033 down to 1,006 | 2 | 1,005 |
| 1,039 | 1,035 down to 1,008 | 1,007 | 2 |

Label the leaves cyclically. Start from their directed cycle and the two spokes at a prescribed leaf. The target has both spokes at every leaf. Each move deletes at most two arcs and adds allowed arcs. Each state spans all vertices and is inclusion-minimal strongly connected. The spokes and initial cycle arcs are always allowed. The fixed pool selects other directed arcs between distinct leaves.

Rotate the start to zero. An interior backward chord $u\to v$ has $2\le v<u\le k-2$. Write $d=u-v$, $s=d+3$, $t=s/(2m)$ and $C=(2m)!/2^m$. Divide the number of shortest chains using that chord by $C$ to obtain its normalized weight $R$. With the first-order approximation $F$ [3] and correction $A$ [2], define

$$F=\frac23-\frac4{(d+2)(d+3)}+\frac{d+4}{4m(d+2)},\qquad Z=2m(F-R),$$

$$A=\frac{t^2}{(2-t)^2}-\frac1m\left(\frac{t(48-44t+6t^2-t^3)}{4(2-t)^4}+\tfrac12\mathbf1_{s=4}\right),\qquad E=A-Z.$$

Ranks count each span once. Exact comparison of $|E|$ over every span gives the boundary table. The two plots show where the relevant differences change sign.

![Figure 1. Left, the rank-29 candidate against span two. Right, the last gap against the preceding gap. Points are evaluated at odd arm counts.](figures/crossover.png)

## 2. Clearing the two endpoint inequalities

Put $K=E(m,D-28)$, $B=s(s-1)(s-2)\binom{2m}{s}$ and $N=BZ$. For a fixed offset $p$, substitute $s=2m-p$. Let $j=m-i$, $a=p-2i$, $q=s-2-j$ and $(w_0,w_1,w_2)=(a+5q,8q,4q-3)$. Complementing the lower binomial index in the Newton expansion of $N$ [1, §2] gives

$$N=\sum_{i=0}^{\lfloor p/2\rfloor}\binom mi 2^a j(s-2)\sum_{e=0}^2 w_e\binom{j-4}{p-2-2i+e}.$$

An out-of-range index contributes zero. At $p=28$ and $m\ge19$, the 15 terms give the reduced fraction

$$K=\frac{P(m)}{4mL(m)},\qquad L=(m+14)^4(2m-29)\prod_{i=1}^{14}(m-i)(2m-2i+1).$$

The integer polynomial $P$ has degree 32 and leading coefficient 147,456. Its constant term and the endpoint limit are

$$P(0)=-20731514206024437883651584000000,\qquad \lim_{m\to\infty}m^2K=\frac98.$$

The program **endpoint.py** derives the rational function and checks the polynomial used in **runner.py**.

For $4\le s\le2m-28$, put $w=4m-s$, $U=4mw^4A$ and $X=(2m-s)_{28}$, where $(x)_r$ denotes a falling factorial. Both signs have the same positive multiplier for $m\ge519$:

$$V_\pm=X\{Pw^4B\ \pm L(UB-4mw^4N)\}=4mLw^4BX(K\pm E).$$

At fixed $s$ write $V_\pm=\sum_j c_j^\pm\binom mj$. Put $a=2j-s$, $h=s-j$ and $q=h-2$. The coefficient of $B$ on its support is $s(s-1)(s-2)2^a\binom jh$. For $s\ge9$ the coefficient of $N$ is $2^a j(s-2)\sum_{e=0}^2w_e\binom{j-4}{q-e}$. The nonzero exceptional coefficients are listed as pairs of index and value.

| $s$ | Pairs |
|---:|:---|
| 4 | $(2,-12), (3,-48)$ |
| 5 | $(3,54)$ |
| 6 | $(3,12), (4,128)$ |
| 7 | $(4,320), (5,600)$ |
| 8 | $(4,120), (5,1800), (6,2304)$ |

Multiplication by $\alpha m+\beta$ sends a row $b_j$ to $(\alpha j+\beta)b_j+\alpha j b_{j-1}$. Applying this rule to $B,N$ constructs both rows and includes the separate $s=4$ correction.

## 3. Positivity on the unbounded domain

The multipliers of $B,N$ have total degree at most $n=33+5+28=66$ in $m,s$. By induction over the linear factors, a shift of $\ell$ indices in the recurrence contributes $(j)_\ell$ times a polynomial of degree at most $n-\ell$. Use the common scaling factor

$$M=\frac{2^{2n}(h+n)!\,a!\,(j-1)_{n+3}}{2^a j!}.$$

Apart from the shift polynomial and constant powers of two, the terms from $B$ and $N$ then have factors, respectively,

$$s(s-1)(s-2)(h+n)_{n-\ell}(a)_{2\ell}(j-1)_{n+3},$$

$$(s-2)w'_e(h+n)_{n+2-\ell+e}(a)_{2\ell+2-e}
\frac{(j-1)_{n+3}}{(j-\ell-1)(j-\ell-2)(j-\ell-3)},$$

where $w'_e$ is evaluated at $j-\ell$. The three denominator factors cancel because $0\le\ell\le n$. The falling factorials vanish outside the binomial support. On the quadrants below, $Mc_j^\pm$ thus agrees with a polynomial in $a,h$ of total degree at most $3n+6=204$.

**Large spans.** On the support $a\ge0$, $h\ge-66$. For $s\ge1598$ and $h\le399$, $a=s-2h\ge800$. The northeast quadrants with corners $(0,400)$ and $(800,-66)$ cover the support, with $M>0$ on both. At each corner and sign, mixed forward differences on a $205\times205$ grid give the product-binomial coefficients. Of the 168,100 coefficients, 70,380 are positive and 97,720 vanish. Nonnegativity follows on both integer quadrants.

At $(0,400)$ the coefficients of orders $(28,0)$ for plus and $(29,0)$ for minus are positive. For odd $s$ use $a=29$ for both signs. For even $s$ use $a=28$ for plus and, strictly below the endpoint, $a=30$ for minus. These choices give $h=(s-a)/2\ge400$ and $j=(s+a)/2\le m$, so the witness multiplies a positive $\binom mj$. At the even endpoint the plus witness proves $2K>0$.

**Small spans.** For $4\le s\le1597$, let $m_0=\max(519,\lceil(s+28)/2\rceil)$. At $m=m_0+y$ the coefficient of $\binom yi$ is $\sum_{j\ge i}c_j^\pm\binom{m_0}{j-i}$. Across the 1,594 spans, 2,758,920 coefficients are positive and 6,670 vanish. The constant term is zero only for minus at $s=2m_0-28$, where the linear coefficient is positive.

Hence $K>0$ and $|E|<K$ at every shorter span. Against the 28 longer spans, strict ordering follows from [1]. The boundary at 1,037 proves sharpness. The leading 29 widths agree with the predecessor's table at all 253 odd sizes from 1,039 through 1,543.

## 4. The 28 adjacent gaps

Set $E_j=E(m,D-j)$, $g_i=E_{i-1}-E_i$ for $1\le i\le28$, and $\Delta g_i=g_{i+1}-g_i$. All endpoint errors in Theorem 1 are positive.

**Theorem 2.** Among odd $k\ge1039$, the first size with $g_1<\cdots<g_{28}$ is 1,601. This order persists. On the same domain all 351 quantities $T_{r,i}=(-1)^{r-1}\Delta^r g_i$ are strictly positive for $2\le r\le27$ and $1\le i\le28-r$.

For all 281 integers $519\le m\le799$, exact comparison gives $g_{28}<g_{27}$. With $m=800+y$, the reduced fraction for $g_{28}-g_{27}=2E_{27}-E_{26}-E_{28}$ has 38 positive numerator coefficients and 42 positive denominator coefficients in ordinary powers of $y$. The leading coefficients are 4,063,232 and 1,048,576. Thus $g_{28}>g_{27}$ for all $y\ge0$. The preceding 27 gaps increase strictly from 1,543 arms [1].

Let $Q$ be the least common denominator of $E_0,\ldots,E_{28}$ over $\mathbb Z[m]$. It has degree 142, leading coefficient $2^{73}$, and is positive on the domain:

$$Q=4m(2m-29)\prod_{i=1}^{14}(m-i)(2m-2i+1)(m+i)^4(2m+2i-1)^4.$$

The table gives the first odd size from which $g_{28}>g_i$ persists within $k\ge1039$.

| $i$ | 1–8 | 9 | 10 | 11 | 12 | 13 | 14 |
|:---|---:|---:|---:|---:|---:|---:|---:|
| Arms | 1,039 | 1,057 | 1,089 | 1,119 | 1,151 | 1,181 | 1,213 |
| $i$ | 15 | 16 | 17 | 18 | 19 | 20 | 21 |
| Arms | 1,243 | 1,273 | 1,303 | 1,333 | 1,363 | 1,393 | 1,423 |
| $i$ | 22 | 23 | 24 | 25 | 26 | 27 |  |
| Arms | 1,453 | 1,483 | 1,513 | 1,543 | 1,571 | 1,601 |  |

At each stated base $m=(k-1)/2$, all Newton coefficients of $Q(g_{28}-g_i)$ are positive. At each earlier integer down to 519 its value is negative. At base 519 all coefficients of $Qg_{28}$ and each rightmost $QT_{r,28-r}$ are positive as well. The 54 polynomials have 7,156 positive coefficients. Descending through the orders, use $T_{r,i}=T_{r,i+1}+T_{r+1,i}$ to propagate positivity from right to left. The degree-112 numerator $QT_{27,1}$ gives

$$\Delta^{27}g_1\sim\frac{345863805611283765439336828125}{32m^{30}}.$$

## 5. Shortest chains on 93 arms

**Theorem 3.** For all $2^{8463}$ fixed pools and every prescribed starting leaf, the shortest distance on 93 arms is 47. Write $C=92!/2^{46}$. For start $b$ and pool $S$, the number of shortest chains is

$$N_b(S)=3C+\sum_{(u,v)\in S}w\big((u-b)\bmod93,(v-b)\bmod93\big),$$

where **weights.tsv** gives $w$ at start zero. All 93 initial cycle arcs must be deleted. The deletion budget gives the lower bound of 47 moves, attained by the empty-pool construction [5]. A shortest chain has only 94 deletion slots. Each optional arc used must be removed before the target. The $3C$ empty-pool chains [5] and the classes using one optional arc are disjoint. Rotation gives the displayed formula.

At start zero there are 182 incident arcs, 4,095 forward arcs, 4,005 interior backward arcs, 180 backward arcs touching one boundary and one touching both. Each has $\binom{47}{2}=1081$ introduction–removal pairs. The 9,148,503 entries of **timing.tsv** include zeros. Each arc sum reproduces its weight. Every backward-arc bin agrees with a paired-slot enumeration [4]. For the empty and full pools,

$$N_b(\varnothing)=3C,\qquad \frac{N_b(S_{\rm full})}{C}=\frac{1344127913926522491622662547075028453797}{242840874371970407662066835779081200}.$$

**Graph-state check.** A separate reachability and arc-minimality computation checks the $(1,2)$ bin for every arc, all bins for $0\to x$ and $(93-x)\to0$ at $2\le x\le12$, and the first three bins at eight other arcs. All $8463+22(1081-1)+8(3-1)=32239$ distinct bins agree, as do all 2,370 bins on 5, 7, 9 and 11 arms. First-cut weights recover all 5,260 discrepancies across the four boundary stars. The supplement gives six exact pool totals and regeneration records for all eleven numerical tables.

## References

[1] Okino, K. (2026). Generative Structural Theory v2.78 — The Exact 1,003-Arm Threshold for the Twenty-Eighth-Largest Interior Backward-Chord Error and Shortest-Chain Counts for Every Ninety-One-Arm Pool. Zenodo. <https://doi.org/10.5281/zenodo.24629463>

[2] Okino, K. (2026). Generative Structural Theory v2.49 — A Sharp Uniform Correction for Interior Backward-Chord Errors and Shortest-Chain Counts for Every Thirty-Three-Arm Pool. Zenodo. <https://doi.org/10.5281/zenodo.24584642>

[3] Okino, K. (2026). Generative Structural Theory v2.46 — A Uniform Sign Theorem for the First-Order Error of Interior Backward Chords and Shortest-Chain Counts for Every Twenty-Seven-Arm Pool. Zenodo. <https://doi.org/10.5281/zenodo.24583212>

[4] Okino, K. (2026). Generative Structural Theory v2.40 — A Finite Sum for Backward-Chord Weights and Shortest-Chain Counts for Every Pool on Odd Unit-Arm Stars. Zenodo. <https://doi.org/10.5281/zenodo.24579558>

[5] Okino, K. (2026). Generative Structural Theory v2.37 — Counting Shortest Chains on Odd Unit-Arm Stars, with Exact Weights for Seven and Nine Arms. Zenodo. <https://doi.org/10.5281/zenodo.24575476>

© 2026 Koji Okino · CC BY 4.0.

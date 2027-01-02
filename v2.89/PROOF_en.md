# Generative Structural Theory v2.89 — Eventual Ordering of the Longest Spans at Every Fixed Rank and Shortest-Chain Counts for Every 113-Arm Pool

Koji Okino · SD Lab LLC · ORCID 0009-0003-9273-9813  
2 December 2026 · [DOI 10.5281/zenodo.24707392](https://doi.org/10.5281/zenodo.24707392)

**Abstract.** Fix any positive rank $r$. On every sufficiently large odd unit-arm star, the $r$ longest interior backward-chord spans are exactly the top $r$ spans by absolute error, in descending order of span. We prove a lower bound for the loss in absolute error at every distance from the longest span. Its limiting slope is optimal. For 113 arms, the shortest distance is 57 from every prescribed start and for every fixed pool. We give all 12,543 optional-arc weights and all 20,018,628 introduction–removal counts in a lossless representation.

**Keywords.** Generative Structural Theory, digraph reconfiguration, minimally strongly connected digraphs, interior backward chords, fixed-rank stabilization, uniform error bounds, finite differences, shortest-chain enumeration.

## 1. Ranking the spans

Let $k=2m+1$. Number the leaves in the direction of the rim, starting at the prescribed leaf 0. An interior backward chord $u\to v$ has $2\le v<u\le k-2$. Its span is $d=u-v$, with $1\le d\le D=2m-3$. Each distinct span enters the ranking once. Write $s=d+3$, $t=s/(2m)$ and $p=D-d=2m-s$. The single-chord weight divided by $C=(2m)!/2^m$ is $R$. In the notation of [1, 2], put

$$F=\frac23-\frac4{(d+2)(d+3)}+\frac{d+4}{4m(d+2)},\qquad Z=2m(F-R),$$

$$A=\frac{t^2}{(2-t)^2}-\frac1m\left(\frac{t(48-44t+6t^2-t^3)}{4(2-t)^4}+\frac{\mathbf1_{s=4}}2\right),\qquad E_p=A-Z.$$

**Theorem 1 (every fixed rank).** For each integer $r\ge1$, there is an odd $K(r)$ such that, for every odd $k\ge K(r)$, the spans with the $r$ largest values of $|E_p|$ are, in strict order, $D,D-1,\ldots,D-r+1$.

The rank-38 result in [1] gives the exact threshold 1,367 arms for that rank. Theorem 1 establishes existence at arbitrary fixed rank. The proof treats offsets growing with the number of arms by one inequality.

<!-- page -->
## 2. A uniform bound and the finite reduction

**Theorem 2 (loss from the longest span).** For every integer $m\ge128$ and every $0\le p\le 2m-4$,

$$E_0-|E_p|\ \ge\ \frac{p}{8m^2(m+5)},\qquad E_0=\frac9{4m(2m-1)}.\tag{1}$$

Sections 3 and 4 prove (1) by an integer coefficient certificate. The baseline $m=128$ specifies the range of this bound. The individual settling thresholds can depend on $r$.

**Proof of Theorem 1.** Put $q=r-1$ and $P=36q+1$. For each fixed $p$, the expansion in [1, §6] gives

$$E_p=\frac9{8m^2}+\frac{9-72p}{16m^3}+O_p(m^{-4}).\tag{2}$$

Consequently the finite list $E_0,\ldots,E_{P-1}$ is eventually positive and strictly decreasing. For $P=1$ only positivity is required. In particular,

$$m^3(E_0-E_q)\ \longrightarrow\ \frac{9q}{2},\qquad
\frac{Pm}{8(m+5)}\ \longrightarrow\ \frac{9q}{2}+\frac18.$$

Choose an integer $m\ge128$ sufficiently large that the full finite list exists, has that order, and the first expression is strictly smaller than the second. These properties hold for all larger $m$. For every remaining admissible $p\ge P$, inequality (1) gives

$$m^3(E_0-|E_p|)\ \ge\ \frac{pm}{8(m+5)}
\ \ge\ \frac{Pm}{8(m+5)}\ >\ m^3(E_0-E_q).$$

Thus $|E_p|<E_q$. Offsets $q<p<P$ were already compared within the finite list. This proves the asserted strict rankings. The admissible odd thresholds form a nonempty set and hence have a least member. No numerical formula for that member is needed. $\square$

**Sharp limiting slope.** Let $c_m$ be the minimum of $m^3(E_0-|E_p|)/p$ over all nonzero admissible offsets. By (1), $c_m\ge m/[8(m+5)]$. Span two has $p=2m-5$ and $E_{2m-5}=-7/(8m^2)+O(m^{-3})$ by the $s=5$ row below. Since $m^2E_0\to9/8$, the quotient at span two tends to $1/8$. Hence $c_m\to1/8$. This establishes optimality of the limiting coefficient for inequalities linear in $p$ over the whole span range.

<!-- page -->
## 3. Clearing the two inequalities

Let $w=4m-s$, $B=s(s-1)(s-2)\binom{2m}{s}$, $N=BZ$ and $U=4mw^4 A$. Explicitly,

$$U=4ms^2w^2-s\big[48(2m)^3-44s(2m)^2+6s^2(2m)-s^3\big]-2\mathbf1_{s=4}w^4.$$

For fixed $s$, use the basis $\binom mj$. Write $a=2j-s$, $h=s-j$, $q'=h-2$. The coefficient of $B$ is $s(s-1)(s-2)2^a\binom jh$, by extracting the coefficient of $x^s$ in $(1+2x+x^2)^m$. For $s\ge9$, the exact row for $N$ from [1, §2] is

$$2^a j(s-2)\sum_{e=0}^{2} w_e\binom{j-4}{q'-e},
\qquad (w_0,w_1,w_2)=(a+5q',8q',4q'-3).$$

The input rows vanish outside $\lceil s/2\rceil\le j\le s$. Binomial coefficients outside their support are zero. For $4\le s\le8$ the nonzero coefficients of $N$ are the following pairs $(j,c_j)$.

| $s$ | Coefficients | $s$ | Coefficients |
|---:|:---|---:|:---|
| 4 | $(2,-12),(3,-48)$ | 7 | $(4,320),(5,600)$ |
| 5 | $(3,54)$ | 8 | $(4,120),(5,1800),(6,2304)$ |
| 6 | $(3,12),(4,128)$ | | |

At $s=2m$ only $j=m$ contributes in evaluating $N$. This gives $Z=(4m-11)/[2(2m-1)]$ and $A=1-9/(4m)$, so $A-Z=E_0$ as in (1).

The common multiplier $8m^2(m+5)(2m-1)w^4B$ is positive on the stated domain. Applied to $E_0-p/[8m^2(m+5)]\pm E_p$, it gives the fixed-$s$ polynomials

$$V_\pm=\big[18m(m+5)-(2m-1)p\big]w^4B
\ \pm\ 2m(m+5)(2m-1)(UB-4mw^4N).\tag{3}$$

The multiplier of each input row $B,N$ has total degree at most $n=8$ in $m,s$. At fixed $s$, $V_\pm$ therefore have degree at most $s+8$ in $m$. Multiplication by $\alpha m+\beta$ sends row $c_j$ to $(\alpha j+\beta)c_j+\alpha j c_{j-1}$. This yields the rows of (3), with $a\ge0$ and $h\ge-8$ throughout their support.

<!-- page -->
## 4. One certificate for all moving spans

Let $(x)_b=x(x-1)\cdots(x-b+1)$ and $(x)_0=1$. For $s\ge126$ the support lies in the union of two integer quadrants with bases $(a,h)=(0,32)$ and $(64,-8)$: if $a\le63$ and $h\le31$, then $s=a+2h\le125$. On either quadrant $j=a+h$ is large enough for the following multiplier to be positive:

$$M=\frac{2^{2n}(h+n)!\,a!\,(j-1)_{n+3}}{2^a j!},\qquad n=8.$$

**Polynomial degree.** A shift by $\ell$ rows in multiplication by a degree-$n$ polynomial contributes $(j)_\ell$ times a polynomial of degree at most $n-\ell$ in $j,s$. This follows by induction using the row recurrence in §3. Write $a'=a-2\ell$, $h'=h+\ell$, $j'=j-\ell$. After multiplying by $M$, the shifted binomial $2^{a'}\binom{j'}{h'}$ together with $(j)_\ell$ contributes

$$2^{2n-2\ell}(h+n)_{n-\ell}(a)_{2\ell}(j-1)_{n+3}.$$

For $B$ the extra factor is cubic in $s$. For $N$ the extra factor, relative to $2^{a'}\binom{j'}{h'}$, has numerator of degree at most six and denominator $(j'-1)(j'-2)(j'-3)$. Indeed its numerator is $(s-2)(h')_2$ times

$$(a'+5q')(a')_2+8(q')^2a'+(4q'-3)(q')_2,\qquad q'=h'-2.$$

The denominator divides $(j-1)_{n+3}$. If $a'<0$ or $h'<0$, the corresponding falling factorial vanishes. The normalized row is therefore a polynomial of total degree at most $3n+6=30$ on both quadrants.

**Integer signs.** Grid values at $u,v\ge0$ with $u+v\le30$ determine all 496 coefficients. The basis functions are
$$\binom{u}{i}\binom{v}{j},\qquad i,j\ge0,\quad i+j\le30.$$
Their coefficients are the mixed forward differences at the base. The archive stores every coefficient. The counts are:

| Base $(a,h)$ | $V_+$ positive | $V_+$ zero | $V_-$ positive | $V_-$ zero |
|:---|---:|---:|---:|---:|
| $(0,32)$ | 432 | 64 | 403 | 93 |
| $(64,-8)$ | 378 | 118 | 377 | 119 |

Consequently every normalized entry is nonnegative on the integer quadrants. Summing the original rows against $\binom mj\ge0$ gives $V_\pm\ge0$. For $4\le s\le125$, both sign polynomials are expanded in $\binom{m-128}{i}$ through degree $s+8$. All 244 rows have nonnegative coefficients and positive constant terms. The verifier computes these coefficients both by exact evaluation and by translating the rows of §3. This proves (1). $\square$

<!-- page -->
## 5. Shortest chains on 113 unit arms

A state is a spanning inclusion-minimal strongly connected digraph. A move between distinct states deletes at most two arcs and may simultaneously add allowed arcs. The allowed arcs are the directed rim, the inward and outward hub spokes, and a fixed pool $S$ of optional arcs between distinct leaves excluding rim arcs. The start contains the rim and the two spokes at a prescribed leaf $b$. The target consists of both spokes at every leaf. We count state sequences.

**Theorem 3.** On 113 unit arms the distance is 57 for every $b$ and every $S$. Let $C=112!/2^{56}$. With coordinates modulo 113, the exact number of shortest chains is

$$N_b(S)=3C+\sum_{(u,v)\in S} w\big((u-b)\bmod 113,(v-b)\bmod 113\big).$$

The 113 rim arcs must all be deleted, and two deletions per move require at least 57 moves. The empty-pool construction [3, Thm. 1] attains this bound. A shortest chain has at most 114 deletions. An optional arc introduced during the chain must also be removed. This uses the only spare deletion slot, so each chain using any optional arc uses exactly one, during one interval. The other chains contribute $3C$ by [4, Thm. 1]. Rotation and the disjoint singleton-arc classes give the formula [4, Thm. 2].

| Family at start zero | Labelled arcs | Timing profiles |
|:---|---:|---:|
| Incident with the starting leaf | 222 | 111 |
| Forward | 6,105 | 110 |
| Interior backward | 5,995 | 109 |
| Backward, one boundary contact | 220 | 110 |
| Backward, two boundary contacts | 1 | 1 |
| **Total** | **12,543** | **441** |

For each arc, its weight is the sum of the bins $1\le i<j\le57$ counting introduction at move $i$ and removal at move $j$. Applying the timing formulas [5–9] gives 1,596 bins per arc, hence 20,018,628 labelled bins. **19,102,383 are positive and 916,245 are zero.** The table and rotation give the count for every one of the $2^{12543}$ pools and every starting leaf.

For a single arc $b\to b+2$, the weight is $C/6216$, giving $18649C/6216$ shortest chains. The empty pool gives $3C$ and the full pool gives

$$\frac{N_b(S_{\mathrm{full}})}{C}=\frac{121829710167655589261236041546237432177925932022293553}{14803576031600883222554374486269828488000853411600}.$$

<!-- page -->
## 6. Reproducing the results

From the extracted archive run **python scripts/verify.py** with Python 3.9 or later and Node.js 18 or later. It verifies member hashes and runs the checks sequentially. The inputs and programs are bundled.

**Rank certificate.** The two quadrant grids are computed in integer arithmetic. A separate evaluation at consecutive values of $m$ reproduces both cleared binomial-basis rows for every $4\le s\le125$. This includes both triangular grids. The generating-function implementation in [1, §7] also gives a direct numerical cross-check of (1) at all 5,823 spans for $m=128,129,191,256,511,683,1024$.

**Arc and timing data.** The arc table records the family, span and weight of each labelled arc. The pair (family, span) identifies its timing profile. The encoder checks reconstruction of every profile bin against the timing formulas. The decoder sums the bins and checks all labelled weights. Further checks recover the 109 interior-span weights from the chord-error formula, compare all 45 single-arc timing bins with state enumeration on five arms, and reproduce the full-pool totals for odd sizes 5 through 15. The release replay regenerates both 111-arm TSVs and compares their bytes directly with the corresponding members of the v2.88 distribution.

The canonical 113-arm timing TSV has 20,018,628 data rows and occupies 3,361,073,280 bytes. Its SHA-256 is given in `data/expanded.json`. Default verification streams the rows without writing the expanded file. To evaluate a specific fixed pool from an arc list, see `README.md`.

## References

[1] Okino, K. (2026). Generative Structural Theory v2.88. The Exact 1,367-Arm Threshold for the Thirty-Eighth-Largest Interior Backward-Chord Error and Shortest-Chain Counts for Every 111-Arm Pool. Zenodo. [DOI 10.5281/zenodo.24707377](https://doi.org/10.5281/zenodo.24707377).

[2] Okino, K. (2026). Generative Structural Theory v2.49. A Sharp Uniform Correction for Interior Backward-Chord Errors and Shortest-Chain Counts for Every Thirty-Three-Arm Pool. Zenodo. [DOI 10.5281/zenodo.24584642](https://doi.org/10.5281/zenodo.24584642).

[3] Okino, K. (2026). Generative Structural Theory v2.36. Optimal Reconfiguration on Unit-Arm Stars and Shortest-Chain Counts for Every Five-Arm Pool. Zenodo. [DOI 10.5281/zenodo.24575464](https://doi.org/10.5281/zenodo.24575464).

[4] Okino, K. (2026). Generative Structural Theory v2.37. Counting Shortest Chains on Odd Unit-Arm Stars, with Exact Weights for Seven and Nine Arms. Zenodo. [DOI 10.5281/zenodo.24575476](https://doi.org/10.5281/zenodo.24575476).

[5] Okino, K. (2026). Generative Structural Theory v2.38. Closed-Form Weights for Leaf Arcs at the Prescribed Start and Shortest-Chain Counts for Every Eleven-Arm Pool. Zenodo. [DOI 10.5281/zenodo.24579502](https://doi.org/10.5281/zenodo.24579502).

[6] Okino, K. (2026). Generative Structural Theory v2.39. Shortest-Chain Weights for Forward Chords on Odd Unit-Arm Stars, with Counts for Every Thirteen-Arm Pool. Zenodo. [DOI 10.5281/zenodo.24579536](https://doi.org/10.5281/zenodo.24579536).

[7] Okino, K. (2026). Generative Structural Theory v2.40. A Finite Sum for Backward-Chord Weights and Shortest-Chain Counts for Every Pool on Odd Unit-Arm Stars. Zenodo. [DOI 10.5281/zenodo.24579558](https://doi.org/10.5281/zenodo.24579558).

[8] Okino, K. (2026). Generative Structural Theory v2.41. Timing Formulas for Backward Chords with One Boundary Contact and Shortest-Chain Counts for Every Seventeen-Arm Pool. Zenodo. [DOI 10.5281/zenodo.24581213](https://doi.org/10.5281/zenodo.24581213).

[9] Okino, K. (2026). Generative Structural Theory v2.42. A Single Sum and a Mixed-Difference Formula for Interior Backward Chords, with Counts for Every Nineteen-Arm Pool. Zenodo. [DOI 10.5281/zenodo.24581466](https://doi.org/10.5281/zenodo.24581466).

© 2026 Koji Okino · Creative Commons Attribution 4.0 International.

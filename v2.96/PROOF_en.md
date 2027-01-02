# Generative Structural Theory v2.96 — Frequencies and Multiplicities of Increment Patterns in the Least Stabilization Threshold and Shortest-Chain Counts for Every 127-Arm Pool

Koji Okino · SD Lab LLC · ORCID 0009-0003-9273-9813  
3 December 2026 · DOI 10.5281/zenodo.24715604

**Abstract.** For every fixed length $h$, the $h+1$ recurring patterns of threshold increments have just two or three distinct limiting frequencies. We give the number of patterns at each frequency by applying the classical three-distance theorem to the GST circle partition. We also prove $K(46)=1657$ and count shortest chains for every fixed pool of optional arcs on 127 arms.

## 1. How many patterns share a frequency?

Label the leaves of a unit-arm star $0,\ldots,2m$ in rim order. An interior backward chord $u\to v$ satisfies $2\le v<u\le 2m-1$. Its span is $d=u-v$, with maximum $D=2m-3$. Rank each distinct span once by decreasing absolute error $|E_{D-d}|$ as defined in §3. Let $K(r)$ be the least odd size from which the $r$ longest spans occupy the top $r$ places in strictly decreasing order of span at every odd size. Missing spans and ties in required comparisons fail the test.

Eventually $K(r+1)-K(r)$ is 36 or 38 [1]. Encode these increments by 0 and 1, respectively. Put $\alpha=(\lambda-36)/2$, where $\lambda$ is the unique positive root of
$$x^6-30x^5-232x^4-2x^3-61x^2-24x-4=0.$$
The root lies between 36.3799337236384 and 36.3799337236385. A rational root would be an integer, so $\alpha$ is irrational.

**Theorem 1.** Fix an integer $h\ge1$. Among the reduced fractions in $[0,1]$ with denominator at most $h$, take the largest below $\alpha$ and the smallest above it. Write them as $a/b<\alpha<c/d$. Set $n=h+1$, $u=b\alpha-a$ and $v=c-d\alpha$. The $n$ recurring words of length $h$ have the following limiting frequencies among all starting ranks.

| Frequency per word | Number of words | Condition for occurrence |
|:---|:---|:---|
| $u$ | $n-b$ | Always |
| $v$ | $n-d$ | Always |
| $u+v$ | $b+d-n$ | $b+d>n$ |

Thus exactly two frequencies occur if $b+d=h+1$, and three otherwise.

<!-- page -->
## 2. Proof by following the circle in order

**From GST to gaps.** By [1, Theorem 1], the cuts $\{-j\alpha\}$, $0\le j\le h$, give one distinct recurring word per half-open interval. Braces denote fractional parts. For $\theta$ in that interval the letters are
$$w_i=\lfloor\theta+i\alpha\rfloor-\lfloor\theta+(i-1)\alpha\rfloor,\qquad 1\le i\le h.$$
Each word has frequency equal to the interval length. Reflection preserves the multiset of lengths, so we can work with $x_j=\{j\alpha\}$. This is the Farey formulation of the three-distance theorem [4, §3]. We give the count directly to specify the indexing.

**Neighbouring fractions.** Start with $0/1,1/1$. While the denominator sum is at most $h$, insert the mediant $(a+c)/(b+d)$ and keep the pair bracketing $\alpha$. Each step preserves $bc-ad=1$ and strictly increases $b+d$. Any fraction $p/q$ strictly inside the pair satisfies
$$q=d(bp-aq)+b(cq-dp)\ge d+b.$$
The mediant is reduced by the determinant identity. At termination the pair is therefore the required one, with $b,d\le h$ and $b+d\ge n$.

**Successors.** For each index $j$, choose the following destination and positive forward distance modulo 1.

| Starting index | Destination index | Distance | Count |
|:---|:---|:---|---:|
| $0\le j<n-b$ | $j+b$ | $u$ | $n-b$ |
| $n-b\le j<d$ | $j+b-d$ | $u+v$ | $b+d-n$ |
| $d\le j<n$ | $j-d$ | $v$ | $n-d$ |

All destinations are in range. Since $du+bv=bc-ad=1$, the listed distances sum to 1, and every distance actually used is less than 1. Each is at least the true next gap at its start. The true gaps also sum to 1, forcing equality at every start. Irrationality excludes $u=v$, and $u+v$ exceeds both. This proves Theorem 1.

**Ten increments.** The neighbours are $1/6$ and $1/5$. The positions below are counted from 1 and specify all occurrences of 38 in a word.

| Positions of 38 | Words | Each frequency | Each share |
|:---|---:|:---|---:|
| 5 alone, 6 alone, or $(i,i+6)$ for $1\le i\le4$ | 6 | $1-5\alpha$ | 5.0166% |
| $(i,i+5)$ for $1\le i\le5$ | 5 | $6\alpha-1$ | 13.9801% |

The exact sum is $6(1-5\alpha)+5(6\alpha-1)=1$. At length nine the sole gap of length $\alpha$ belongs to 000010000. The tenth cut at $2-10\alpha$ splits it into lengths $1-5\alpha$ and $6\alpha-1$, giving the two extensions ending in 0 and 1, respectively.

<!-- page -->
## 3. The exact threshold at rank 46

**Theorem 2.** $K(46)=1657$, an increase of 36 arms from $K(45)=1621$ [1, Theorem 2].

For the rest of the rank calculation use $n=2m$, $s=d+3$, $t=s/n$ and $p=D-d=n-s$. Let $R$ be the weight of an interior backward chord at start zero divided by $n!/2^m$. The weight counts shortest chains using that chord (§6). Put
$$F=\frac23-\frac4{(d+2)(d+3)}+\frac{d+4}{4m(d+2)},\qquad Z=n(F-R).$$
The signed error of the corrected approximation is
$$E_p=\frac{t^2}{(2-t)^2}-\frac1m\left(\frac{t(48-44t+6t^2-t^3)}{4(2-t)^4}+\frac{\mathbf{1}_{s=4}}2\right)-Z.$$

**Exact rows.** Let $w=4m-s$, $B=s(s-1)(s-2)\binom{2m}{s}$, $N=BZ$ and $U=4mw^4(E_p+Z)$. Then
$$E_p=\frac{UB-4mw^4N}{4mw^4B}.$$
For a fixed $s$, expand $B,N$ in the basis $\binom mj$ [3, §2]. Write $a=2j-s$, $b=s-j$, $k=b-2$. The coefficient of $B$ is $s(s-1)(s-2)2^a\binom jb$ on $\lceil s/2\rceil\le j\le s$. For $s\ge9$ the coefficient of $N$ on this support is
$$2^a j(s-2)\left[(a+5k)\binom{j-4}{k}+8k\binom{j-4}{k-1}+(4k-3)\binom{j-4}{k-2}\right].$$
Out-of-range terms vanish. For smaller $s$ the nonzero coefficients of $N$ are given as pairs of index and value.

| $s$ | Pairs $(j,N_j)$ | $s$ | Pairs $(j,N_j)$ |
|---:|:---|---:|:---|
| 4 | $(2,-12),(3,-48)$ | 7 | $(4,320),(5,600)$ |
| 5 | $(3,54)$ | 8 | $(4,120),(5,1800),(6,2304)$ |
| 6 | $(3,12),(4,128)$ | | |

**Boundary witnesses.** The all-span binomial moments [3, §7] give the following exact rankings. The strict prefix counts the longest spans already in their required places. The archive includes the reduced rational differences $|E_{45}|-|E_{D-2}|$.

| Arms | Spans tested | $D-45$ | Candidate rank | Span-two rank | Strict prefix |
|---:|---:|---:|---:|---:|---:|
| 1,655 | 1,651 | 1,606 | 47 | 46 | 45 |
| 1,657 | 1,653 | 1,608 | 46 | 47 | 46 |

Failure at 1,655 proves the lower bound. To prove minimality it remains to cover every odd size from 1,659 onward.

<!-- page -->
## 4. Building the certificate for all larger sizes

Fix $q=45$ and $m\ge829$. We must prove $E_0>E_1>\cdots>E_q>0$ and $E_q>|E_{2m-s}|$ for every $4\le s<2m-q$. Write $(x)_i$ for the falling factorial, with $(x)_0=1$.

**A fixed offset.** For $0\le p\le q$, set $s=2m-p$ in §3 and substitute $j=m-i$. Only $0\le i\le\lfloor p/2\rfloor$ can contribute. Now $a=p-2i$ and complementing the three binomials gives lower indices $a-2,a-1,a$. The binomial $\binom mj$ becomes $\binom mi$. Each term of $N$ is polynomial in $m$ of degree at most $i+3+a\le p+3$. Since $(2m)_{p+3}=p!B$ at this offset, the formula of [2, §2] gives
$$L_p=(2m+p)^4(2m)_{p+3},\qquad P_p=4mL_p E_p,\qquad \deg P_p\le p+8.$$
Thus $P_q$ is recovered exactly from 54 consecutive integer arguments beginning at 829. All denominators are positive on the ray.

**Adjacent comparisons.** For $0\le p<45$, a common denominator for $E_p-E_{p+1}$ is
$$4m(2m)_{p+4}(2m+p)^4(2m+p+1)^4.$$
Both cleared polynomials have degree at most $p+13$. Interpolate the numerator, cancel common linear factors and write $m=829+y$. In every one of the 45 pairs, numerator and denominator have positive constant terms and all remaining coefficients are nonnegative. This proves strict signed order down to $E_q$.

**Comparing both signs.** Put $L=L_q$, $P=P_q$ and $X=(2m-s)_q$. For $4\le s\le2m-q$, multiplication by $4mLw^4BX>0$ turns $E_q\pm E_{2m-s}$ into
$$V_\pm=X\left[Pw^4 B\ \pm\ L(UB-4mw^4N)\right]=\sum_j c_j^\pm(s)\binom mj.$$
The multipliers of $B$ and $N$ have total degree at most $\nu=2q+12=102$ in $m,s$. To compute a row, multiplication by $Am+C$ replaces its coefficient $c_j$ by
$$(Aj+C)c_j+Ajc_{j-1}.$$
This follows from $m\binom mj=j\binom mj+(j+1)\binom m{j+1}$. The initial rows in §3 and this recurrence specify every integer used below. The extra factor $X$ never vanishes on the comparison domain.

<!-- page -->
## 5. Checking the signs on the infinite domain

**Large spans.** Put $a=2j-s$, $b=s-j$, so $j=a+b$. The row support satisfies $a\ge0$, $b\ge-\nu$. If $s=a+2b\ge2398$, then $b\ge600$ or $a\ge1200$. On the two resulting quadrants normalize as in [3, §3] by setting
$$H^\pm(a,b)=c_j^\pm(s)\frac{2^{2\nu}(b+\nu)!\,a!\,(j-1)_{\nu+3}}{2^a j!}.$$
The factor is positive there. A shift by $\ell$ in §4 contributes $(j)_\ell$ times a polynomial of degree at most $\nu-\ell$. After normalization the shifted binomial contributes, up to a power of two,
$$(b+\nu)_{\nu-\ell}(a)_{2\ell}(j-1)_{\nu+3}.$$
For $B$ the remaining factor has degree three. For $N$, division by the shifted binomial leaves a numerator of degree at most six over $(j-\ell-1)_3$, which cancels against $(j-1)_{\nu+3}$. The falling factorials vanish outside the original support. In either case the total degree is at most $3\nu+6=312$.

At each base take mixed forward differences of orders $(i,k)$ with $i+k\le312$. These $\binom{314}{2}=49{,}141$ entries per sign are all coefficients of the Newton expansion in the products $\binom{a-a_0}i\binom{b-b_0}k$. The products are nonnegative at integer points in the quadrant.

| Base $(a_0,b_0)$ | Sign | Positive | Zero | Negative |
|:---|:---:|---:|---:|---:|
| $(0,600)$ | $+$ | 35,508 | 13,633 | 0 |
| $(0,600)$ | $-$ | 35,242 | 13,899 | 0 |
| $(1200,-102)$ | $+$ | 46,860 | 2,281 | 0 |
| $(1200,-102)$ | $-$ | 46,814 | 2,327 | 0 |

At the first base the first positive horizontal orders are 45 for plus and 46 for minus. For even $s$ choose $a=46$ for both. For odd $s$ choose 45 for plus and 47 for minus, using minus only if $s<2m-45$. Then $j=(s+a)/2\le m$ and $b=(s-a)/2\ge600$. The indicated term contributes strictly.

**Remaining spans.** For $4\le s\le2397$ put $m_0=\max(829,\lceil(s+45)/2\rceil)$. Of 4,788 signed rows, 4,012 are already nonnegative. For the other 776, Vandermonde translation gives nonnegative coefficients $\sum_j c_j^\pm(s)\binom{m_0}{j-i}$ in the basis $\binom{m-m_0}i$. Only 393 minus rows vanish at the base, all at $s=2m_0-45$ with positive first difference. All other base values are positive.

At equality of spans, plus proves $2E_q>0$. Below the endpoint both signs are strict. Combining §§3–5 proves Theorem 2.

<!-- page -->
## 6. Shortest chains for every 127-arm pool

Number the leaves modulo 127. The allowed arcs comprise the directed rim, both hub spokes at each leaf and a fixed pool $S$ of optional directed arcs between distinct leaves, excluding rim arcs. A state is a spanning inclusion-minimal strongly connected subgraph. A move changes the state, deletes at most two arcs and may add allowed arcs simultaneously. The initial state consists of the rim and the two spokes at a prescribed leaf $b$. The target consists of all spokes. We count sequences of states.

**Theorem 3.** For every starting leaf and every one of the $2^{15875}$ pools the distance is 64 moves. Put $C=126!/2^{63}$. If $w(u,v)$ counts shortest chains using $u\to v$ at start zero, the number of shortest chains is
$$N_b(S)=3C+\sum_{(u,v)\in S}w\big((u-b)\bmod127,(v-b)\bmod127\big).$$

**Proof.** Each of the 127 rim arcs must be deleted, requiring at least 64 moves. The empty-pool construction attains this bound, with exactly $3C$ chains [5, Theorem 1]. A shortest chain has 128 deletion slots. Each optional arc introduced must be removed by the end, so at most one can occur, once introduced and once removed. Inclusion-minimality depends only on the arcs present. The chains using a given optional arc therefore remain exactly the same in every pool containing it. Add the disjoint classes and rotate the labels to start zero [5, Theorem 2].

**Timing counts.** There are $127\cdot125=15{,}875$ optional arcs. For each, the introduction and removal times satisfy $1\le i<j\le64$, giving $\binom{64}{2}=2016$ bins. The timing formulas [3, §5 and the references there] assign one profile to each family and span. The weight is the sum of its profile. Positive and zero counts include labelled arc multiplicities at start zero.

| Family | Arcs | Profiles | Positive bins | Zero bins |
|:---|---:|---:|---:|---:|
| Start-incident | 250 | 125 | 7,938 | 496,062 |
| Forward | 7,750 | 124 | 15,616,250 | 7,750 |
| Interior backward | 7,626 | 123 | 14,893,578 | 480,438 |
| One boundary contact | 248 | 124 | 178,374 | 321,594 |
| Both boundary contacts | 1 | 1 | 63 | 1,953 |
| **Total** | **15,875** | **497** | **30,696,203** | **1,307,797** |

The empty pool gives $3C$. For the singleton $b\to b+2$ the count is $3C+C/7875$. Allowing all optional arcs gives the reduced ratio
$$\frac{N_b(S_{\rm full})}{C}=\frac{8639233352402524631320339675623027023540939963823858849913}{828038025327595403053578936889502856476327735577846000}.$$

<!-- page -->
## 7. Reproducing the results

Extract the ZIP and run **python scripts/verify.py** with Python and Node.js available. The README describes the data and how to evaluate a chosen pool.

**Frequencies.** The verifier brackets the positive root using rational arithmetic. It checks that no nonzero multiple of $\alpha$ up to $h$ can cross an integer within that bracket, refining if necessary. This fixes the order of cuts and all prefix floors. Each length is represented exactly as an integer pair $(A,B)$ meaning $A+B\alpha$.

Direct partitions and the Farey counts agree for all $1\le h\le64$. In that range, the lengths with exactly two frequencies are
$$1,\ 2,\ 3,\ 4,\ 5,\ 10,\ 15,\ 20,\ 36,\ 57.$$
At $h=6$ the counts for $u,v,u+v$ are $1,2,4$. At $h=10$ they are $5,6,0$. The two percentages in §2 are certified by the root bracket. The finite check illustrates the result for all fixed lengths proved in §2.

**Rank 46.** The scripts evaluate both boundary rankings, reconstruct the endpoint polynomial, check the 45 adjacent differences and recompute all four triangular tables and the 4,788 remaining signed rows. The summary records the mixed differences by sign and the exceptional zero base values.

**Timing tables.** A separate decoder uses the packed first row, diagonal, removal-time changes and their slopes in introduction time. All $497\cdot2016=1{,}001{,}952$ decoded integers equal their direct values. Ordered by tail, head, introduction and removal, the two expanded streams agree in SHA-256 and contain 32,004,000 data rows each. Each stream occupies 6,227,714,519 bytes including its header. The verifier also checks 123 interior weights against §3, enumerates 45 timing bins on five arms, and regenerates both 125-arm tables byte for byte from the formulas.

## References

[1] Okino, K. (2026). Generative Structural Theory v2.95. Finite Patterns and Frequencies of 36- and 38-Arm Increments in the Least Stabilization Threshold and Shortest-Chain Counts for Every 125-Arm Pool. Zenodo. [DOI 10.5281/zenodo.24715546](https://doi.org/10.5281/zenodo.24715546).

[2] Okino, K. (2026). Generative Structural Theory v2.90. Computing the Least Stabilization Threshold at Any Fixed Rank and Counting Shortest Chains for Every 115-Arm Pool. Zenodo. [DOI 10.5281/zenodo.24707408](https://doi.org/10.5281/zenodo.24707408).

[3] Okino, K. (2026). Generative Structural Theory v2.88. The Exact 1,367-Arm Threshold for the Thirty-Eighth-Largest Interior Backward-Chord Error and Shortest-Chain Counts for Every 111-Arm Pool. Zenodo. [DOI 10.5281/zenodo.24707377](https://doi.org/10.5281/zenodo.24707377).

[4] Alessandri, P., and Berthé, V. (1998). Three distance theorems and combinatorics on words. L’Enseignement Mathématique, 44(1–2), 103–132. [DOI 10.5169/seals-63900](https://doi.org/10.5169/seals-63900).

[5] Okino, K. (2026). Generative Structural Theory v2.37. Counting Shortest Chains on Odd Unit-Arm Stars, with Exact Weights for Seven and Nine Arms. Zenodo. [DOI 10.5281/zenodo.24575476](https://doi.org/10.5281/zenodo.24575476).

© 2026 Koji Okino · Creative Commons Attribution 4.0 International.

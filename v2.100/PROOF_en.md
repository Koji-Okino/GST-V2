# Generative Structural Theory v2.100 — The Distribution of Missing Pattern Counts for Increments of the Least Stabilization Threshold, Sharp Guarantees for Partial Collection, and Shortest-Chain Counts for Every 135-Arm Pool

Koji Okino · SD Lab LLC · ORCID 0009-0003-9273-9813  
4 December 2026 · DOI 10.5281/zenodo.24751070

**Abstract.** Among the 101 recurring patterns of 100 consecutive threshold increments, every sufficiently late window of 277 increments contains at least 100. Guaranteeing all 101 requires 478. We determine the full distribution of the number missing for every fixed pattern length and observation length. For lengths at least two, the cost of guaranteeing the last pattern exceeds one increment exactly at convergent denominators of the rotation slope. We also prove $K(50)=1803$ and count shortest chains for all fixed pools on 135 arms.

## 1. How many distinct patterns appear?

Label the leaves of a unit-arm star $0,\ldots,2m$ in rim order. An interior backward chord $u\to v$ has $2\le v<u\le 2m-1$ and span $d=u-v\le D=2m-3$. Rank distinct spans once each by decreasing absolute error $|E_{D-d}|$ (§4). Let $K(r)$ be the least odd size from which the $r$ longest spans occupy the first $r$ places in strictly decreasing order of span at every odd size. A missing required span or a tie in a required comparison fails the test.

Eventually $K(r+1)-K(r)$ is 36 or 38. Encode these as 0 and 1. Among the $h+1$ recurring length-$h$ patterns [2], let $M_h(W)$ count those absent from a window of $W$ successive increments. Overlaps count. Probabilities are natural densities over starting ranks, for fixed integers $h\ge1$ and $W\ge0$. Write $C_d(W)$ for the probability of collecting all length-$d$ patterns and put $C_0(W)=1$.

**Theorem 1 (missing counts).** For $0\le k\le h$ we have
$$F_{h,k}(W)=\Pr(M_h(W)\le k)=
\begin{cases}0 & W<2h-k,\\ C_{h-k}(W)& W\ge2h-k.\end{cases}$$
Set $F_{h,-1}=0$ and $F_{h,h+1}=1$. The mass at $k$ is $F_{h,k}-F_{h,k-1}$ for $0\le k\le h+1$. In particular, $W<h$ leaves all $h+1$ patterns missing.

**Example.** For $h=100$, the columns give the least $W$ achieving the indicated proportion of starts. Any subset of the specified size qualifies. The last column applies to every sufficiently late start.

| Target | Allowed missing | 50% | 90% | 95% | Guarantee |
|---:|---:|---:|---:|---:|---:|
| 101 | 0 | 275 | 371 | 412 | 478 |
| 100 | 1 | 199 | 267 | 277 | 277 |
| 99 | 2 | 198 | 265 | 276 | 276 |
| 96 | 5 | 195 | 259 | 273 | 273 |
| 91 | 10 | 190 | 249 | 264 | 268 |

<!-- page -->
## 2. A reduction within each window

**Rotation model.** Let $\alpha=(\lambda-36)/2$, where $\lambda$ is the unique positive zero of
$$f(x)=x^6-30x^5-232x^4-2x^3-61x^2-24x-4.$$
One sign change and substitution give $36.3799337236384<\lambda<36.3799337236385$. A rational root would be integral, so $\alpha$ is irrational. By [2, Theorem 1], for fixed $W$ each sufficiently late window is a finite Sturmian word of the form
$$w_i(x)=\lfloor x+(i+1)\alpha\rfloor-\lfloor x+i\alpha\rfloor,\qquad 0\le i<W.$$
The cuts $\{-j\alpha\}$ for $0\le j\le W$ give $W+1$ left-closed, right-open cells with distinct words. Each word has limiting frequency equal to its positive cell length. This statement concerns each finite window length separately. No common phase for an infinite tail is needed.

**Why the reduction works.** Let $p_w(n)$ count distinct contiguous length-$n$ factors of a word $w$ of length $W$, with $p_w(0)=1$. The trapezoidal complexity theorem of de Luca [8, 9] gives, for some integer $0\le l\le\lfloor W/2\rfloor$,
$$p_w(n)=1+\min\{n,l,W-n\},\qquad 0\le n\le W.$$
For a constant word take $l=0$. Here is a direct verification. In the infinite rotation language every length-$n$ factor extends to the right and exactly one admits both letters, since the counts go from $n+1$ to $n+2$. In $w$ at most one such factor survives. The lengths admitting one form an initial interval, by taking suffixes. A factor has no right extension in $w$ exactly when it is a suffix occurring only once. Such lengths form a terminal interval, by lengthening the suffix.

Consequently $p_w(n+1)-p_w(n)$ is the first interval's indicator minus the second's for $0\le n<W$. The two intervals have equal size because $p_w(0)=p_w(W)=1$. Cancelling their overlap gives a rise, a plateau and an equal fall, proving the formula.

**Proof of Theorem 1.** Put $d=h-k$. If $W<h+d$, fewer than $d+1$ length-$h$ factors fit. Otherwise $W\ge h+d\ge2d$, so
$$p_w(h)\ge d+1\quad\Longleftrightarrow\quad l\ge d
\quad\Longleftrightarrow\quad p_w(d)=d+1.$$
Every length-$d$ factor here belongs to the recurring language by the rotation model. The last condition means complete collection at length $d$, including the empty word when $d=0$. Taking densities proves the claim.

**Explicit evaluation.** For $d\ge1$ take consecutive convergent denominators $q\le d<Q$ of $\alpha$, starting at 1. Put $\delta=\|q\alpha\|$, $\varepsilon=\|Q\alpha\|$ (distance to the nearest integer), $b=Q-d$, $a=1+((b-1)\bmod q)$ and $s=W-2d+1$. By [1, Theorem 1],
$$C_d(W)=\begin{cases}0&s\le0,\\2s\delta&1\le s<a,\\(q+s)\delta&a\le s<b,\\1-(Q-s)\varepsilon&b\le s<b+q,\\1&s\ge b+q.\end{cases}$$
Empty ranges contribute nothing. Together the two formulas determine every mass.

<!-- page -->
## 3. Sharp guarantees and the last pattern

Let $R_k(h)$ be the shortest window in which every sufficiently late start yields at least $h+1-k$ distinct patterns of length $h$. Write $R(h)=R_0(h)$, with $R(0)=0$. By the Morse–Hedlund recurrence formula [3] and its transfer to threshold increments [1, 7],
$$R(d)=d-1+q+Q\qquad(q\le d<Q,\ d\ge1).$$

**Theorem 2 (partial collection).** For $0\le k\le h$,
$$R_k(h)=\max\{2h-k,R(h-k)\}.$$
For any $0<\rho\le1$, replace $R$ on the right by the least $W$ with $C_{h-k}(W)\ge\rho$ to obtain the corresponding partial-collection quantile.

**Proof.** Section 2 gives the equivalence in each sufficiently late window once the length bound is met. Below the bound, the target is impossible. Above or at the bound, every failure of complete collection at length $h-k$ is also a failure for the target. This proves both directions of the guarantee. Each fixed window type occurs with positive density, so density one is equivalent here to eventual certainty. The quantile claim also follows directly from Theorem 1. The starting rank from which a guarantee applies may depend on the chosen lengths.

**At a single start.** Let $T_{h,k}(r)$ be the first length reaching the target at rank $r$, with $T_{0,0}(r)=0$. In fact, for all sufficiently late $r$,
$$T_{h,k}(r)=\max\{2h-k,T_{h-k,0}(r)\}.$$
Apply §2 simultaneously to the finitely many lengths through $R(h)$. Every target has been reached by then, and the first successful prefix is the first one meeting both conditions.

**Corollary (cost of the final pattern).** Define $\Delta(h)=R(h)-R_1(h)$. For $h\ge2$,
$$\Delta(h)=\begin{cases}
Q-p+1 & \text{if }p<h<Q\text{ are three consecutive convergent denominators},\\
1 & \text{if }h\text{ is not a convergent denominator}.
\end{cases}$$

**Proof.** If $u\le h-1<v$ are consecutive denominators, then $u\ge1$ and $v\ge h$. Thus $R(h-1)=h-2+u+v\ge2h-1$, so $R_1(h)=R(h-1)$. Unless $h=v$, the same pair governs both lengths, giving a difference of one. When $h=v$, the pair changes from $(p,h)$ to $(h,Q)$ and subtraction gives $Q-p+1>1$. At $h=1$ the separate values are $R(1)=6$, $R_1(1)=1$ and $\Delta(1)=5$.

| $p$ | $h$ | $Q$ | All patterns $R(h)$ | All but one $R_1(h)$ | $\Delta(h)$ |
|---:|---:|---:|---:|---:|---:|
| 1 | 5 | 16 | 25 | 9 | 16 |
| 5 | 16 | 21 | 52 | 35 | 17 |
| 16 | 21 | 79 | 120 | 56 | 64 |
| 21 | 79 | 100 | 257 | 177 | 80 |
| 79 | 100 | 279 | 478 | 277 | 201 |
| 100 | 279 | 1,216 | 1,773 | 656 | 1,117 |

**Reading the difference.** At length 100, the guarantee increases by 201 increments. This compares two worst-case lengths. At 277 increments, a proportion $2964-15600\alpha$ (51.6956%) of starts already have all 101 patterns. The remaining 48.3044% lack exactly one. Even at 477, a proportion $279\alpha-53$ (0.0754%) still lack one.

<!-- page -->

## 4. The exact threshold at rank 50

**Theorem 3.** $K(50)=1803$, an increase of 36 arms from $K(49)=1767$ [1, Theorem 3].

For the rest of the rank calculation use $n=2m$, $s=d+3$, $t=s/n$ and $p=D-d=n-s$. Let $R$ be the weight of an interior backward chord at start zero divided by $n!/2^m$. The weight counts shortest chains using that chord (§7). Put
$$F=\frac23-\frac4{(d+2)(d+3)}+\frac{d+4}{4m(d+2)},\qquad Z=n(F-R).$$
The signed error of the corrected approximation is
$$E_p=\frac{t^2}{(2-t)^2}-\frac1m\left(\frac{t(48-44t+6t^2-t^3)}{4(2-t)^4}+\frac{\mathbf{1}_{s=4}}2\right)-Z.$$

**Exact rows.** Let $w=4m-s$, $B=s(s-1)(s-2)\binom{2m}{s}$, $N=BZ$ and $U=4mw^4(E_p+Z)$. Then
$$E_p=\frac{UB-4mw^4N}{4mw^4B}.$$
For a fixed $s$, expand $B,N$ in the basis $\binom mj$ [4, §2]. Write $a=2j-s$, $b=s-j$, $k=b-2$. The coefficient of $B$ is $s(s-1)(s-2)2^a\binom jb$ on $\lceil s/2\rceil\le j\le s$. For $s\ge9$ the coefficient of $N$ on this support is
$$2^a j(s-2)\left[(a+5k)\binom{j-4}{k}+8k\binom{j-4}{k-1}+(4k-3)\binom{j-4}{k-2}\right].$$
Out-of-range terms vanish. For smaller $s$ the nonzero coefficients of $N$ are given as pairs of index and value.

| $s$ | Pairs $(j,N_j)$ | $s$ | Pairs $(j,N_j)$ |
|---:|:---|---:|:---|
| 4 | $(2,-12),(3,-48)$ | 7 | $(4,320),(5,600)$ |
| 5 | $(3,54)$ | 8 | $(4,120),(5,1800),(6,2304)$ |
| 6 | $(3,12),(4,128)$ | | |

**Boundary witnesses.** The all-span binomial moments [4, §7] give the following exact rankings. The strict prefix counts the longest spans already in their required places. The archive includes the reduced rational differences $|E_{49}|-|E_{D-2}|$.

| Arms | Spans tested | $D-49$ | Candidate rank | Span-two rank | Strict prefix |
|---:|---:|---:|---:|---:|---:|
| 1,799 | 1,795 | 1,746 | 51 | 50 | 49 |
| 1,801 | 1,797 | 1,748 | 51 | 50 | 49 |
| 1,803 | 1,799 | 1,750 | 50 | 51 | 50 |
| 1,805 | 1,801 | 1,752 | 50 | 51 | 50 |

Failure at 1,801 gives the lower bound. The scan proves success at 1,803. The certificate starts at 1,805, overlapping the last row.

<!-- page -->

## 5. A certificate from 1,805 arms onward

In Sections 5 and 6, $q$ denotes a span offset. Fix $q=49$ and $m\ge902$. We must prove $E_0>E_1>\cdots>E_q>0$ and $E_q>|E_{2m-s}|$ for every $4\le s<2m-q$. Write $(x)_i$ for the falling factorial, with $(x)_0=1$.

**A fixed offset.** For $0\le p\le q$, set $s=2m-p$ in §4 and substitute $j=m-i$. Only $0\le i\le\lfloor p/2\rfloor$ can contribute. Now $a=p-2i$ and complementing the three binomials gives lower indices $a-2,a-1,a$. The binomial $\binom mj$ becomes $\binom mi$. Each term of $N$ is polynomial in $m$ of degree at most $i+3+a\le p+3$. Since $(2m)_{p+3}=p!B$ at this offset, the formula of [5, §2] gives
$$L_p=(2m+p)^4(2m)_{p+3},\qquad P_p=4mL_p E_p,\qquad \deg P_p\le p+8.$$
Thus $P_q$ is recovered exactly from 58 consecutive integer arguments beginning at 902. All denominators are positive on the ray.

**Adjacent comparisons.** For $0\le p<49$, a common denominator for $E_p-E_{p+1}$ is
$$4m(2m)_{p+4}(2m+p)^4(2m+p+1)^4.$$
Both cleared polynomials have degree at most $p+13$. Interpolate the numerator, cancel common linear factors and write $m=902+y$. In every one of the 49 pairs, numerator and denominator have positive constant terms and all remaining coefficients are nonnegative. This proves strict signed order down to $E_q$.

**Comparing both signs.** Put $L=L_q$, $P=P_q$ and $X=(2m-s)_q$. For $4\le s\le2m-q$, multiplication by $4mLw^4BX>0$ turns $E_q\pm E_{2m-s}$ into
$$V_\pm=X\left[Pw^4 B\ \pm\ L(UB-4mw^4N)\right]=\sum_j c_j^\pm(s)\binom mj.$$
The multipliers of $B$ and $N$ have total degree at most $\nu=2q+12=110$ in $m,s$. When computing a row, multiplying by $Am+C$ replaces the coefficient $c_j$ by
$$(Aj+C)c_j+Ajc_{j-1}.$$
This follows from $m\binom mj=j\binom mj+(j+1)\binom m{j+1}$. The initial rows in §4 and this recurrence specify every integer used below. The extra factor $X$ never vanishes on the comparison domain.

**Why the finite checks suffice.** Each multiplication raises the largest possible row index by at most one. Thus a row at fixed $s$ ends by $j=s+\nu$. For unbounded $s$ we instead control the coefficients as functions of two indices. The next section gives the degree bound that makes this second check finite.

<!-- page -->

## 6. Checking the signs on the infinite domain

**Large spans.** Put $a=2j-s$, $b=s-j$, so $j=a+b$. The row support satisfies $a\ge0$, $b\ge-\nu$. If $s=a+2b\ge2398$, then $b\ge600$ or $a\ge1200$. On the two resulting quadrants normalize as in [4, §3] by setting
$$H^\pm(a,b)=c_j^\pm(s)\frac{2^{2\nu}(b+\nu)!\,a!\,(j-1)_{\nu+3}}{2^a j!}.$$
The factor is positive there. A shift by $\ell$ in §5 contributes $(j)_\ell$ times a polynomial of degree at most $\nu-\ell$. After normalization the shifted binomial contributes, up to a power of two,
$$(b+\nu)_{\nu-\ell}(a)_{2\ell}(j-1)_{\nu+3}.$$
For $B$ the remaining factor has degree three. For $N$, division by the shifted binomial leaves a numerator of degree at most six over $(j-\ell-1)_3$, which cancels against $(j-1)_{\nu+3}$. The falling factorials vanish outside the original support. In either case the total degree is at most $3\nu+6=336$.

At each base take mixed forward differences of orders $(i,k)$ with $i+k\le336$. These $\binom{338}{2}=56{,}953$ entries per sign are all coefficients of the Newton expansion in the products $\binom{a-a_0}i\binom{b-b_0}k$. The products are nonnegative at integer points in the quadrant.

| Base $(a_0,b_0)$ | Sign | Positive | Zero | Negative |
|:---|:---:|---:|---:|---:|
| $(0,600)$ | $+$ | 41,038 | 15,915 | 0 |
| $(0,600)$ | $-$ | 40,752 | 16,201 | 0 |
| $(1200,-110)$ | $+$ | 54,386 | 2,567 | 0 |
| $(1200,-110)$ | $-$ | 54,336 | 2,617 | 0 |

At the first base the first positive horizontal orders are 49 for plus and 50 for minus. Choose the least integer $a$ of the same parity as $s$ at or above that order. For odd $s$ this gives 49 for plus and 51 for minus. For even $s$ it gives 50 for both. Plus has $2m-s\ge49$, and minus is needed only for $2m-s\ge50$. Hence $a\le2m-s$, $j=(s+a)/2\le m$ and $b=(s-a)/2\ge600$. The positive horizontal term gives a strictly positive contribution.

**Remaining spans.** For $4\le s\le2397$ put $m_0=\max(902,\lceil(s+49)/2\rceil)$. Of 4,788 signed rows, 3,943 are already nonnegative. For the other 845, Vandermonde translation gives nonnegative coefficients $\sum_j c_j^\pm(s)\binom{m_0}{j-i}$ in the basis $\binom{m-m_0}i$. Only 322 minus rows vanish at the base, all at $s=2m_0-49$ with positive first difference. All other base values are positive.

At equality of spans, plus proves $2E_q>0$. Below the endpoint both signs are strict. Combining Sections 4–6 proves Theorem 3.

<!-- page -->

## 7. Shortest chains for every 135-arm pool

Number the leaves modulo 135. The allowed arcs comprise the directed rim, both hub spokes at each leaf and a fixed pool $S$ of optional directed arcs between distinct leaves, excluding rim arcs. A state is a spanning inclusion-minimal strongly connected subgraph. A move changes the state, deletes at most two arcs and may add allowed arcs simultaneously. The initial state consists of the rim and the two spokes at a prescribed leaf $b$. The target consists of all spokes. We count sequences of states.

**Theorem 4.** For every starting leaf and every one of the $2^{17955}$ pools the distance is 68 moves. Put $C=134!/2^{67}$. If $w(u,v)$ counts shortest chains using $u\to v$ at start zero, the number of shortest chains is
$$N_b(S)=3C+\sum_{(u,v)\in S}w\big((u-b)\bmod135,(v-b)\bmod135\big).$$

**Proof.** Each of the 135 rim arcs must be deleted, requiring at least 68 moves. The empty-pool construction attains this bound, with exactly $3C$ chains [6, Theorem 1]. A shortest chain has 136 deletion slots. Each optional arc introduced must be removed by the end, so at most one can occur, once introduced and once removed. Inclusion-minimality depends only on the arcs present. The chains using a given optional arc therefore remain exactly the same in every pool containing it. Add the disjoint classes and rotate the labels to start zero [6, Theorem 2].

**Timing counts.** There are $135\cdot133=17{,}955$ optional arcs. For each, the introduction and removal times satisfy $1\le i<j\le68$, giving $\binom{68}{2}=2278$ bins. The timing formulas [4, §5 and the references there] assign one profile to each family and span. The weight is the sum of its profile. Positive and zero counts include labelled arc multiplicities at start zero. First separate arcs incident with zero. Among the rest, forward arcs have $u<v$. A backward arc makes one contact for each true condition $u=134$ and $v=1$. Zero contacts give the interior family.

| Family | Arcs | Profiles | Positive bins | Zero bins |
|:---|---:|---:|---:|---:|
| Start-incident | 266 | 133 | 8,978 | 596,970 |
| Forward | 8,778 | 132 | 19,987,506 | 8,778 |
| Interior backward | 8,646 | 131 | 19,116,306 | 579,282 |
| One boundary contact | 264 | 132 | 213,730 | 387,662 |
| Both boundary contacts | 1 | 1 | 67 | 2,211 |
| **Total** | **17,955** | **529** | **39,326,587** | **1,574,903** |

The empty pool gives $3C$. For the singleton $b\to b+2$ the count is $3C+C/8911$. Allowing all optional arcs gives the reduced ratio
$$\frac{N_b(S_{\rm full})}{C}=\frac{1195721654515306140237272813901715681594779375949560859}{101247208660086829984359397599304508372664147935200}.$$

<!-- page -->


## 8. Reproducing the calculations

Extract the archive and run `python scripts/verify.py` with 64-bit Python 3.10 or later and Node.js 18 or later. The README gives commands for querying a distribution, a quantile or a fixed pool.

**Direct binary counts.** For $1\le h\le100$ fix $R=R(h)$. For each of the $R+1$ cells at length $R$, build the whole word at its left endpoint $\{i\alpha\}$, $-R\le i\le0$. Its letters are differences of successive floors $\lfloor(i+j)\alpha\rfloor$. For each prefix length $W=h,\ldots,R$ insert the newest length-$h$ substring into a set. Subtract the set size from $h+1$ and add the cell length to the mass at that count. The set uses the actual binary strings.

A cell-prefix observation is one triple $(h,i,W)$. The same partition at length $R$ is retained for all prefixes, even when distinct cells give the same prefix. There are 15,428 cells in total. With $L_h=R(h)-h+1$ the three counts are
$$\sum_{h=1}^{100} L_h=10{,}378,\qquad
\sum_{h=1}^{100}(R(h)+1)L_h=2{,}073{,}593,\qquad
\sum_{h=1}^{100}(h+1)L_h=675{,}629.$$

**Exact comparisons.** The bounds in §2 certify all floors at both endpoints for indices from $-R$ to $R$, hence all cut orders. Polynomial signs also bracket $\alpha$ between consecutive multiples of $10^{-32}$ for the continued fractions and rounding checks. Cell lengths and masses are integer pairs representing $A+B\alpha$. All 675,629 cumulative comparisons agree. Of 114,243 positive masses, the 32,252 in the range of [7] match its table exactly. At $k=0$, the reconstructed 656,730-row table through $h=1000$ matches the SHA-256 of [1].

<!-- plot -->

At 276 increments the probabilities of missing zero, one and two patterns are 51.0328%, 42.0082% and 6.9590%, respectively. One more increment eliminates the two-missing case.

**Rank and timing.** Direct sums and binomial moments agree on all 7,192 signed errors. The certificate checks 49 adjacent pairs, 227,812 mixed differences and 4,788 signed rows. All $529\cdot2278=1{,}205{,}062$ decoded integers agree with the direct timing formulas. Both expanded streams have 40,901,490 data rows and 8,594,733,099 bytes including the header, with the same SHA-256 in `data/expanded.json`. Checks also cover 131 interior spans, 45 five-arm bins by state enumeration and byte comparisons of both 133-arm tables with [1].

<!-- page -->
## Relation to earlier work

The finite-word input is the trapezoidal complexity of Sturmian factors established by de Luca [8]. Bucci, De Luca and Fici [9, Propositions 2.8–2.9] give equivalent descriptions and attribute the Sturmian case to [8, Proposition 7.1]. Section 2 includes the short extension-count proof to make the precise implication used here explicit.

The Morse–Hedlund recurrence function [3] already gives the guarantee for complete collection. The changes in its pair of convergent denominators determine the exceptional lengths in §3 once the identity $R_1(h)=R(h-1)$ has been proved. In GST, [2] supplies the finite language and frequencies, [7] treats missing counts near the guarantee, and [1] gives complete-collection probabilities at all lengths. Theorem 1 combines these inputs to evaluate every missing-count allowance in the same observation window. The rank and pool calculations extend the exact computations in [1, 4–6].

## References

[1] Okino, K. (2026). Generative Structural Theory v2.99 — The Distribution of Observation Lengths Needed to See All Increment Patterns of the Least Stabilization Threshold and Shortest-Chain Counts for Every 133-Arm Pool. Zenodo. [DOI 10.5281/zenodo.24751060](https://doi.org/10.5281/zenodo.24751060).

[2] Okino, K. (2026). Generative Structural Theory v2.95. Finite Patterns and Frequencies of 36- and 38-Arm Increments in the Least Stabilization Threshold and Shortest-Chain Counts for Every 125-Arm Pool. Zenodo. [DOI 10.5281/zenodo.24715546](https://doi.org/10.5281/zenodo.24715546).

[3] Morse, M. and Hedlund, G. A. (1940). Symbolic Dynamics II. Sturmian Trajectories. American Journal of Mathematics, 62(1), 1–42. [DOI 10.2307/2371431](https://doi.org/10.2307/2371431).

[4] Okino, K. (2026). Generative Structural Theory v2.88. The Exact 1,367-Arm Threshold for the Thirty-Eighth-Largest Interior Backward-Chord Error and Shortest-Chain Counts for Every 111-Arm Pool. Zenodo. [DOI 10.5281/zenodo.24707377](https://doi.org/10.5281/zenodo.24707377).

[5] Okino, K. (2026). Generative Structural Theory v2.90. Computing the Least Stabilization Threshold at Any Fixed Rank and Counting Shortest Chains for Every 115-Arm Pool. Zenodo. [DOI 10.5281/zenodo.24707408](https://doi.org/10.5281/zenodo.24707408).

[6] Okino, K. (2026). Generative Structural Theory v2.37. Counting Shortest Chains on Odd Unit-Arm Stars, with Exact Weights for Seven and Nine Arms. Zenodo. [DOI 10.5281/zenodo.24575476](https://doi.org/10.5281/zenodo.24575476).

[7] Okino, K. (2026). Generative Structural Theory v2.98. Return Gaps and Shortest Complete Windows for Increment Patterns of the Least Stabilization Threshold and Shortest-Chain Counts for Every 131-Arm Pool. Zenodo. [DOI 10.5281/zenodo.24732952](https://doi.org/10.5281/zenodo.24732952).

[8] de Luca, A. (1999). On the combinatorics of finite words. Theoretical Computer Science, 218(1), 13–39. [DOI 10.1016/S0304-3975(98)00248-5](https://doi.org/10.1016/S0304-3975(98)00248-5).

[9] Bucci, M., De Luca, A. and Fici, G. (2013). Enumeration and structure of trapezoidal words. Theoretical Computer Science, 468, 12–22. [DOI 10.1016/j.tcs.2012.11.007](https://doi.org/10.1016/j.tcs.2012.11.007).

© 2026 Koji Okino · Creative Commons Attribution 4.0 International.

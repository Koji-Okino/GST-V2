# Generative Structural Theory v2.102 — The Full Collection Process and the Unique Waiting Interval for Increment Patterns of the Least Stabilization Threshold, and Shortest-Chain Counts for Every 139-Arm Pool

Koji Okino · SD Lab LLC · ORCID 0009-0003-9273-9813  
4 December 2026 · DOI 10.5281/zenodo.24751115

**Abstract.** Fix a pattern length $h$ and collect the $h+1$ recurring patterns in the increments of the least stabilization threshold. At every sufficiently late starting rank, the first-arrival times have at most one gap longer than one increment. We prove this pointwise and determine the joint distribution of the entire arrival vector from the last-pattern waiting laws at shorter lengths. At $h=100$ there are 377 arrival vectors of positive frequency; 0.6628% of starts have no waiting interval. The mean number of repeated patterns before completion, including zero, is 85.6695. We also prove $K(52)=1875$ and count shortest chains for every fixed pool on 139 arms.

## 1. One interval of repeated patterns

Label the leaves of a unit-arm star $0,\ldots,2m$ in rim order. An interior backward chord $u\to v$ has $2\le v<u\le2m-1$ and span $d=u-v\le D=2m-3$. Rank distinct spans once each by decreasing absolute error $|E_{D-d}|$ (§4). Let $K(r)$ be the least odd size from which the $r$ longest spans permanently occupy the first $r$ places in strictly decreasing order of span. Missing spans and ties fail the test.

Eventually $K(r+1)-K(r)$ is 36 or 38; encode these by 0 and 1. For fixed $h$ there are $h+1$ recurring length-$h$ patterns [2]. Read from rank $r$, including overlapping occurrences. Let $F_{h,j}(r)$ be the prefix length at which the $j$th distinct pattern first appears, and set
$$G_{h,j}(r)=F_{h,j+1}(r)-F_{h,j}(r),\qquad 1\le j\le h.$$

**Main conclusion.** There is at most one $j$ with $G_{h,j}>1$. If it exists, write $J=j$ and $E=G_{h,j}-1$. Otherwise put $(J,E)=(h+1,0)$. Then
$$F_{h,j}=h+j-1+E\,\mathbf{1}_{j>J},\qquad 1\le j\le h+1.$$
Thus $E$ counts repeated-pattern occurrences during the sole waiting interval; the next discovery is $E+1$ increments after the preceding discovery.

**An example, not the most frequent case.** At $h=100$, $(J,E)=(79,78)$ has frequency 0.3314%. The first 79 discoveries end at increments 100 through 178. Repeated patterns end at 179 through 256. The remaining 22 discoveries end at 257 through 278. In contrast, 66.8618% of starts wait after the hundredth discovery.

All probabilities below are limiting proportions of starting ranks. Pointwise claims hold for every sufficiently late start, separately for each fixed $h$. No effective starting-rank bound is asserted.

<!-- page -->
## 2. Two pointwise inputs

**Finite language.** Put $\alpha=(\lambda-36)/2$, where $\lambda$ is the unique positive root of
$$x^6-30x^5-232x^4-2x^3-61x^2-24x-4=0.$$
There is one sign change and $36.3799337236384<\lambda<36.3799337236385$. A rational root would be an integer, so $\alpha$ is irrational. For each fixed window length $W$, all sufficiently late increment windows have the form [2]
$$w_i(x)=\lfloor x+(i+1)\alpha\rfloor-\lfloor x+i\alpha\rfloor,\quad 0\le i<W.$$
The cuts $\{-j\alpha\}$, $0\le j\le W$, give $W+1$ half-open cells with distinct words and frequencies equal to their lengths. Only finitely many window lengths are used for fixed $h$; a single phase for an infinite tail is not assumed.

**Partial collection [8].** Write $B_d=T_{d,0}$ for complete collection at length $d$, with $B_0=0$. At the same start,
$$F_{h,j}=\max\{h+j-1,B_{j-1}\}.$$
For completeness, the factor complexity of a finite Sturmian word $w$ of length $W$ has the classical trapezoidal form [13,14]
$$p_w(n)=1+\min\{n,\ell,W-n\},\qquad 0\le n\le W.$$
Indeed, at most one factor of each length has two right extensions. The lengths for which one does form an initial interval. A factor with no right extension is precisely a suffix occurring once, and such lengths form a terminal interval. Their indicator difference is $p_w(n+1)-p_w(n)$. Since $p_w(0)=p_w(W)=1$, the two intervals have equal size; cancelling overlap gives the displayed form. Constant words have $\ell=0$. Put $d=j-1$. At $W\ge h+d$, collecting $d+1$ length-$h$ factors is equivalent to $\ell\ge d$, hence to collecting all length-$d$ factors. Below that bound too few positions fit. This proves the identity at first arrival.

**Last wait [12].** Set $A_j=\max\{2j-1,B_{j-1}\}$ and $L_j=B_j-A_j$. Then
$$L_j>1\quad\Longrightarrow\quad A_j=2j-1.$$
Here is the graph argument. Use length-$(j-1)$ factors as vertices and length-$j$ factors as edges. There is exactly one vertex of outdegree two, all others having outdegree one [11]; at $j=1$ use the empty vertex and two loops. If the last unseen edge leaves a vertex of outdegree one, its predecessor is necessarily a new edge, so $L_j=1$. Otherwise remove the last edge. Every vertex now has one successor. Once an edge repeats, no further edge in this reduced graph can be new. All its $j$ edges must therefore have appeared before the first repeat, finishing at $2j-1$.

<!-- page -->
## 3. The unique interval and the joint law

**Theorem 1 (all discoveries).** Fix $h\ge1$. At every sufficiently late start, for $1\le j\le h$,
$$G_{h,j}=\max\{1,L_j-(h-j)\},\qquad
G_{h,j}>1\ \Longrightarrow\ F_{h,j}=h+j-1.$$
Consequently at most one $G_{h,j}$ exceeds one, and the arrival formula in §1 holds.

**Proof.** If $L_j=1$, then $B_j=\max\{2j-1,B_{j-1}\}+1$. Because $h\ge j$, partial collection gives
$$F_{h,j+1}=\max\{h+j,B_j\}=\max\{h+j,B_{j-1}+1\}=F_{h,j}+1.$$
If $L_j>1$, §2 gives $A_j=2j-1$, $B_{j-1}\le2j-1$ and $B_j=2j-1+L_j$. Thus $F_{h,j}=h+j-1$, and subtraction gives the stated maximum.

For uniqueness, suppose $G_{h,i}>1$ and $i<j$. Since every intervening gap is at least one,
$$F_{h,j}\ge F_{h,i}+G_{h,i}+j-i-1>h+j-1.$$
The second implication excludes $G_{h,j}>1$. This uses the earliest-arrival implication, not merely the formula for the gaps. Finally $F_{h,1}=h$; summing the gaps gives all arrivals.

**Theorem 2 (entire arrival vector).** For $1\le j\le h$ and $e\ge1$,
$$p_h(j,e):=\Pr(J=j,E=e)=\Pr(L_j=h-j+e+1).$$
The only other atom is
$$p_h(h+1,0)=C_h(2h),$$
where $C_d(W)=\Pr(B_d\le W)$. These masses and $F_{h,k}=h+k-1+e\mathbf1_{k>j}$ determine the full joint distribution of $(F_{h,1},\ldots,F_{h,h+1})$.

**Proof.** By Theorem 1, $G_{h,j}=e+1$ is equivalent to $L_j=h-j+e+1$. Uniqueness makes this exactly the event $(J,E)=(j,e)$. No stall is equivalent to completion at the earliest possible length $2h$. Every vector determines its gap position and size, or the no-stall case; hence distinct atoms give distinct vectors. All events depend on a finite window through $R(h)$ and therefore have limiting frequencies by §2.

**Relation to first repetition.** The initial non-repetitive complexity $I_h$ [9] counts the distinct initial length-$h$ blocks before their first repeat. Here $J=I_h$, including the case $I_h=h+1$. The full process requires the additional integer $E$.

<!-- page -->
## 3.1. Explicit evaluation and consequences

For $d\ge1$, let $q\le d<Q$ be consecutive continued-fraction denominators of $\alpha$, starting at 1. Set
$$\delta=\|q\alpha\|,\quad\varepsilon=\|Q\alpha\|,\quad
b=Q-d,\quad a=1+((b-1)\bmod q),\quad s=W-2d+1.$$
The complete-collection law [1] and recurrence formula [3,7,10] are
$$C_d(W)=\begin{cases}0&s\le0,\\2s\delta&1\le s<a,\\(q+s)\delta&a\le s<b,\\1-(Q-s)\varepsilon&b\le s<b+q,\\1&s\ge b+q,\end{cases}
\qquad R(d)=d-1+q+Q.$$
Use $C_0(W)=1$ for $W\ge0$ and a separate denominator pair for each positive subscript. The inclusive last-wait tail [12] is
$$S_j(g)=\begin{cases}1&g\le1,\\C_{j-1}(2j+g-3)-C_j(2j+g-2)&g\ge2.\end{cases}$$
Therefore, with $g=h-j+e+1$,
$$p_h(j,e)=S_j(g)-S_j(g+1).$$
Equivalently, writing $t=h+j+e$, the joint atom uses only four CDF values:
$$p_h(j,e)=C_j(t)-C_j(t-1)-C_{j-1}(t-1)+C_{j-1}(t-2).$$
Together with the no-stall atom, this is a finite exact algorithm for any fixed $h$. It does not assume independence of any arrival times.

**Consequences.** At every start, $B_h=2h+E$. Thus
$$\Pr(E\le e)=C_h(2h+e)\quad(e\ge0),\qquad
\max E=R(h)-2h=q+Q-h-1.$$
The largest gap anywhere in the collection process is $q+Q-h$. The maximum is attained with positive frequency. The mean excess is $\mathbb E E=\mathbb E B_h-2h$, with no-stall starts contributing zero. Conditioning on a stall divides this mean by $1-C_h(2h)$.

For arbitrary integer bounds $w_1,\ldots,w_{h+1}$, the simultaneous arrival probability is obtained by summing $p_h(j,e)$ over the atoms satisfying $h+k-1+e\mathbf1_{k>j}\le w_k$ for every $k$. This supplies all joint events, as well as each marginal.

<!-- page -->
## 3.2. All 377 processes at length 100

Put $\delta=19-100\alpha$ and $\varepsilon=279\alpha-53$. The complete list of positive atoms is short when grouped by equal mass. All unspecified pairs have probability zero.

| $J$ | $E$ | Number of atoms | Mass per atom |
|:---|:---|---:|:---|
| 79 | 1–78 | 78 | $\delta$ |
| 80–99 | 78 | 20 | $\delta$ |
| 100 | 1–77 and 79–178 | 177 | $\delta$ |
| 100 | 78 | 1 | $2\delta$ |
| 100 | 179–278 | 100 | $\varepsilon$ |
| 101 | 0 | 1 | $2\delta$ |

Hence the probabilities of a stall after discovery 79, after discoveries 80–99 combined, and after discovery 100 are 25.8478%, 6.6276% and 66.8618%, respectively. No stall occurs at discoveries 1–78. The no-stall probability is 0.6628%.

The unconditional mean excess is $-818700+4310150\alpha\approx85.6695$. Conditional on a stall it is 86.2410 increments. The maximum excess is 278, the maximum wait is 279, and completion ranges from 200 to 478 increments. At $J=80,\ldots,99$, the excess is always 78.

**Changing the pattern length.** The count below is the number of distinct arrival vectors having strictly positive limiting probability.

| $h$ | Arrival vectors | No stall | Stall after discovery $h$ |
|---:|---:|---:|---:|
| 5 | 16 | 30.0994% | 69.9006% |
| 10 | 21 | 30.0994% | 5.0166% |
| 16 | 35 | 7.8940% | 36.8483% |
| 21 | 98 | 2.1392% | 77.5386% |
| 79 | 177 | 1.4764% | 41.6815% |
| 99 | 100 | 67.1932% | 0.3314% |
| 100 | 377 | 0.6628% | 66.8618% |
| 101 | 378 | 0.6628% | 0.6628% |
| 279 | 1,493 | 0.1509% | 78.9509% |
| 1,000 | 2,151 | 0.1509% | 0.1509% |

At $h=101$, only 0.6628% wait for the final discovery, but 98.6745% stall earlier. The last wait alone therefore omits most of the delay at this adjacent length.

<!-- page -->
## 4. The exact threshold at rank 52

**Theorem 3.** $K(52)=1875$, an increase of 36 arms from $K(51)=1839$ [12, Theorem 3].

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

**Boundary witnesses.** The all-span binomial moments [4, §7] give the following exact rankings. The strict prefix counts the longest spans already in their required places. The archive includes the reduced rational differences $|E_{51}|-|E_{D-2}|$.

| Arms | Spans tested | $D-51$ | Candidate rank | Span-two rank | Strict prefix |
|---:|---:|---:|---:|---:|---:|
| 1,871 | 1,867 | 1,816 | 53 | 52 | 51 |
| 1,873 | 1,869 | 1,818 | 53 | 52 | 51 |
| 1,875 | 1,871 | 1,820 | 52 | 53 | 52 |
| 1,877 | 1,873 | 1,822 | 52 | 53 | 52 |
| 1,879 | 1,875 | 1,824 | 52 | 53 | 52 |
| 1,881 | 1,877 | 1,826 | 52 | 53 | 52 |

Failure at 1,873 gives the lower bound. The scan proves success at 1,875. The certificate begins at 1,877, overlapping the last three rows.

<!-- page -->

## 5. A certificate from 1,877 arms onward

In Sections 5 and 6, $q$ denotes a span offset. Fix $q=51$ and $m\ge938$. We must prove $E_0>E_1>\cdots>E_q>0$ and $E_q>|E_{2m-s}|$ for every $4\le s<2m-q$. Write $(x)_i$ for the falling factorial, with $(x)_0=1$.

**A fixed offset.** For $0\le p\le q$, set $s=2m-p$ in §4 and substitute $j=m-i$. Only $0\le i\le\lfloor p/2\rfloor$ can contribute. Now $a=p-2i$ and complementing the three binomials gives lower indices $a-2,a-1,a$. The binomial $\binom mj$ becomes $\binom mi$. Each term of $N$ is polynomial in $m$ of degree at most $i+3+a\le p+3$. Since $(2m)_{p+3}=p!B$ at this offset, the formula of [5, §2] gives
$$L_p=(2m+p)^4(2m)_{p+3},\qquad P_p=4mL_p E_p,\qquad \deg P_p\le p+8.$$
Thus $P_q$ is recovered exactly from 60 consecutive integer arguments beginning at 938. All denominators are positive on the ray.

**Adjacent comparisons.** For $0\le p<51$, a common denominator for $E_p-E_{p+1}$ is
$$4m(2m)_{p+4}(2m+p)^4(2m+p+1)^4.$$
Both cleared polynomials have degree at most $p+13$. Interpolate the numerator, cancel common linear factors and write $m=938+y$. In every one of the 51 pairs, numerator and denominator have positive constant terms and all remaining coefficients are nonnegative. This proves strict signed order down to $E_q$.

**Comparing both signs.** Put $L=L_q$, $P=P_q$ and $X=(2m-s)_q$. For $4\le s\le2m-q$, multiplication by $4mLw^4BX>0$ turns $E_q\pm E_{2m-s}$ into
$$V_\pm=X\left[Pw^4 B\ \pm\ L(UB-4mw^4N)\right]=\sum_j c_j^\pm(s)\binom mj.$$
The multipliers of $B$ and $N$ have total degree at most $\nu=2q+12=114$ in $m,s$. When computing a row, multiplying by $Am+C$ replaces the coefficient $c_j$ by
$$(Aj+C)c_j+Ajc_{j-1}.$$
This follows from $m\binom mj=j\binom mj+(j+1)\binom m{j+1}$. The initial rows in §4 and this recurrence specify every integer used below. The extra factor $X$ never vanishes on the comparison domain.

**Why the finite checks suffice.** Each multiplication raises the largest possible row index by at most one. Thus a row at fixed $s$ ends by $j=s+\nu$. For unbounded $s$ we instead control the coefficients as functions of two indices. The next section gives the degree bound that makes this second check finite.

<!-- page -->

## 6. Checking the signs on the infinite domain

**Large spans.** Put $a=2j-s$, $b=s-j$, so $j=a+b$. The row support satisfies $a\ge0$, $b\ge-\nu$. If $s=a+2b\ge2398$, then $b\ge600$ or $a\ge1200$. On the two resulting quadrants normalize as in [4, §3] by setting
$$H^\pm(a,b)=c_j^\pm(s)\frac{2^{2\nu}(b+\nu)!\,a!\,(j-1)_{\nu+3}}{2^a j!}.$$
The factor is positive there. A shift by $\ell$ in §5 contributes $(j)_\ell$ times a polynomial of degree at most $\nu-\ell$. After normalization the shifted binomial contributes, up to a power of two,
$$(b+\nu)_{\nu-\ell}(a)_{2\ell}(j-1)_{\nu+3}.$$
For $B$ the remaining factor has degree three. For $N$, division by the shifted binomial leaves a numerator of degree at most six over $(j-\ell-1)_3$, which cancels against $(j-1)_{\nu+3}$. The falling factorials vanish outside the original support. In either case the total degree is at most $3\nu+6=348$.

At each base take mixed forward differences of orders $(i,k)$ with $i+k\le348$. These $\binom{350}{2}=61{,}075$ entries per sign are all coefficients of the Newton expansion in the products $\binom{a-a_0}i\binom{b-b_0}k$. The products are nonnegative at integer points in the quadrant.

| Base $(a_0,b_0)$ | Sign | Positive | Zero | Negative |
|:---|:---:|---:|---:|---:|
| $(0,600)$ | $+$ | 43,953 | 17,122 | 0 |
| $(0,600)$ | $-$ | 43,657 | 17,418 | 0 |
| $(1200,-114)$ | $+$ | 58,359 | 2,716 | 0 |
| $(1200,-114)$ | $-$ | 58,307 | 2,768 | 0 |

At the first base the first positive horizontal orders are 51 for plus and 52 for minus. Choose the smallest $a$ of the same parity as $s$ at or above each order. For odd $s$ they are 51 and 53. For even $s$ both choices are 52. Plus requires $2m-s\ge51$, and minus is needed only for $2m-s\ge52$. Thus $a\le2m-s$, $j=(s+a)/2\le m$ and $b=(s-a)/2\ge600$. The positive horizontal term gives strict positivity.

**Remaining spans.** For $4\le s\le2397$ put $m_0=\max(938,\lceil(s+51)/2\rceil)$. Of 4,788 signed rows, 3,907 are already nonnegative. For the other 881, Vandermonde translation gives nonnegative coefficients $\sum_j c_j^\pm(s)\binom{m_0}{j-i}$ in the basis $\binom{m-m_0}i$. Only 287 minus rows vanish at the base, all at $s=2m_0-51$ with positive first difference. All other base values are positive.

At equality of spans, plus proves $2E_q>0$. Below the endpoint both signs are strict. Combining Sections 4–6 proves Theorem 3.

<!-- page -->

## 7. Shortest chains for every 139-arm pool

Number the leaves modulo 139. The allowed arcs comprise the directed rim, both hub spokes at each leaf and a fixed pool $S$ of optional directed arcs between distinct leaves, excluding rim arcs. A state is a spanning inclusion-minimal strongly connected subgraph. A move changes the state, deletes at most two arcs and may add allowed arcs simultaneously. The initial state consists of the rim and the two spokes at a prescribed leaf $b$. The target consists of all spokes. We count sequences of states.

**Theorem 4.** For every starting leaf and every one of the $2^{19043}$ pools the distance is 70 moves. Put $C=138!/2^{69}$. If $w(u,v)$ counts shortest chains using $u\to v$ at start zero, the number of shortest chains is
$$N_b(S)=3C+\sum_{(u,v)\in S}w\big((u-b)\bmod139,(v-b)\bmod139\big).$$

**Proof.** Each of the 139 rim arcs must be deleted, requiring at least 70 moves. The empty-pool construction attains this bound, with exactly $3C$ chains [6, Theorem 1]. A shortest chain has 140 deletion slots. Each optional arc introduced must be removed by the end, so at most one can occur, once introduced and once removed. Inclusion-minimality depends only on the arcs present. The chains using a given optional arc therefore remain exactly the same in every pool containing it. Add the disjoint classes and rotate the labels to start zero [6, Theorem 2].

**Timing counts.** There are $139\cdot137=19{,}043$ optional arcs. For each, the introduction and removal times satisfy $1\le i<j\le70$, giving $\binom{70}{2}=2415$ bins. The timing formulas [4, §5 and the references there] assign one profile to each family and span. The weight is the sum of its profile. Positive and zero counts include labelled arc multiplicities at start zero. First separate arcs incident with zero. Among the rest, forward arcs have $u<v$. A backward arc makes one contact for each true condition $u=138$ and $v=1$. Zero contacts give the interior family.

| Family | Arcs | Profiles | Positive bins | Zero bins |
|:---|---:|---:|---:|---:|
| Start-incident | 274 | 137 | 9,522 | 652,188 |
| Forward | 9,316 | 136 | 22,488,824 | 9,316 |
| Interior backward | 9,180 | 135 | 21,536,280 | 633,420 |
| One boundary contact | 272 | 136 | 233,036 | 423,844 |
| Both boundary contacts | 1 | 1 | 69 | 2,346 |
| **Total** | **19,043** | **545** | **44,267,731** | **1,721,114** |

The empty pool gives $3C$. For the singleton $b\to b+2$ the count is $3C+C/9453$. Allowing all optional arcs gives the reduced ratio
$$\frac{N_b(S_{\rm full})}{C}=\frac{3149983597030347679803865479617093998767351036209205630616381}{251391462131255817079257783537156215275117288250786743200}.$$

<!-- page -->

## 8. Reproducing the calculations

Extract the archive and run `python scripts/verify.py` with 64-bit Python 3.10 or later and Node.js 18 or later. The entry point runs the checks sequentially under a Windows process-tree memory limit of 27,500,000,000 bytes. Expanded timing tables are hashed without being written. The README gives distribution and fixed-pool queries.

**Direct discovery vectors.** For each $1\le h\le1000$ put $R=R(h)$. A tape of floor differences from index $-R$ through $R-1$ contains the windows at all cut phases $\{i\alpha\}$, $-R\le i\le0$. These are the $R+1$ distinct words of length $R$. Scan starting positions of actual length-$h$ binary strings from right to left. An ordered dictionary holds the first occurrence of each string in the current suffix. On insertion, move that string to the front; the order of every other first occurrence is unchanged.

At each tested start there are $h+1$ keys. Their positions, minus the start plus $h$, are all arrival times in order. Inspect every adjacent difference, check the earliest-arrival implication whenever it exceeds one, and check that there is at most one such difference. Sum exact cell lengths by $(J,E)$. Every required final occurrence lies within the tested window.

| Check for lengths 1–1,000 | Count |
|:---|---:|
| Phase cells | 1,657,730 |
| Adjacent arrival differences inspected | 1,037,552,705 |
| Positive arrival-vector masses | 1,425,245 |
| Cells without a stall | 5,666 |
| Cells with two or more stalls | 0 |
| Disagreements with Theorem 2 | 0 |

The full joint table is generated in canonical order and hashed. The archive stores all 1,000 summary rows and all atoms for eleven selected lengths, including every row at $h=100$. Aggregating the joint law by $E$ also reproduces the complete-collection CDF at every possible completion length. The auxiliary last-wait verifier regenerates all 6,431 wait masses and checks the v2.99 coverage and v2.100 guarantee-table digests. These are author-side calculations, not external validation.

**Exact arithmetic.** For word decisions we use
$$3799337236384/(2\cdot10^{13})<\alpha<3799337236385/(2\cdot10^{13}).$$
Both endpoints give the same floors and cut order. Probabilities are integer pairs $A+B\alpha$. Exact polynomial signs certify the finer bracket $N/10^{32}<\alpha<(N+1)/10^{32}$, where $N=18996686181920429097722420647103$. Every reported sign and rounded decimal agrees at both endpoints.

**Rank and timing.** Direct sums and binomial moments agree on all 11,232 errors in the six rank windows. All 244,300 mixed forward differences are nonnegative. The 545 decoded timing profiles agree with all 1,316,175 direct entries. Both expanded streams contain 45,988,845 data rows and 10,030,140,021 bytes including the header, with identical SHA-256. Checks also cover 135 interior spans, 45 five-arm bins by state enumeration, and both 137-arm tables from [12].

<!-- page -->
## Relation to earlier work

The combinatorial inputs are classical. The finite-factor complexity underlying partial collection is the trapezoidal shape studied by de Luca [13]; Bucci, De Luca and Fici [14, §2, Proposition 2.8] describe its equivalent characterizations. Section 2 gives the short argument needed here. The unique right-special vertex and the two-cycle Rauzy graph structure are reviewed in [11, §1.2]. The proof uses these properties and does not treat them as new features of GST.

Initial non-repetitive complexity [9] determines how many initial factors are different before the first repetition. Our coordinate $J$ is precisely this quantity. The additional coordinate $E$ measures the repeated occurrences between the last initial discovery and the resumption of discoveries. Theorem 1 proves that there is no later interruption before complete collection. Together these two coordinates specify the entire first-arrival vector; the finite-language frequencies supply its probability law.

Morse and Hedlund [3] give the worst-case recurrence length. Equation (1.1) of Rotondo and Vallée [10] states the formula used here. Their probabilistic setting varies the slope, whereas the present law fixes the GST slope and varies the starting rank. The recurrence bound, the initial repetition count and the vector of all discovery times are different observables.

Within GST, [2] supplies the finite language and its limiting frequencies; [1] determines complete collection; [8] reduces partial collection to shorter complete collection; and [12] determines the final wait at one length. The additional deduction in this paper is the earliest-arrival implication at every intermediate discovery and its consequence that only one stall is possible. This makes the last-wait laws at lengths $1,\ldots,h$ sufficient to recover the simultaneous distribution of every arrival at length $h$. Sections 4–7 extend the exact rank and pool calculations of [4–6,12].

The literature comparison identifies the dependencies and the observables used in these cited works. It is not a claim that every equivalent formulation in the literature has been excluded. The structural argument in Sections 2–3 applies to a Sturmian word independently of its particular slope. The explicit probabilities and the computations here use the fixed GST slope.

<!-- page -->
## References

[1] Okino, K. (2026). Generative Structural Theory v2.99 — The Distribution of Observation Lengths Needed to See All Increment Patterns of the Least Stabilization Threshold and Shortest-Chain Counts for Every 133-Arm Pool. Zenodo. [DOI 10.5281/zenodo.24751060](https://doi.org/10.5281/zenodo.24751060).

[2] Okino, K. (2026). Generative Structural Theory v2.95. Finite Patterns and Frequencies of 36- and 38-Arm Increments in the Least Stabilization Threshold and Shortest-Chain Counts for Every 125-Arm Pool. Zenodo. [DOI 10.5281/zenodo.24715546](https://doi.org/10.5281/zenodo.24715546).

[3] Morse, M. and Hedlund, G. A. (1940). Symbolic Dynamics II. Sturmian Trajectories. American Journal of Mathematics, 62(1), 1–42. [DOI 10.2307/2371431](https://doi.org/10.2307/2371431).

[4] Okino, K. (2026). Generative Structural Theory v2.88. The Exact 1,367-Arm Threshold for the Thirty-Eighth-Largest Interior Backward-Chord Error and Shortest-Chain Counts for Every 111-Arm Pool. Zenodo. [DOI 10.5281/zenodo.24707377](https://doi.org/10.5281/zenodo.24707377).

[5] Okino, K. (2026). Generative Structural Theory v2.90. Computing the Least Stabilization Threshold at Any Fixed Rank and Counting Shortest Chains for Every 115-Arm Pool. Zenodo. [DOI 10.5281/zenodo.24707408](https://doi.org/10.5281/zenodo.24707408).

[6] Okino, K. (2026). Generative Structural Theory v2.37. Counting Shortest Chains on Odd Unit-Arm Stars, with Exact Weights for Seven and Nine Arms. Zenodo. [DOI 10.5281/zenodo.24575476](https://doi.org/10.5281/zenodo.24575476).

[7] Okino, K. (2026). Generative Structural Theory v2.98. Return Gaps and Shortest Complete Windows for Increment Patterns of the Least Stabilization Threshold and Shortest-Chain Counts for Every 131-Arm Pool. Zenodo. [DOI 10.5281/zenodo.24732952](https://doi.org/10.5281/zenodo.24732952).

[8] Okino, K. (2026). Generative Structural Theory v2.100 — The Distribution of Missing Pattern Counts for Increments of the Least Stabilization Threshold, Sharp Guarantees for Partial Collection, and Shortest-Chain Counts for Every 135-Arm Pool. Zenodo. [DOI 10.5281/zenodo.24751070](https://doi.org/10.5281/zenodo.24751070).

[9] Nicholson, J. and Rampersad, N. (2016). Initial non-repetitive complexity of infinite words. Discrete Applied Mathematics, 208, 114–122. [DOI 10.1016/j.dam.2016.03.010](https://doi.org/10.1016/j.dam.2016.03.010).

[10] Rotondo, P. and Vallée, B. (2017). The recurrence function of a random Sturmian word. Proceedings of ANALCO 2017, 100–114. [DOI 10.1137/1.9781611974775.10](https://doi.org/10.1137/1.9781611974775.10).

[11] Wojcik, C. (2025). α-numbers, diophantine exponent and factorisations of sturmian words. [arXiv:2504.13636](https://arxiv.org/abs/2504.13636), §1.2.

[12] Okino, K. (2026). Generative Structural Theory v2.101 — Waiting for the Last Increment Pattern of the Least Stabilization Threshold and Shortest-Chain Counts for Every 137-Arm Pool. Zenodo. [DOI 10.5281/zenodo.24751088](https://doi.org/10.5281/zenodo.24751088).

[13] de Luca, A. (1999). On the combinatorics of finite words. Theoretical Computer Science, 218(1), 13–39. [DOI 10.1016/S0304-3975(98)00248-5](https://doi.org/10.1016/S0304-3975(98)00248-5).

[14] Bucci, M., De Luca, A. and Fici, G. (2013). Enumeration and structure of trapezoidal words. Theoretical Computer Science, 468, 12–22. [DOI 10.1016/j.tcs.2012.11.007](https://doi.org/10.1016/j.tcs.2012.11.007).

© 2026 Koji Okino · [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/).

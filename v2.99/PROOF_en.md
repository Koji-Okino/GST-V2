# Generative Structural Theory v2.99 — The Distribution of Observation Lengths Needed to See All Increment Patterns of the Least Stabilization Threshold and Shortest-Chain Counts for Every 133-Arm Pool

Koji Okino · SD Lab LLC · ORCID 0009-0003-9273-9813  
4 December 2026 · DOI 10.5281/zenodo.24751060

**Abstract.** How long must we observe the increments of the least stabilization threshold to see every recurring pattern of a given length? For length 100, the median is 275 increments and the 95th percentile is 412. A guarantee requires 478. We determine the distribution for every fixed length, characterize when the earliest completion has elevated probability, prove $K(49)=1767$ and give shortest-chain counts for every fixed pool on 133 arms.

## 1. The first complete window

Label the leaves of a unit-arm star $0,\ldots,2m$ in rim order. An interior backward chord $u\to v$ satisfies $2\le v<u\le 2m-1$. Its span is $d=u-v$, with maximum $D=2m-3$. Rank distinct spans by decreasing absolute error $|E_{D-d}|$ from §4. Let $K(r)$ be the least odd size from which the $r$ longest spans permanently occupy the first $r$ places in strictly decreasing order of span. A missing required span or a tie in a required comparison fails the test.

Eventually $K(r+1)-K(r)$ is 36 or 38. Encode these as 0 and 1. Fix $h\ge1$. Starting at rank $r$, let $T_h(r)$ count the increments through the first appearance of all $h+1$ recurring length-$h$ words, allowing overlaps. Write $C_h(W)$ for the natural density of ranks with $T_h(r)\le W$. For the increment tail $\mathbf{x}$ starting at any sufficiently late rank $r$, the notation of [8, §10.10] gives $T_h(r)=R'_{\mathbf{x}}(h)=\alpha_{\mathbf{x}}(h)+h$.

**Theorem 1.** Let $\lambda$ be the unique positive root of
$$f(x)=x^6-30x^5-232x^4-2x^3-61x^2-24x-4,$$
and put $\alpha=(\lambda-36)/2$. For consecutive convergent denominators $q\le h<Q$ of $\alpha$, starting at 1, set
$$\delta=\|q\alpha\|,\quad\varepsilon=\|Q\alpha\|,\quad b=Q-h,\quad a=1+((b-1)\bmod q).$$
Here $\|\cdot\|$ denotes distance to the nearest integer. For integer $W\ge0$ put $s=W-2h+1$. Then
$$C_h(W)=\begin{cases}0 & s\le0,\\2s\delta & 1\le s<a,\\(q+s)\delta & a\le s<b,\\1-(Q-s)\varepsilon & b\le s<b+q,\\1 & s\ge b+q.\end{cases}$$

Empty ranges contribute nothing. The least length guaranteeing completion at all sufficiently late ranks is $R(h)=h-1+q+Q$. The rank from which the guarantee applies may depend on $h$.

<!-- page -->
## 2. Proof of the distribution formula

**From ranks to phases.** One sign change in $f$ and rational substitution give $36.3799337236384<\lambda<36.3799337236385$. A rational root would be integral, so $\alpha$ is irrational. By [2, Theorem 1], for each fixed length $L$, every sufficiently late block has the form
$$w_i(x)=\lfloor x+(i+1)\alpha\rfloor-\lfloor x+i\alpha\rfloor,\qquad 0\le i<L.$$
The cuts $\{-j\alpha\}$ for $0\le j\le L$ label distinct words on left-closed, right-open cells of the unit circle. Each word has limiting frequency equal to its cell length. We apply this statement to the entire observation window. It does not require a common phase for the infinite increment sequence.

A length-$W$ window with $W\ge h$ samples $n=W-h+1=h+s$ points. If $W<2h$, fewer than $h+1$ words fit. Otherwise, completeness means visiting every cell of the length-$h$ partition. We can omit finitely many phase endpoints when computing densities. At each endpoint the full word agrees with one of the adjacent open cells.

**Orientation.** Reflect the circle if needed, writing $\beta=\pm\alpha$ so that $q\beta\equiv\delta$ and $Q\beta\equiv-\varepsilon$ modulo one. For the two convergents $p/q,P/Q$, the continued fraction gives $|qP-Qp|=1$ and $\alpha=(zP+p)/(zQ+q)$ with $z>1$. Hence
$$\delta=z\varepsilon>\varepsilon>0,\qquad Q\delta+q\varepsilon=1.$$
On $i\beta$ for $0\le i<q+Q$, the successor adds $q$ modulo $q+Q$ to the index. Indeed this is a single cycle, with $Q$ steps of length $\delta$ and $q$ of length $\varepsilon$ summing to one. After restricting to the first $Q$ points, each deleted point joins two gaps of lengths $\delta$ and $\varepsilon$. Thus any block of at most $Q$ consecutive orbit points has minimum separation at least $\delta$.

**The word cells.** Write $t_j=-j\beta$ modulo one for every integer $j$. Let $\ell=\lceil b/q\rceil$, $d_*=Q-\ell q=h-q+a$ and $M=\ell\delta+\varepsilon$. For $0\le j\le h$, the following table gives the successor of $t_j$ among the word cuts.

| Index of left cut | Index of right cut | Gap | Multiplicity |
|:---|:---|:---|---:|
| $q\le j\le h$ | $j-q$ | $\delta$ | $h-q+1$ |
| $0\le j\le q-a$ | $j+d_*$ | $M$ | $q-a+1$ |
| $q-a<j<q$ | $j+d_*-q$ | $M+\delta$ | $a-1$ |

The target ranges partition $0,\ldots,h$. The displayed positive displacements follow from the two congruences and sum to $d_*\delta+qM=1$. Each cycle must wind at least once, proving that these are precisely the successors. In particular, the shortest cells end at $t_j$ for $0\le j\le h-q$.

<!-- page -->
## 2.1. Which phases visit every cell?

**Fewer than $Q$ samples.** Suppose $1\le s<b$. A sample $x+i\beta$ hits the shortest cell ending at $t_j$ precisely when $x=t_k-y$ with $0<y<\delta$ and $k=i+j$. Thus for each $j$ the allowed indices are $j,\ldots,j+n-1$. Two consecutive lists together have $n+1\le Q$ entries, so their phase intervals have disjoint interiors for distinct indices. To hit every shortest cell, the same $k$ must work throughout. Intersecting the lists gives
$$h-q\le k\le n-1.$$
These $q+s$ disjoint intervals each have length $\delta$. On interval $k$ the samples are $t_l-y$ for $k-n+1\le l\le k$. If $k\ge h$, all cuts are sampled just to their left. If $k\le n-q-1$, the index range contains $-q,\ldots,h-q$, so every $t_j$ is sampled just to its right at $t_{j-q}-y=t_j+\delta-y$. Both cases give completion.

**The middle indices.** The remaining case requires $s<q$. Write $k=n-q+r$ with $0\le r\le q-s-1$. Nonnegative sample indices $0,\ldots,k$ hit exactly the cells ending at those indices. The negative indices $r+1-q,\ldots,-1$ hit exactly the cells beginning at $r+1,\ldots,q-1$, by the same right shift. A cell beginning at $j\ge q$ ends at $j-q\le k$. Hence only $0\le j\le r$ can still fail.

For $j>q-a$ in this range the end is $j+d_*-q\le h-q\le k$. Otherwise the end $j+d_*$ exceeds $k$ precisely when $j>r+s-a$. For $s\ge a$ this is impossible. For $s<a$, choose $j=\min(r,q-a)$. Both $r$ and $q-a$ exceed $r+s-a$, the latter because $r+s<q$. This cell is missed. Thus for $s<a$ just the two outer groups of $s$ indices each succeed. For $s\ge a$ all $q+s$ indices succeed.

**Example.** For $h=6$ we have $q=5$, $Q=16$, $a=5$ and $b=10$. With $W=12$ there are seven samples. The six candidate indices are $1,\ldots,6$, and only 1 and 6 work. Thus $C_6(12)=2\delta$. At $W=16$ the middle group has disappeared and all ten candidates work, giving $C_6(16)=10\delta$.

**At least $Q$ samples.** At $n=q+Q$ the largest sample gap is $\delta$, so all words occur. For $Q\le n<q+Q$ put $t=q+Q-n=b+q-s$. Remove the final $t$ samples from the full orbit. Each removed index $i$ has retained neighbours $i-q$ and $i-Q$, opening a gap of length $\delta+\varepsilon$. Only a shortest cell can be missed. Comparing its endpoints $t_{j+q},t_j$ with the two neighbours gives the failure interval
$$t_{i+j}-\varepsilon<x<t_{i+j}\pmod 1.$$
The sums $i+j$ range over $h-q+t=Q-s$ consecutive integers, at most $Q$. Distinct sums give disjoint intervals by separation. Their total length is $(Q-s)\varepsilon$, recovering [1, Theorem 2]. At $R(h)-1$ the failure density is $(h-q+1)\varepsilon>0$. This proves minimality and completes Theorem 1.

<!-- page -->
## 3. Means, quantiles and the earliest completion

The mass at $W$ is $C_h(W)-C_h(W-1)$ for $W\ge1$. For $0<p\le1$ the $p$-quantile is the least integer $W$ with $C_h(W)\ge p$. Summing $1-C_h(W)$ over $0\le W<R(h)$ gives
$$\mathbb E T_h=2h+b-1-\left[a(a-1)+(b-a)\left(q+\frac{a+b-1}{2}\right)\right]\delta+\left[qh-\frac{q(q-1)}2\right]\varepsilon.$$
The first $2h$ terms contribute one each. The next $b-1$ terms subtract the two arithmetic sums in $\delta$. The last $q$ terms contribute $(h-i)\varepsilon$ for $0\le i<q$.

| $h$ | Mean | Median | 90% | 95% | Guarantee |
|---:|---:|---:|---:|---:|---:|
| 5 | 15.3246 | 14 | 23 | 24 | 25 |
| 10 | 24.5722 | 24 | 30 | 30 | 30 |
| 20 | 42.1392 | 40 | 51 | 56 | 56 |
| 21 | 72.3076 | 67 | 107 | 114 | 120 |
| 100 | 285.6695 | 275 | 371 | 412 | 478 |
| 1,000 | 2,251.0750 | 2,215 | 2,494 | 2,494 | 2,494 |

**Two examples.** At $h=100$ the completion rate rises from 94.9452% at 411 increments to 95.0206% at 412. At $h=1000$, only 78.6268% have completed at 2,493. The last step accounts for the remaining 21.3732%, so both upper quantiles equal the guarantee.

<!-- plot -->

**Theorem 2.** For $h\ge5$, $C_h(2h)>2\delta$ holds exactly when the recurring words have two distinct frequencies.

**Proof.** In §2 the lengths $\delta,M,M+\delta$ are distinct. Only the last can be absent, exactly when $a=1$. If $a>1$, Theorem 1 at $s=1$ gives $2\delta$. If $a=1<b$, it gives $(q+1)\delta>2\delta$ since $q\ge5$. If $b=1$, it gives $1-(Q-1)\varepsilon=Q\delta-(Q-1-q)\varepsilon\ge(q+1)\delta$. For $h=1,\ldots,4$ we have $q=1$ and two frequencies, but the probability is $2\delta$ for $h<4$ and exceeds it for $h=4$.

By [7] the qualifying lengths from 5 through 1,000 are
$$5,\ 10,\ 15,\ 20,\ 36,\ 57,\ 78,\ 99,\ 178,\ 278,\ 378,\ 657,\ 936.$$

<!-- page -->

## 4. The exact threshold at rank 49

**Theorem 3.** $K(49)=1767$, an increase of 36 arms from $K(48)=1731$ [1, Theorem 3].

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

**Boundary witnesses.** The all-span binomial moments [4, §7] give the following exact rankings. The strict prefix counts the longest spans already in their required places. The archive includes the reduced rational differences $|E_{48}|-|E_{D-2}|$.

| Arms | Spans tested | $D-48$ | Candidate rank | Span-two rank | Strict prefix |
|---:|---:|---:|---:|---:|---:|
| 1,763 | 1,759 | 1,711 | 50 | 49 | 48 |
| 1,765 | 1,761 | 1,713 | 50 | 49 | 48 |
| 1,767 | 1,763 | 1,715 | 49 | 50 | 49 |
| 1,769 | 1,765 | 1,717 | 49 | 50 | 49 |

Failure at 1,765 gives the lower bound. The scan proves success at 1,767. The certificate starts at 1,769, overlapping the last row.

<!-- page -->

## 5. A certificate from 1,769 arms onward

In §§5–6, $q$ denotes a span offset. Fix $q=48$ and $m\ge884$. We must prove $E_0>E_1>\cdots>E_q>0$ and $E_q>|E_{2m-s}|$ for every $4\le s<2m-q$. Write $(x)_i$ for the falling factorial, with $(x)_0=1$.

**A fixed offset.** For $0\le p\le q$, set $s=2m-p$ in §4 and substitute $j=m-i$. Only $0\le i\le\lfloor p/2\rfloor$ can contribute. Now $a=p-2i$ and complementing the three binomials gives lower indices $a-2,a-1,a$. The binomial $\binom mj$ becomes $\binom mi$. Each term of $N$ is polynomial in $m$ of degree at most $i+3+a\le p+3$. Since $(2m)_{p+3}=p!B$ at this offset, the formula of [5, §2] gives
$$L_p=(2m+p)^4(2m)_{p+3},\qquad P_p=4mL_p E_p,\qquad \deg P_p\le p+8.$$
Thus $P_q$ is recovered exactly from 57 consecutive integer arguments beginning at 884. All denominators are positive on the ray.

**Adjacent comparisons.** For $0\le p<48$, a common denominator for $E_p-E_{p+1}$ is
$$4m(2m)_{p+4}(2m+p)^4(2m+p+1)^4.$$
Both cleared polynomials have degree at most $p+13$. Interpolate the numerator, cancel common linear factors and write $m=884+y$. In every one of the 48 pairs, numerator and denominator have positive constant terms and all remaining coefficients are nonnegative. This proves strict signed order down to $E_q$.

**Comparing both signs.** Put $L=L_q$, $P=P_q$ and $X=(2m-s)_q$. For $4\le s\le2m-q$, multiplication by $4mLw^4BX>0$ turns $E_q\pm E_{2m-s}$ into
$$V_\pm=X\left[Pw^4 B\ \pm\ L(UB-4mw^4N)\right]=\sum_j c_j^\pm(s)\binom mj.$$
The multipliers of $B$ and $N$ have total degree at most $\nu=2q+12=108$ in $m,s$. To compute a row, multiplication by $Am+C$ replaces its coefficient $c_j$ by
$$(Aj+C)c_j+Ajc_{j-1}.$$
This follows from $m\binom mj=j\binom mj+(j+1)\binom m{j+1}$. The initial rows in §4 and this recurrence specify every integer used below. The extra factor $X$ never vanishes on the comparison domain.

**Why the finite checks suffice.** Each multiplication raises the largest possible row index by at most one. Thus a row at fixed $s$ ends by $j=s+\nu$. For unbounded $s$ we instead control the coefficients as functions of two indices. The next section gives the degree bound that makes this second check finite.

<!-- page -->

## 6. Checking the signs on the infinite domain

**Large spans.** Put $a=2j-s$, $b=s-j$, so $j=a+b$. The row support satisfies $a\ge0$, $b\ge-\nu$. If $s=a+2b\ge2398$, then $b\ge600$ or $a\ge1200$. On the two resulting quadrants normalize as in [4, §3] by setting
$$H^\pm(a,b)=c_j^\pm(s)\frac{2^{2\nu}(b+\nu)!\,a!\,(j-1)_{\nu+3}}{2^a j!}.$$
The factor is positive there. A shift by $\ell$ in §5 contributes $(j)_\ell$ times a polynomial of degree at most $\nu-\ell$. After normalization the shifted binomial contributes, up to a power of two,
$$(b+\nu)_{\nu-\ell}(a)_{2\ell}(j-1)_{\nu+3}.$$
For $B$ the remaining factor has degree three. For $N$, division by the shifted binomial leaves a numerator of degree at most six over $(j-\ell-1)_3$, which cancels against $(j-1)_{\nu+3}$. The falling factorials vanish outside the original support. In either case the total degree is at most $3\nu+6=330$.

At each base take mixed forward differences of orders $(i,k)$ with $i+k\le330$. These $\binom{332}{2}=54{,}946$ entries per sign are all coefficients of the Newton expansion in the products $\binom{a-a_0}i\binom{b-b_0}k$. The products are nonnegative at integer points in the quadrant.

| Base $(a_0,b_0)$ | Sign | Positive | Zero | Negative |
|:---|:---:|---:|---:|---:|
| $(0,600)$ | $+$ | 39,618 | 15,328 | 0 |
| $(0,600)$ | $-$ | 39,337 | 15,609 | 0 |
| $(1200,-108)$ | $+$ | 52,452 | 2,494 | 0 |
| $(1200,-108)$ | $-$ | 52,403 | 2,543 | 0 |

At the first base the first positive horizontal orders are 48 for plus and 49 for minus. For even $s$ take $a=48$ for plus and $a=50$ for minus. For odd $s$ take $a=49$ for both. Use minus only for $s<2m-48$. Parity gives $j=(s+a)/2\le m$, and $b=(s-a)/2\ge600$. The indicated positive Newton coefficient contributes strictly to the chosen entry.

**Remaining spans.** For $4\le s\le2397$ put $m_0=\max(884,\lceil(s+48)/2\rceil)$. Of 4,788 signed rows, 3,960 are already nonnegative. For the other 828, Vandermonde translation gives nonnegative coefficients $\sum_j c_j^\pm(s)\binom{m_0}{j-i}$ in the basis $\binom{m-m_0}i$. Only 339 minus rows vanish at the base, all at $s=2m_0-48$ with positive first difference. All other base values are positive.

At equality of spans, plus proves $2E_q>0$. Below the endpoint both signs are strict. Combining §§4–6 proves Theorem 3.

<!-- page -->

## 7. Shortest chains for every 133-arm pool

Number the leaves modulo 133. The allowed arcs comprise the directed rim, both hub spokes at each leaf and a fixed pool $S$ of optional directed arcs between distinct leaves, excluding rim arcs. A state is a spanning inclusion-minimal strongly connected subgraph. A move changes the state, deletes at most two arcs and may add allowed arcs simultaneously. The initial state consists of the rim and the two spokes at a prescribed leaf $b$. The target consists of all spokes. We count sequences of states.

**Theorem 4.** For every starting leaf and every one of the $2^{17423}$ pools the distance is 67 moves. Put $C=132!/2^{66}$. If $w(u,v)$ counts shortest chains using $u\to v$ at start zero, the number of shortest chains is
$$N_b(S)=3C+\sum_{(u,v)\in S}w\big((u-b)\bmod133,(v-b)\bmod133\big).$$

**Proof.** Each of the 133 rim arcs must be deleted, requiring at least 67 moves. The empty-pool construction attains this bound, with exactly $3C$ chains [6, Theorem 1]. A shortest chain has 134 deletion slots. Each optional arc introduced must be removed by the end, so at most one can occur, once introduced and once removed. Inclusion-minimality depends only on the arcs present. The chains using a given optional arc therefore remain exactly the same in every pool containing it. Add the disjoint classes and rotate the labels to start zero [6, Theorem 2].

**Timing counts.** There are $133\cdot131=17{,}423$ optional arcs. For each, the introduction and removal times satisfy $1\le i<j\le67$, giving $\binom{67}{2}=2211$ bins. The timing formulas [4, §5 and the references there] assign one profile to each family and span. The weight is the sum of its profile. Positive and zero counts include labelled arc multiplicities at start zero. First separate arcs incident with zero. Among the rest, forward arcs have $u<v$. A backward arc makes one contact for each true condition $u=132$ and $v=1$. Zero contacts give the interior family.

| Family | Arcs | Profiles | Positive bins | Zero bins |
|:---|---:|---:|---:|---:|
| Start-incident | 262 | 131 | 8,712 | 570,570 |
| Forward | 8,515 | 130 | 18,818,150 | 8,515 |
| Interior backward | 8,385 | 129 | 17,985,825 | 553,410 |
| One boundary contact | 260 | 130 | 204,490 | 370,370 |
| Both boundary contacts | 1 | 1 | 66 | 2,145 |
| **Total** | **17,423** | **521** | **37,017,243** | **1,505,010** |

The empty pool gives $3C$. For the singleton $b\to b+2$ the count is $3C+C/8646$. Allowing all optional arcs gives the reduced ratio
$$\frac{N_b(S_{\rm full})}{C}=\frac{30324517923525420560347679476096069283400937205478907331839}{2646629725902338632760059041389837821996861664699988000}.$$

<!-- page -->

## 8. Reproducing the calculations

Extract the archive and run `python scripts/verify.py` with 64-bit Python 3.10 or later and Node.js 18 or later. The command checks the manifest and runs the calculations sequentially. The README explains how to evaluate another pool or request a rational quantile.

**A direct count on the circle.** For each $1\le h\le1000$, partition the phases at length $R=R(h)$. On the cell beginning at $\{i\alpha\}$, $-R\le i\le0$, successive length-$h$ words are the labels of $\{(i+j)\alpha\}$ in the partition for $h$, starting with $j=0$. The label is the index of the last cut at or below the point. Keep the points in orbit order, count occurrences of each label and advance the right end until all labels occur. Remove the leftmost point and repeat. The minimal right end can only move forward.

A segment of $m$ labels gives a first complete prefix of $m+h-1$ increments. Adding the corresponding phase-cell lengths gives the first-completion masses directly, without the branches of Theorem 1. Rational endpoints separated by $10^{-32}$ bracket $\alpha$, certified by opposite polynomial signs. The verifier checks that the continued fractions agree through the first denominator above 1,000 and that all relevant floors agree at both endpoints. Subtracting indices certifies the comparisons between orbit points and cuts. Each mass is an exact pair $(A,B)$ representing $A+B\alpha$.

**Results.** The sweep covers 1,657,730 phase cells. All 656,730 pairs $(h,W)$ with $2h\le W\le R(h)$ agree with Theorem 1. Means computed from first-completion masses and 3,000 quantiles agree with §3. The first 5,328 rows reproduce the coverage table in [1] byte for byte. Counting gap lengths directly recovers the 17 two-frequency cases through 1,000 in [7], including the four small lengths.

**Earliest completion.** For selected lengths, the entries below are percentages at $W=2h$. Lengths 5, 10 and 15 share $q=5$ with lengths 6, 9 and 11. The latter three have $a>1$ and the same baseline probability $2\delta$.

| $h$ | 5 | 6 | 9 | 10 | 11 | 15 | 20 | 21 | 36 |
|:---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| % | 30.0994 | 10.0331 | 10.0331 | 30.0994 | 10.0331 | 40.7953 | 78.6082 | 2.1392 | 23.5310 |

**Rank 49.** Direct binomial sums and the moment method agree on 7,048 signed errors. The program checks 48 adjacent comparisons, 219,784 mixed differences and 4,788 signed rows, including 339 zero base values with positive first differences.

**Timing tables.** The decoder reconstructs each profile from its first row, diagonal, changes in removal time and their slopes in introduction time. All $521\cdot2211=1{,}151{,}931$ integers match the direct formulas. Each expanded stream has 38,522,253 data rows and 7,941,507,840 bytes including the header. Both yield the SHA-256 digest in `data/expanded.json`. Separate checks cover all 129 interior spans and 45 bins from direct five-arm enumeration. The regenerated 131-arm arc and profile tables agree byte for byte with [1].

<!-- page -->

## Relation to earlier work

The guaranteed length is the Morse–Hedlund recurrence function [3]. Allouche and Shallit [8, §10.10, p. 333] distinguish the zero-based starting position $\alpha_{\mathbf{x}}(h)$ of the last new factor from the length $R'_{\mathbf{x}}(h)$ of the shortest prefix containing every length-$h$ factor. The latter counts the additional $h$ letters needed to read that factor. The indexed function $\alpha_{\mathbf{x}}$ is distinct from our fixed slope $\alpha$. Rotondo and Vallée [9] choose a slope uniformly and study a limiting distribution of the recurrence function. Here the slope and $h$ are fixed. The starting rank varies. Theorem 1 gives the distribution of $R'_{\mathbf{x}}(h)$ over these tails, extending the final $q$ pre-guarantee lengths in [1] to all observation lengths.

## References

[1] Okino, K. (2026). Generative Structural Theory v2.98. Return Gaps and Shortest Complete Windows for Increment Patterns of the Least Stabilization Threshold and Shortest-Chain Counts for Every 131-Arm Pool. Zenodo. [DOI 10.5281/zenodo.24732952](https://doi.org/10.5281/zenodo.24732952).

[2] Okino, K. (2026). Generative Structural Theory v2.95. Finite Patterns and Frequencies of 36- and 38-Arm Increments in the Least Stabilization Threshold and Shortest-Chain Counts for Every 125-Arm Pool. Zenodo. [DOI 10.5281/zenodo.24715546](https://doi.org/10.5281/zenodo.24715546).

[3] Morse, M. and Hedlund, G. A. (1940). Symbolic Dynamics II. Sturmian Trajectories. American Journal of Mathematics, 62(1), 1–42. [DOI 10.2307/2371431](https://doi.org/10.2307/2371431).

[4] Okino, K. (2026). Generative Structural Theory v2.88. The Exact 1,367-Arm Threshold for the Thirty-Eighth-Largest Interior Backward-Chord Error and Shortest-Chain Counts for Every 111-Arm Pool. Zenodo. [DOI 10.5281/zenodo.24707377](https://doi.org/10.5281/zenodo.24707377).

[5] Okino, K. (2026). Generative Structural Theory v2.90. Computing the Least Stabilization Threshold at Any Fixed Rank and Counting Shortest Chains for Every 115-Arm Pool. Zenodo. [DOI 10.5281/zenodo.24707408](https://doi.org/10.5281/zenodo.24707408).

[6] Okino, K. (2026). Generative Structural Theory v2.37. Counting Shortest Chains on Odd Unit-Arm Stars, with Exact Weights for Seven and Nine Arms. Zenodo. [DOI 10.5281/zenodo.24575476](https://doi.org/10.5281/zenodo.24575476).

[7] Okino, K. (2026). Generative Structural Theory v2.97. Lengths with Exactly Two Pattern Frequencies for Increments of the Least Stabilization Threshold and Shortest-Chain Counts for Every 129-Arm Pool. Zenodo. [DOI 10.5281/zenodo.24717287](https://doi.org/10.5281/zenodo.24717287).

[8] Allouche, J.-P. and Shallit, J. (2003). Automatic Sequences. Theory, Applications, Generalizations. Cambridge University Press, §10.10, Appearance. [DOI 10.1017/CBO9780511546563](https://doi.org/10.1017/CBO9780511546563).

[9] Rotondo, P. and Vallée, B. (2017). The Recurrence Function of a Random Sturmian Word. Proceedings of ANALCO 2017, 100–114. [DOI 10.1137/1.9781611974775.10](https://doi.org/10.1137/1.9781611974775.10).

© 2026 Koji Okino · Creative Commons Attribution 4.0 International.

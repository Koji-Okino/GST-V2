# Generative Structural Theory v2.101 — Waiting for the Last Increment Pattern of the Least Stabilization Threshold and Shortest-Chain Counts for Every 137-Arm Pool

Koji Okino · SD Lab LLC · ORCID 0009-0003-9273-9813  
4 December 2026 · DOI 10.5281/zenodo.24751088

**Abstract.** For each fixed length $h$, we measure the number of additional increments between the first appearances of the last two distinct patterns at the same starting rank. A wait longer than one forces the first $h$ patterns to appear without repetition. This gives the joint distribution of the two arrival times and an explicit list of the possible waits and their probabilities. At $h=100$ the mean wait is 71.2900 and the maximum is 279, although the two guarantee lengths differ by 201. We also prove $K(51)=1839$ and count shortest chains for every fixed pool on 137 arms.

## 1. Two arrivals at one starting rank

Label the leaves of a unit-arm star $0,\ldots,2m$ in rim order. An interior backward chord $u\to v$ has $2\le v<u\le 2m-1$ and span $d=u-v\le D=2m-3$. Rank distinct spans once each by decreasing absolute error $|E_{D-d}|$ (§4). Let $K(r)$ be the least odd size from which the $r$ longest spans occupy the first $r$ places in strictly decreasing order of span at every odd size. A missing required span or a tie in a required comparison fails the test.

Eventually the increments $K(r+1)-K(r)$ are 36 or 38. Encode them by 0 and 1. There are $h+1$ recurring binary patterns of length $h$ [2]. Read consecutive increments from rank $r$, counting overlapping occurrences. Let $A=T_{h,1}(r)$ and $B=T_{h,0}(r)$ be the first prefix lengths containing $h$ and $h+1$ distinct patterns, respectively. The wait is $L_h(r)=B-A$.

**Example.** For $h=100$, the sharp guarantees for $A$ and $B$ are 277 and 478 [8]. Their difference compares two maxima taken separately. In fact, when $B=478$, the hundredth distinct pattern first appears at increment 199. The wait then lasts 279 increments.

| Mean | Median | 90th percentile | 95th percentile | Maximum |
|---:|---:|---:|---:|---:|
| 71.2900 | 52 | 172 | 213 | 279 |

At this length 33.1382% of starts finish one increment after the hundredth pattern, while 5.8847% wait more than 201. All probabilities in this paper are limiting proportions of starting ranks. Each pointwise statement about these patterns applies to every sufficiently late start for fixed $h$.

<!-- page -->
## 2. When can the last pattern take longer?

**The finite language.** Let $\alpha=(\lambda-36)/2$, where $\lambda$ is the unique positive root of
$$f(x)=x^6-30x^5-232x^4-2x^3-61x^2-24x-4.$$
There is one sign change and $36.3799337236384<\lambda<36.3799337236385$. A rational root would be integral. In particular $\alpha$ is irrational. By [2, Theorem 1], for each fixed $W$ all sufficiently late windows of $W$ increments are words of the form
$$w_i(x)=\lfloor x+(i+1)\alpha\rfloor-\lfloor x+i\alpha\rfloor,\quad 0\le i<W,\quad 0\le x<1.$$
The cuts at $\{-j\alpha\}$ for $0\le j\le W$ give $W+1$ half-open intervals with distinct words and limiting frequencies equal to their lengths. We use this for finite windows through the complete-collection guarantee $R(h)$ in §3. No single phase for an infinite tail is assumed.

**Theorem 1 (the last two discoveries).** For every fixed $h\ge1$ and every sufficiently late $r$,
$$L_h(r)>1\quad\Longrightarrow\quad A=2h-1.$$
Equivalently, if $A\ge2h$, the last pattern appears at $A+1$.

**Proof.** Form the Rauzy graph with the $h$ recurring words of length $h-1$ as vertices. A length-$h$ pattern is an edge from its prefix to its suffix of length $h-1$. For $h=1$ take the empty vertex with two labelled loops. All vertices extend to the right. Since there are $h+1$ edges, precisely one vertex has two outgoing edges and every other vertex has one [11, §1.2]. Successive patterns trace a walk.

Let $e$ be the last edge to appear. If its tail has only one outgoing edge, the edge immediately preceding $e$ cannot have appeared earlier. Any earlier occurrence would already have forced $e$ on the next step. Thus the preceding edge was the penultimate discovery and $L_h=1$.

Otherwise, delete $e$ temporarily. Each vertex now has exactly one successor. The walk up to but excluding the first occurrence of $e$ uses all $h$ remaining edges. As soon as any edge repeats, the walk in this reduced graph cycles through previously seen edges. It must therefore have seen all $h$ edges before the first repetition. The first edge ends at increment $h$, so the $h$th ends at $2h-1$. This proves the implication.

**A short walk.** At $h=2$ the phase $x=0.9$ gives the prefix $100001$. Its edges are $10,00,00,00,01$. The first two distinct edges finish by increment 3. Edge $01$ finishes at 6, so the wait is 3.

**Connection with first repetition.** Let $I_h$ count distinct initial length-$h$ blocks before the first repeat [9]. Then $L_h>1$ if and only if $I_h=h$. The forward direction follows from Theorem 1 and a repeat at the next step. The reverse direction follows directly from the definition. When $I_h=h+1$, both discoveries are as early as possible and $L_h=1$.

<!-- page -->
## 3. The joint law and the distribution of the wait

**Inputs.** Write $C_d(W)$ for the limiting probability that a window of length $W$ contains every recurring length-$d$ pattern, and put $C_0(W)=1$ for $W\ge0$. For $d\ge1$ take consecutive continued-fraction denominators $q\le d<Q$ of $\alpha$ starting at 1. Define
$$\delta=\|q\alpha\|,\quad \varepsilon=\|Q\alpha\|,\quad b=Q-d,\quad a=1+((b-1)\bmod q),\quad s=W-2d+1.$$
Here $\|\cdot\|$ means distance to the nearest integer. The recurrence formula [3, 7] gives $R(d)=d-1+q+Q$. The complete-collection law [1, Theorem 1] is
$$C_d(W)=\begin{cases}0&s\le0,\\2s\delta&1\le s<a,\\(q+s)\delta&a\le s<b,\\1-(Q-s)\varepsilon&b\le s<b+q,\\1&s\ge b+q.\end{cases}$$
Use the pair for each subscript separately. For $u=2h-1$, the partial-collection identity [8, §3] gives $A=\max\{u,T_{h-1,0}(r)\}$, with $T_{0,0}=0$. Thus $\Pr(A\le W)=C_{h-1}(W)$ for $W\ge u$.

**Why the partial identity holds.** At least $h$ edges require $W\ge u$. A walk using $h$ distinct edges visits every vertex. At an unvisited vertex the sole unused edge would have to supply both the incoming and the outgoing edge, forming an isolated loop. This is impossible because the full graph admits a walk covering every edge. Conversely, at $W\ge u$ a walk visiting all $h$ vertices has at least $h$ steps and repeats a vertex. Its distinct edges include the $h-1$ first entries to new vertices and the edge at the first repeat. This last edge is new because its tail has never been left before.

**Theorem 2 (same-start law).** Put $S_h(g)=\Pr(L_h\ge g)$. For integer $g\le1$ it is 1. For $g\ge2$,
$$S_h(g)=C_{h-1}(2h+g-3)-C_h(2h+g-2).$$
The mass at $g\ge1$ is $S_h(g)-S_h(g+1)$. Every mass for $g\ge2$ lies at $(A,B)=(u,u+g)$. The remaining joint masses are
$$\Pr(A=t,B=t+1)=\begin{cases}C_h(u+1)&t=u,\\ C_{h-1}(t)-C_{h-1}(t-1)&t>u.\end{cases}$$

**Proof.** Set $W=u+g-2$. Since $B\ge A+1$, the event $B\le W+1$ is contained in $A\le W$. Their difference is $A\le W,\ B\ge W+2$. A start in the difference waits at least two steps, so Theorem 1 forces $A=u$ and hence $L_h\ge g$. Conversely, $L_h\ge g$ forces $A=u$ and $B\ge u+g=W+2$. Subtraction gives the tail. At $t=u$, completion by $u+1$ forces the earliest possible pair. For $t>u$, every arrival at $t$ finishes at $t+1$ by Theorem 1.

The mean is $\sum_{g\ge1} S_h(g)$. The quantile at level $\rho$ is the least integer $g$ with $1-S_h(g+1)\ge\rho$.

<!-- page -->
## 3.1. Possible waits and their exact probabilities

Use $q,Q,a,b,\delta,\varepsilon$ for $d=h$ and put $M=b+q$. Consecutive convergents give $Q\delta+q\varepsilon=1$ by their determinant and opposite errors, with $0<\varepsilon<\delta$.

**Corollary 1.** The largest wait is $q+Q-h$ and its probability is $\|Q\alpha\|$. The following rules give the mass $m_g=\Pr(L_h=g)$ for every $g\ge2$. Assign the remaining mass to 1. Brackets denote indicators and contributions at coincident indices add.

**At a convergent denominator.** If $h=q>1$, write $p$ for the preceding denominator. For $h=q=1$ use the convention $p=1$. Then
$$m_g=\delta[2\le g\le b]+\delta[g=p]+\varepsilon[b<g\le Q].$$
In particular every wait from 1 through $Q$ occurs.

**Between convergent denominators.** If $q<h<Q$, then
$$m_g=(\delta-\varepsilon)[g=b]+\varepsilon[g=M]+
\begin{cases}\delta[g=a]&a<q,\\ \delta[2\le g\le q]&a=q.\end{cases}$$
Thus $a<q$ allows at most four different waits including 1.

**Proof.** The two $s$ arguments in Theorem 2 are $g$ and $g-1$. When $h=q>1$, the first term uses $(p,h)$ with $b'=1$. It equals $1-(h-g)\delta$ through $g=p$ and 1 thereafter. Write $Q=ch+p$ with $c\ge1$, so $a=p$ and $b\ge p$. Subtracting the second term gives, for $2\le g\le M$,
$$S_h(g)=\begin{cases}1-(h+g-2)\delta&g\le p,\\1-(h+g-1)\delta&p<g\le b,\\(Q-g+1)\varepsilon&b<g\le M.\end{cases}$$
For $h=1$ the first term is 1 and the last two branches still apply. Differencing gives the first rule, including $p=b$.

When $h>q$ both terms use $(q,Q)$, with $b'=b+1$. If $a<q$, then $a'=a+1$. The tail equals $2\delta$ for $2\le g\le a$, then $\delta$ for $a<g\le b$, then $\varepsilon$ for $b<g\le M$. If $a=q$, then $a'=1$ and the first range instead gives $(q-g+2)\delta$. Differencing gives the second rule. Empty ranges are ignored.

Always $L_h\le R(h)-u=M$ and the mass at $M$ is $\varepsilon>0$. Each word cell has positive frequency, so the bound is sharp at arbitrarily late starts. The mass at 1 is positive since $C_h(2h)>0$.

<!-- page -->
## 3.2. Why length 100 stands out

The denominators around 100 are 79, 100 and 279. Put $\delta=19-100\alpha$ and $\varepsilon=279\alpha-53$. At $h=100$, Corollary 1 gives $p=79$ and $b=179$. The whole distribution has the following four classes.

| Wait in increments | Number of values | Probability per value | Percent per value |
|:---|---:|---:|---:|
| 1 | 1 | $100\delta$ | 33.1382% |
| 2–78 and 80–179 | 177 | $\delta$ | 0.3314% |
| 79 | 1 | $2\delta$ | 0.6628% |
| 180–279 | 100 | $\varepsilon$ | 0.0754% |

In particular $\Pr(L_{100}>201)=78\varepsilon$ and $\mathbb E L_{100}=-906878+4774250\alpha$. The 78 integers from 202 through 279 all have the same probability. The maximum occurs exactly at $(A,B)=(199,478)$.

<!-- plot -->

**Adjacent lengths.** At 99 the only waits are 1 and 80. At 101 the only waits are 1, 78, 178 and 278. The sharp drop in the mean on either side of 100 comes from a change in the set of possible waits as well as their frequencies.

| $h$ | Mean | Median | 90th | 95th | Max. | Wait of 1 | Values |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 5 | 6.3246 | 5 | 14 | 15 | 16 | 30.0994% | 16 |
| 10 | 1.4482 | 1 | 1 | 6 | 11 | 94.9834% | 3 |
| 16 | 3.6918 | 1 | 12 | 17 | 21 | 63.1517% | 21 |
| 21 | 29.3824 | 26 | 66 | 73 | 79 | 22.4614% | 79 |
| 79 | 18.4054 | 1 | 70 | 85 | 100 | 58.3185% | 100 |
| 99 | 1.2618 | 1 | 1 | 1 | 80 | 99.6686% | 2 |
| 100 | 71.2900 | 52 | 172 | 213 | 279 | 33.1382% | 279 |
| 101 | 1.9172 | 1 | 1 | 1 | 278 | 99.3372% | 4 |
| 279 | 420.7808 | 384 | 914 | 1048 | 1,216 | 21.0491% | 1,216 |
| 1,000 | 1.4070 | 1 | 1 | 1 | 495 | 99.8491% | 3 |

The table uses the smallest quantile attaining each probability. The last column counts values with strictly positive probability. The archived table includes all lengths through 1,000.

<!-- page -->

## 4. The exact threshold at rank 51

**Theorem 3.** $K(51)=1839$, an increase of 36 arms from $K(50)=1803$ [8, Theorem 3].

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

**Boundary witnesses.** The all-span binomial moments [4, §7] give the following exact rankings. The strict prefix counts the longest spans already in their required places. The archive includes the reduced rational differences $|E_{50}|-|E_{D-2}|$.

| Arms | Spans tested | $D-50$ | Candidate rank | Span-two rank | Strict prefix |
|---:|---:|---:|---:|---:|---:|
| 1,835 | 1,831 | 1,781 | 52 | 51 | 50 |
| 1,837 | 1,833 | 1,783 | 52 | 51 | 50 |
| 1,839 | 1,835 | 1,785 | 51 | 52 | 51 |
| 1,841 | 1,837 | 1,787 | 51 | 52 | 51 |
| 1,843 | 1,839 | 1,789 | 51 | 52 | 51 |

Failure at 1,837 gives the lower bound. The scan proves success at 1,839. The certificate begins at 1,841, overlapping the last two rows.

<!-- page -->

## 5. A certificate from 1,841 arms onward

In Sections 5 and 6, $q$ denotes a span offset. Fix $q=50$ and $m\ge920$. We must prove $E_0>E_1>\cdots>E_q>0$ and $E_q>|E_{2m-s}|$ for every $4\le s<2m-q$. Write $(x)_i$ for the falling factorial, with $(x)_0=1$.

**A fixed offset.** For $0\le p\le q$, set $s=2m-p$ in §4 and substitute $j=m-i$. Only $0\le i\le\lfloor p/2\rfloor$ can contribute. Now $a=p-2i$ and complementing the three binomials gives lower indices $a-2,a-1,a$. The binomial $\binom mj$ becomes $\binom mi$. Each term of $N$ is polynomial in $m$ of degree at most $i+3+a\le p+3$. Since $(2m)_{p+3}=p!B$ at this offset, the formula of [5, §2] gives
$$L_p=(2m+p)^4(2m)_{p+3},\qquad P_p=4mL_p E_p,\qquad \deg P_p\le p+8.$$
Thus $P_q$ is recovered exactly from 59 consecutive integer arguments beginning at 920. All denominators are positive on the ray.

**Adjacent comparisons.** For $0\le p<50$, a common denominator for $E_p-E_{p+1}$ is
$$4m(2m)_{p+4}(2m+p)^4(2m+p+1)^4.$$
Both cleared polynomials have degree at most $p+13$. Interpolate the numerator, cancel common linear factors and write $m=920+y$. In every one of the 50 pairs, numerator and denominator have positive constant terms and all remaining coefficients are nonnegative. This proves strict signed order down to $E_q$.

**Comparing both signs.** Put $L=L_q$, $P=P_q$ and $X=(2m-s)_q$. For $4\le s\le2m-q$, multiplication by $4mLw^4BX>0$ turns $E_q\pm E_{2m-s}$ into
$$V_\pm=X\left[Pw^4 B\ \pm\ L(UB-4mw^4N)\right]=\sum_j c_j^\pm(s)\binom mj.$$
The multipliers of $B$ and $N$ have total degree at most $\nu=2q+12=112$ in $m,s$. When computing a row, multiplying by $Am+C$ replaces the coefficient $c_j$ by
$$(Aj+C)c_j+Ajc_{j-1}.$$
This follows from $m\binom mj=j\binom mj+(j+1)\binom m{j+1}$. The initial rows in §4 and this recurrence specify every integer used below. The extra factor $X$ never vanishes on the comparison domain.

**Why the finite checks suffice.** Each multiplication raises the largest possible row index by at most one. Thus a row at fixed $s$ ends by $j=s+\nu$. For unbounded $s$ we instead control the coefficients as functions of two indices. The next section gives the degree bound that makes this second check finite.

<!-- page -->

## 6. Checking the signs on the infinite domain

**Large spans.** Put $a=2j-s$, $b=s-j$, so $j=a+b$. The row support satisfies $a\ge0$, $b\ge-\nu$. If $s=a+2b\ge2398$, then $b\ge600$ or $a\ge1200$. On the two resulting quadrants normalize as in [4, §3] by setting
$$H^\pm(a,b)=c_j^\pm(s)\frac{2^{2\nu}(b+\nu)!\,a!\,(j-1)_{\nu+3}}{2^a j!}.$$
The factor is positive there. A shift by $\ell$ in §5 contributes $(j)_\ell$ times a polynomial of degree at most $\nu-\ell$. After normalization the shifted binomial contributes, up to a power of two,
$$(b+\nu)_{\nu-\ell}(a)_{2\ell}(j-1)_{\nu+3}.$$
For $B$ the remaining factor has degree three. For $N$, division by the shifted binomial leaves a numerator of degree at most six over $(j-\ell-1)_3$, which cancels against $(j-1)_{\nu+3}$. The falling factorials vanish outside the original support. In either case the total degree is at most $3\nu+6=342$.

At each base take mixed forward differences of orders $(i,k)$ with $i+k\le342$. These $\binom{344}{2}=58{,}996$ entries per sign are all coefficients of the Newton expansion in the products $\binom{a-a_0}i\binom{b-b_0}k$. The products are nonnegative at integer points in the quadrant.

| Base $(a_0,b_0)$ | Sign | Positive | Zero | Negative |
|:---|:---:|---:|---:|---:|
| $(0,600)$ | $+$ | 42,483 | 16,513 | 0 |
| $(0,600)$ | $-$ | 42,192 | 16,804 | 0 |
| $(1200,-112)$ | $+$ | 56,355 | 2,641 | 0 |
| $(1200,-112)$ | $-$ | 56,304 | 2,692 | 0 |

At the first base the first positive horizontal orders are 50 for plus and 51 for minus. Choose the smallest $a$ of the same parity as $s$ at or above each order. For odd $s$ both choices are 51. For even $s$ they are 50 and 52. Plus requires $2m-s\ge50$, and minus is needed only for $2m-s\ge51$. Thus $a\le2m-s$, $j=(s+a)/2\le m$ and $b=(s-a)/2\ge600$. The positive horizontal term gives strict positivity.

**Remaining spans.** For $4\le s\le2397$ put $m_0=\max(920,\lceil(s+50)/2\rceil)$. Of 4,788 signed rows, 3,926 are already nonnegative. For the other 862, Vandermonde translation gives nonnegative coefficients $\sum_j c_j^\pm(s)\binom{m_0}{j-i}$ in the basis $\binom{m-m_0}i$. Only 304 minus rows vanish at the base, all at $s=2m_0-50$ with positive first difference. All other base values are positive.

At equality of spans, plus proves $2E_q>0$. Below the endpoint both signs are strict. Combining Sections 4–6 proves Theorem 3.

<!-- page -->

## 7. Shortest chains for every 137-arm pool

Number the leaves modulo 137. The allowed arcs comprise the directed rim, both hub spokes at each leaf and a fixed pool $S$ of optional directed arcs between distinct leaves, excluding rim arcs. A state is a spanning inclusion-minimal strongly connected subgraph. A move changes the state, deletes at most two arcs and may add allowed arcs simultaneously. The initial state consists of the rim and the two spokes at a prescribed leaf $b$. The target consists of all spokes. We count sequences of states.

**Theorem 4.** For every starting leaf and every one of the $2^{18495}$ pools the distance is 69 moves. Put $C=136!/2^{68}$. If $w(u,v)$ counts shortest chains using $u\to v$ at start zero, the number of shortest chains is
$$N_b(S)=3C+\sum_{(u,v)\in S}w\big((u-b)\bmod137,(v-b)\bmod137\big).$$

**Proof.** Each of the 137 rim arcs must be deleted, requiring at least 69 moves. The empty-pool construction attains this bound, with exactly $3C$ chains [6, Theorem 1]. A shortest chain has 138 deletion slots. Each optional arc introduced must be removed by the end, so at most one can occur, once introduced and once removed. Inclusion-minimality depends only on the arcs present. The chains using a given optional arc therefore remain exactly the same in every pool containing it. Add the disjoint classes and rotate the labels to start zero [6, Theorem 2].

**Timing counts.** There are $137\cdot135=18{,}495$ optional arcs. For each, the introduction and removal times satisfy $1\le i<j\le69$, giving $\binom{69}{2}=2346$ bins. The timing formulas [4, §5 and the references there] assign one profile to each family and span. The weight is the sum of its profile. Positive and zero counts include labelled arc multiplicities at start zero. First separate arcs incident with zero. Among the rest, forward arcs have $u<v$. A backward arc makes one contact for each true condition $u=136$ and $v=1$. Zero contacts give the interior family.

| Family | Arcs | Profiles | Positive bins | Zero bins |
|:---|---:|---:|---:|---:|
| Start-incident | 270 | 135 | 9,248 | 624,172 |
| Forward | 9,045 | 134 | 21,210,525 | 9,045 |
| Interior backward | 8,911 | 133 | 20,299,258 | 605,948 |
| One boundary contact | 268 | 134 | 223,244 | 405,484 |
| Both boundary contacts | 1 | 1 | 68 | 2,278 |
| **Total** | **18,495** | **537** | **41,742,343** | **1,646,927** |

The empty pool gives $3C$. For the singleton $b\to b+2$ the count is $3C+C/9180$. Allowing all optional arcs gives the reduced ratio
$$\frac{N_b(S_{\rm full})}{C}=\frac{90460947930113063690327470424361673944341497265325489143353903}{7434703703662808896833037369572101695058517369071320836000}.$$

<!-- page -->

## 8. Reproducing the calculations

Extract the archive and run `python scripts/verify.py` with 64-bit Python 3.10 or later and Node.js 18 or later. The README describes the queries and the optional comparison with the preceding release.

**Counting actual words.** For each $1\le h\le1000$ put $R=R(h)$. The left endpoints $\{i\alpha\}$, $-R\le i\le0$, give all $R+1$ words of length $R$. Build one tape of differences of successive floors from index $-R$ to $R$. The window starting at tape index $i$ uses the differences from $i$ through $i+R-1$.

Scan starting positions of length-$h$ binary strings from right to left. For each string retain its earliest position in the current suffix. On inserting a block, move its key to the front of an ordered dictionary. All other positions retain their order. The last two keys therefore give the two latest first occurrences. For each tested start the dictionary has $h+1$ keys and even the last occurrence required ends within the window. Subtract the start index and add $h$ to each of the two positions to obtain $A,B$ in increasing order. Accumulate the exact cell lengths for $(A,B)$ and $B-A$.

| Quantity checked for lengths 1–1,000 | Count |
|:---|---:|
| Phase cells, $\sum_h(R(h)+1)$ | 1,657,730 |
| Cells with a wait above one, all with $A=2h-1$ | 7,601 |
| Wait comparisons including zeros, $\sum_h(q+Q-h)$ | 656,730 |
| Positive masses indexed by $(h,g)$ | 6,431 |
| Positive joint masses indexed by $(h,A,B)$ | 660,668 |

**Precision.** Every floor and cut order agrees at the two bounds on $\lambda$ in §2. All probabilities and means are integer pairs representing $x+y\alpha$. For the signs, continued fractions and rounding, exact polynomial evaluation gives
$$N/10^{32}<\alpha<(N+1)/10^{32},\qquad N=18996686181920429097722420647103.$$
For example, $\mathbb E L_{279}=46100530-242674479\alpha$ lies between 420.78075960 and 420.78075961. Both endpoints round to 420.7808. All direct distributions match Theorem 2 and Corollary 1. Reconstructed tables of complete coverage [1] and guarantee differences [8] match their archived digests.

**Rank and timing.** The two rank methods agree on 9,175 signed errors. All 235,984 mixed differences are nonnegative. The 537 decoded profiles match all 1,259,802 direct entries. Both expanded streams give 43,389,270 data rows and 9,290,331,352 bytes including the header, with identical SHA-256. Checks include 133 interior spans, 45 five-arm bins by state enumeration and both 135-arm tables from [8].

<!-- page -->
## Relation to earlier work

Morse and Hedlund [3] determine the worst-case window length. Rotondo and Vallée [10] study the recurrence function under a random choice of slope. Here the slope is fixed and the starting rank varies. The random quantity is the difference of two first-arrival times on a single walk.

The Rauzy graph and its unique vertex with two right extensions are classical [11, §1.2]. Initial non-repetitive complexity [9] detects the event $L_h>1$ via §2. Its value alone does not specify the duration. For example, at length 100 each of the 278 waits from 2 to 279 has $I_h=100$.

Within GST, [2] supplies the finite language and its frequencies, [7] the return gaps, [1] the complete-collection law and [8] the partial-collection identity. The additional step here is to locate every wait longer than one at a single penultimate time. This determines the joint probabilities from the two marginal distributions. Sections 4–7 extend the computations of [4–6, 8].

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

© 2026 Koji Okino · Creative Commons Attribution 4.0 International.

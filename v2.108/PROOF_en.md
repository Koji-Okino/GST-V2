# Generative Structural Theory v2.108 — Classification and Rarity of Observation Windows Attaining Both Two-Interval Record Bounds for Quadratically Normalized Cumulative Counts of Full Collection Processes, and Shortest-Chain Counts for Every 151-Arm Pool

Koji Okino · SD Lab LLC · 2026-12-05 · ORCID 0009-0003-9273-9813  
DOI 10.5281/zenodo.24802331

**Abstract.** For each length $h$, count the first-arrival vectors of positive limiting frequency in the increments of the least stabilization threshold. Let $A(H)$ sum these counts through $H$. Between consecutive convergent denominators, the strict highs and strict lows of $A(H)/H^2$ each form at most two runs. We classify every window attaining both bounds in one block. Its start lies in that block, and the admissible endpoint pairs form a single integer rectangle whenever they exist. Fewer than $2\sqrt N$ starts qualify through $N$, so the proportion of qualifying windows tends to zero. The first rectangle contains 6,582 windows ending in its own block. Through $10^{100}$ we find 33 rectangles and 1,040 starts. We also prove $K(58)=2095$ and give exact shortest-chain counts for all fixed pools on 151 arms.

## 1. Which observation windows attain both bounds?

On a star with $2m+1$ unit arms, rank the interior backward-chord spans $1,\ldots,D$, $D=2m-3$, by decreasing absolute error (§4). Let $K(r)$ be the least odd size from which the $r$ longest spans permanently occupy the first $r$ places in strictly decreasing order of span. A missing span or a tie in a required comparison fails the condition.

Eventually the increments of $K$ are 36 or 38. Encode them by 0 and 1. From each starting rank, read overlapping words of length $h$. At each discovery of a new word, record how many increments have been read. There are $h+1$ recurring words [7]. Ignoring their identities, let $S(h)$ count distinct vectors of these discovery times having positive limiting frequency over starting ranks. Set

$$
A(0)=0,\qquad A(H)=\sum_{h=1}^{H}S(h),\qquad B(H)=A(H)/H^2.
$$

On $1\le L<R\le N$, initialize both records at $B(L)$. A later value sets an upper record if it strictly exceeds every preceding value since $L$, and a lower record if it falls strictly below all of them. Ties and the initial index $L$ are excluded. A run is a maximal interval of consecutive record positions of one kind, possibly a singleton.

**Simultaneous attainment.** Restrict both sets of record positions to a single denominator block $[q,Q-1]$ (§2). Each has at most two runs [1]. A window qualifies if both have exactly two in the same block. Record levels persist across boundaries. The window may extend into later blocks.

## 2. Two peaks and an intervening low

The slope is $\alpha=(\lambda-36)/2=0.1899668618192\ldots$, where $\lambda$ is the unique positive root of

$$
f(X)=X^6-30X^5-232X^4-2X^3-61X^2-24X-4 .
$$

Let $p,q,Q$ be successive convergent denominators of $\alpha$, with $Q=aq+p$ and $1\le p<q$. All intervals below contain integers and include both endpoints.

**Theorem 1 (classification).** A qualifying block contains $L$, hence is unique. For each block the qualifying pairs through $N$ form the empty set or

$$
\boxed{[\ell,q+p-3]\times[r,N].}
$$

Section 3.2 gives $\ell$ and $r$. Requiring the whole window to lie in the block changes the rightmost endpoint to $\min(N,Q-1)$.

**Theorem 2 (rarity).** Let $J(N)$ count distinct qualifying starts and $W(N)$ count qualifying pairs, allowing later endpoints outside the block. For all $N\ge1$,

$$
J(N)<2\sqrt N,\qquad W(N)<2N^{3/2},\qquad
 W(N)=\sum_{u=1}^N J(u)<\tfrac43(N+1)^{3/2}.
$$

In particular $W(N)/\binom N2\to0$.

**The count law.** The initial block $[1,4]$ has counts $5,6,7,5$ and strictly decreasing ratios. For $q>1$ the last count is $S(Q-1)=Q$. On $q\le h\le Q-2$, the count is $Q+q-2$ for $a=1$. For $a\ge2$ the law [2, Theorem 1] gives

$$
S(h)=\begin{cases}
 Q+h-2 & q\le h\le q+p-2,\\
 Q+h-1-(q-1)\mathbf1_{\{q\mid h+1-p\}} & q+p-1\le h\le Q-q-1,\\
 2Q-q-2 & Q-q\le h\le Q-2 .
 \end{cases} \tag{1}
$$

Empty ranges contribute nothing. With affine counts $S(h)=sh+d$ on $l<h\le u$, summation gives $2A(h)=sh^2+vh+w$ on $[l,u]$, where $v=s+2d$ and $w=2A(l)-sl^2-vl$. Thus $B'(h)=-(vh+2w)/(2h^3)$ on the real extension. Here $v>0$, so each such piece rises then falls, allowing a missing side and a tie only at the peak.

For $a=1$ the last step decreases [1, §2], leaving just one peak. For $a\ge2$ put $t=q+p-1$, $n=t-1$. The first piece is $[q-1,n]$. The second starts at $t$, includes the exceptional count in its initial value, then has affine counts through $2q-1$ and a strictly decreasing tail [1, §2]. If $p=1$ the first piece is only the comparison point. Thus only $a\ge2$, $p\ge2$ need further study.

## 2.1. A necessary last rise

Let $T=A(q-1)$ and $M=B(n)$. The preceding block has $S(h)\ge q$ on $[p,q-1]$, and $S(h)\ge h+1$ before it. Summing (1) on $[q,n]$ and using $Q\ge2q+p$ gives

$$
T\ge(q-p)q+\frac{(p-1)(p+2)}2,\qquad A(n)-n^2\ge p^2+q-2>0 .
$$

In particular $M>1$. Around the exceptional step, (1) gives

$$
S(t)=S(n)+3-q,\qquad S(t+1)=S(n)+\delta,\qquad
 (s,\delta)=\begin{cases}(0,2)&a=2,\\(1,3)&a\ge3,\end{cases}
$$

where $s$ is the slope of the counts from $t+1$ through $2q-1$.

**Why the first peak must be at $n$.** Each piece can supply at most one upper run [1, §2.1]. Suppose $B(n)\le B(n-1)$ and let $M_1=\max_{q-1\le h\le n}B(h)$. Then $S(n)\le(2n-1)M_1$. As $M_1>1$ and $q\ge5$,

$$
S(t)<(2t-1)M_1,\qquad S(t+1)<(2t+1)M_1 .
$$

The count slope is at most one thereafter through $2q-1$, while the comparison level increases by $2M_1$ at each step. Summing and applying the tail inequality shows that the second piece cannot exceed $M_1$. Any first-piece upper record forces the first maximum to be observed by $n$ if the window reaches $t$. Starting at or beyond that maximum precludes a first-piece high. Both alternatives rule out two upper runs.

Consequently $B$ increases strictly through $n$ on the first piece and $L<n$. There is no lower record there. The second piece can supply two lower runs only if $t$ sets a low, the rise clears $M$, and the subsequent descent goes strictly below $V=B(t)$. For $L\ge q$ these conditions are sufficient when $B(L)>V$ and the window reaches the crossing below $V$. If $L<q$, the observation at $q-1$ forces $B(q-1)>V$ as well.

## 3. How close must the start be?

For this argument use the local quantities

$$
\begin{aligned}
 g&=S(n)-(2n-1)M, & D&=Mt^2-A(t)=2M+q-3-g,\\
 b&=M-\tfrac12, & b'&=M-\tfrac{s}{2},\qquad K_*=g+\delta-4M+b'.
 \end{aligned}
$$

The drop at $t$ forces $D>0$. Summing backward and forward respectively gives

$$
\begin{aligned}
 M(n-j)^2-A(n-j)&=j(g-b+bj) &&(q-1\le n-j\le n),\\
 A(t+i)-M(t+i)^2&=-D+K_*i-b'i^2 &&(t\le t+i\le2q-1).
 \end{aligned} \tag{2}
$$

## 3.1. Excluding starts in earlier blocks

The second expression in (2) is positive for some integer $i\ge1$, since the tail decreases. Hence $K_*>2\sqrt{b'D}$ and $K_*-b'=g+\delta-4M>0$. In particular $D<q-2$. Also $b'\ge b>1/2$ and $g-b-K_*=4M-\delta-b-b'>0$ for both choices of $(s,\delta)$.

Put $j=n-\max(L,q-1)$. Since $B(n-j)>V=M-D/t^2$,

$$
j(2\sqrt{bD}+bj)<j(g-b+bj)<D\frac{(n-j)^2}{t^2}<D .
$$

With $x=j\sqrt{b/D}$, this gives $x^2+2x<1$, so

$$
j<(\sqrt2-1)\sqrt{D/b}<(2-\sqrt2)\sqrt{q-2}. \tag{3}
$$

Suppose $L<q$. Then $j=p-1<0.6\sqrt q$. The denominators below 25 are $1,5,16,21$. The first three were excluded by the initial block, $p=1$ and $a=1$, respectively. At 21 we have $p=16$, contradicting (3). Take $q\ge25$.

**Case $a\ge3$.** For $h<q$, the count law in the earlier blocks gives $S(h)\le q+h-1$, hence $B(q-1)\le3/2+1/[2(q-1)]$. The first $p-1$ counts from $q$ are each at least $4q$, and $S(t)\ge3q$. Their sum is at least $(4p-1)q\ge3.5pq$. Yet

$$
[t^2-(q-1)^2]B(q-1)\le p(2q+p-2)\left(\tfrac32+\tfrac1{2(q-1)}\right)<3.5pq,
$$

because $2q+p-2<2.12q$ and the last factor is at most $3/2+1/48$. Thus $V>B(q-1)$, a contradiction.

**Case $a=2$.** Now $p<1+0.6\sqrt q$ implies $q>2p$. Set $a'=\lfloor q/p\rfloor$. Summing (1) over the preceding block [8, §2] gives

$$
2T=2A(p-1)+3q^2-2qp-2p^2-7q+6p+2a'+4 .
$$

Use $2A(p-1)\ge(p-1)(p+2)$ and add the counts through $n$. We obtain

$$
\tfrac32n^2-A(n)\le pq+\tfrac12p^2-5p+\tfrac12q+2-a'<(p+\tfrac12)n.
$$

Thus $M>3/2-(p+1/2)/n$. Since $S(n)=3q+2p-4$, we get $g<p+4.5$, $K_*=g+2-3M<p+3.5$ and $D>q-p-5.5$. For $x=\sqrt q\ge5$,

$$
K_*^2<(0.6x+4.5)^2<4(x^2-0.6x-6.5)<4b'D .
$$

The middle gap is $3.64x^2-7.8x-46.25$, positive at 5 and increasing thereafter. This contradicts $K_*>2\sqrt{b'D}$. The start must therefore lie in the block.

## 3.2. Constructing the rectangle and counting windows

**Proof of Theorem 1, continued.** Let $H=\min(N,Q-1)$. Require $q<n<t<H$, a strict final rise at $n$, a drop at $t$, a second peak higher than $M$ and a subsequent value below $V$ by $H$. Failure of any test gives the empty set. Otherwise define

$$
\begin{aligned}
 \ell&=\min\{h\in[q,n-1]:B(h)>V\},\\
 u&=\min\{h\in[t,H]:B(h)>M\},\\
 v&=\min\operatorname*{arg\,max}_{t\le h\le H} B(h),\\
 r&=\min\{h\in[v+1,H]:B(h)<V\}.
 \end{aligned}
$$

If $\ell$ does not exist, the set is empty. The first piece increases strictly, so precisely $\ell\le L\le n-1$ can start a qualifying window. Once $R\ge r$, write $R'=\min(R,Q-1)$. The four runs in this block are exactly

$$
\begin{array}{c@{\qquad}cc}
 \text{upper}&[L+1,n]&[u,v]\\
 \text{lower}&[t,t]&[r,R'] .
 \end{array}
$$

A tie at the second peak ends the upper run at its earlier index. No smaller endpoint $R$ can include a second lower run. Extending beyond $Q-1$ changes none of the four intervals. This proves the product description.

**A separation between the two rises.** With $j=n-\ell$, every $1\le i\le j$ satisfies $i(K_*-b'i)<j(g-b+bj)<D$. By (2) the second rise cannot clear $M$ in its first $j$ steps. Hence $n-\ell\le u-t-1$. This gives a second check on the width of every rectangle.

**Proof of Theorem 2.** Write $m_q=n-\ell$ for each qualifying block. The starts are disjoint across blocks. With $r_q$ the corresponding $r$,

$$
J(N)=\sum_q m_q,\qquad W(N)=\sum_q m_q(N-r_q+1).
$$

Successive qualifying denominators grow by a factor greater than two since the next is at least $Q=aq+p>2q$. Apply (3) to the earliest start in each block, working backward from the largest denominator at most $N$ to obtain

$$
J(N)<(2-\sqrt2)\sqrt N\sum_{i\ge0}2^{-i/2}=2\sqrt N .
$$

Now $W(N)\le NJ(N)$. Persistence under extension also gives exactly $J(u)$ windows ending at $u$. Summation and $\sum_{u=1}^N\sqrt u\le\int_1^{N+1}\sqrt x\,dx$ prove the remaining claims. We leave the optimal order of growth open.

## 3.3. The first rectangle and the search through $10^{100}$

For $(p,q,Q,T)=(279,1216,2711,1886775)$ the first peak is at 1,493, the exceptional low at 1,494 and the second peak at 1,552. Cross-multiplication gives

$$
\begin{aligned}
 B(1486)&<B(1494)<B(1487),\\
 B(1500)&<B(1493)<B(1501),\\
 B(1613)&>B(1494)>B(1614).
 \end{aligned}
$$

Figure 1 appears in the PDF. Its coordinates are in source/crossings.tex.
**Figure 1.** Both panels show $10^4[B(h)-B(1494)]$. The six teal starts lie above zero and precede the first peak. The orange endpoints begin at the first strict crossing below zero after the second peak. At 1,493 the first peak has already been reached, leaving no first upper run.

Thus $1487\le L\le1492$ and $1614\le R\le2710$ give exactly $6\cdot1097=6582$ contained windows. Allowing endpoints through 3,000 gives $6(3000-1614+1)=8322$ windows. The next qualifying block first contributes at $R=1{,}914{,}655{,}210{,}150{,}600{,}690$. Consequently $W(N)=6(N-1613)$ for every $1614\le N<1{,}914{,}655{,}210{,}150{,}600{,}690$.

| Cutoff $N$|**Blocks tested**|**Qualifying**|**$J(N)$**|**Largest $m_q$** |
|---|---|---|---|---|
| 2,710 | 8 | 1 | 6 | 6 |
| 10,154,449 | 16 | 1 | 6 | 6 |
| $10^{12}$ | 23 | 1 | 6 | 6 |
| $10^{20}$ | 38 | 2 | 46 | 40 |
| $10^{30}$ | 60 | 5 | 54 | 40 |
| $10^{50}$ | 112 | 17 | 351 | 141 |
| $10^{100}$ | 223 | 33 | 1,040 | 417 |

**Cost.** Given a sufficient continued-fraction prefix, (1) sums in constant arithmetic cost per block. On an affine piece, comparison with a rational level reduces to a quadratic inequality. Integer square root and neighboring integer tests locate strict crossings. In the decreasing tail the test at the right edge of each residue cell is quadratic in the cell index [1, Theorem 2]. Locate the cell first, then the crossing inside it. As denominators at least double every two steps, all rectangles and totals take $O(\log N)$ arithmetic operations for $N\ge2$, counting floor division and integer square root at unit cost and excluding prefix generation and bit costs.

## 4. The exact threshold at rank 58

**Theorem 3.** $K(58)=2095$, an increase of 38 arms from $K(57)=2057$ [1, Theorem 3].

For the rest of the rank calculation use $n=2m$, $s=d+3$, $t=s/n$ and $p=D-d=n-s$. Let $R$ be the weight of an interior backward chord at start zero divided by $n!/2^m$. The weight counts shortest chains using that chord (§7). Put

$$
F=\frac23-\frac4{(d+2)(d+3)}+\frac{d+4}{4m(d+2)},\qquad Z=n(F-R).
$$

The signed error of the corrected approximation is

$$
E_p=\frac{t^2}{(2-t)^2}-\frac1m\left(\frac{t(48-44t+6t^2-t^3)}{4(2-t)^4}+\frac{\mathbf{1}_{s=4}}2\right)-Z.
$$

**Exact rows.** Let $w=4m-s$, $B=s(s-1)(s-2)\binom{2m}{s}$, $N=BZ$ and $U=4mw^4(E_p+Z)$. Then

$$
E_p=\frac{UB-4mw^4N}{4mw^4B}.
$$

For a fixed $s$, expand $B,N$ in the basis $\binom mj$ [4, §2]. Write $a=2j-s$, $b=s-j$, $k=b-2$. The coefficient of $B$ is $s(s-1)(s-2)2^a\binom jb$ on $\lceil s/2\rceil\le j\le s$. For $s\ge9$ the coefficient of $N$ on this support is

$$
2^a j(s-2)\left[(a+5k)\binom{j-4}{k}+8k\binom{j-4}{k-1}+(4k-3)\binom{j-4}{k-2}\right].
$$

Out-of-range terms vanish. For smaller $s$ the nonzero coefficients of $N$ are given as pairs of index and value.

| $s$ | Pairs $(j,N_j)$ | $s$ | Pairs $(j,N_j)$ |
|---|---|---|---|
| 4 | $(2,-12),(3,-48)$ | 7 | $(4,320),(5,600)$ |
| 5 | $(3,54)$ | 8 | $(4,120),(5,1800),(6,2304)$ |
| 6 | $(3,12),(4,128)$ |  |  |

**Boundary witnesses.** The all-span binomial moments [4, §7] give the following exact rankings. The strict prefix counts the longest spans already in their required places. The archive includes the reduced rational differences $|E_{57}|-|E_{D-2}|$.

| Arms | Spans tested | $D-57$ | Candidate rank | Span-two rank | Strict prefix |
|---|---|---|---|---|---|
| 2,087 | 2,083 | 2,026 | 59 | 58 | 57 |
| 2,089 | 2,085 | 2,028 | 59 | 58 | 57 |
| 2,091 | 2,087 | 2,030 | 59 | 58 | 57 |
| 2,093 | 2,089 | 2,032 | 59 | 58 | 57 |
| **2,095** | **2,091** | **2,034** | **58** | **59** | **58** |
| 2,097 | 2,093 | 2,036 | 58 | 59 | 58 |

Failure at 2,093 gives the lower bound. The scan proves success at 2,095. The certificate starts at 2,097, overlapping the last row.

## 5. A certificate from 2,097 arms onward

In Sections 5 and 6, $q$ denotes a span offset. Fix $q=57$ and $m\ge1048$. We must prove $E_0>E_1>\cdots>E_q>0$ and $E_q>|E_{2m-s}|$ for every $4\le s<2m-q$. Write $(x)_i$ for the falling factorial, with $(x)_0=1$.

**A fixed offset.** For $0\le p\le q$, set $s=2m-p$ in §4 and substitute $j=m-i$. Only $0\le i\le\lfloor p/2\rfloor$ can contribute. Now $a=p-2i$ and complementing the three binomials gives lower indices $a-2,a-1,a$. The binomial $\binom mj$ becomes $\binom mi$. Each term of $N$ is polynomial in $m$ of degree at most $i+3+a\le p+3$. Since $(2m)_{p+3}=p!B$ at this offset, the formula of [5, §2] gives

$$
L_p=(2m+p)^4(2m)_{p+3},\qquad P_p=4mL_p E_p,\qquad \deg P_p\le p+8.
$$

Thus $P_q$ is recovered exactly from 66 consecutive integer arguments beginning at 1048. All denominators are positive on the ray.

**Adjacent comparisons.** For $0\le p<57$, a common denominator for $E_p-E_{p+1}$ is

$$
4m(2m)_{p+4}(2m+p)^4(2m+p+1)^4.
$$

Both cleared polynomials have degree at most $p+13$. Interpolate the numerator, cancel common linear factors and write $m=1048+y$. In every one of the 57 pairs, numerator and denominator have positive constant terms and all remaining coefficients are nonnegative. This proves strict signed order down to $E_q$.

**Comparing both signs.** Put $L=L_q$, $P=P_q$ and $X=(2m-s)_q$. For $4\le s\le2m-q$, multiplication by $4mLw^4BX>0$ turns $E_q\pm E_{2m-s}$ into

$$
V_\pm=X\left[Pw^4 B\ \pm\ L(UB-4mw^4N)\right]=\sum_j c_j^\pm(s)\binom mj.
$$

The multipliers of $B$ and $N$ have total degree at most $\nu=2q+12=126$ in $m,s$. When computing a row, multiplying by $Am+C$ replaces the coefficient $c_j$ by

$$
(Aj+C)c_j+Ajc_{j-1}.
$$

This follows from $m\binom mj=j\binom mj+(j+1)\binom m{j+1}$. The initial rows in §4 and this recurrence specify every integer used below. The extra factor $X$ never vanishes on the comparison domain.

**Why the finite checks suffice.** Each multiplication raises the largest possible row index by at most one. Thus a row at fixed $s$ ends by $j=s+\nu$. For unbounded $s$ we instead control the coefficients as functions of two indices. The next section gives the degree bound that makes this second check finite.

## 6. Checking the signs on the infinite domain

**Large spans.** Put $a=2j-s$, $b=s-j$, so $j=a+b$. The row support satisfies $a\ge0$, $b\ge-\nu$. If $s=a+2b\ge2398$, then $b\ge600$ or $a\ge1200$. On the two resulting quadrants normalize as in [4, §3] by setting

$$
H^\pm(a,b)=c_j^\pm(s)\frac{2^{2\nu}(b+\nu)!\,a!\,(j-1)_{\nu+3}}{2^a j!}.
$$

The factor is positive there. A shift by $\ell$ in §5 contributes $(j)_\ell$ times a polynomial of degree at most $\nu-\ell$. After normalization the shifted binomial contributes, up to a power of two,

$$
(b+\nu)_{\nu-\ell}(a)_{2\ell}(j-1)_{\nu+3}.
$$

For $B$ the remaining factor has degree three. For $N$, division by the shifted binomial leaves a numerator of degree at most six over $(j-\ell-1)_3$, which cancels against $(j-1)_{\nu+3}$. The falling factorials vanish outside the original support. In either case the total degree is at most $3\nu+6=384$.

At each base take mixed forward differences of orders $(i,k)$ with $i+k\le384$. These $\binom{386}{2}=74{,}305$ entries per sign are all coefficients of the Newton expansion in the products $\binom{a-a_0}i\binom{b-b_0}k$. The products are nonnegative at integer points in the quadrant.

| Base $(a_0,b_0)$ | Sign | Positive | Zero | Negative |
|---|---|---|---|---|
| $(0,600)$ | $+$ | 53,298 | 21,007 | 0 |
| $(0,600)$ | $-$ | 52,972 | 21,333 | 0 |
| $(1200,-126)$ | $+$ | 71,118 | 3,187 | 0 |
| $(1200,-126)$ | $-$ | 71,060 | 3,245 | 0 |

At the first base the first positive horizontal orders are 57 for plus and 58 for minus. Take the least $a$ of the parity of $s$ at or above each order. For even $s$ use 58 for both, and for odd $s$ use 57 and 59 respectively. Plus requires $2m-s\ge57$ and minus is needed only for $2m-s\ge58$. By parity $a\le2m-s$, so $j=(s+a)/2\le m$ and $b=(s-a)/2\ge600$. The positive horizontal term gives strict positivity.

**Remaining spans.** For $4\le s\le2397$ put $m_0=\max(1048,\lceil(s+57)/2\rceil)$. Of 4,788 signed rows, 3,804 have nonnegative coefficients. For the other 984, Vandermonde translation gives nonnegative coefficients $\sum_j c_j^\pm(s)\binom{m_0}{j-i}$ in the basis $\binom{m-m_0}i$. Only 180 minus rows vanish at the base, all at $s=2m_0-57$ with positive first difference. All other base values are positive.

At equality of spans, plus proves $2E_q>0$. Below the endpoint both signs are strict. Combining Sections 4–6 proves Theorem 3.

## 7. Shortest chains for every 151-arm pool

Number the leaves modulo 151. The allowed arcs comprise the directed rim, both hub spokes at each leaf and a fixed pool $S$ of optional directed arcs between distinct leaves, excluding rim arcs. A state is a spanning inclusion-minimal strongly connected subgraph. A move changes the state, deletes at most two arcs and may add allowed arcs simultaneously. The initial state consists of the rim and the two spokes at a prescribed leaf $b$. The target consists of all spokes. We count sequences of states.

**Theorem 4.** For every starting leaf and every one of the $2^{22499}$ pools the distance is 76 moves. Put $C=150!/2^{75}$. If $w(u,v)$ counts shortest chains using $u\to v$ at start zero, the number of shortest chains is

$$
N_b(S)=3C+\sum_{(u,v)\in S}w\big((u-b)\bmod151,(v-b)\bmod151\big).
$$

**Proof.** Each of the 151 rim arcs must be deleted, requiring at least 76 moves. The empty-pool construction attains this bound, with exactly $3C$ chains [6, Theorem 1]. A shortest chain has 152 deletion slots. Each optional arc introduced must be removed by the end, so at most one can occur, once introduced and once removed. Inclusion-minimality depends only on the arcs present. The chains using a given optional arc therefore remain exactly the same in every pool containing it. Add the disjoint classes and rotate the labels to start zero [6, Theorem 2].

**Timing counts.** There are $151\cdot149=22{,}499$ optional arcs. For each, the introduction and removal times satisfy $1\le i<j\le76$, giving $\binom{76}{2}=2850$ bins. The timing formulas [4, §5 and the references there] assign one profile to each family and span. For an incident arc use span $(v-u)\bmod151$, otherwise $|v-u|$. The weight is the sum of its profile. Positive and zero counts include labelled arc multiplicities at start zero. First separate arcs incident with zero. Among the rest, forward arcs have $u<v$. A backward arc makes one contact for each true condition $u=150$ and $v=1$. Zero contacts give the interior family.

| Family | Arcs | Profiles | Positive bins | Zero bins |
|---|---|---|---|---|
| Start-incident | 298 | 149 | 11,250 | 838,050 |
| Forward | 11,026 | 148 | 31,413,074 | 11,026 |
| Interior backward | 10,878 | 147 | 30,186,450 | 815,850 |
| One boundary contact | 296 | 148 | 297,850 | 545,750 |
| Both boundary contacts | 1 | 1 | 75 | 2,775 |
| **Total** | **22,499** | **593** | **61,908,699** | **2,213,451** |

The empty pool gives $3C$. For the singleton $b\to b+2$ the count is $3C+C/11175$. Allowing all optional arcs gives the reduced ratio

$$
\frac{N_b(S_{\rm full})}{C}=\frac{1379166176950984302465581509469201350599946412005753328716745144654893}{93067413228082851192072079692730007445312805555696540761671700000}.
$$

## 8. Reproduction and scope of the checks

Run `python -B verify.py` from the extracted archive with 64-bit Python 3.10 or later and Node.js 18 or later. The launcher checks the manifest and runs the calculations sequentially. On Windows it applies a 27,500,000,000-byte job limit. The recorded runs used Linux.

**Certifying the search range.** Put $D_0=10^{256}$. Integer bisection gives opposite signs of $D_0^6 f(36+2z/D_0)$ at consecutive integers. The polynomial has just one positive root by its single sign change and the bracket. Both rational bounds for $\alpha$ have identical continued-fraction digits through the first denominator above $10^{100}$. The interval property of a continued-fraction prefix therefore certifies all 223 blocks. The bracket and prefix are in `data/prefix.json`.

**Search checks.** A second prefix sum and bisection on the two rises and final descent reproduce every rectangle at all seven cutoffs. Of the 223 blocks, 101 fail the shape or length test, 28 fail the last-rise test and 61 more have $B(n-1)\le V$. The remaining 33 qualify. The tables `blocks.tsv` and `rectangles.tsv` give the decisions and endpoints. For each rectangle we checked four corners and four adjacent excluded pairs against full run lists.

For coprime $1\le p<q$, $5\le q\le23$ and $1\le a\le6$, take the distinct integers

$$
T\in\left\{(q-p)q+\frac{(p-1)(p+2)}2,\ 
 \left\lfloor\frac{(3q-2)(q-1)}2\right\rfloor,\ (q-1)^2+\lfloor q^2/4\rfloor\right\}.
$$

Across 2,988 synthetic cases, all 5,308,185 pairs with $q-1\le L<R<Q$ agreed with direct comparison. These tests allow the predecessor as a start and do not assume an actual earlier history. For the GST slope all 4,498,500 pairs through 3,000 agreed, including windows crossing boundaries.

**Rank checks.** Direct and moment sums coincide on 12,528 spans. The certificate recomputes 57 adjacent comparisons, 297,220 mixed differences and 4,788 signed rows. For translation the program adds a power of two $c>\max_j|c_j|$ before convolution with the reversed binomial row. Each digit is below $2c\,2^{m_0}$. Using a larger radix prevents carries, and subtraction of the known offsets restores the signed coefficients.

**Timing checks.** Five-arm state enumeration checks 45 bins. For 151 arms the interior formula checks 147 spans covering 10,878 arcs. We reconstructed 1,690,050 integers and compared each with a direct timing formula. The prior 149-arm arc and timing tables agree byte for byte with [1]. Both the direct Node.js stream and the Python expansion give 64,122,150 rows plus a header, totaling 15,520,191,219 bytes. Their common SHA-256 is
`9f688cd3897579268057bf54120dc73746615cdc18aff53931c6d2ae11910a9d`

## Relation to earlier work

Reference [7] describes the recurring words in the increments of $K(r)$. Reference [2] counts the arrival vectors. The cumulative count has growth exponent two while its quadratic normalization oscillates [3]. Reference [8] locates extrema on subintervals. Reference [1] bounds the runs of strict records and supplies one window attaining both bounds.

Theorems 1 and 2 determine which starting and ending positions work. Excluding starts before the block is essential for summing the widths of disjoint rectangles. The density result permits infinitely many qualifying blocks. Whether there are infinitely many for this slope remains open.

The rank and pool calculations specialize [4–6]. Neither is needed to prove the rectangle or density theorem. The reported comparisons share mathematical inputs and were performed during preparation of this work.

## References

[1] Okino, K. (2026). Generative Structural Theory v2.107 — A Sharp Two-Interval Bound for Upper and Lower Records of Quadratically Normalized Cumulative Counts of Full Collection Processes, and Shortest-Chain Counts for Every 149-Arm Pool. Zenodo. DOI 10.5281/zenodo.24784830

[2] Okino, K. (2026). Generative Structural Theory v2.104 — Extrema, Growth and Cumulative Counts of Full Collection Processes for Increment Patterns of the Least Stabilization Threshold, and Shortest-Chain Counts for Every 143-Arm Pool. Zenodo. DOI 10.5281/zenodo.24763604

[3] Okino, K. (2026). Generative Structural Theory v2.105 — The Growth Exponent of Cumulative Counts of Full Collection Processes, Oscillation after Quadratic Normalization, and Shortest-Chain Counts for Every 145-Arm Pool. Zenodo. DOI 10.5281/zenodo.24784789

[4] Okino, K. (2026). Generative Structural Theory v2.88. The Exact 1,367-Arm Threshold for the Thirty-Eighth-Largest Interior Backward-Chord Error and Shortest-Chain Counts for Every 111-Arm Pool. Zenodo. DOI 10.5281/zenodo.24707377

[5] Okino, K. (2026). Generative Structural Theory v2.90. Computing the Least Stabilization Threshold at Any Fixed Rank and Counting Shortest Chains for Every 115-Arm Pool. Zenodo. DOI 10.5281/zenodo.24707408

[6] Okino, K. (2026). Generative Structural Theory v2.37. Counting Shortest Chains on Odd Unit-Arm Stars, with Exact Weights for Seven and Nine Arms. Zenodo. DOI 10.5281/zenodo.24575476

[7] Okino, K. (2026). Generative Structural Theory v2.95. Finite Patterns and Frequencies of 36- and 38-Arm Increments in the Least Stabilization Threshold and Shortest-Chain Counts for Every 125-Arm Pool. Zenodo. DOI 10.5281/zenodo.24715546

[8] Okino, K. (2026). Generative Structural Theory v2.106 — Exact Extrema and Record Values of Quadratically Normalized Cumulative Counts of Full Collection Processes, and Shortest-Chain Counts for Every 147-Arm Pool. Zenodo. DOI 10.5281/zenodo.24784807

© 2026 Koji Okino · CC BY 4.0

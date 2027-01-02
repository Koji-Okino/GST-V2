# Generative Structural Theory v2.105 — The Growth Exponent of Cumulative Counts of Full Collection Processes, Oscillation after Quadratic Normalization, and Shortest-Chain Counts for Every 145-Arm Pool

Koji Okino · SD Lab LLC · 2026-12-05 · DOI 10.5281/zenodo.24784789  
ORCID 0009-0003-9273-9813

**Abstract.** We count the distinct lists of discovery times that occur with positive limiting frequency when reading overlapping patterns in the increments of the least stabilization threshold. Summing over pattern lengths through $H$ gives $A(H)=H^{2+o(1)}$. Yet $A(H)/H^2$ oscillates by at least $7/26$ in the limit. Every finite value between its lower and upper limits is a subsequential limit. The exponent follows from Roth's theorem. The oscillation follows from the shape of the count between consecutive convergent denominators. We also prove $K(55)=1985$ and give exact shortest-chain counts for every fixed pool on 145 arms.

## 1. What counts as a collection process?

For a star with $2m+1$ unit arms, rank the interior backward-chord spans $1,\ldots,D$, $D=2m-3$, once each by absolute error (§4). Let $K(r)$ be the least odd size from which $D,D-1,\ldots,D-r+1$ occupy the top $r$ places in strict order at every odd size. A missing span or a tie in a required comparison fails this condition.

Eventually the increments $K(r+1)-K(r)$ equal 36 or 38. Encode them as 0 or 1. For fixed $h$, read successive overlapping words of length $h$ from a starting rank. There are $h+1$ recurring words [2]. Record the number of increments read when the $j$th distinct word first appears, for $1\le j\le h+1$. For instance, at $h=2$, $(2,5,6)$ and $(2,3,6)$ are different processes despite their common completion time [7].

Let $S(h)$ count these vectors of positive limiting frequency over starting ranks, ignoring word identities. Take this limit separately at each $h$. Put

$$
 A(H)=\sum_{h=1}^H S(h),\quad B(H)=\frac{A(H)}{H^2},\quad
 L=\liminf_{H\to\infty}B(H),\quad U=\limsup_{H\to\infty}B(H).
$$

**Theorem 1.** For the GST increment sequence,

$$
 \boxed{\displaystyle\lim_{H\to\infty}\frac{\log A(H)}{\log H}=2,\qquad
 1\le L\le\frac32,\qquad U\ge L+\frac7{26}.}
$$

The finite subsequential limits of $B$ fill $[L,U]$ if $U<\infty$ and $[L,\infty)$ otherwise. Whether $U$ is finite remains open here. By [1, Corollary 3] it is finite exactly when the continued-fraction partial quotients of the slope in §2 are bounded.

## 2. The count on one denominator interval

The finite-word law [2] has slope $\alpha=(\lambda-36)/2=0.1899668618192\ldots$, where $\lambda$ is the unique positive zero of

$$
 f(X)=X^6-30X^5-232X^4-2X^3-61X^2-24X-4.
$$

Write $p=q_{n-1},\ q=q_n,\ Q=q_{n+1}=aq+p$ for consecutive convergent denominators, with $q>1$. On $q\le h<Q$ we use [1, Theorem 1]. The terminal value is $S(Q-1)=Q$. For $q\le h\le Q-2$, the count is $Q+q-2$ if $a=1$. If $a\ge2$, it is

$$
 S(h)=\begin{cases}
 Q+h-2 & q\le h\le q+p-2,\\
 Q+h-1-(q-1)\mathbf1_{\{q\mid h+1-p\}} & q+p-1\le h\le Q-q-1,\\
 2Q-q-2 & Q-q\le h\le Q-2.
 \end{cases}
$$

Empty ranges contribute nothing. The initial four counts are $5,6,7,5$. Define $T(N)=A(N-1)$, with $A(0)=0$. Summing one complete interval gives

$$
 T(Q)-T(q)=\begin{cases}
 Q^2-q^2-q-2p+2 & a=1,\\
 (3Q^2-2Qq-2q^2-7Q+6q+2a+4)/2 & a\ge2.
 \end{cases}\tag{1}
$$

For $a=1$ sum $(p-1)(Q+q-2)+Q$. Otherwise start with $Q+\sum_{h=q}^{Q-2}(Q+h-1)$. Subtract $p-1$ for the first segment, $(a-1)(q-1)$ for the exceptional residues and $q(q-1)/2$ for the last plateau.

**Figure 1.** The PDF joins 604 samples from $q-1$ to $Q-1$, with $q=591161$ and $Q=10154450$. The unique maximum in the finite range $1000\le H\le10154449$ was found by comparing integer cross products in a separate sequential scan. Each of the five totals below agrees with the pointwise sum [7].

| $H$ | $A(H)$ | $A(H)/H^2$ | Position |
|---:|---:|---:|:---|
| 591,160 | 462,565,555,858 | 1.323620 | $q-1$ |
| 1,000,000 | 4,939,374,920,766 | 4.939375 | Inside the interval |
| 1,125,630 | 6,348,599,859,901 | 5.010564 | Finite maximum |
| 1,182,321 | 6,989,685,781,576 | 5.000194 | $2q-1$ |
| 10,154,449 | 148,779,427,848,164 | 1.442880 | $Q-1$ |

## 3. A lower limit controlled by endpoints

Put $V(N)=T(N)/N^2$, $b_n=V(q_n)$ and $x=Q/q$. Since $B(H)=(1+1/H)^2V(H+1)$ and both sequences are nonnegative, they have the same lower and upper limits, allowing infinity.

**Theorem 2.** The lower limit satisfies $1\le L=\liminf_n b_n\le3/2$.

**Proof.** For $q>1$ integrate the following upper bound for the point count.

$$
 G(t)=\begin{cases}Q+q&a=1,\\ \min(Q+t,2Q-q)&a\ge2,\end{cases}
 \qquad I(y)=\int_q^y G(t)\,dt .
$$

For every integer $q\le N\le Q$,

$$
 0\le I(N)-\big[T(N)-T(q)\big]\le5N.\tag{2}
$$

Indeed, $G$ is nondecreasing with slopes at most one, so the left sum loses at most $(N-q)/2$. At nonterminal lengths the deficit $G(h)-S(h)$ is at most two plus an extra $q-1$ at the exceptional indices $kq+p-1$. There are at most $\lfloor N/q\rfloor$ such indices. The terminal deficit, present only if $N=Q$, is at most $N$. This proves (2).

The function $I(y)-(y^2-q^2)$ is concave. It starts at zero. At $Q$ it equals zero for $a=1$ and $Q(Q-2q)/2\ge0$ for $a\ge2$. Hence $I(N)\ge N^2-q^2$. In particular the integral for $a\ge2$ can be evaluated as

$$
 2I(N)=2Q(N-q)+N^2-q^2-\max(0,N-Q+q)^2.
$$

Sum (2) from $T(5)=23$. Every second denominator at least doubles. Summing the completed right endpoints in the two parity classes thus gives at most $4N$. Allow another $5N$ for a final partial interval. We obtain

$$
 T(N)\ge N^2-2-25N\ge N^2-26N \qquad(N\ge5).
$$

The weaker bound holds directly below 5. Thus $L\ge1$. For all $h<Q$, including earlier intervals, $S(h)\le Q+h-1$. Summation yields $T(Q)<3Q^2/2$, giving $L\le3/2$.

Finally let $c=\min(b_n,b_{n+1})$. Eventually $c\ge1/2$, so $T(q)+I(y)-cy^2$ is concave. Both endpoints are nonnegative by (2) and the definition of $c$. Throughout the interval, $V(N)\ge c-5/N$. Taking lower limits and then using the denominator subsequence proves the equality.

## 3.1. The exponent and the set of limit values

**The degree of the slope.** Descartes' rule of signs and $f(36)<0<f(37)$ locate the unique positive root. Over $\mathbb F_{29}$ the gcd of $f$ and $X^{841}-X$ is one. Here is the Euclidean computation, starting with $f$ and the remainder of $X^{841}-X$ modulo $f$. Each row lists coefficients in ascending degree.

$$
 \begin{array}{r@{\qquad}l}
 f &(25,5,26,27,0,28,1)\\
 r_1 &(15,27,21,6,8)\\
 r_2 &(15,22,26,7)\\
 r_3 &(9,11,7)\\
 r_4 &(4,6)\\
 r_5 &(8)
 \end{array}
$$

A rational factor of degree one or two would yield a monic integer factor of that degree by Gauss's lemma. Its reduction would have an irreducible factor of degree one or two. Each such factor divides $X^{29^2}-X$ because its roots lie in $\mathbb F_{29^2}$. This contradicts the computation. Thus $\lambda$ and $\alpha$ have degree at least three. In particular the partial quotients cannot be eventually constant. A constant tail satisfies a quadratic equation and reattaching a finite prefix is a rational fractional linear transformation.

**Growth exponent.** Fix $\varepsilon>0$. For every sufficiently large convergent $u/q$ of $\alpha$, Roth's theorem [3] and the convergent error bound give

$$
 q^{-2-\varepsilon}\le |\alpha-u/q|<\frac1{qQ},
 \qquad Q<q^{1+\varepsilon}.
$$

For $q\le h<Q$, §2 gives $h+1\le Q\le S(h)\le Q+h-1$. Thus $S(h)=h^{1+o(1)}$. Summing gives $H(H+3)/2\le A(H)=O_\varepsilon(H^{2+\varepsilon})$, proving the exponent in Theorem 1. This argument allows unbounded partial quotients.

**Subsequential limits.** Choose $0<\varepsilon<1$. Consecutive normalized counts satisfy

$$
 |B(H+1)-B(H)|\le \frac{S(H+1)}{(H+1)^2}
 +\frac{(2H+1)A(H)}{H^2(H+1)^2}=O_\varepsilon(H^{-1+\varepsilon}).
$$

For a finite $y$ strictly between $L$ and $U$, terms on both sides occur arbitrarily late. Choose the first term at least $y$ on successive upward crossings. Its excess tends to zero. Finite endpoints are subsequential limits by definition. This proves the limit-set assertion even if $U=\infty$.

## 3.2. Oscillation inside long intervals

Write $\Delta=U-L$. If $U=\infty$ the oscillation bound is immediate. For the rest of the proof suppose $U<\infty$. Then $x=Q/q$ is bounded. Indeed, whenever $x\ge2$, the $q$ terms with $q\le h<2q$ are each at least $Q$, so

$$
 V(2q)\ge\frac{qQ}{4q^2}=\frac x4 .
$$

We compare two interior values with the endpoints. For $x\ge5/2$ put

$$
 N_1=\lfloor3q/2\rfloor,\qquad N_2=\lfloor2Q/3\rfloor.
$$

Through $3q/2$ the envelope equals $Q+t$. Its integral from $q$ to $3q/2$ is $q^2(x/2+5/8)$. From (2) we obtain

$$
 V(N_1)\ge\frac49\left(b_n+\frac{x}{2}+\frac58\right)-O(1/q).\tag{3}
$$

Starting instead at the right endpoint, use $T(Q)-T(N_2)\le(Q-N_2)(2Q-q)$. This gives

$$
 V(N_2)\ge\frac94 b_{n+1}-\frac34(2-1/x)-O(1/q).\tag{4}
$$

In either calculation rounding changes the sum by $O(q)$ since $x$ is bounded. The unrounded denominators are of order $q^2$ and change by $O(q)$, while $T(Q)<3Q^2/2$. Thus rounding costs $O(1/q)$ after normalization.

**Case I. Infinitely many partial quotients are at least three.** Pass to a subsequence of these intervals with $x\to x_0\ge3$. Both endpoint sequences have lower limit at least $L$, and both interior sequences have upper limit at most $U$. Subtracting $L$ in (3) and (4) gives

$$
 \Delta\ge\frac{2x_0}{9}+\frac5{18}-\frac{5L}{9},
 \qquad
 \Delta\ge\frac{5L}{4}-\frac32+\frac{3}{4x_0}.
$$

Adding $4/9$ of the second bound to the first eliminates $L$. Consequently

$$
 \boxed{\Delta\ge\frac{4x_0-7+6/x_0}{26}\ge\frac7{26}.}
$$

The last expression in $x_0$ is increasing for $x_0\ge3$, since $4-6/x_0^2>0$. The argument uses two points because the endpoint that gives a useful comparison can depend on the interval.

## 3.3. When the tail uses only ones and twos

**Case II.** Suppose $a_{n+1}=a\in\{1,2\}$ eventually. Write $e_n=b_n-1$ and $E=\limsup_n e_n$. Theorem 2 and the upper bound for every $b_n$ give $0\le E\le1/2$. Divide (1) by $Q^2$ and subtract one to obtain

$$
 e_{n+1}=\frac{e_n}{x^2}+
 \begin{cases}
 0 & a=1,\\
 1/2-1/x & a=2
 \end{cases}
 +O(1/q).\tag{5}
$$

For $a=1$ we have $x\ge4/3$ eventually, because the preceding digit is at most two. For $a=2$, $2<x<3$. The derivative of $E/x^2+1/2-1/x$ is $(x-2E)/x^3>0$ on this range. Taking upper limits gives

$$
 E\le\max(9E/16,E/9+1/6),\qquad E\le3/16.
$$

The tail cannot be constant (§3.1), so there are infinitely many transitions $a_n=1,\ a_{n+1}=2$. At each, put $r=p/q$. Then $q=p+q_{n-2}$, $1/2<r<1$, $x=2+r$ and (3) yields

$$
 V(N_1)-b_n\ge\frac{3+4r-10e_n}{18}-O(1/q).\tag{6}
$$

We keep one more digit of the history. With $z=q_{n-3}/q_{n-2}>1/3$ we have

$$
 r=\left(1+\frac{1}{a_{n-1}+z}\right)^{-1}.
$$

**If $a_{n-1}=2$,** then $r\ge7/10$. The previous digit $a_n=1$ gives $e_n\le(3/16)r^2+o(1)$ by (5). The quadratic $3+4r-15r^2/8$ increases up to $r=1$. Hence (6) is at least

$$
 \frac{3+4(7/10)-(15/8)(7/10)^2}{18}-o(1)=\frac{781}{2880}-o(1).
$$

**If $a_{n-1}=1$,** then $r\ge4/7$. Applying (5) twice gives $e_n\le(3/16)(q_{n-2}/q)^2+o(1)=(3/16)(1-r)^2+o(1)$. The resulting numerator increases with $r$, giving

$$
 V(N_1)-b_n\ge\frac{3+4(4/7)-(15/8)(3/7)^2}{18}-o(1)=\frac{1937}{7056}-o(1).
$$

Both fractions exceed $7/26$. Along the transitions the upper limit of the difference is at most $U-L$. This proves the remaining case of Theorem 1. We make no claim of optimality for $7/26$.

## 4. The exact threshold at rank 55

**Theorem 3.** $K(55)=1985$, an increase of 36 arms from $K(54)=1949$ [1, Theorem 3].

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
|---|---|---|---|
| 4 | $(2,-12),(3,-48)$ | 7 | $(4,320),(5,600)$ |
| 5 | $(3,54)$ | 8 | $(4,120),(5,1800),(6,2304)$ |
| 6 | $(3,12),(4,128)$ |  |  |

**Boundary witnesses.** The all-span binomial moments [4, §7] give the following exact rankings. The strict prefix counts the longest spans already in their required places. The archive includes the reduced rational differences $|E_{54}|-|E_{D-2}|$.

| Arms | Spans tested | $D-54$ | Candidate rank | Span-two rank | Strict prefix |
|---|---|---|---|---|---|
| 1,979 | 1,975 | 1,921 | 56 | 55 | 54 |
| 1,981 | 1,977 | 1,923 | 56 | 55 | 54 |
| 1,983 | 1,979 | 1,925 | 56 | 55 | 54 |
| 1,985 | 1,981 | 1,927 | 55 | 56 | 55 |
| 1,987 | 1,983 | 1,929 | 55 | 56 | 55 |
| 1,989 | 1,985 | 1,931 | 55 | 56 | 55 |

Failure at 1,983 gives the lower bound. The scan proves success at 1,985. The certificate begins at 1,987, overlapping the last two rows.

## 5. A certificate from 1,987 arms onward

In Sections 5 and 6, $q$ denotes a span offset. Fix $q=54$ and $m\ge993$. We must prove $E_0>E_1>\cdots>E_q>0$ and $E_q>|E_{2m-s}|$ for every $4\le s<2m-q$. Write $(x)_i$ for the falling factorial, with $(x)_0=1$.

**A fixed offset.** For $0\le p\le q$, set $s=2m-p$ in §4 and substitute $j=m-i$. Only $0\le i\le\lfloor p/2\rfloor$ can contribute. Now $a=p-2i$ and complementing the three binomials gives lower indices $a-2,a-1,a$. The binomial $\binom mj$ becomes $\binom mi$. Each term of $N$ is polynomial in $m$ of degree at most $i+3+a\le p+3$. Since $(2m)_{p+3}=p!B$ at this offset, the formula of [5, §2] gives

$$L_p=(2m+p)^4(2m)_{p+3},\qquad P_p=4mL_p E_p,\qquad \deg P_p\le p+8.$$

Thus $P_q$ is recovered exactly from 63 consecutive integer arguments beginning at 993. All denominators are positive on the ray.

**Adjacent comparisons.** For $0\le p<54$, a common denominator for $E_p-E_{p+1}$ is

$$4m(2m)_{p+4}(2m+p)^4(2m+p+1)^4.$$

Both cleared polynomials have degree at most $p+13$. Interpolate the numerator, cancel common linear factors and write $m=993+y$. In every one of the 54 pairs, numerator and denominator have positive constant terms and all remaining coefficients are nonnegative. This proves strict signed order down to $E_q$.

**Comparing both signs.** Put $L=L_q$, $P=P_q$ and $X=(2m-s)_q$. For $4\le s\le2m-q$, multiplication by $4mLw^4BX>0$ turns $E_q\pm E_{2m-s}$ into

$$V_\pm=X\left[Pw^4 B\ \pm\ L(UB-4mw^4N)\right]=\sum_j c_j^\pm(s)\binom mj.$$

The multipliers of $B$ and $N$ have total degree at most $\nu=2q+12=120$ in $m,s$. When computing a row, multiplying by $Am+C$ replaces the coefficient $c_j$ by

$$(Aj+C)c_j+Ajc_{j-1}.$$

This follows from $m\binom mj=j\binom mj+(j+1)\binom m{j+1}$. The initial rows in §4 and this recurrence specify every integer used below. The extra factor $X$ never vanishes on the comparison domain.

**Why the finite checks suffice.** Each multiplication raises the largest possible row index by at most one. Thus a row at fixed $s$ ends by $j=s+\nu$. For unbounded $s$ we instead control the coefficients as functions of two indices. The next section gives the degree bound that makes this second check finite.

## 6. Checking the signs on the infinite domain

**Large spans.** Put $a=2j-s$, $b=s-j$, so $j=a+b$. The row support satisfies $a\ge0$, $b\ge-\nu$. If $s=a+2b\ge2398$, then $b\ge600$ or $a\ge1200$. On the two resulting quadrants normalize as in [4, §3] by setting

$$H^\pm(a,b)=c_j^\pm(s)\frac{2^{2\nu}(b+\nu)!\,a!\,(j-1)_{\nu+3}}{2^a j!}.$$

The factor is positive there. A shift by $\ell$ in §5 contributes $(j)_\ell$ times a polynomial of degree at most $\nu-\ell$. After normalization the shifted binomial contributes, up to a power of two,

$$(b+\nu)_{\nu-\ell}(a)_{2\ell}(j-1)_{\nu+3}.$$

For $B$ the remaining factor has degree three. For $N$, division by the shifted binomial leaves a numerator of degree at most six over $(j-\ell-1)_3$, which cancels against $(j-1)_{\nu+3}$. The falling factorials vanish outside the original support. In either case the total degree is at most $3\nu+6=366$.

At each base take mixed forward differences of orders $(i,k)$ with $i+k\le366$. These $\binom{368}{2}=67{,}528$ entries per sign are all coefficients of the Newton expansion in the products $\binom{a-a_0}i\binom{b-b_0}k$. The products are nonnegative at integer points in the quadrant.

| Base $(a_0,b_0)$ | Sign | Positive | Zero | Negative |
|---|---|---|---|---|
| $(0,600)$ | $+$ | 48,513 | 19,015 | 0 |
| $(0,600)$ | $-$ | 48,202 | 19,326 | 0 |
| $(1200,-120)$ | $+$ | 64,581 | 2,947 | 0 |
| $(1200,-120)$ | $-$ | 64,526 | 3,002 | 0 |

At the first base the first positive horizontal orders are 54 for plus and 55 for minus. Choose the smallest $a$ of the parity of $s$ at or above the respective order. For odd $s$ take 55 for both, and for even $s$ take 54 and 56 respectively. Plus requires $2m-s\ge54$ and minus is needed only for $2m-s\ge55$. By parity $a\le2m-s$, so $j=(s+a)/2\le m$ and $b=(s-a)/2\ge600$. The positive horizontal term gives strict positivity.

**Remaining spans.** For $4\le s\le2397$ put $m_0=\max(993,\lceil(s+54)/2\rceil)$. Of 4,788 signed rows, 3,856 are already nonnegative. For the other 932, Vandermonde translation gives nonnegative coefficients $\sum_j c_j^\pm(s)\binom{m_0}{j-i}$ in the basis $\binom{m-m_0}i$. Only 233 minus rows vanish at the base, all at $s=2m_0-54$ with positive first difference. All other base values are positive.

At equality of spans, plus proves $2E_q>0$. Below the endpoint both signs are strict. Combining Sections 4–6 proves Theorem 3.

## 7. Shortest chains for every 145-arm pool

Number the leaves modulo 145. The allowed arcs comprise the directed rim, both hub spokes at each leaf and a fixed pool $S$ of optional directed arcs between distinct leaves, excluding rim arcs. A state is a spanning inclusion-minimal strongly connected subgraph. A move changes the state, deletes at most two arcs and may add allowed arcs simultaneously. The initial state consists of the rim and the two spokes at a prescribed leaf $b$. The target consists of all spokes. We count sequences of states.

**Theorem 4.** For every starting leaf and every one of the $2^{20735}$ pools the distance is 73 moves. Put $C=144!/2^{72}$. If $w(u,v)$ counts shortest chains using $u\to v$ at start zero, the number of shortest chains is

$$N_b(S)=3C+\sum_{(u,v)\in S}w\big((u-b)\bmod145,(v-b)\bmod145\big).$$

**Proof.** Each of the 145 rim arcs must be deleted, requiring at least 73 moves. The empty-pool construction attains this bound, with exactly $3C$ chains [6, Theorem 1]. A shortest chain has 146 deletion slots. Each optional arc introduced must be removed by the end, so at most one can occur, once introduced and once removed. Inclusion-minimality depends only on the arcs present. The chains using a given optional arc therefore remain exactly the same in every pool containing it. Add the disjoint classes and rotate the labels to start zero [6, Theorem 2].

**Timing counts.** There are $145\cdot143=20{,}735$ optional arcs. For each, the introduction and removal times satisfy $1\le i<j\le73$, giving $\binom{73}{2}=2628$ bins. The timing formulas [4, §5 and the references there] assign one profile to each family and span. The weight is the sum of its profile. Positive and zero counts include labelled arc multiplicities at start zero. First separate arcs incident with zero. Among the rest, forward arcs have $u<v$. A backward arc makes one contact for each true condition $u=144$ and $v=1$. Zero contacts give the interior family.

| Family | Arcs | Profiles | Positive bins | Zero bins |
|---|---|---|---|---|
| Start-incident | 286 | 143 | 10,368 | 741,240 |
| Forward | 10,153 | 142 | 26,671,931 | 10,153 |
| Interior backward | 10,011 | 141 | 25,588,116 | 720,792 |
| One boundary contact | 284 | 142 | 264,120 | 482,232 |
| Both boundary contacts | 1 | 1 | 72 | 2,556 |
| **Total** | **20,735** | **569** | **52,534,607** | **1,956,973** |

The empty pool gives $3C$. For the singleton $b\to b+2$ the count is $3C+C/10296$. Allowing all optional arcs gives the reduced ratio

$$\frac{N_b(S_{\rm full})}{C}=\frac{7056288158823657975781928640333586770026440152216401599326345397}{516921526839617780284593823796695250795535138471816009784800}.$$

## 8. Reproduction and scope of the checks

Run `python scripts/verify.py` from the extracted archive with 64-bit Python 3.10 or later and Node.js 18 or later. The launcher checks hashes and runs the calculations sequentially. It applies a 27,500,000,000-byte process-tree limit on Windows. The recorded run used Linux. See the README for pool and single-length queries.

**Certified continued fractions.** For $M=18996686181920429097722420647103$, exact substitution in $f(36+2t)$ gives opposite signs at the endpoints of

$$
 M/10^{32}<\alpha<(M+1)/10^{32}.
$$

Both endpoints have the same convergents through denominator $1{,}121{,}419{,}311{,}431$. The set with a prescribed continued-fraction prefix is an interval. Thus all 23 denominator intervals used for $H\le10^{12}$ are certified. Their sum truncated at $10^{12}$ is

$$
 A(10^{12})=1{,}537{,}940{,}255{,}565{,}805{,}410{,}277{,}452.
$$

**Words and counts.** For $h=1,\ldots,200$ we generated the overlapping words directly from floor differences over windows of length $h-1+q+Q$. The floors and cut order agree at both endpoints of a separate bracket with numerators 3799337236384 and 3799337236385 over $2\cdot10^{13}$. We tested 68,378 phase intervals and 9,055,901 adjacent arrival gaps. The exact frequency of each vector, represented in the basis $1,\alpha$, agrees with [7]. The cumulative count is $A(200)=53{,}918$. Counting positive masses through length 1,000 gives 1,425,245 vectors.

For coprime $1\le p<q\le60$ and $1\le a\le6$, 6,606 intervals give 796,140 length cases. We checked the point formulas, two prefix sums, the integral estimates and (1). Both prefix methods agree with successive addition through $10^6$. We also recovered all 76 rows of the earlier block table [1]. The longer scan in §2 compares each candidate ratio with the running maximum by cross multiplication.

**Ranks and pools.** The direct sums and moments agree on 11,880 spans. All 270,112 mixed differences are nonnegative. A Python decoder matches 1,495,332 timing integers from the Node.js formulas. The two expanded streams each have 54,491,580 data rows and 12,536,220,085 bytes including the header, with identical SHA-256. At 145 arms we checked 141 interior spans and 10,011 interior arcs. At five arms, state enumeration confirms all 45 bins. Both 143-arm tables match [1] byte for byte.

These checks reuse earlier formulas. They establish consistency of the stated calculations. The infinite-range conclusions depend on the proofs and the cited results.

## Relation to earlier work

The fixed-length word law comes from [2]. The explicit joint law in [7] counts the first-arrival vectors, and [1] gives the interval shape used in §2. Reference [1] also shows that bounded partial quotients are equivalent to a quadratic upper bound for the cumulative count. This equivalence alone leaves open whether a finite quadratic coefficient could exist in the bounded case.

Here the estimate (2) controls every partial interval with an error linear in its endpoint. It locates the lower limit on the convergent denominators. The comparison at two interior points handles infinitely many digits at least three. For a tail of ones and twos, two successive steps of the endpoint recurrence suffice to give the same oscillation bound. The degree argument excludes a constant tail. Roth's theorem enters only in the proof of the exponent and the estimate for successive differences.

The exact rank and pool results specialize earlier methods [4–6] to rank 55 and to 145 arms. They are separate from the limit argument. Neither the observed maximum in Figure 1 nor any finite continued-fraction prefix settles the finiteness of $U$.

## References

[1] Okino, K. (2026). Generative Structural Theory v2.104 — Extrema, Growth and Cumulative Counts of Full Collection Processes for Increment Patterns of the Least Stabilization Threshold, and Shortest-Chain Counts for Every 143-Arm Pool. Zenodo. DOI 10.5281/zenodo.24763604

[2] Okino, K. (2026). Generative Structural Theory v2.95. Finite Patterns and Frequencies of 36- and 38-Arm Increments in the Least Stabilization Threshold and Shortest-Chain Counts for Every 125-Arm Pool. Zenodo. DOI 10.5281/zenodo.24715546

[3] Roth, K. F. (1955). Rational approximations to algebraic numbers. Mathematika, 2(1), 1–20. [https://doi.org/10.1112/S0025579300000644](https://doi.org/10.1112/S0025579300000644)

[4] Okino, K. (2026). Generative Structural Theory v2.88. The Exact 1,367-Arm Threshold for the Thirty-Eighth-Largest Interior Backward-Chord Error and Shortest-Chain Counts for Every 111-Arm Pool. Zenodo. DOI 10.5281/zenodo.24707377

[5] Okino, K. (2026). Generative Structural Theory v2.90. Computing the Least Stabilization Threshold at Any Fixed Rank and Counting Shortest Chains for Every 115-Arm Pool. Zenodo. DOI 10.5281/zenodo.24707408

[6] Okino, K. (2026). Generative Structural Theory v2.37. Counting Shortest Chains on Odd Unit-Arm Stars, with Exact Weights for Seven and Nine Arms. Zenodo. DOI 10.5281/zenodo.24575476

[7] Okino, K. (2026). Generative Structural Theory v2.103 — An Explicit Continued-Fraction Classification and Count of Full Collection Processes for Increment Patterns of the Least Stabilization Threshold, and Shortest-Chain Counts for Every 141-Arm Pool. Zenodo. DOI 10.5281/zenodo.24763597

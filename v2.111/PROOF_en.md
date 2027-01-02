# Generative Structural Theory v2.111 — Admissible Continuations after Partial Quotient Two, the Sharp Threshold 3/32, Realization of Arbitrary Five-Symbol Sequences, and Shortest-Chain Counts for Every 157-Arm Pool

Koji Okino · SD Lab LLC · 2026-12-05 · ORCID 0009-0003-9273-9813  
DOI 10.5281/zenodo.24833092

**Abstract.** We classify the partial quotients that allow two runs each of strict upper and lower records in one observation window. For a sufficiently large initial denominator, increasing $c$ in the pair $c,2$ changes the admissible set from $\{2\}$ to $\{2,3\}$ and finally to $\{3\}$. The last transition has sharp constant $3/32$. Together with the earlier threshold $1/6$, it yields five possible states on adjacent blocks. Any infinite sequence of these states occurs within a family of continued fractions beginning with 5. For the fixed GST slope, a preceding digit of at least 2 eventually guarantees that 2 is admissible. Of 3,900 blocks tested, 558 admit the actual digit. We also prove $K(61)=2203$ and count shortest chains for every fixed pool on 157 arms.

## 1. Two questions about consecutive blocks

On a star with $2m+1$ unit arms, order the interior backward-chord spans $1,\ldots,D$, $D=2m-3$, by decreasing absolute error (§4). Let $K(r)$ be the least odd size from which the $r$ longest spans permanently hold the top $r$ places in strict order, longest first. Encode the eventual increments 36 and 38 by 0 and 1.

Starting at a rank, read overlapping words of length $h$. Each time a new word appears, record how many increments have been read. There are $h+1$ recurring words [8]. Forget the word identities and let $S(h)$ count distinct vectors of discovery times with positive limiting frequency over starting ranks [7]. Define

$$
 A(0)=0,\qquad A(H)=\sum_{h=1}^H S(h),\qquad B(H)=A(H)/H^2.
$$
An upper record in $[L,R]$ strictly exceeds all earlier values of $B$ since $L$. A lower record falls strictly below them. Neither $L$ nor a tie counts. A run is a maximal string of consecutive record positions of the same kind. In a block between consecutive convergent denominators, each kind has at most two runs [9]. A window contained in that block *qualifies* when both bounds are attained [10].

**The distinction.** Consider two adjacent blocks. Did the actual digit 2 give a qualifying window in the first? Which next digits would give one in the second? The pair of answers has five possible values. For example, from $[0;5,200000,2]$, changing $c$ from 187,499 to 187,500 removes 2 from the second set. The first answer stays positive until $c$ reaches 333,332. This separation makes the five-symbol construction possible.

## 2. The admissible set after the digit 2

Use the count law [7] as a definition on continued fractions $[0;5,\ldots]$, retaining a specified terminal 1. We assume no graph realization for general slopes. Fix the last denominators $s<r$ and $V=A(r-1)$. Append positive digits $c,2,a$, in that order. Thus

$$
 p=cr+s,\qquad q=2p+r,\qquad Q=aq+p,\qquad W=A(p-1),\quad T=A(q-1).
$$
For each $c$ restart from the same $(s,r,V)$. Let $I_c$ consist of the digits $a$ for which some $q\le L<R<Q$ qualifies. This changes the whole block, including its endpoint.

**Theorem 1.** If $r\ge10^6$, all three ranges below are nonempty and

$$
 \boxed{ I_c=\begin{cases}
 \{2\} & 1\le c<\ell,\\
 \{2,3\} & \ell\le c\le h,\\
 \{3\} & c>h .
 \end{cases}} \tag{1}
$$
Put $u=V/r^2$, $X=3r/32+9/8-4u/3-s/r$ and $j=\lfloor X+1/2\rfloor$. Then

$$
 \ell=4-\mathbf1_{\{3\in I_3\}},\qquad h=j-1+\mathbf1_{\{2\in I_j\}} . \tag{2}
$$
Two membership tests suffice. Neither needs a square root. The cutoff is sufficient.

**Counts and sums.** The first four counts are $5,6,7,5$. For $q>1$, $S(Q-1)=Q$. On $q\le x\le Q-2$, the count is $Q+q-2$ if $a=1$. For $a\ge2$ it is

$$
 S(x)=\begin{cases}
 Q+x-2 & q\le x\le q+p-2,\\
 Q+x-1-(q-1)\mathbf1_{\{q\mid x+1-p\}} & q+p-1\le x\le Q-q-1,\\
 2Q-q-2 & Q-q\le x\le Q-2 .
 \end{cases}
$$
For $x<r$, the bounds $x+1\le S(x)\le r+x-1$ give $(r-1)(r+2)\le2V\le(r-1)(3r-2)$. Hence $1/2\le u\le3/2$, and likewise for $W/p^2,T/q^2$. Summation gives

$$
 W-V=\begin{cases}
 p^2-r^2-r-2s+2 & c=1,\\
 (3p^2-2pr-2r^2-7p+6r+2c+4)/2 & c\ge2.
 \end{cases}
$$
**The record tests [1, 2].** For $p\ge3$ the digit 1 fails. For $a\ge2$ put $n=q+p-2$, $S=S(n)=Q+n-2$, $A=A(n)=T+(p-1)(2Q+q+n-4)/2$, $M=A/n^2$, $g_a=nS-2A$ and $z_a=g_a/n$. We need $B(n-1)>B(n+1)$ and $B(n+y)>B(n)$ for some integer $2\le y\le q-p+1$. Equivalently,

$$
 z_a<\frac{(q-3)(n-1)^2}{2n^2}-\frac{S}{n^2}, \tag{3}
$$

$$
 H_a(y)=\begin{cases}
 (z_a+2)y-My^2-q+1 & a=2,\\
 (z_a+3/2)y-(M-1/2)y^2-q+1 & a\ge3
 \end{cases} >0. \tag{4}
$$
Here $H_a(y)=A(n+y)-(n+y)^2 M$. When both tests pass, $[n-1,Q-1]$ qualifies.

## 2.1. Where the digit 3 first becomes admissible

Since $M>1$ [1, §2.1], $z_a\le0$ precludes (4). Substituting the block sum for $T-W$ into $g_a$ gives

$$
 g_2=pq-2W+p^2-5p+3q-6,\qquad g_{a+1}-g_a=q(q-p).
$$
Thus $g_2\ge pr+p+3r-6>pr$ and $z_2<q/3+4$. The upper bound uses $2W\ge p^2$ and $pq/n\le q/3+1$. For $a=2$, $S=3q+2p-4$ and the right side of (3) exceeds $q/2-4$. Thus 2 passes (3). Since $(q-p)/n>1/3$, we have $z_4>2q/3$, excluding all $a\ge4$. For 3, we have $z_3>q/3$ and $M=(S-z_3)/(2n)<2$. Taking $y=4$ proves (4).

**The remaining comparison for 3.** Put $F=2g_3-qn$. With $S$ evaluated at 3, the valley test (3) reads

$$
 F<-3n-2(q-3)+(q-3)/n-2S/n .
$$
The right side lies strictly between $-20p$ and zero, since $q<3p$, $n<4p$ and $S=4q+2p-4$. For $c=1$ the first block sum on the preceding page gives

$$
 F=-4V+3pr+14p+5r^2+4r-20>0 .
$$
For $c\ge2$ the second sum gives

$$
 F=-2p^2+7pr+5r^2-4V+20p-4r-4c-20. \tag{5}
$$
If $c=2$, write $P=p/r\in(2,3)$. The quadratic part divided by $r^2$ is at least $-2P^2+7P-1\ge2$, and the remaining terms are positive. For $c\ge4$, $r/p\le1/4$ and $4V\ge2r^2$ give $F\le-p^2/16+20p<-20p$. Only $c=3$ needs a test. This proves the formula for $\ell$.

**How the preceding digit matters.** Suppose $c=3$ and the digit $e$ leading to $r$ is at least 2. Write $t=s/r\le1/2$. Using $2A(s-1)\le3s^2$ in the block sum and $-7r+6s+2e+4<0$ gives $2u\le3-2t+t^2$. Indeed $s\le r/2$ and $e\le r/s\le r/5$ in this range. With $P=3+t$, the quadratic part in (5) divided by $r^2$ is at least

$$
 -2(3+t)^2+7(3+t)+5-2(3-2t+t^2)=2-t-4t^2\ge1/2.
$$
Thus $\ell=4$. Conversely, for $[0;5,k,1]$ with $k\ge200000$, $r=s+5$ and $P=3+s/r>3.99$. Then $F/r^2\le-2P^2+7P+3+20P/r<-20P/r$, so $\ell=3$.

**Six boundary examples.** Each row gives the digits after the initial zero. Here $\ell$ is the first $c$ admitting 3, $h$ the last admitting 2, and $H$ the last permitting any successful continuation at $p$. The tests in §8 cover every integer $1\le c\le j+2$ for each row.

| **Prefix digits** | $r$ | $\ell$ | $h$ | $j$ | $H$ |
|---|---|---|---|---|---|
| 5, 200000 | 1,000,001 | 4 | 93,749 | 93,749 | 166,663 |
| 5, 200000, 1 | 1,000,006 | 3 | 93,748 | 93,749 | 166,662 |
| 5, 5, 40000 | 1,040,005 | 4 | 97,499 | 97,500 | 173,330 |
| 5, 2, 90909 | 1,000,004 | 4 | 93,749 | 93,750 | 166,663 |
| 5, 3, 62500 | 1,000,005 | 4 | 93,749 | 93,750 | 166,663 |
| 5, 200000, 2 | 2,000,007 | 4 | 187,499 | 187,500 | 333,331 |

## 2.2. Where the digit 2 ceases to be admissible

Take $a=2$. Then $M=(8p+3r-4-z_2)/(2n)<3/2$. First suppose $p\le r^2/32$. For $c=1$, $p<2r$, $q<5r$ and $z_2>r/4$. Substituting $y=\lfloor r/12\rfloor$ gives $H_2(y)>(r/4)(r/12-1)-r^2/96-5r>0$. For $c\ge2$,

$$
 g_2=3pr+2r^2-2V+8p-3r-2c-10\ge3pr-r^2 .
$$
Since $p\ge2r$, $z_2\ge5r/7$. At $y=\lfloor r/5\rfloor$, we obtain

$$
 H_2(y)\ge(5r/7)(r/5-1)-3r^2/50-r^2/16-r>0.
$$
Both choices are feasible. Now suppose $p\ge r^2/32$. Put $U=g_2+2n$. Then

$$
\begin{aligned}
 U&=3pr+2r^2-2V+14p-r-2c-14,\\
 A&=12p^2+7pr+r^2/2+V-18p-7r/2+c+9,\\
 n^2H_2(y)&=-Ay^2+nUy-(q-1)n^2 .
\end{aligned}
$$
For $v=nU/(2A)$ and $D=U^2-4A(q-1)$, the bounds $3r-20<U/p<3r+47$, $11.99<A/p^2<12.01$ and $3<n/p<3.001$ give $r/4<v<r/2$. Both $\lfloor v\rfloor$ and $\lfloor v\rfloor+1$ are feasible. The real maximum is $n^2D/(4A)$, and rounding costs at most $A/4$. Thus $D\le0$ rules out success, while $D>A^2/n^2$ ensures it.

**Uniform error bound.** Put $L=2-2u$, $\delta=p-3r^2/32$ and $p_*=3r^2/32+(9/8-4u/3)r$. We claim

$$
 \left|D/p^2-96(p_*-p)\right|\le5000+2048|\delta|/r . \tag{6}
$$
Indeed $U/p=3r+14+Lr^2/p+e$ with $|e|\le35/r$. Since $|14+Lr^2/p|\le46$, the square differs from $9r^2+84r+6Lr^3/p$ by less than 2400. Using $|A-12p^2-7pr|\le83p$, the difference between $4A(q-1)/p^2$ and $96p+104r$ is at most $48+28r^2/p+332(2+r/p)<1700$. Finally

$$
 |6Lr^3/p-64Lr|=64|L|r|\delta|/p\le2048|\delta|/r .
$$
Combining these bounds with $-20+64L=108-128u$ gives (6).

**The one undecided integer.** If $d=|p-p_*|\ge r/2$, then $|\delta|\le d+r$, so the right side of (6) is less than $d$. Below $p_*$ we have $D/p^2>95d>A^2/(n^2p^2)$, and above it $D<0$. Since $p-p_*=r(c-X)$, every $c\le j-1$ succeeds and every $c\ge j+1$ fails. At $c=j$ we have $p\ge r^2/32$. Test the two integers at the vertex, using

$$
 j=\left\lfloor\frac{9r^3+156r^2-128V-96sr}{96r^2}\right\rfloor .
$$
Since $j-1>4$, this proves (1) and (2).

## 3. Sharpness and the shortest sufficient suffix

**Theorem 2.** Consider a sequence of designated stages ending in $c,2$, with $r\to\infty$. If $\limsup p/r^2<3/32$, then eventually $2\in I_c$ at every such stage. If $\limsup p/r^2>3/32$, then $2\notin I_c$ infinitely often. At $p/r^2\to3/32$ the answers at the designated stages can follow any prescribed binary sequence.

**Proof.** The upper endpoint satisfies $hr+s=3r^2/32+O(r)$ uniformly in the history by (2). A fixed positive separation from $3/32$ therefore decides the test on either side. At the boundary start with $[0;5,200000,2]$. Recompute $j$ at each step. Choose $c=j-1$ for inclusion or $c=j+1$ for exclusion, append 2 and update $(s,r,V)$ to $(p,q,T)$. These choices give $\{2,3\}$ and $\{3\}$ respectively. In both cases $p=3r^2/32+O(r)$. The intervening ratios $q/p^2$ tend to zero.

**A preceding digit of at least 3.** Temporarily allow $q=bp+r$, $b\ge3$ and $p\ge10^6$. With the same two record tests, the general block sum gives

$$
 g_3=q^2-(2W-p^2)-5p+3q-2b-2 .
$$
Since $2W\le3p^2$ and $b\le q/p$,

$$
 12g_3-7qn\ge (q-3p)(5q+8p)+50q-60p-24b-24>0 .
$$
Thus $z_3>7q/12$. All digits at least 3 fail (3), so any nonempty admissible set is $\{2\}$.

**Algebraic slopes.** For any fixed algebraic irrational $\alpha=[0;5,\ldots]$, Roth’s theorem [3] gives, for all sufficiently late convergents $v/p$ with next denominator $q$,

$$
 p^{-5/2}\le|\alpha-v/p|<1/(pq).
$$
Hence $q/p^2\to0$ and likewise $p/r^2\to0$. For $b=2$ apply Theorem 2. For $b\ge3$ apply eventual nonemptiness [1, Theorem 2] and the preceding inequality for $g_3$. Eventually a preceding digit $b\ge2$ guarantees that 2 is admissible, and $b\ge3$ forces the singleton $\{2\}$.

**Optimal suffix length.** Suppose $p\ge10^6$ and each of the last three digits leading to $q$ is 2 or 3. For $b=3$, the upper endpoint for $b$ in [1, Theorem 1] is at least $p/6-7>3$, so the set is $\{2\}$. For $b=2$ we have $c=2$ or 3 and $r>p/4\ge250000$. The estimates in §2.1 and the small-$p$ case of §2.2 hold already for $r\ge250000$ and $p<4r\le r^2/32$. Thus 2 works. The digit leading to $r$ is at least 2, so $\ell=4$ and 3 fails.

For every $k\ge200000$, §2.1 and Theorem 1 give

$$
 [0;5,k,1,3,2]\ \longmapsto\ \{2,3\},\qquad
 [0;5,k,2,3,2]\ \longmapsto\ \{2\}.
$$
The common suffix $3,2$ fails to force a singleton even at arbitrarily large sizes. Three is therefore the shortest uniform sufficient length for this alphabet.

## 3.1. Five possible states on adjacent blocks

**Theorem 3.** For $r\ge10^6$, let $E_c$ indicate whether the actual digit 2 gives a qualifying window in $[p,q-1]$. Only the five pairs $(E_c,I_c)$ in the table can occur. If the digit leading to $r$ is 2, all five occur for each fixed history, in the indicated ranges. Here $H$ is the largest $c$ allowing *some* digit at $p$ [1, Theorem 1]. The last column uses $[0;5,200000,2]$, with $(s,r,V)=(1000001,2000007,4500021700056)$.


| **State** | **Range of $c$** | **Hit at $p$** | **Choices at $q$** | **Example range** |
|---|---|---|---|---|
| A | $c=1$ | No | $\{2\}$ | 1 |
| B | $c=2,3$ | Yes | $\{2\}$ | 2--3 |
| C | $4\le c\le h$ | Yes | $\{2,3\}$ | 4--187,499 |
| D | $h<c\le H$ | Yes | $\{3\}$ | 187,500--333,331 |
| E | $c>H$ | No | $\{3\}$ | 333,332 and above |

**Proof.** By [1, Theorem 1], $H=J-1$ or $J$, where $J=\lfloor r/6+17/6-4u-s/r\rfloor$. Use $H=J$ precisely when 2 succeeds at $p=Jr+s$. The two thresholds give $H\ge r/6-7$ and $h\le3r/32+2$, so $4<h<H$. For $c\ge3$, apply the $b\ge3$ argument of §3 one block earlier. Only 2 can work at $p$, so $E_c=1$ exactly when $c\le H$. In particular $I_c=\{2,3\}$ implies $3\le\ell\le c\le h$ and hence $E_c=1$. This excludes the sixth pair.

Now assume $r=2s+t$, $5\le t<s$, so $\ell=4$. At $c=2$ the test one block earlier gives $z_2>rs/(3r+s-2)>r/12$. The valley test passes by §2.1, and $y=48$ works in (4) since $M<3/2$ and $p<3r$. At $c=1$ the corresponding numerator in [1, Eq. (4)] satisfies

$$
 ps-2V+r^2-r-2\le-(r-2s)(2r+s)+6r-7s-8<0 .
$$
Here $2V\ge(s-1)(s+2)+3r^2-2rs-2s^2-7r+6s+8$ by the block sum, and $r-2s\ge5$. Thus (4) fails. This proves all ranges.

**Arbitrary sequences.** For A through E take $c=1,2,4,h+1,H+1$, respectively. Append $c,2$ and replace the history by $(p,q,T)$. It again ends in 2, so induction realizes every infinite five-symbol sequence using two digits per symbol. The second component records the available choices. The actual next digit belongs to the next pair and its success cannot be specified separately.

**The fixed GST slope.** Here $\alpha=(\lambda-36)/2$, where $\lambda\in(36,37)$ is the unique positive root of $f(X)=X^6-30X^5-232X^4-2X^3-61X^2-24X-4$. The monic polynomial has no rational root in this interval. Section 8 certifies the following counts by left denominator $q$.

| **Limit** | **Blocks** | **Empty** | **One** | **Several** | **Total choices** | **Actual hits** |
|---|---|---|---|---|---|---|
| $10^{1000}$ | 1,976 | 5 | 1,019 | 952 | 23,758 | 270 |
| $10^{2000}$ | 3,900 | 5 | 2,009 | 1,886 | 102,209 | 558 |

The five empty blocks start at $1,5,16,21,79$. Block 2,445 has the most choices, all 46,238 integers from 92,473 to 138,710. Its actual digit is 1.

## 4. The exact threshold at rank 61

**Theorem 4.** $K(61)=2203$, an increase of 36 arms from $K(60)=2167$ [1, Theorem 4].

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

For a fixed $s$, expand $B,N$ in the basis $\binom mj$ [5, §2]. Write $a=2j-s$, $b=s-j$, $k=b-2$. The coefficient of $B$ is $s(s-1)(s-2)2^a\binom jb$ on $\lceil s/2\rceil\le j\le s$. For $s\ge9$ the coefficient of $N$ on this support is

$$
2^a j(s-2)\left[(a+5k)\binom{j-4}{k}+8k\binom{j-4}{k-1}+(4k-3)\binom{j-4}{k-2}\right].
$$

Out-of-range terms vanish. For smaller $s$ the nonzero coefficients of $N$ are given as pairs of index and value.

| $s$ | Pairs $(j,N_j)$ | $s$ | Pairs $(j,N_j)$ |
|---|---|---|---|
| 4 | $(2,-12),(3,-48)$ | 7 | $(4,320),(5,600)$ |
| 5 | $(3,54)$ | 8 | $(4,120),(5,1800),(6,2304)$ |
| 6 | $(3,12),(4,128)$ |  |  |

**Boundary witnesses.** The all-span binomial moments [5, §7] give the following exact rankings. The strict prefix counts the longest spans already in their required places. The archive includes the reduced rational differences $|E_{60}|-|E_{D-2}|$.

| Arms | Spans tested | $D-60$ | Candidate rank | Span-two rank | Strict prefix |
|---|---|---|---|---|---|
| 2,195 | 2,191 | 2,131 | 62 | 61 | 60 |
| 2,197 | 2,193 | 2,133 | 62 | 61 | 60 |
| 2,199 | 2,195 | 2,135 | 62 | 61 | 60 |
| 2,201 | 2,197 | 2,137 | 62 | 61 | 60 |
| **2,203** | **2,199** | **2,139** | **61** | **62** | **61** |
| 2,205 | 2,201 | 2,141 | 61 | 62 | 61 |

Failure at 2,201 gives the lower bound. The scan proves success at 2,203. The certificate starts at 2,205, overlapping the last row.

## 5. A certificate from 2,205 arms onward

In Sections 5 and 6, $q$ denotes a span offset. Fix $q=60$ and $m\ge1102$. We must prove $E_0>E_1>\cdots>E_q>0$ and $E_q>|E_{2m-s}|$ for every $4\le s<2m-q$. Write $(x)_i$ for the falling factorial, with $(x)_0=1$.

**A fixed offset.** For $0\le p\le q$, set $s=2m-p$ in §4 and substitute $j=m-i$. Only $0\le i\le\lfloor p/2\rfloor$ can contribute. Now $a=p-2i$ and complementing the three binomials gives lower indices $a-2,a-1,a$. The binomial $\binom mj$ becomes $\binom mi$. Each term of $N$ is polynomial in $m$ of degree at most $i+3+a\le p+3$. Since $(2m)_{p+3}=p!B$ at this offset, the formula of [6, §2] gives

$$
L_p=(2m+p)^4(2m)_{p+3},\qquad P_p=4mL_p E_p,\qquad \deg P_p\le p+8.
$$

Thus $P_q$ is recovered exactly from 69 consecutive integer arguments beginning at 1102. All denominators are positive on the ray.

**Adjacent comparisons.** For $0\le p<60$, a common denominator for $E_p-E_{p+1}$ is

$$
4m(2m)_{p+4}(2m+p)^4(2m+p+1)^4.
$$

Both cleared polynomials have degree at most $p+13$. Interpolate the numerator, cancel common linear factors and write $m=1102+y$. In every one of the 60 pairs, numerator and denominator have positive constant terms and all remaining coefficients are nonnegative. This proves strict signed order down to $E_q$.

**Comparing both signs.** Put $L=L_q$, $P=P_q$ and $X=(2m-s)_q$. For $4\le s\le2m-q$, multiplication by $4mLw^4BX>0$ turns $E_q\pm E_{2m-s}$ into

$$
V_\pm=X\left[Pw^4 B\ \pm\ L(UB-4mw^4N)\right]=\sum_j c_j^\pm(s)\binom mj.
$$

The multipliers of $B$ and $N$ have total degree at most $\nu=2q+12=132$ in $m,s$. When computing a row, multiplying by $Am+C$ replaces the coefficient $c_j$ by

$$
(Aj+C)c_j+Ajc_{j-1}.
$$

This follows from $m\binom mj=j\binom mj+(j+1)\binom m{j+1}$. The initial rows in §4 and this recurrence specify every integer used below. The extra factor $X$ never vanishes on the comparison domain.

**Why the finite checks suffice.** Each multiplication raises the largest possible row index by at most one. Thus a row at fixed $s$ ends by $j=s+\nu$. For unbounded $s$ we instead control the coefficients as functions of two indices. The next section gives the degree bound that makes this second check finite.

## 6. Checking the signs on the infinite domain

**Large spans.** Put $a=2j-s$, $b=s-j$, so $j=a+b$. The row support satisfies $a\ge0$, $b\ge-\nu$. If $s=a+2b\ge2398$, then $b\ge600$ or $a\ge1200$. On the two resulting quadrants normalize as in [5, §3] by setting

$$
H^\pm(a,b)=c_j^\pm(s)\frac{2^{2\nu}(b+\nu)!\,a!\,(j-1)_{\nu+3}}{2^a j!}.
$$

The factor is positive there. A shift by $\ell$ in §5 contributes $(j)_\ell$ times a polynomial of degree at most $\nu-\ell$. After normalization the shifted binomial contributes, up to a power of two,

$$
(b+\nu)_{\nu-\ell}(a)_{2\ell}(j-1)_{\nu+3}.
$$

For $B$ the remaining factor has degree three. For $N$, division by the shifted binomial leaves a numerator of degree at most six over $(j-\ell-1)_3$, which cancels against $(j-1)_{\nu+3}$. The falling factorials vanish outside the original support. In either case the total degree is at most $3\nu+6=402$.

At each base take mixed forward differences of orders $(i,k)$ with $i+k\le402$. These $\binom{404}{2}=81{,}406$ entries per sign are all coefficients of the Newton expansion in the products $\binom{a-a_0}i\binom{b-b_0}k$. The products are nonnegative at integer points in the quadrant.

| Base $(a_0,b_0)$ | Sign | Positive | Zero | Negative |
|---|---|---|---|---|
| $(0,600)$ | $+$ | 58,308 | 23,098 | 0 |
| $(0,600)$ | $-$ | 57,967 | 23,439 | 0 |
| $(1200,-132)$ | $+$ | 77,970 | 3,436 | 0 |
| $(1200,-132)$ | $-$ | 77,909 | 3,497 | 0 |

At the first base the first positive horizontal orders are 60 for plus and 61 for minus. For even $s$ take $a=60,62$ respectively, and for odd $s$ take $a=61$ for both. Plus is needed for $2m-s\ge60$ and minus for $2m-s\ge61$. By parity $a\le2m-s$, so $j=(s+a)/2\le m$ and $b=(s-a)/2\ge600$. The positive horizontal term makes the selected coefficient strictly positive.

**Remaining spans.** For $4\le s\le2397$ put $m_0=\max(1102,\lceil(s+60)/2\rceil)$. Of 4,788 signed rows, 3,753 have nonnegative coefficients. For the other 1,035, Vandermonde translation gives nonnegative coefficients $\sum_j c_j^\pm(s)\binom{m_0}{j-i}$ in the basis $\binom{m-m_0}i$. Only 127 minus rows vanish at the base, all at $s=2m_0-60$ with positive first difference. All other base values are positive.

At equality of spans, plus proves $2E_q>0$. Below the endpoint both signs are strict. Combining Sections 4–6 proves Theorem 4.

## 7. Shortest chains for every 157-arm pool

Number the leaves modulo 157. The allowed arcs comprise the directed rim, both hub spokes at each leaf and a fixed pool $S$ of optional directed arcs between distinct leaves, excluding rim arcs. A state is a spanning inclusion-minimal strongly connected subgraph. A move changes the state, deletes at most two arcs and may add allowed arcs simultaneously. The initial state consists of the rim and the two spokes at a prescribed leaf $b$. The target consists of all spokes. We count sequences of states.

**Theorem 5.** For every starting leaf and every one of the $2^{24335}$ pools the distance is 79 moves. Put $C_0=156!/2^{78}$. If $w(u,v)$ counts shortest chains using $u\to v$ at start zero, the number of shortest chains is

$$
N_b(S)=3C_0+\sum_{(u,v)\in S}w\big((u-b)\bmod157,(v-b)\bmod157\big).
$$

**Proof.** Each of the 157 rim arcs must be deleted, requiring at least 79 moves. The empty-pool construction attains this bound, with exactly $3C_0$ chains [4, Theorem 1]. A shortest chain has 158 deletion slots. Each optional arc introduced must be removed by the end, so at most one can occur, once introduced and once removed. Inclusion-minimality depends only on the arcs present. The chains using a given optional arc therefore remain exactly the same in every pool containing it. Add the disjoint classes and rotate the labels to start zero [4, Theorem 2].

**Timing counts.** There are $157\cdot155=24{,}335$ optional arcs. For each, the introduction and removal times satisfy $1\le i<j\le79$, giving $\binom{79}{2}=3081$ bins. The timing formulas [5, §5 and the references there] assign one profile to each family and span. For an incident arc use span $(v-u)\bmod157$, otherwise $|v-u|$. The weight is the sum of its profile. Positive and zero counts include labelled arc multiplicities at start zero. First separate arcs incident with zero. Among the rest, forward arcs have $u<v$. A backward arc makes one contact for each true condition $u=156$ and $v=1$. Zero contacts give the interior family.

| Family | Arcs | Profiles | Positive bins | Zero bins |
|---|---|---|---|---|
| Start-incident | 310 | 155 | 12,168 | 942,942 |
| Forward | 11,935 | 154 | 36,759,800 | 11,935 |
| Interior backward | 11,781 | 153 | 35,378,343 | 918,918 |
| One boundary contact | 308 | 154 | 334,334 | 614,614 |
| Both boundary contacts | 1 | 1 | 78 | 3,003 |
| **Total** | **24,335** | **617** | **72,484,723** | **2,491,412** |

The empty pool gives $3C_0$. For the singleton $b\to b+2$ the count is $3C_0+C_0/12090$. Allowing all optional arcs gives the reduced ratio

$$
\frac{N_b(S_{\rm full})}{C_0}=\frac{117181172840183135995207938157380290076918987890004822566049232317819197}{7307653286669065475601499697473160184605961492233292380606461884000}.
$$

## 8. Reproducing the calculations

Run `python -B verify.py` in the extracted directory with 64-bit Python 3.10 or later and Node.js 18 or later. The programs run sequentially. On Windows the job limit is 27,500,000,000 bytes. The reported runs used Linux.

**Certifying the GST prefix.** With $D_0=10^{4064}$, integer Newton iteration locates two successive integers $z,z+1$ giving strictly opposite signs for $D_0^6 f(36+2z/D_0)$. Both rational bounds on $\alpha$ share the same continued fraction through the first denominator above $10^{2000}$. A fixed prefix defines an interval, so these signs and common digits certify the prefix. Select blocks by $q$, test each through its full endpoint and count the fixed first block as a failure. The first 1,976 rows agree with [1] on index, denominator, actual digit, endpoints and hit.

**Observed suffixes.** Of 3,882 blocks with $r\ge10^6$, all 2,200 with $b\ge2$ admit 2. For $b=2$, the sets $\{2\}$ and $\{2,3\}$ occur 442 and 198 times. For the suffix $3,2$ the counts are 35 and 16. For the 101 cases where the digits leading to $r$ and $q$ are both 2, the counts A through E are $51,15,35,0,0$.

| **Preceding digit** | $b=1$ | $b=2$ | $b\ge3$ |
|---|---|---|---|
| Blocks | 1,682 | 640 | 1,560 |
| Actual hits | 206 | 118 | 233 |

**Direct checks.** The rectangle algorithm [10] confirms all 3,900 actual decisions and 1,280 extra tests of 2 and 3. For 3,898 histories we also use an alternate sum, testing every digit from 2 through the first failure of (3). Maximizing $B$ on the second piece recovers all 102,209 choices in 298,198 trials. Tracking both records on 696 small blocks agrees with rectangle membership for all 16,155,384 windows.

For 12,440 prefixes we made 174,160 interval checks, 74,640 rectangle checks and 27,990 adjacent-block comparisons. Six examples add 660,010 consecutive tests. All 3,125 five-symbol words of length five and 256 binary words of length eight at the critical limit passed.

**Rank certificate.** Direct sums and binomial moments agree on 13,176 spans. The replay regenerates 60 adjacent comparisons, 325,624 mixed differences and 4,788 signed rows. For translation, add a power of two $c>\max_j |c_j|$ to each coefficient. Convolve with the reversed binomial row using a radix above $2c\,2^{m_0}$ to prevent carries. Subtract the known offsets.

**Timing profiles.** Enumeration checks 45 five-arm bins. The 157-arm interior calculation covers 153 spans and 11,781 arcs. All 1,900,977 decoded integers agree with the timing formulas. Both 155-arm tables agree byte for byte with [1]. The Node.js direct stream and Python decoded stream each contain 74,976,135 data rows and 19,046,219,286 bytes including the header. Their common SHA-256 digest is
`72816f81c958e67147d78fbb71c9f8c77c3f51e4a0ca1b58605ae91bd6779ca2`

## Relation to earlier work and open questions

The record bounds [9], the window classification [10] and the digit interval [2] lead to the existence threshold $1/6$ in [1]. The new threshold $3/32$ tracks the loss of one particular choice in the next block. The gap between these thresholds produces state D. Theorems 1–3 use neither the census nor the rank certificate. Sections 4–7 specialize [4–6].

In [1] a binary symbol could indicate whether any continuation was possible. Here, in state D, the preceding digit succeeds and the next choice is forced to be 3. In state E the same choice is forced after a failure. These two states separate the effect of changing the first block from the effect on the second.

**Open questions.** For the fixed GST slope, do the five observed empty blocks exhaust the exceptions? Do the actual digits succeed infinitely often? The free construction varies the slope, and the argument from Roth’s theorem gives no effective last exception.
## References

[1] Okino, K. (2026). Generative Structural Theory v2.110 — Two Successive Partial Quotients for Simultaneous Record Runs, Eventual Admissibility at Algebraic Slopes, Binary Coding, and Shortest-Chain Counts for Every 155-Arm Pool. Zenodo. DOI 10.5281/zenodo.24802417

[2] Okino, K. (2026). Generative Structural Theory v2.109 — Admissible Next Partial Quotients for Simultaneous Upper and Lower Record Runs, a Sharp Asymptotic Bound on Their Number, and Shortest-Chain Counts for Every 153-Arm Pool. Zenodo. DOI 10.5281/zenodo.24802373

[3] Roth, K. F. (1955). Rational approximations to algebraic numbers. Mathematika, 2(1), 1–20. [https://doi.org/10.1112/S0025579300000644](https://doi.org/10.1112/S0025579300000644)

[4] Okino, K. (2026). Generative Structural Theory v2.37. Counting Shortest Chains on Odd Unit-Arm Stars, with Exact Weights for Seven and Nine Arms. Zenodo. DOI 10.5281/zenodo.24575476

[5] Okino, K. (2026). Generative Structural Theory v2.88. The Exact 1,367-Arm Threshold for the Thirty-Eighth-Largest Interior Backward-Chord Error and Shortest-Chain Counts for Every 111-Arm Pool. Zenodo. DOI 10.5281/zenodo.24707377

[6] Okino, K. (2026). Generative Structural Theory v2.90. Computing the Least Stabilization Threshold at Any Fixed Rank and Counting Shortest Chains for Every 115-Arm Pool. Zenodo. DOI 10.5281/zenodo.24707408

[7] Okino, K. (2026). Generative Structural Theory v2.104 — Extrema, Growth and Cumulative Counts of Full Collection Processes for Increment Patterns of the Least Stabilization Threshold, and Shortest-Chain Counts for Every 143-Arm Pool. Zenodo. DOI 10.5281/zenodo.24763604

[8] Okino, K. (2026). Generative Structural Theory v2.95. Finite Patterns and Frequencies of 36- and 38-Arm Increments in the Least Stabilization Threshold and Shortest-Chain Counts for Every 125-Arm Pool. Zenodo. DOI 10.5281/zenodo.24715546

[9] Okino, K. (2026). Generative Structural Theory v2.107 — A Sharp Two-Interval Bound for Upper and Lower Records of Quadratically Normalized Cumulative Counts of Full Collection Processes, and Shortest-Chain Counts for Every 149-Arm Pool. Zenodo. DOI 10.5281/zenodo.24784830

[10] Okino, K. (2026). Generative Structural Theory v2.108 — Classification and Rarity of Observation Windows Attaining Both Two-Interval Record Bounds for Quadratically Normalized Cumulative Counts of Full Collection Processes, and Shortest-Chain Counts for Every 151-Arm Pool. Zenodo. DOI 10.5281/zenodo.24802331

© 2026 Koji Okino · [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/).

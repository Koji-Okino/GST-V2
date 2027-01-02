# Generative Structural Theory v2.115 — Counting Exceptional Denominators, Moments of Indistinguishable History Counts, Optimal Fixed and Adaptive Observations, and Shortest-Chain Counts for Every 165-Arm Pool

Koji Okino · SD Lab LLC · ORCID 0009-0003-9273-9813 · 2026-12-06  
DOI 10.5281/zenodo.24850341

**Abstract.** For integer denominators in a set of natural density one, indexed increment tails determine continued-fraction histories beginning with 5. How often does recovery fail, and what can early observations resolve? For four notions of agreement, the number of exceptional denominators through $X$ lies between constant multiples of $\sqrt X$ and $\sqrt X(1+\log X)^4$. If $Z$ is the largest class size at a denominator minus one, then $\sum Z^t$ has order $X^{(t+1)/2}$ for every fixed $t>0$. The family $r=2u(u+1)$ supplies asymptotically all of each such sum.

Exactly 45,803 of 9,000,001 tested denominators admit an indexed tail collision. For one tail, 70 histories form 42 classes. Identifying the class takes 24 fixed increment queries or seven adaptive queries in the worst case, both optimal. We also certify $K(65)=2349$ and count shortest chains for every fixed pool on 165 arms.

## 1. What can the observations distinguish?

On a star with $2m+1$ unit arms, order the interior backward-chord spans $1,\ldots,D$, $D=2m-3$, by decreasing absolute error (§6). Write $K(j)$ for the least odd arm count from which the $j$ longest spans permanently occupy the top $j$ places in strict order, longest first. The eventual increments of $K$ take the two values 36 and 38 [1, §1].

Read overlapping length-$h$ patterns from a starting rank. Record the number of increments read at each first appearance of a new pattern. Let $S(h)$ count distinct arrival vectors of positive limiting frequency over starts, ignoring pattern names. Set

$$
 A(0)=0,\qquad A(H)=\sum_{h=1}^H S(h),\qquad R(H)=A(H)/H^2.
$$

A window qualifies if its strict upper records of $R$ form exactly two runs and so do its strict lower records. Each record beats all preceding values since the start. Exclude the first position and ties. Runs are maximal consecutive sets of positions.

**Two questions.** We count denominators that allow indistinguishable histories (§§2–3). Then we fix one known tail and find the fewest additional observations that identify a class (§§4–5).

## 1.1. The admissible interval

For general continued fractions $[0;5,\ldots]$ we use the block law of [1, §1.1] as a definition, without assuming a graph realization. Preserve specified terminal ones. Fix consecutive denominators $s<r$, $r\ge10^6$, and $V=A(r-1)$. Appending $c,1,v$ gives

$$
 p=cr+s,\qquad q=p+r,\qquad Q=vq+p,\qquad W=A(p-1),\quad T=A(q-1).
$$

Let $I_c$ contain the positive integers $v$ for which $[q,Q-1]$ contains a qualifying window. Write $w_c=|I_c|$. Both the block and its counts depend on the trial digit $v$. The fixed history consists of the prefix together with $(s,r,V)$.

**Block law.** The first four counts are $5,6,7,5$. In a subsequent block $S(Q-1)=Q$. For $q\le h\le Q-2$, use $S(h)=Q+q-2$ if $v=1$. For $v\ge2$ use

$$
 S(h)=\begin{cases}
 Q+h-2 & q\le h\le q+p-2,\\
 Q+h-1-(q-1)\mathbf1_{q\mid h+1-p} & q+p-1\le h\le Q-q-1,\\
 2Q-q-2 & Q-q\le h\le Q-2.
 \end{cases}
$$

Consequently $T=W+q^2-p^2-p-2r+2$ and

$$
 W-V=\begin{cases}
 p^2-r^2-r-2s+2 & c=1,\\
 (3p^2-2pr-2r^2-7p+6r+2c+4)/2 & c\ge2.
 \end{cases}
$$

**Strict boundaries.** The interval theorem [3] and its specialization [2, §§2–3] give the following tests. Put $n=q+p-2$, $S_0=p+n-2$, $A_0=T+(p-1)(2p+q+n-4)/2$, $g_0=nS_0-2A_0$. Define $F_y=N_y/D_y$, $U=N_U/D_U$ by

$$
\begin{aligned}
 N_y&=(2A_0-n^2)y^2-(2g_0+3n)ny+2(q-1)n^2,\\
 D_y&=2qy(nr-(p-1)y),\\
 N_U&=4n(A_0-S_0)-(n-1)^2(2S_0+3-q),\qquad D_U=2q(nr+1).
\end{aligned}
$$

For $v\ge3$ the tests are $v<U$ and $v>F_y$ for some integer $2\le y\le r+1$. The denominators are positive. The digit 1 fails. For 2 retain $2<U$ and test $n^2(S_2+2)y-A_2y(2n+y)>(q-1)n^2$ for some such $y$, where $S_2=S_0+2q$ and $A_2=A_0+2q(p-1)$. For $c\ge2$ this digit fails and the nonempty interval has endpoints $\lfloor\min_y F_y\rfloor+1$ and $\lceil U\rceil-1$.

## 1.2. Four ways to compare histories

For each $c\ge1$ restart at the same prefix. Write $\Delta_c=w_{c+1}-w_c$. Keep the original indices throughout. We use $D$ for the full increment observation in §§1–5 and $\Delta$ for its eventual version. No cyclic shifts are allowed.

| **Observation** | **Values compared** | **Required agreement** |
|---|---|---|
| $I$ | Both endpoints of $I_c$ | All $c\ge1$ |
| $w$ | Count $w_c$ | All $c\ge1$ |
| $D$ | Increment $\Delta_c$ | All $c\ge1$ |
| $\Delta$ | Increment $\Delta_c$ | All sufficiently large $c$ |

Let $L_T(r)$ be the maximum size of a class for observation $T$ at $r$. Every integer $r\ge10^6$ occurs [1, §2]. We count each denominator once and set

$$
 Z_T(r)=L_T(r)-1,\qquad E_T(X)=\#\{10^6\le r\le X: Z_T(r)>0\}.
$$

Taking counts, taking differences and dropping initial terms give $L_I\le L_w\le L_D\le L_\Delta$. Within a full increment class two count sequences can differ by a constant.

**The phase test from [1, §§1–2].** Let $Y$ be the unique integer with $Y^2+Y\le2r\le Y^2+3Y$. Temporarily let $m$ denote a modulus and $H$ an integer. Define

$$
\begin{gathered}
 M=Y(Y+2)-2r,\quad |M|\le Y,\quad m=4(Y+1),\\
 H=Y(2r-Y),\quad G=\gcd(mr,H),\quad B=H/G,\quad a=mr/G-2B.
\end{gathered}
$$

The least eventual period $B$ and the number $a$ of zeros per period determine $r$, with $0<a<B$ and $\gcd(a,B)=1$. Thus no class crosses denominators. At fixed $r$ two indexed tails agree precisely when their phases $j=P(s)\bmod B$ agree. Here

$$
\begin{aligned}
 P(s)&=\lfloor\theta+ms/G\rfloor,\qquad \theta=B\beta_0,\qquad D_0=rY(2r-Y)^2,\\
 D_0\beta_0&=-2\big(6r^3Y-2r^3-4r^2Y^2+20r^2Y+8r^2\\
 &\hspace{48pt}{}+rY^3-9rY^2-8rY+2Y^2\big).
\end{aligned}
$$

For a given $j$ solve $j+kB\le\theta+ms/G<j+kB+1$ with $1\le s<r$. At most three $k$ occur since $mr/G=2B+a\le3B-1$. Retain the pairs that reach $(1,5)$ by reverse Euclidean division. Each gives exactly one history.

**Obtaining the phase.** If $S_0'$ is the sum of the actual indices of the zero increments in any complete period in the tail, [1, Theorem 1] gives

$$
 j\equiv -a^{-1}\big(a(a+1)/2\big)-S_0'\pmod B.
$$

Divide the product by two before reducing. This formula assumes that the period and its alignment have already been established.

## 2. Counting candidate denominators by divisors

Write $\|x\|_m$ for the distance to $m\mathbb Z$. Let $U(X)$ count denominators in $[10^6,X]$ failing the sufficient test of [1, Theorem 2],

$$
 G\le m,\qquad \|H\|_m\ge G,\qquad \|2H\|_m\ge G.
$$

**Theorem 1.** For each $Y$ it suffices to try at most four values of $M$ for each divisor of $4Y^2(Y+1)$. In particular $E_\Delta(X)\le U(X)\ll\sqrt X(1+\log X)^4$.

**Proof.** Since $H=2(Y+1)(r-Y)+M$, we have $\|2H\|_m=2|M|$. According to the parity of $r-Y$, the distance $\|H\|_m$ is $|M|$ or $2(Y+1)-|M|$. Either is at least $|M|$. Failure therefore implies $|M|<G$, also when $G>m$. The identities

$$
 2Y(mr)-mH=mY^2,\qquad mr-2H=4Y(Y+1)-2M
$$

give $G\mid4Y^2(Y+1)$ and $M\equiv2Y(Y+1)\pmod{G/\gcd(G,2)}$. This progression has at most four terms in $(-G,G)$. Impose $|M|\le Y$, $M\equiv Y\bmod 2$ and the range of $r$. Recompute the gcd and the sufficient test to remove spurious candidates.

**A short divisor sum.** Let $\tau$ count divisors and $d_j$ count ordered factorizations into $j$ positive factors. We claim

$$
 \tau(n^2)\le4\sum_{\substack{d\mid n\\d\le\sqrt n}}d_3(d).
$$

The function $F(n)=\sum_{d\mid n}\sqrt{d_3(d)d_3(n/d)}$ is multiplicative. For $b_i=\binom{i+2}2$, we have $F(p^e)=\sum_{i=0}^e\sqrt{b_i b_{e-i}}$. At $e=0,\ldots,4$ the values are

$$
 1,\quad 2\sqrt3,\quad 2\sqrt6+3,\quad 2\sqrt{10}+2\sqrt{18},\quad 2\sqrt{15}+2\sqrt{30}+6.
$$

Their squares are at least $(2e+1)\binom{e+3}3$. For $e\ge5$ sum the lower bounds $(i+1)(e-i+1)/2$ to obtain $F(p^e)\ge\binom{e+3}3/2$, and use $\binom{e+3}3\ge4(2e+1)$. Multiplication gives $F(n)^2\ge\tau(n^2)d_4(n)$. Symmetry and Cauchy–Schwarz bound it above by $4d_4(n)\sum_{d\mid n,\,d\le\sqrt n}d_3(d)$, proving the claim.

**Example.** For $Y=1413$ and the divisor $G=4239$ the progression contributes $-1413$ and $2826$ in $(-G,G)$. Only $-1413$ meets $|M|\le Y$. It gives $r=1{,}000{,}404$, $m=5656$ and $H=2{,}825{,}145{,}135$. The gcd is indeed 4239. Since $2|M|=2826<G$, this denominator requires a collision test. Section 3 exhibits a witness.

## 2.1. The upper bound and the moment law

Put $N=\lfloor\sqrt{2X}\rfloor$. Since $\tau(ab)\le\tau(a)\tau(b)$ and $\tau(4)=3$, the number of trials is at most

$$
 12\sum_{Y\le N}\tau(Y^2)\tau(Y+1).
$$

Apply the short divisor sum and pair the divisors of $Y+1$ about its square root. Conditions $d\mid Y$ and $e\mid Y+1$ require $\gcd(d,e)=1$, in which case the Chinese remainder theorem leaves at most $N/(de)+1$ choices. Hence

$$
 U(X)\le96\sum_{d\le\sqrt N}\sum_{e\le\sqrt{N+1}}d_3(d)\left(\frac{N}{de}+1\right).
$$

Expanding the three factors gives $\sum_{d\le R}d_3(d)/d\le(1+\log R)^3$ and $\sum_{d\le R}d_3(d)\le R(1+\log R)^2$. The two terms contribute $O(N(1+\log N)^4)$ and $O(N(1+\log N)^2)$ respectively. This proves Theorem 1.

**Theorem 2.** For $T\in\{I,w,D,\Delta\}$ and every fixed real $t>0$,

$$
 \boxed{\sqrt X\ll E_T(X)\ll\sqrt X(1+\log X)^4,\qquad
 \sum_{10^6\le r\le X} Z_T(r)^t=\Theta_t(X^{(t+1)/2}).}
$$

In particular $\log E_T(X)/\log X\to1/2$. Call $r$ central if $M=0$, equivalently $r=2u(u+1)$ for an integer $u>0$. The fraction of the moment sum contributed by noncentral denominators is $O_t(X^{-t/4}(1+\log X)^4)$. For some absolute $\eta>0$, the number of denominators through $X$ with $Z_T(r)\ge\eta\sqrt X$ is $\Theta(\sqrt X)$.

**Upper bounds.** The phase inverse bounds $L_\Delta(r)$ by $3\lceil G/m\rceil=3\lceil r/(2B+a)\rceil$. By [1, §5], $B\ge Y/4$ everywhere and $6B^2>Y^3$ off the centre. Since $Y\sim\sqrt{2r}$, the class sizes are $O(\sqrt r)$ and $O(r^{1/4})$ respectively. There are $O(\sqrt X)$ central denominators. By Theorem 1 the two contributions are bounded by

$$
 O_t(X^{(t+1)/2})\quad\text{and}\quad O_t(X^{1/2+t/4}(1+\log X)^4).
$$

Only central denominators can meet the displayed threshold for large $X$. To prove the matching lower bounds we need many large classes at distinct denominators.

| **Power** | **All denominators** | **Noncentral upper bound, $f=(1+\log X)^4$** |
|---|---|---|
| $t=1$ | $\Theta(X)$ | $O(X^{3/4}f)$ |
| $t=2$ | $\Theta(X^{3/2})$ | $O(Xf)$ |
| $t=3$ | $\Theta(X^2)$ | $O(X^{5/4}f)$ |
| $t=4$ | $\Theta(X^{5/2})$ | $O(X^{3/2}f)$ |

## 2.2. Many denominators carry a large class

**Lower bounds.** For $r=8b^2+4b$ all genuine histories with $100\le s\le b/100$ share the full interval sequence [1, Theorem 4]. Write $N_b$ for their number. The averaging argument of [1, §5.1] gives, for all sufficiently large integers $L$ and some absolute $c_0>0$,

$$
 \sum_{L\le b<2L}N_b\ge c_0 L^2.
$$

We recall the count to keep track of how many denominators it supplies. Take $P=601$, $T_0=\lfloor L/(100P)\rfloor$ and $s=Pn$ with $n\le T_0$ and $(n,210P)=1$. There are $nf(n)$ residues of $b$ modulo $n$ for which $r$ is a unit, where $f(n)=\prod_{p\mid n}(1-2/p)$. Each such prime excludes two roots. Fix one surviving residue and an inverse $u_0$ of $r$ modulo $n$, using zero for $n=1$.

The 300 distinct inverse values of nonzero residues $8i^2+4i$ modulo $P$ form a set $\mathcal R$. The maximum circular gap over all 600 nonzero multiples of $\mathcal R$ is 16, by sorting each multiple and including the wrap-around gap. For $u=u_0+nh$ to invert $r$ modulo $s$, the available $h$ modulo $P$ range over $n^{-1}(\mathcal R-u_0)$. Since $16<P/30$, one can choose $s/6<u<s/5$. The determinant criterion [1, §5] then supplies a genuine prefix. The Chinese remainder theorem gives at least $nf(n)$ residues modulo $Pn$, each occurring at least $L/(2Pn)$ times.

Summing $f(n)\ge1-\sum_{p\mid n}2/p$ on the stated domain gives

$$
 \sum_{\substack{n\le T_0\\(n,210P)=1}}f(n)
 \ge\left(\frac{48}{210}\frac{600}{601}-2\sum_{k\ge11}k^{-2}\right)T_0-O(1)
 \ge\frac{593}{21035}T_0-O(1).
$$

Thus the pair count is $\gg L^2$. Since $N_b\le L/50$, at least $25c_0L$ indices have $N_b\ge c_0L/2$. Otherwise the sum falls short. Choose $L=\lfloor\sqrt X/6\rfloor$. These distinct central denominators satisfy $r\le X$ and $Z_I(r)\ge c_0L/2-1$. The inclusions in §1.2 give every lower bound, completing Theorem 2.

**Uniform sampling of denominators.** For a uniform draw from the integers in $[10^6,X]$, $Z_T\to0$ in probability while its mean is $\Theta(1)$ and its second moment is $\Theta(\sqrt X)$. The sampling unit is a denominator, and the statistic uses its largest class. The logarithmic loss for $E_T$ and the distribution along the fixed GST convergents remain open.

## 3. An exact census of indexed tail collisions

**Theorem 3.** Among the 9,000,001 integers $10^6\le r\le10^7$, exactly 45,803 admit two different histories with the same indexed increment tail. Every history is recoverable at each of the other 8,954,198 denominators.

| **Through** | **Open in [1]** | **Newly unique** | **Collision** | **Total unique** |
|---|---|---|---|---|
| 1,100,000 | 1,178 | 360 | 818 | 99,183 |
| 2,000,000 | 10,693 | 3,269 | 7,424 | 992,577 |
| 5,000,000 | 34,587 | 10,216 | 24,371 | 3,975,630 |
| 10,000,000 | 64,361 | 18,558 | 45,803 | 8,954,198 |

**Proof by finite enumeration.** For $s$ and $s+d$ in $[1,r-1]$, the floor difference must equal $nB$ with $n\in\{0,1,2\}$ by §1.2. Write $W_*=\lfloor G\theta\rfloor$. Since $ms$ is integral, $P(s)=\lfloor(W_*+ms)/G\rfloor$. Thus for $e=md-nH$ we need $|e|<G$, and the exact remaining test is

$$
 0\le ((W_*+ms)\bmod G)+e<G.
$$

Test $1\le d\le r-2$ within these bounds. For even $r$ both predecessors must be odd, so discard odd $d$.

**Testing a predecessor.** Require $(s,r)=1$. For $u=s^{-1}\bmod r$ in $[1,r-1]$, the test is $r/6<\min(u,r-u)<r/5$. Indeed the last numerator is congruent to $\pm u$ by the determinant identity. Conversely the reduced fraction with this smaller numerator starts with 5. Its two finite expansions have complementary preceding denominators, so one gives $s$. The endpoints would force a reduced denominator of 5 or 6.

**Excluding all remaining pairs.** The period of the residue test is $P_*=G/\gcd(G,m)$. For $k=\gcd(P_*,r)$ discard a residue class if either predecessor fails coprimality with $k$. Test all remaining positions by inversion. Gap bounds and parity settle 17,175 cases, residue and unit tests settle 118 more, and 788,777 position pairs settle the last 1,265.

A direct scan using Euclidean division and the divisor enumeration using inverses agree. The archive includes a genuine witness pair for each collision. All 1,529 central denominators in range have collisions. The unique proportion is $99.4910778343\ldots%$. A collision here need only persist in the tail.

**Example continued.** At $r=1{,}000{,}404$, take $s=809$ and $s+d=999799$. Both pass the inverse test. Here $B=666465$, $n=2$, $e=-2830$, and the two phases both equal 602. The floor difference is $1{,}332{,}930$. This noncentral collision illustrates why a count of central denominators alone cannot give the exact census.

## 4. What the first observations recover

Fix the indexed tail $(B,a,j)=(354,1,0)$, which forces $r=1{,}003{,}944$. The inverse in §1.2 leaves exactly 70 histories [1, §3]. All observation costs below are conditional on knowing this tail. A query returns one exact value at a chosen positive index. An increment counts as one reading and need not be binary before the periodic tail. We use a single observation type throughout a run.

**Theorem 4.** The three complete observations $D,w,I$ give the same partition of the 70 histories into 42 classes. The class with $s\in\{485,493,517,575\}$ can be recognized with two increment readings. All optimal unordered index pairs are given by

$$
 \boxed{\{2,4,9\}\times\{2122,2123\}.}
$$

The shortest prefix has length 2,122. The unique shortest consecutive window is $[9,2122]$, of length 2,114.

**Proof of the finite reduction.** Use the reference interval of [1, §3]. At $c=1$ it is $[3,3]$. For $c\ge2$ begin with $[2c+\lfloor c/354\rfloor-2,3c-3]$. Add one to the lower endpoint at $2,3,4$, the range $349$–$353$, and $706,707,1061,1415,1769$. Add two to the upper endpoint at 2 and one from 3 through 9.

By [1, §1.3], with $P_0=P(s)$ and $J=\lfloor 3s/r-5/2-11/r+1/(2r^2)\rfloor$, the eventual endpoints are

$$
 2c+\left\lfloor(ac+P_0)/B\right\rfloor+1,\qquad 3c+J.
$$

Here $354\mid P_0$. From a certified index $C\ge1770$ onward, the endpoint differences from the reference are $P_0/354+3$ and $J+3$. We explain the cutoff check on the next page.

For each history store the initial endpoint offsets and every change through $C$. Subtract the lower offset from the upper to obtain count offsets. Take consecutive differences to get increment offsets, zero from $C$ onward. These are lossless encodings relative to the same reference. Grouping equal encodings gives identical member lists for all three observations.

| **Class size** | 1 | 2 | 3 | 4 | 5 | 7 | **Total** |
|---|---|---|---|---|---|---|---|
| Classes | 28 | 7 | 4 | 1 | 1 | 1 | 42 |
| Histories | 28 | 14 | 12 | 4 | 5 | 7 | 70 |

The size-five class has predecessors $502187,502211,502231,502243,502283$. The size-seven class has $1002899,1002911,1002949,1002995,1003001,1003049,1003121$. The archived lists identify the individual members of all 42 classes.

## 4.1. Certifying the cutoff and the two queries

**A certificate for every later index.** For $c\ge2$ consider $F_Y$ and $U$ of §1.1. The cross products $N_{Y\pm1}D_Y-N_YD_{Y\pm1}$ are positive beyond the computed cutoff. Indeed all forward differences of orders zero through five at the cutoff are nonnegative, with positive values at order zero. These are polynomials of degree at most five, so Newton expansion proves the signs for every later integer. The quadratic $N_yD_Y-N_YD_y$ vanishes at $Y$ and is positive at both neighbours. Its leading coefficient is positive and it is positive at all other integer arguments. This certifies the minimizing $Y$.

For either boundary write $N/D=kc+\beta+J_*/(g_*D)$, where $g_*$ is the least common denominator of $k,\beta$. Put $e=g_*/\operatorname{den}(k)$, $\rho=g_*\beta\bmod e$ and $h=e-\rho$. In units of $1/g_*$ the affine part lies on the grid of residue $\rho$ modulo $e$. The same forward-difference checks give $0<J_*<hD$ for both boundaries. Thus a positive residual never reaches the next integer, and at an integer the strict upper rounding gives that integer. The code additionally tests the lower margin. Starting at 2 and doubling until the signs hold gives cutoffs from 4,096 to 524,288.

Across 70 histories the sum of the cutoffs is 1,331,200. A second check minimizes the recovery quadratic at the nearest admissible integer to its vertex for the lower endpoint and its predecessor, with the special test at digit 2. It also checks $u_cD_U<N_U\le(u_c+1)D_U$. Specifically, for trial digit $v\ge2$ put $A_v=A_0+vq(p-1)$, $S_v=S_0+vq$. The recovery test asks whether some integer $2\le y\le r+1$ makes this polynomial negative.

$$
 (2A_v-\mathbf1_{v\ge3}n^2)y^2
 -[2(nS_v-2A_v)+(3+\mathbf1_{v=2})n]ny+2(q-1)n^2.
$$

Its leading coefficient is checked positive. For $v\ge3$ the polynomial decreases with $v$ at each test point because $D_y>0$. A separate scan of count differences against their eventual constants recognizes the four survivors in 35,889 evaluations.

**Why two queries suffice.** Relative to the target, $s=719$ differs in its increments exactly at $\{2122,2123\}$ and $s=1002899$ exactly at $\{1,2,3,4,7,9\}$. A successful set must meet both disjoint sets. Checking the twelve possible pairs against the 70 encodings leaves precisely the six in Theorem 4. In particular $\Delta_2=0$ and $\Delta_{2122}=1$ together select exactly the four histories. The closest pair across the two sets is $(9,2122)$ and it succeeds. The earliest possible right endpoint is 2,122.

| **First increment mismatch** | 1 | 2 | 347 | 704 | 1,059 | 2,122 | **None** |
|---|---|---|---|---|---|---|---|
| Histories | 38 | 9 | 1 | 9 | 6 | 3 | 4 |

## 5. Identifying any of the 42 classes

**Theorem 5.** On the 70 histories of §4 the following fixed and adaptive query counts are optimal in the worst case. The last column counts optimal fixed sets of distinct partitions.

| **Query** | **Partitions** | **Fixed** | **Adaptive** | **Optimal sets** |
|---|---|---|---|---|
| Increment | 37 | 24 | 7 | 216 |
| Count | 44 | 18 | 5 | 76 |
| Endpoint pair | 41 | 17 | 5 | 14 |

**Proof.** Each index partitions the 42 classes by equality of the response. Subtracting the common reference value preserves this partition. For increments the union of all nonzero offsets contains 2,712 indices, ending at 477,191. Elsewhere the partition is trivial. For counts or endpoint pairs it suffices to test index 1 and each change of any offset. Merge identical partitions after ignoring response labels.

**Fixed queries.** This is a test cover problem with possibly more than two responses per query. For the classical binary formulation see [5]. For each of the $\binom{42}2=861$ pairs form the set of partitions that separate it. A choice succeeds precisely when it meets every such set. Remove duplicates and strict supersets, leaving 78, 25 and 22 constraints respectively.

For a remaining partition $q$ in a constraint, branch on taking it or omitting it. Taking it costs one and removes all constraints containing it. Omitting it deletes it from every constraint. No constraints give cost zero, and an empty constraint gives infinite cost. Each branch reduces the problem. Taking the cheaper branch proves optimality by induction. On ties add the numbers of solutions, since the two branches are disjoint.

An optimal set never repeats a partition. For increments, weight each inclusion by the number of indices giving the selected partition. Summing the products gives precisely $581{,}330{,}534{,}400$ optimal sets of 24 indices. One such set is

$$
\begin{gathered}
 1,\ 348,\ 704,\ 1059,\ 1413,\ 1768,\ 2122,\ 2476,\ 2830,\ 3184,\ 3892,\ 4518,\\
 4600,\ 5176,\ 5412,\ 5859,\ 6502,\ 6724,\ 7432,\ 8848,\ 9202,\ 13331,\ 20124,\ 26548.
\end{gathered}
$$

**Consecutive observations.** This set fits inside $[1,26548]$. The histories $s=502957$ and $s=503023$ first differ at 26,548. Any successful window starts by 9 to separate $485,1002899$. If it skips 1, it must reach 62,744 to separate $501953,501991$, who differ only at those two indices. Thus $[1,26548]$ is the unique shortest window.

## 5.1. Optimal adaptive observations

An adaptive rule is a decision tree. Classical binary identification problems are discussed in [6]. Here each query may have several responses and the objective is the maximum number of readings on a path. For a remaining class set $S$, put $d(S)=0$ when $|S|\le1$. Otherwise use

$$
 \boxed{d(S)=1+\min_{\mathcal P}\ 
 \max_{\substack{A\in\mathcal P\\ A\cap S\ne\varnothing}}d(A\cap S).}
$$

Minimize over all query partitions splitting $S$ into at least two nonempty parts. No constant query improves a strategy. For each first query the worst child gives a lower bound. Attaching an optimal continuation at every child attains it. The children are proper subsets, proving the formula by induction.

Evaluating the recurrence with stored results visits 60,131 subsets for increments, 1,280 for counts and 370 for endpoint pairs. At each minimizer keep one representing index and restore its actual response labels. Simulating each tree on all 70 histories verifies every leaf and attains the claimed worst depth. This completes the proof of Theorem 5.

**A path for $s=485$.** The table follows one optimal increment tree. The last two columns count the classes and individual histories left after each answer.

| **Step** | **Index $c$** | **Answer $\Delta_c$** | **Classes left** | **Histories left** |
|---|---|---|---|---|
| 0 | — | — | 42 | 70 |
| 1 | 1 | 2 | 22 | 32 |
| 2 | 1,768 | 0 | 16 | 26 |
| 3 | 2 | 0 | 13 | 23 |
| 4 | 704 | 1 | 5 | 13 |
| 5 | 1,059 | 1 | 3 | 7 |
| 6 | 2,122 | 1 | 1 | 4 |

The leaf is $\{485,493,517,575\}$. Six readings arise here because the tree must classify every input. A membership test for this leaf alone takes two readings. Even the complete interval sequence cannot distinguish the four members.

**Scope.** The bounds apply to this specified set with noiseless responses and unit query costs. Acquiring the common tail, mixing query types and optimizing expected cost are separate problems. The finite reduction and the numerical optima depend on the available histories.

## 6. The exact threshold at rank 65

**Theorem 6.** $K(65)=2349$, an increase of 36 arms from $K(64)=2313$ [1, Theorem 6].

For the rest of the rank calculation use $n=2m$, $s=d+3$, $t=s/n$ and $p=D-d=n-s$. Let $R$ be the weight of an interior backward chord at start zero divided by $n!/2^m$. The weight counts shortest chains using that chord (§9). Put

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

For a fixed $s$, expand $B,N$ in the basis $\binom mj$ [1, §6]. Write $a=2j-s$, $b=s-j$, $k=b-2$. The coefficient of $B$ is $s(s-1)(s-2)2^a\binom jb$ on $\lceil s/2\rceil\le j\le s$. For $s\ge9$ the coefficient of $N$ on this support is

$$
2^a j(s-2)\left[(a+5k)\binom{j-4}{k}+8k\binom{j-4}{k-1}+(4k-3)\binom{j-4}{k-2}\right].
$$

Out-of-range terms vanish. For smaller $s$ the nonzero coefficients of $N$ are given as pairs of index and value.

| $s$ | Pairs $(j,N_j)$ | $s$ | Pairs $(j,N_j)$ |
|---|---|---|---|
| 4 | $(2,-12),(3,-48)$ | 7 | $(4,320),(5,600)$ |
| 5 | $(3,54)$ | 8 | $(4,120),(5,1800),(6,2304)$ |
| 6 | $(3,12),(4,128)$ |  |  |

**Boundary witnesses.** The all-span binomial moments [1, §6] give the following exact rankings. The strict prefix counts the longest spans already in their required places. The archive includes the reduced rational differences $|E_{64}|-|E_{D-2}|$.

| Arms | Spans tested | $D-64$ | Candidate rank | Span-two rank | Strict prefix |
|---|---|---|---|---|---|
| 2,341 | 2,337 | 2,273 | 66 | 65 | 64 |
| 2,343 | 2,339 | 2,275 | 66 | 65 | 64 |
| 2,345 | 2,341 | 2,277 | 66 | 65 | 64 |
| 2,347 | 2,343 | 2,279 | 66 | 65 | 64 |
| **2,349** | **2,345** | **2,281** | **65** | **66** | **65** |
| 2,351 | 2,347 | 2,283 | 65 | 66 | 65 |
| 2,353 | 2,349 | 2,285 | 65 | 66 | 65 |

Direct sums agree with binomial moments on all 16,401 spans. Failure at 2,347 gives the lower bound. The scan proves success at 2,349. The certificate starts at 2,351 and overlaps the last two rows.

## 7. A certificate from 2,351 arms onward

In Sections 7 and 8, $q$ denotes a span offset. Fix $q=64$ and $m\ge1175$. We must prove $E_0>E_1>\cdots>E_q>0$ and $E_q>|E_{2m-s}|$ for every $4\le s<2m-q$. Write $(x)_i$ for the falling factorial, with $(x)_0=1$.

**A fixed offset.** For $0\le p\le q$, set $s=2m-p$ in §6 and substitute $j=m-i$. Only $0\le i\le\lfloor p/2\rfloor$ can contribute. Now $a=p-2i$ and complementing the three binomials gives lower indices $a-2,a-1,a$. The binomial $\binom mj$ becomes $\binom mi$. Each term of $N$ is polynomial in $m$ of degree at most $i+3+a\le p+3$. Since $(2m)_{p+3}=p!B$ at this offset, the formula of [1, §7] gives

$$
L_p=(2m+p)^4(2m)_{p+3},\qquad P_p=4mL_p E_p,\qquad \deg P_p\le p+8.
$$

Thus $P_q$ is recovered exactly from 73 consecutive integer arguments beginning at 1175. All denominators are positive on the ray.

**Adjacent comparisons.** For $0\le p<64$, a common denominator for $E_p-E_{p+1}$ is

$$
4m(2m)_{p+4}(2m+p)^4(2m+p+1)^4.
$$

Both cleared polynomials have degree at most $p+13$. Interpolate the numerator, cancel common linear factors and write $m=1175+y$. In every one of the 64 pairs, numerator and denominator have positive constant terms and all remaining coefficients are nonnegative. This proves strict signed order down to $E_q$.

**Comparing both signs.** Put $L=L_q$, $P=P_q$ and $X=(2m-s)_q$. For $4\le s\le2m-q$, multiplication by $4mLw^4BX>0$ turns $E_q\pm E_{2m-s}$ into

$$
V_\pm=X\left[Pw^4 B\ \pm\ L(UB-4mw^4N)\right]=\sum_j c_j^\pm(s)\binom mj.
$$

The multipliers of $B$ and $N$ have total degree at most $\nu=2q+12=140$ in $m,s$. When computing a row, multiplying by $Am+C$ replaces the coefficient $c_j$ by

$$
(Aj+C)c_j+Ajc_{j-1}.
$$

This follows from $m\binom mj=j\binom mj+(j+1)\binom m{j+1}$. The initial rows in §6 and this recurrence specify every integer used below. The extra factor $X$ never vanishes on the comparison domain.

**Why the finite checks suffice.** Each multiplication raises the largest possible row index by at most one. Thus a row at fixed $s$ ends by $j=s+\nu$. For unbounded $s$ we instead control the coefficients as functions of two indices. The next section gives the degree bound that makes this second check finite.

## 8. Checking the signs on the infinite domain

**Large spans.** Put $a=2j-s$, $b=s-j$, so $j=a+b$. The row support satisfies $a\ge0$, $b\ge-\nu$. If $s=a+2b\ge2398$, then $b\ge600$ or $a\ge1200$. On the two resulting quadrants normalize as in [1, §8] by setting

$$
H^\pm(a,b)=c_j^\pm(s)\frac{2^{2\nu}(b+\nu)!\,a!\,(j-1)_{\nu+3}}{2^a j!}.
$$

The factor is positive there. A shift by $\ell$ in §7 contributes $(j)_\ell$ times a polynomial of degree at most $\nu-\ell$. After normalization the shifted binomial contributes, up to a power of two,

$$
(b+\nu)_{\nu-\ell}(a)_{2\ell}(j-1)_{\nu+3}.
$$

For $B$ the remaining factor has degree three. For $N$, division by the shifted binomial leaves a numerator of degree at most six over $(j-\ell-1)_3$, which cancels against $(j-1)_{\nu+3}$. The falling factorials vanish outside the original support. In either case the total degree is at most $3\nu+6=426$.

At each base take mixed forward differences of orders $(i,k)$ with $i+k\le426$. These $\binom{428}{2}=91{,}378$ entries per sign are all coefficients of the Newton expansion in the products $\binom{a-a_0}i\binom{b-b_0}k$. The products are nonnegative at integer points in the quadrant.

| Base $(a_0,b_0)$ | Sign | Positive | Zero | Negative |
|---|---|---|---|---|
| $(0,600)$ | $+$ | 65,338 | 26,040 | 0 |
| $(0,600)$ | $-$ | 64,977 | 26,401 | 0 |
| $(1200,-140)$ | $+$ | 87,596 | 3,782 | 0 |
| $(1200,-140)$ | $-$ | 87,531 | 3,847 | 0 |

The 365,512 mixed differences are nonnegative. At the first base the first positive horizontal orders are 64 for plus and 65 for minus. For even $s$ choose $a=64$ for plus and $a=66$ for minus. For odd $s$ choose $a=65$ for both signs. Plus is needed for $2m-s\ge64$ and minus for $2m-s\ge65$. By parity $a\le2m-s$, so $j=(s+a)/2\le m$ and $b=(s-a)/2\ge600$. The positive horizontal term makes the selected coefficient strictly positive.

**Remaining spans.** For $4\le s\le2397$ put $m_0=\max(1175,\lceil(s+64)/2\rceil)$. Of 4,788 signed rows, 3,683 have nonnegative coefficients. For the other 1,105, Vandermonde translation gives nonnegative coefficients $\sum_j c_j^\pm(s)\binom{m_0}{j-i}$ in the basis $\binom{m-m_0}i$. Only 56 minus rows vanish at the base, all at $s=2m_0-64$ with positive first difference. All other base values are positive.

At equality of spans, plus proves $2E_q>0$. Below the endpoint both signs are strict. This completes the proof of Theorem 6.

## 9. Shortest chains for every 165-arm pool

Number the leaves modulo 165. The allowed arcs comprise the directed rim, both hub spokes at each leaf and a fixed pool $S$ of optional directed arcs between distinct leaves, excluding rim arcs. A state is a spanning inclusion-minimal strongly connected subgraph. A move changes the state, deletes at most two arcs and may add allowed arcs simultaneously. The initial state consists of the rim and the two spokes at a prescribed leaf $b$. The target consists of all spokes. We count sequences of states.

**Theorem 7.** For every starting leaf and every one of the $2^{26895}$ pools the distance is 83 moves. Put $C_0=164!/2^{82}$. If $w(u,v)$ counts shortest chains using $u\to v$ at start zero, the number of shortest chains is

$$
N_b(S)=3C_0+\sum_{(u,v)\in S}w\big((u-b)\bmod165,(v-b)\bmod165\big).
$$

**Proof.** Each of the 165 rim arcs must be deleted, requiring at least 83 moves. The empty-pool construction attains this bound, with exactly $3C_0$ chains [4, Theorem 1]. A shortest chain has 166 deletion slots. Each optional arc introduced must be removed by the end, so at most one can occur, once introduced and once removed. Inclusion-minimality depends only on the arcs present. The chains using a given optional arc therefore remain exactly the same in every pool containing it. Add the disjoint classes and rotate the labels to start zero [4, Theorem 2].

**Timing counts.** There are $165\cdot163=26{,}895$ optional arcs. For each, the introduction and removal times satisfy $1\le i<j\le83$, giving $\binom{83}{2}=3403$ bins. The timing formulas [1, §9 and the references there] assign one profile to each family and span. For an incident arc use span $(v-u)\bmod165$, otherwise $|v-u|$. The weight is the sum of its profile. Positive and zero counts include labelled arc multiplicities at start zero. First separate arcs incident with zero. Among the rest, forward arcs have $u<v$. A backward arc makes one contact for each true condition $u=164$ and $v=1$. Zero contacts give the interior family.

| Family | Arcs | Profiles | Positive bins | Zero bins |
|---|---|---|---|---|
| Start-incident | 326 | 163 | 13,448 | 1,095,930 |
| Forward | 13,203 | 162 | 44,916,606 | 13,203 |
| Interior backward | 13,041 | 161 | 43,309,161 | 1,069,362 |
| One boundary contact | 324 | 162 | 387,450 | 715,122 |
| Both boundary contacts | 1 | 1 | 82 | 3,321 |
| **Total** | **26,895** | **649** | **88,626,747** | **2,896,938** |

The empty pool gives $3C_0$. For the singleton $b\to b+2$ the count is $3C_0+C_0/13366$. Allowing all optional arcs gives the reduced ratio

$$
\frac{N_b(S_{\rm full})}{C_0}=\frac{193834109069672978389323673532116326157971041543847889255766189413813513}{10931354997576427989180210188090447643198816082429702241606037237600}.
$$

## 9.1. Reconstructing the labelled counts

Here are the timing rules used for the numerical specialization of [1, §9]. Let $x_{ij}$ denote $2^{82}$ times the count at introduction $i$ and removal $j$ for one arc of span $d$. Write $L_t=166-2t$ and $f(n,k)=(n)_k$ for $0\le k\le n$, zero otherwise. Empty sums vanish. For each family $w(u,v)=2^{-82}\sum_{i<j}x_{ij}$.

**Start-incident.** Only $i=1$ contributes. With $k=2(j-2)$,

$$
 x_{1j}=2(162-k)!\,f(d-2,k).
$$

In particular $d=2$ leaves only $j=2$, giving $2\cdot162!/164!=1/13366$ after division by the baseline $C_0$.

**Forward.** For the first row sum over $0\le t\le j-3$ with $2t\le d-2$. For later introductions the count is constant along the row.

$$
 x_{1j}=4\sum_t f(d-2,2t)(161-2t)!,\qquad
 x_{ij}=(16(83-i)-4)\,161!\quad(i>1).
$$

**Two boundary contacts.** Only $i=1$ contributes, with $x_{1j}=4\cdot163!$.

**One boundary contact.** Write $U_j=f(L_j,d-1)$ and $V_t=f(L_t,d)+2(t-2)(d-1)f(L_t-1,d-2)$. Then

$$
 \begin{aligned}
 x_{1j}&=2d(162-d)!\left[(163-d)U_j+2\sum_{t=2}^{j-1}V_t\right],\\
 x_{ij}&=4d(162-d)!\,U_j\qquad(i>1).
 \end{aligned}
$$

**Interior backward.** The first row vanishes. For $i>1$, put $z=L_i-1$, $P=f(161,d)$ and $B_i=4(P-f(z,d))+8z(P-f(z-1,d))$. Then

$$
 \begin{aligned}
 T_{it}&=2f(L_t,d)+(d-1)(4(t-i)-3)f(L_t-1,d-2),\\
 x_{ij}&=(161-d)!\left[B_i+8d(162-d)U_j+8d\sum_{t=i+1}^{j-1}T_{it}\right].
 \end{aligned}
$$

For $i\ge2$ the difference $x_{i,j+1}-x_{ij}$ is affine in $i$ at fixed $j$. The archive stores the first row, diagonal $j=i+1$, differences at $i=2$ and slopes. The decoder recovers each later row by addition. All 2,208,547 decoded integers agree with the formulas.

## 10. Reproducing the calculations

Run `python -B verify.py` in the extracted directory with 64-bit Python 3.10 or later and Node.js 18 or later. Python uses only the standard library. The Windows launcher sets a process-tree memory limit of 27,500,000,000 bytes. The recorded run used Linux. All calculations are author-side checks with shared mathematical inputs.

**Census and observations.** The default replay checks the divisor enumeration, witnesses and negative cases. Set `GST_CPP=1` with GNU C++17 available to repeat the direct scan as well. Both paths were run. The program `cross115.py` checks the covering modulo 601 and all 1,331,200 finite intervals. Run `python -B query115.py delta --simulate 485` to reproduce the path in §5.1. The three trees and the fixed examples are tested on every input.

**Rank and timing.** For a translated row add a power of two $C>\max_j|c_j|$, convolve with the reversed binomial row in a radix exceeding $2C\,2^{m_0}$, then remove the offsets. The two 163-arm tables agree byte for byte with [1]. The direct and decoded 165-arm streams each have 91,523,685 data rows and 24,777,351,651 bytes including the header. Their common SHA-256 is
`d96fa3d16422e0715367e76b4fe2d4571486ad6cad510cc66fad618763519b68`

## References

[1] Okino, K. (2026). Generative Structural Theory v2.114 — Recovering Continued-Fraction Histories from Indexed Increments, a Square-Root Law for Indistinguishable Histories, and Shortest-Chain Counts for Every 163-Arm Pool. Zenodo. DOI 10.5281/zenodo.24850287

[2] Okino, K. (2026). Generative Structural Theory v2.112 — Admissible Counts after Partial Quotient One, Optimal Three-Digit Coding of Arbitrary Nonnegative Integer Sequences, and Shortest-Chain Counts for Every 159-Arm Pool. Zenodo. DOI 10.5281/zenodo.24833138

[3] Okino, K. (2026). Generative Structural Theory v2.109 — Admissible Next Partial Quotients for Simultaneous Upper and Lower Record Runs, a Sharp Asymptotic Bound on Their Number, and Shortest-Chain Counts for Every 153-Arm Pool. Zenodo. DOI 10.5281/zenodo.24802373

[4] Okino, K. (2026). Generative Structural Theory v2.37. Counting Shortest Chains on Odd Unit-Arm Stars, with Exact Weights for Seven and Nine Arms. Zenodo. DOI 10.5281/zenodo.24575476

[5] De Bontridder, K. M. J., Halldórsson, B. V., Halldórsson, M. M., Hurkens, C. A. J., Lenstra, J. K., Ravi, R., and Stougie, L. (2003). Approximation algorithms for the test cover problem. Mathematical Programming, 98, 477–491. <https://doi.org/10.1007/s10107-003-0414-6>

[6] Hyafil, L., and Rivest, R. L. (1976). Constructing optimal binary decision trees is NP-complete. Information Processing Letters, 5(1), 15–17. <https://doi.org/10.1016/0020-0190(76)90095-8>

© 2026 Koji Okino · CC BY 4.0.

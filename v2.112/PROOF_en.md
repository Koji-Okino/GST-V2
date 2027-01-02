# Generative Structural Theory v2.112 — Admissible Counts after Partial Quotient One, Optimal Three-Digit Coding of Arbitrary Nonnegative Integer Sequences, and Shortest-Chain Counts for Every 159-Arm Pool

Koji Okino · SD Lab LLC · 2026-12-05 · ORCID 0009-0003-9273-9813  
DOI 10.5281/zenodo.24833138

**Abstract.** Every sequence of nonnegative integers can be read as counts of admissible next partial quotients, with three new digits per observation. A positive symbol has a fixed codeword. Zero uses the current denominator. Two digits per observation cannot realize every positive sequence from a common prefix. We prove this by finding a forbidden pair of outputs. The construction relies on a three-value bound after the digits $c,1$. Holding the earlier digits fixed instead gives an eventual translation law in $c$. For $[0;5,200000]$ we determine both the least period and the last failure of this law. We also certify $K(62)=2239$ and give all shortest-chain counts for 159 arms.

## 1. Reading an integer from a continued fraction

On a star with $2m+1$ unit arms, order the interior backward-chord spans $1,\ldots,D$, $D=2m-3$, by decreasing absolute error (§6). Let $K(j)$ be the least odd size from which the $j$ longest spans permanently hold the top $j$ places in strict order, longest first. Read the eventual increments 36 and 38 as two letters [1, §1].

Starting at a rank, read overlapping patterns of length $h$. Whenever a new pattern appears, record the number of increments read so far. Forget the pattern identities. Let $S(h)$ count the distinct vectors of these arrival times with positive limiting frequency over starting ranks. Put

$$
 A(0)=0,\qquad A(H)=\sum_{h=1}^H S(h),\qquad B(H)=A(H)/H^2.
$$

In a window $[L,J]$ a strict upper record exceeds all earlier values of $B$ since $L$. A strict lower record falls below all of them. Exclude $L$ and ties. A run is a maximal interval of consecutive records of one kind. A window *qualifies* if there are exactly two upper runs and two lower runs.

**Observation rule.** Each next digit determines an entire denominator block. Count the digits for which that block contains a qualifying window. For instance, once the denominator is at least $10^6$, the triples $(5,1,1)$ and $(3,4,1)$ in succession produce counts 2 and 5. The first triple allows 2 and 3 as next digits. The next triple actually starts with 3. Only the counts are prescribed.

## 1.1. Exact tests for a candidate digit

Use the count law of [1, §2] as a definition on all continued fractions $[0;5,\ldots]$. Keep a specified terminal 1. No graph realization is assumed for general slopes. Fix consecutive denominators $s<r$ and $V=A(r-1)$. Appending $c,b,a$ gives

$$
 p=cr+s,\qquad q=bp+r,\qquad Q=aq+p,\qquad W=A(p-1),\quad T=A(q-1).
$$

Write $I(c,b)$ for all positive integers $a$ admitting some qualifying window inside $[q,Q-1]$. Set $w(c,b)=|I(c,b)|$. When $b=1$ write $I_c,w_c$. Each trial restarts at the same history, with the prescribed $c,b$.

**Counts and block sums.** The initial counts are $5,6,7,5$. For $q>1$ the last count is $S(Q-1)=Q$. On $q\le h\le Q-2$ the count is $Q+q-2$ for $a=1$. For $a\ge2$ it is

$$
 S(h)=\begin{cases}
 Q+h-2 & q\le h\le q+p-2,\\
 Q+h-1-(q-1)\mathbf 1_{q\mid h+1-p} & q+p-1\le h\le Q-q-1,\\
 2Q-q-2 & Q-q\le h\le Q-2 .
 \end{cases}
$$

For $h<r$ we have $h+1\le S(h)\le r+h-1$, so $(r-1)(r+2)\le2V\le(r-1)(3r-2)$. Thus $1/2\le V/r^2\le3/2$, and the same bounds hold at $p,q$. Summation gives

$$
 W-V=\begin{cases}
 p^2-r^2-r-2s+2 & c=1,\\
 (3p^2-2pr-2r^2-7p+6r+2c+4)/2 & c\ge2.
 \end{cases}
$$

Shift $(s,r,p,c)$ to $(r,p,q,b)$ for $T-W$. In particular $T=W+q^2-p^2-p-2r+2$ when $b=1$.

**Valley and recovery [1–3].** For $p\ge3$ the digit 1 fails. For $a\ge2$ put

$$
 \begin{gathered}
 n=q+p-2,\quad S=S(n)=Q+n-2,\quad A=A(n)=T+(p-1)(2Q+q+n-4)/2,\\
 M=A/n^2>1,\qquad g_a=nS-2A,\qquad z_a=g_a/n .
 \end{gathered}
$$

The necessary and sufficient tests are $B(n-1)>B(n+1)$ and $B(n+y)>B(n)$ for some integer $2\le y\le q-p+1$. In local notation these become

$$
 4n(A-S)>(n-1)^2(2S+3-q), \tag{1}
$$

$$
 H_a(y)=\begin{cases}
 (z_a+2)y-My^2-q+1 & a=2,\\
 (z_a+3/2)y-(M-1/2)y^2-q+1 & a\ge3
 \end{cases}>0. \tag{2}
$$

Indeed $H_a(y)=A(n+y)-(n+y)^2M$. When both tests pass, $[n-1,Q-1]$ qualifies. For fixed history the admissible digits form a finite integer interval, possibly empty [3].

## 2. A uniform bound after the digit 1

Take $b=1$, $r\ge10^6$, $t=s/r$, $x=p/r=c+t$ and $u=V/r^2$. Let $U$ be the real zero of the left side of (1) minus the right side, an affine expression with slope $-2q(nr+1)$. Define $R$ by

$$
 g_2=qr-2W+p^2-p-2,\qquad R=2-g_2/(qr),\qquad g_a=qr(a-R).
$$

**Theorem 1.** The admissible interval satisfies

$$
 (R+8x/\sqrt r,U)\cap\mathbb Z\ \subseteq I_c\ \subseteq (R,U)\cap\mathbb Z,
 \qquad 0<R+x+\tfrac12-U<6/r. \tag{3}
$$

Consequently

$$
 \lfloor x+\tfrac12-8x/\sqrt r-6/r\rfloor\le w_c\le c+2 . \tag{4}
$$

If also $r\ge1024(c+1)^2$, then

$$
 \boxed{w_c\in\{c,c+1,c+2\}},\qquad
 \min I_c\in\{\lfloor R\rfloor+1,\lfloor R\rfloor+2\},\quad \max I_c=\lceil U\rceil-1 . \tag{5}
$$

Only the first candidate needs a recovery test.

**Proof.** Since $2W\ge p^2$, we have $R>1$. For $c=1$ we obtain

$$
 g_2=3r^2-2V-rs-s^2+r+3s-6>-qr,
$$

so $R<3$. For $c\ge2$ we obtain

$$
 R=2x-3+\frac{2+2u}{x+1}+\frac{-6p+6r+2c+6}{qr}. \tag{6}
$$

The last term lies between $-6/r$ and zero. The function $2x-3+3/(x+1)$ equals 2 at 2 and has derivative at least $5/3$ thereafter. Since $s\ge5$, we get $2<R<2x$. Thus $1<R<3x$ in both cases.

Recovery requires $g_a>0$, since $M>1$ makes both quadratics negative on the test range when $z_a\le0$. The valley test requires $a<U$. Writing $S_v=vq+p+n-2$, its slack is $(q-3)(n-1)^2-2S_a-2ng_a$. At $R$ this is positive since $S_R<(3x+3)q$ and $n\ge q$. Solving for $U$ gives

$$
 U=R+\frac{n}{2r}-\frac{3n+2(q-3)-(q-3)/n+2S_U/n}{2qr}.
$$

Thus $R<U<R+x+1/2<4x+1$ and $S_U<(4x+4)q$. Now $n<2q$ and $S_U/(nq)<1$ bound the last fraction by $5/r$. Since $n/(2r)=x+1/2-1/r$, this proves the second assertion of (3).

## 2.1. Recovery, rounding and algebraic slopes

For $a\ge3$, collecting the terms in $a-R$ in (2) gives

$$
 a-R>D_y=\frac{(q-1)n/(qry)-3n/(2qr)+(R+(p-2)/q)y/(2r)}
 {1-(p-1)y/(nr)}. \tag{7}
$$

The denominator is positive throughout $2\le y\le r+1$ because $(p-1)/n<1/2$. Choose $y=\lfloor\sqrt{2r}\rfloor$, so $1.4\sqrt r<y<1.415\sqrt r$. The denominator exceeds $0.999$. Since $n<3xr$ and $R+(p-2)/q<4x$, the first and third terms in the numerator sum to less than $(3/1.4+4\cdot1.415/2)x/\sqrt r$. Hence $D_y<8x/\sqrt r$.

For $a=2$ with $2-R>8x/\sqrt r$, we have $A<nS/2$ and $S<5q$. At the same $y$,

$$
 (q-1)n/(qry)+Sy/(2qr)<(3/1.4+5\cdot1.415/2)x/\sqrt r<2-R.
$$

This implies (2) directly. We have proved both inclusions in (3).

**Counting integers.** The inner open interval is strictly longer than the expression inside the floor in (4). The outer length is less than $c+3/2$. This proves (4), including integral endpoints. Under the additional hypothesis, $8x/\sqrt r<1/4$. The floor is at least $c$. The first integer $a_0=\lfloor R\rfloor+1$ passes (1). If it fails (2), then $a_0\le R+1/4$, so $a_0+1$ lies in the inner interval. The last integer below $U$ also lies in it. This proves (5). For $a_0$ test the floor of the quadratic vertex and the next integer, clipping both to $[2,r+1]$.

**Algebraic slopes.** For a fixed algebraic irrational $[0;5,\ldots]$, Roth’s theorem [4] with exponent $9/4$ gives $r^{-9/4}\le|\alpha-v/r|<1/(rp)$ for all sufficiently late convergents $v/r$. Hence $c<p/r<r^{1/4}$, and eventually $1024(c+1)^2\le r$. Combining (5) with [1, §§2–3] gives the full eventual classification.

| Preceding digit $b$ | 1 | 2 | $\ge3$ |
|---|---|---|---|
| Possible counts | $c, c+1, c+2$ | 1 or 2 | 1 |

For any irrational in the family, the counts are unbounded exactly when the digits $c$ immediately followed by 1 are unbounded. Indeed $b\ge2$ gives at most two choices (§4.2), and (4) has a lower bound growing at least as $0.992c-1$ on the remaining tail. The upper bound proves the converse.

## 3. Varying one digit with the history fixed

The bound in (5) applies when $r$ grows fast enough with $c$. If the prefix is fixed, eventually the count falls below $c$. Even the rounding fluctuations then have a precise description.

**Theorem 2.** Fix $(s,r,V)$ with $r\ge10^6$. Write

$$
 y_r=\min\{y\in\mathbb Z:y\ge2,\ y^2+3y+1>2r\},\qquad
 \lambda_r=\frac{4r(y_r+1)}{y_r(2r-y_r)}=\frac{A_r}{B_r}
$$

in lowest terms. As $c\to\infty$,

$$
 \min I_c=\lambda_r c+O(1),\quad \max I_c=3c+O(1),\quad
 \lim_{c\to\infty}\frac{w_c}{c}=3-\lambda_r.
$$

The constants may depend on the history. For all sufficiently large $c$,

$$
 \boxed{w_{c+B_r}=w_c+3B_r-A_r}. \tag{8}
$$

The least eventual period of $w_{c+1}-w_c$ is $B_r$. As $r\to\infty$, the limiting ratio is $1-2\sqrt{2/r}+O(1/r)$.

**Proof.** For $c\ge2$, $R>2$ excludes the exceptional digit 2. Put $F_y=R+D_y$. The real lower threshold is $F=\min_{2\le y\le r+1}F_y$ over integers. In fact $F_y>R$ by evaluating the second branch of (2) at $a=R$, where $M=S_R/(2n)>1$. Thus

$$
 \min I_c=\lfloor F\rfloor+1,\qquad \max I_c=\lceil U\rceil-1
$$

by (3)–(4). From (6)–(7), $R/c\to2$, $n/(cr)\to2$ and $(p-1)/n\to1/2$. Hence

$$
 \lim_{c\to\infty}F_y/c=2+\frac{2/y+y/r}{1-y/(2r)}=\frac{4r(y+1)}{y(2r-y)}.
$$

The sign of the forward difference of the last expression is the sign of $y^2+3y+1-2r$. This integer is odd. There is a unique minimum at $y_r$, strictly inside the test range. Since the range is finite for fixed $r$, ultimately $F=F_{y_r}$. The slope of $U$ is 3 by (3) and (6). Also $y_r=\sqrt{2r}+O(1)$ gives the stated expansion.

Both thresholds are rational functions of $c$. Divide each into a rational affine part and a remainder tending to zero. The remainder is eventually zero or has constant sign. On each residue class modulo $B_r$ the affine fractional part is constant. Rounding therefore shifts the two endpoints by $A_r,3B_r$, even at an integral affine value. This gives (8). Any eventual period $P$ of the increments has integer period sum $P(3-\lambda_r)$ by telescoping and the limit. Thus $B_r\mid P$, proving minimality.

## 3.1. Certifying the last failure of translation

**Corollary.** For $[0;5,200000]$ the last failure of (8) occurs at $c_*=22{,}765{,}084{,}406$. Here $s=5$, $r=1{,}000{,}001$, $V=1{,}499{,}994{,}700{,}008$, $y_r=1413$ and

$$
 3-\lambda_r=\frac{2816013115}{2824006257}.
$$

We give a finite certificate for every later integer. It also yields sufficient cutoffs for other prefixes.

**Boundary polynomials.** Evaluate $S,A$ from §1.1 formally at $a=0$, writing $S_0,A_0$. For $c\ge2$ use $F_y=N_y/D^*_y$ and $U=N_U/D^*_U$, where

$$
\begin{aligned}
 N_y&=(2A_0-n^2)y^2-(2g_0+3n)ny+2(q-1)n^2,\\
 D^*_y&=2qy(nr-(p-1)y),\\
 N_U&=4n(A_0-S_0)-(n-1)^2(2S_0+3-q),\qquad D^*_U=2q(nr+1).
\end{aligned}
$$

These follow from (1)–(2). The denominators are positive. Write $Y=y_r$. If $F_{Y\pm1}>F_Y$, then $F_Y$ is the unique global minimum over the integers. Indeed $N_y-F_YD^*_y$ is quadratic in $y$, zero at $Y$ and positive on both neighbours. Its leading coefficient is positive and the other root lies between the neighbours.

**Rounding.** For either boundary $N/D^*$ write $N/D^*=kc+\beta+J/(gD^*)$, where $kc+\beta$ is the polynomial quotient, $g$ the least common denominator of $k,\beta$, and $J=g(N-(kc+\beta)D^*)$ has degree at most one. Set $e=g/\operatorname{den}(k)$ and $h=e-(g\beta\bmod e)$. In units of $1/g$ the distances to the next strictly larger integer are $h,h+e,\ldots$. For the lower boundary,

$$
 g=5644033485199214171373,\quad e=1998590998589,\quad h=1129603115870.
$$

The nearest case occurs precisely at $c\equiv173034350\pmod{B_r}$, by solving $g(kc+\beta)\equiv-h\pmod g$. This includes $c_*$.

**Integer checks.** At $c_*$ the two cross products $N_{Y\pm1}D^*_Y-N_YD^*_{Y\pm1}$, both $J$’s, $h_UD^*_U-J_U$ and $(h+e)D^*_Y-J_Y$ have positive constant and nonnegative forward differences through order 5. At $c_*+B_r$ the same holds for $hD^*_Y-J_Y$. Their degrees are at most 5, so the Newton expansions certify positivity forever from those bases. These seven rows are in `sharp112.json`.

Thus for $c>c_*$ neither boundary crosses its next integer. At the nearest residue the first such $c$ is $c_*+B_r$. At $c_*$ itself, direct substitution gives $hD^*_Y-J_Y<0$, so the lower boundary crosses once. The upper boundary has nonintegral affine part since $k_U=3$ and $\beta_U=-2500000999998/1000002000001$. The two counts at $c_*,c_*+B_r$ are 22,700,649,509 and 25,516,662,625, differing by 2,816,013,116. This exceeds the shift in (8) by one. The first permanent index is therefore **22,765,084,407**.

## 4. Three partial quotients per symbol

**Theorem 3.** Start with any continued-fraction prefix beginning with 5 after the initial zero and ending at a denominator of at least $10^6$. Every infinite sequence of nonnegative integers is the sequence of admissible counts read after successive triples. Positive symbols have fixed codewords. Zero uses the history. No fixed length below three works from any common prefix, even for positive symbols alone.

**Construction.** Before a triple let the last denominators be $d<s$, with $Z=A(s-1)$. Append $(e,c,b)$ to reach $r=es+d$, $p=cr+s$, $q=bp+r$. Read $w(c,b)$ and continue with the new history. The sets in the table are inclusive integer intervals.

| **Symbol $m$** | **Triple $(e,c,b)$** | **Admissible next digits** |
|---|---|---|
| 0 | $(2,2,p)$ with $p=5s+2d$ | $\varnothing$ |
| 1 | $(2,2,3)$ | $\{2\}$ |
| 2 | $(5,1,1)$ | $[2,3]$ |
| 3 | $(90000,2,1)$ | $[3,5]$ |
| 4 or 5 | $(3,m-1,1)$ | $[2m-3,3m-4]$ |
| 6 through 9 | $(10000m^2,m-1,1)$ | $[2m-4,3m-5]$ |
| $m\ge10$ | $(10000m^2,m,1)$ | $[2m-2,3m-3]$ |

For zero, the largest $b$ admitting any continuation is at most $\lfloor p/6+17/6-4W/p^2-r/p\rfloor<p$ by [2, Theorem 1]. For one, the suffix $2,2,3$ forces $\{2\}$ by [1, §3]. For the other rows $b=1$. On applying the block sum at $e\ge2$ we get

$$
 2u=3-2t+(2Z/s^2-2)t^2+\eta,\qquad
 \eta=(-7r+6s+2e+4)/r^2 .
$$

Here $1/(e+1)<t<1/e$, $|2Z/s^2-2|\le1$ and $-7/r<\eta<0$.

**Symbols 2, 4 and 5.** For 2, $1/6<t<1/5$. The formula at $c=1$ gives $t-2t^2\le g_2/r^2<t+12/r$. Thus $1.90<R<1.96$, $R+8x/\sqrt r<2$ and $3<U<4$. This proves the row by (3).

For 4 and 5, $1/4<t<1/3$ and $4.22<2+2u<4.57$. For $c=3$, (6) gives $4.47<R<4.75$ and (3) gives $8<U<9$. For $c=4$ the bounds are $6.29<R<6.54$ and $11<U<12$. Since $8x/\sqrt r<0.05$, (3) yields exactly $[5,8]$ and $[7,11]$.

## 4.1. Large symbols and sharpness

**Symbol 3 and all symbols from 6 onward.** Now $t<1/(10000m^2)$ and $r\ge10^{10}m^2$. Put

$$
 R_0=2c-3+\frac5{c+1},\qquad U_0=R_0+c+1/2.
$$

By (6), $|R-R_0|\le2t+(2t+t^2+7/r)/(c+1)+5t/(c+1)^2+6/r<0.001$. Thus $|U-U_0|<0.002$ and $8x/\sqrt r<0.001$.

- At $c=2$, $R_0=8/3$ and $U_0=31/6$, giving $[3,5]$.
- For $5\le c\le8$, $5/9\le5/(c+1)\le5/6$, so the endpoints are $2c-2$ and $3c-2$.
- For $c\ge10$, $0<5/(c+1)\le5/11$. The gap to the preceding integer can be arbitrarily small. Here (6) gives $R>2c-3+3/(x+1)-6/r>2c-3$ while $R+8x/\sqrt r<2c-2$. The upper endpoint is $3c-3$.

Each interval in the table contains exactly $m$ integers. Each triple increases the final denominator, preserving the hypothesis. Induction gives an infinite continued fraction. A bounded positive input sequence produces bounded digits. The zero codeword is adaptive. In fact any repeated fixed word for zero would produce a quadratic irrational, contradicting eventual nonemptiness on algebraic slopes.

**Positive variant ending in 1.** Replace the codeword for one by $(100s,1,1)$. Then $r\ge100s^2$ and $0<g_2\le rs+8r$ by the same $c=1$ estimates. Hence $z_2\le s+8$ and $H_2(y)\le(s+10)^2/4-q+1<0$. We have $1.99<R<2$ and $3<U<4$, so (3) gives $\{3\}$. Every triple now ends in 1.

**All three excesses on one quadratic irrational.** Use

$$
 [0;5,200000,\overline{1000000,10,1,3,3,1,1000,1,5,1}].
$$

The first two triples in each period give $m=10,4$, hence $w_c-c=0,1$. After the next two digits $1000,1$, the new history has $t>1000/1001$ and $1.49<u<1.5$. Indeed the normalized sum after 1000 exceeds $1.5-1/1000-1/(2\cdot1000^2)-4/10^6$ by the formula for $2u$ in §4. The following 1 changes it to $1+(u_{\rm old}-1)t^2+(-s-2(r-s)+2)/r^2$. For $c=5$ this gives $9.70<R<9.72$ and $16.19<U<16.23$. By (3), $I_5=[10,16]$ and the excess is 2. The repeating tail is an irrational fixed point of a fractional linear map, hence quadratic.

## 4.2. Why two digits cannot suffice

Fix any common prefix $[0;5,\ldots]$ ending at $r\ge5$. Give the encoder full knowledge of the entire requested sequence. We show that for every sufficiently large $N$ the first two observations cannot be $(N,5)$.

**A large first count forces $b=1$.** If $b\ge2$, summing the preceding block gives

$$
 g_2=pq-2W+p^2-5p+3q-2b-2>0 .
$$

Indeed $2W\le3p^2$, $q\ge2p+r$, $r\ge5$ and $b\le q/p$. Thus $z_4=z_2+2q(q-p)/n>2q/3$. The valley test requires $z_a<(q-3)(n-1)^2/(2n^2)-S/n^2<q/2$, so all $a\ge4$ fail. At most two choices remain.

For $b=1$ each fixed $c$ gives finitely many choices [3]. Thus along any family with first count tending to infinity we must eventually have $b=1$ and $c\to\infty$. After that pair the history is $(s',r',V')=(p,p+r,T)$. For $c\ge2$ the sums in §1.1 give

$$
 T=V+\tfrac32p^2+pr-\tfrac92p+r+c+4 .
$$

In particular $t'=s'/r'=1+O_r(1/r')$ and $u'=V'/r'^2=3/2+O_r(1/r')$.

**The second count skips 5.** Write the next two digits as $k,b'$. Again $b'\ge2$ yields at most two choices. Take $b'=1$. For all sufficiently large $c$ we have $r'\ge10^6$. Apply (3)–(6) to the new history.

| $k$ | **Count** | **Reason** |
|---|---|---|
| 1 or 2 | At most 4 | Upper bound in (4) |
| 3 | 4 | The endpoint 6 fails recovery |
| 4 | 6 | $R\to7+5/6$, $U\to13+1/3$, giving $[8,13]$ |
| $\ge5$ | At least 6 | Lower bound in (4) at $k=5$, $t'>0.9$ |

At $k=3$ we have $R=6+O_r(1/r')$ and $U\to10.5$. Using primes for the new denominators gives $z_6=q'r'(6-R)/n'=O_r(1)$. Since $M>1$, the maximum of $H_6$ over the reals is at most $(z_6+3/2)^2/2-q'+1$, eventually negative. All smaller digits fail since $R>5$, while 7 through 10 pass by (3). The lower bound for $k\ge5$ is uniform because its argument increases with $k$.

Only finitely many first digits $c$ escape this exclusion when $b=1$. Take $N$ greater than all their counts and 2. A universal one-digit encoder would also yield a two-digit encoder by prescribing arbitrary fillers at odd observations and reading only even ones. This proves Theorem 3 for the stated fixed spacing.

## 5. The fixed algebraic GST slope

The preceding construction varies the slope. For the GST census we fix $\alpha=(\lambda-36)/2$, where $\lambda$ is the positive root of

$$
 f(X)=X^6-30X^5-232X^4-2X^3-61X^2-24X-4.
$$

There is one sign change and $f(36)<0<f(37)$. The root is irrational by the rational root test. With $D_0=10^{8064}$, integer Newton iteration locates successive integers $z,z+1$ giving opposite signs for $D_0^6 f(36+2z/D_0)$. Both rational bounds on $\alpha$ have the same continued fraction through the first denominator above $10^{4000}$. A continued-fraction prefix defines an interval, so these signs and common digits certify the prefix.

Select by the left denominator $q$ and test the complete block for each candidate. The initial block counts as a fixed failure. A hit means that the actual next partial quotient is admissible.

| **Limit** | **Blocks** | **Empty** | **One** | **Several** | **Total choices** | **Hits** |
|---|---|---|---|---|---|---|
| $10^{1000}$ | 1,976 | 5 | 1,019 | 952 | 23,758 | 270 |
| $10^{2000}$ | 3,900 | 5 | 2,009 | 1,886 | 102,209 | 558 |
| $10^{3000}$ | 5,794 | 5 | 3,010 | 2,779 | 135,513 | 845 |
| $10^{4000}$ | 7,738 | 5 | 4,027 | 3,706 | 176,654 | 1,153 |

The five empty blocks start at $1,5,16,21,79$. Block 2,445 has the most choices. Its digits $c=46237$, $b=1$ allow all 46,238 integers from 92,473 to 138,710. Its actual next digit is 1. The first 3,900 rows agree with [1] on index, denominator, actual digit, both endpoints, hit, $c$ and $b$.

**The digit before the choice.** Of 7,720 blocks with $r\ge10^6$, all 3,306 with $b=1$ satisfy $r\ge1024(c+1)^2$. Their total number of choices is $168361+2622+2\cdot421=171825$.

| Count after $c,1$ | $c$ | $c+1$ | $c+2$ | Total |
|---|---|---|---|---|
| Blocks | 263 | 2,622 | 421 | 3,306 |
| Actual hits | 17 | 344 | 82 | 443 |

Among the 1,261 blocks with $b=2$, there are 867 singletons and 394 pairs, with 222 hits. All 3,153 blocks with $b\ge3$ give $\{2\}$, with 487 hits.

**Open questions.** Are the counts unbounded for this particular slope? Do the five empty blocks exhaust the exceptions? Do the actual digits succeed infinitely often? The first question is equivalent to unboundedness of the partial quotients immediately followed by 1. The free choice of triples in §4 gives no such freedom on the fixed slope.

## 6. The exact threshold at rank 62

**Theorem 4.** $K(62)=2239$, an increase of 36 arms from $K(61)=2203$ [1, Theorem 4].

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

For a fixed $s$, expand $B,N$ in the basis $\binom mj$ [1, §4]. Write $a=2j-s$, $b=s-j$, $k=b-2$. The coefficient of $B$ is $s(s-1)(s-2)2^a\binom jb$ on $\lceil s/2\rceil\le j\le s$. For $s\ge9$ the coefficient of $N$ on this support is

$$
2^a j(s-2)\left[(a+5k)\binom{j-4}{k}+8k\binom{j-4}{k-1}+(4k-3)\binom{j-4}{k-2}\right].
$$

Out-of-range terms vanish. For smaller $s$ the nonzero coefficients of $N$ are given as pairs of index and value.

| **$s$** | **Pairs $(j,N_j)$** | **$s$** | **Pairs $(j,N_j)$** |
|---|---|---|---|
| 4 | $(2,-12),(3,-48)$ | 7 | $(4,320),(5,600)$ |
| 5 | $(3,54)$ | 8 | $(4,120),(5,1800),(6,2304)$ |
| 6 | $(3,12),(4,128)$ |  |  |

**Boundary witnesses.** The all-span binomial moments [1, §4] give the following exact rankings. The strict prefix counts the longest spans already in their required places. The archive includes the reduced rational differences $|E_{61}|-|E_{D-2}|$.

| **Arms** | **Spans tested** | **$D-61$** | **Candidate rank** | **Span-two rank** | **Strict prefix** |
|---|---|---|---|---|---|
| 2,231 | 2,227 | 2,166 | 63 | 62 | 61 |
| 2,233 | 2,229 | 2,168 | 63 | 62 | 61 |
| 2,235 | 2,231 | 2,170 | 63 | 62 | 61 |
| 2,237 | 2,233 | 2,172 | 63 | 62 | 61 |
| **2,239** | **2,235** | **2,174** | **62** | **63** | **62** |
| 2,241 | 2,237 | 2,176 | 62 | 63 | 62 |

Failure at 2,237 gives the lower bound. The scan proves success at 2,239. The certificate starts at 2,241, overlapping the last row.

## 7. A certificate from 2,241 arms onward

In Sections 7 and 8, $q$ denotes a span offset. Fix $q=61$ and $m\ge1120$. We must prove $E_0>E_1>\cdots>E_q>0$ and $E_q>|E_{2m-s}|$ for every $4\le s<2m-q$. Write $(x)_i$ for the falling factorial, with $(x)_0=1$.

**A fixed offset.** For $0\le p\le q$, set $s=2m-p$ in §6 and substitute $j=m-i$. Only $0\le i\le\lfloor p/2\rfloor$ can contribute. Now $a=p-2i$ and complementing the three binomials gives lower indices $a-2,a-1,a$. The binomial $\binom mj$ becomes $\binom mi$. Each term of $N$ is polynomial in $m$ of degree at most $i+3+a\le p+3$. Since $(2m)_{p+3}=p!B$ at this offset, the formula of [1, §5] gives

$$
L_p=(2m+p)^4(2m)_{p+3},\qquad P_p=4mL_p E_p,\qquad \deg P_p\le p+8.
$$

Thus $P_q$ is recovered exactly from 70 consecutive integer arguments beginning at 1120. All denominators are positive on the ray.

**Adjacent comparisons.** For $0\le p<61$, a common denominator for $E_p-E_{p+1}$ is

$$
4m(2m)_{p+4}(2m+p)^4(2m+p+1)^4.
$$

Both cleared polynomials have degree at most $p+13$. Interpolate the numerator, cancel common linear factors and write $m=1120+y$. In every one of the 61 pairs, numerator and denominator have positive constant terms and all remaining coefficients are nonnegative. This proves strict signed order down to $E_q$.

**Comparing both signs.** Put $L=L_q$, $P=P_q$ and $X=(2m-s)_q$. For $4\le s\le2m-q$, multiplication by $4mLw^4BX>0$ turns $E_q\pm E_{2m-s}$ into

$$
V_\pm=X\left[Pw^4 B\ \pm\ L(UB-4mw^4N)\right]=\sum_j c_j^\pm(s)\binom mj.
$$

The multipliers of $B$ and $N$ have total degree at most $\nu=2q+12=134$ in $m,s$. When computing a row, multiplying by $Am+C$ replaces the coefficient $c_j$ by

$$
(Aj+C)c_j+Ajc_{j-1}.
$$

This follows from $m\binom mj=j\binom mj+(j+1)\binom m{j+1}$. The initial rows in §6 and this recurrence specify every integer used below. The extra factor $X$ never vanishes on the comparison domain.

**Why the finite checks suffice.** Each multiplication raises the largest possible row index by at most one. Thus a row at fixed $s$ ends by $j=s+\nu$. For unbounded $s$ we instead control the coefficients as functions of two indices. The next section gives the degree bound that makes this second check finite.

## 8. Checking the signs on the infinite domain

**Large spans.** Put $a=2j-s$, $b=s-j$, so $j=a+b$. The row support satisfies $a\ge0$, $b\ge-\nu$. If $s=a+2b\ge2398$, then $b\ge600$ or $a\ge1200$. On the two resulting quadrants normalize as in [1, §6] by setting

$$
H^\pm(a,b)=c_j^\pm(s)\frac{2^{2\nu}(b+\nu)!\,a!\,(j-1)_{\nu+3}}{2^a j!}.
$$

The factor is positive there. A shift by $\ell$ in §7 contributes $(j)_\ell$ times a polynomial of degree at most $\nu-\ell$. After normalization the shifted binomial contributes, up to a power of two,

$$
(b+\nu)_{\nu-\ell}(a)_{2\ell}(j-1)_{\nu+3}.
$$

For $B$ the remaining factor has degree three. For $N$, division by the shifted binomial leaves a numerator of degree at most six over $(j-\ell-1)_3$, which cancels against $(j-1)_{\nu+3}$. The falling factorials vanish outside the original support. In either case the total degree is at most $3\nu+6=408$.

At each base take mixed forward differences of orders $(i,k)$ with $i+k\le408$. These $\binom{410}{2}=83{,}845$ entries per sign are all coefficients of the Newton expansion in the products $\binom{a-a_0}i\binom{b-b_0}k$. The products are nonnegative at integer points in the quadrant.

| **Base $(a_0,b_0)$** | **Sign** | **Positive** | **Zero** | **Negative** |
|---|---|---|---|---|
| $(0,600)$ | $+$ | 60,028 | 23,817 | 0 |
| $(0,600)$ | $-$ | 59,682 | 24,163 | 0 |
| $(1200,-134)$ | $+$ | 80,324 | 3,521 | 0 |
| $(1200,-134)$ | $-$ | 80,262 | 3,583 | 0 |

At the first base the first positive horizontal orders are 61 for plus and 62 for minus. For even $s$ take $a=62$ for both, and for odd $s$ take $a=61,63$ respectively. Plus is needed for $2m-s\ge61$ and minus for $2m-s\ge62$. By parity $a\le2m-s$, so $j=(s+a)/2\le m$ and $b=(s-a)/2\ge600$. The positive horizontal term makes the selected coefficient strictly positive.

**Remaining spans.** For $4\le s\le2397$ put $m_0=\max(1120,\lceil(s+61)/2\rceil)$. Of 4,788 signed rows, 3,736 have nonnegative coefficients. For the other 1,052, Vandermonde translation gives nonnegative coefficients $\sum_j c_j^\pm(s)\binom{m_0}{j-i}$ in the basis $\binom{m-m_0}i$. Only 110 minus rows vanish at the base, all at $s=2m_0-61$ with positive first difference. All other base values are positive.

At equality of spans, plus proves $2E_q>0$. Below the endpoint both signs are strict. Combining Sections 6–8 proves Theorem 4.

## 9. Shortest chains for every 159-arm pool

Number the leaves modulo 159. The allowed arcs comprise the directed rim, both hub spokes at each leaf and a fixed pool $S$ of optional directed arcs between distinct leaves, excluding rim arcs. A state is a spanning inclusion-minimal strongly connected subgraph. A move changes the state, deletes at most two arcs and may add allowed arcs simultaneously. The initial state consists of the rim and the two spokes at a prescribed leaf $b$. The target consists of all spokes. We count sequences of states.

**Theorem 5.** For every starting leaf and every one of the $2^{24963}$ pools the distance is 80 moves. Put $C_0=158!/2^{79}$. If $w(u,v)$ counts shortest chains using $u\to v$ at start zero, the number of shortest chains is

$$
N_b(S)=3C_0+\sum_{(u,v)\in S}w\big((u-b)\bmod159,(v-b)\bmod159\big).
$$

**Proof.** Each of the 159 rim arcs must be deleted, requiring at least 80 moves. The empty-pool construction attains this bound, with exactly $3C_0$ chains [5, Theorem 1]. A shortest chain has 160 deletion slots. Each optional arc introduced must be removed by the end, so at most one can occur, once introduced and once removed. Inclusion-minimality depends only on the arcs present. The chains using a given optional arc therefore remain exactly the same in every pool containing it. Add the disjoint classes and rotate the labels to start zero [5, Theorem 2].

**Timing counts.** There are $159\cdot157=24{,}963$ optional arcs. For each, the introduction and removal times satisfy $1\le i<j\le80$, giving $\binom{80}{2}=3160$ bins. The timing formulas [1, §7 and the references there] assign one profile to each family and span. For an incident arc use span $(v-u)\bmod159$, otherwise $|v-u|$. The weight is the sum of its profile. Positive and zero counts include labelled arc multiplicities at start zero. First separate arcs incident with zero. Among the rest, forward arcs have $u<v$. A backward arc makes one contact for each true condition $u=158$ and $v=1$. Zero contacts give the interior family.

| **Family** | **Arcs** | **Profiles** | **Positive bins** | **Zero bins** |
|---|---|---|---|---|
| Start-incident | 314 | 157 | 12,482 | 979,758 |
| Forward | 12,246 | 156 | 38,685,114 | 12,246 |
| Interior backward | 12,090 | 155 | 37,249,290 | 955,110 |
| One boundary contact | 312 | 156 | 347,126 | 638,794 |
| Both boundary contacts | 1 | 1 | 79 | 3,081 |
| **Total** | **24,963** | **625** | **76,294,091** | **2,588,989** |

The empty pool gives $3C_0$. For the singleton $b\to b+2$ the count is $3C_0+C_0/12403$. Allowing all optional arcs gives the reduced ratio

$$
\frac{N_b(S_{\rm full})}{C_0}=\frac{1068727355783328747164458338217140883657285556068770578144493362524757}{64962155720085591280177319606342780390021495019204447595665177120}.
$$

## 10. Reproducing the calculations

Run `python -B verify.py` in the extracted directory with 64-bit Python 3.10 or later and Node.js 18 or later. The programs run sequentially. The Windows job limit is 27,500,000,000 bytes. The reported runs used Linux.

**Counts and coding.** The tests cover 6,220 prefixes, 74,640 bound checks, 49,760 single-candidate decisions, 93,300 individual codewords and 6,220 instances of the variant ending in 1. Sharing common prefixes, the tree of all 14,641 length-four words on $0,\ldots,10$ has 16,104 nonroot nodes. There were 62,952 comparisons with the window rectangle test. The periodic example contributes 120 checks and the two-digit obstruction 480 finite examples. The seven-symbol input $1,3,5,2,0,10,1000000$ ends with the interval $[1999998,2999997]$.

**Translation.** We tested 780 translations at 156 histories. The separate certificates use exact differences through order 5. To find a sufficient cutoff for any given prefix, double a trial base from 2 until both neighbour comparisons and the rounding tests hold by nonnegative differences with positive initial values. For each nonzero $J$ certify its eventual sign. Require $-h^-D^*<J<hD^*$, where $h^-=e-h$ if $h<e$ and $h^-=e$ otherwise. Strict leading signs ensure termination. Section 3.1 sharpens this test for one prefix.

**Census and rank.** The rectangle calculation confirms all 7,738 actual decisions. A second block sum tests both endpoints and the two adjacent exterior digits in all 3,306 eligible cases with $b=1$, giving 13,224 trials. Direct sums and binomial moments agree on 13,392 spans. The rank calculation regenerates 61 adjacent comparisons, 335,380 mixed differences and 4,788 signed rows. For row translation add a power of two $C>\max_j|c_j|$ before convolution with the reversed binomial row. A radix above $2C\,2^{m_0}$ prevents carries. Subtract the known offsets.

**Timing profiles.** All 1,975,000 decoded entries agree with the formulas. Both 157-arm tables match [1] byte for byte. The Node.js direct stream and Python decoded stream each contain 78,883,080 data rows and 20,354,991,930 bytes including the header. Their common SHA-256 digest is

`695e4a019c4857ad95c1151b16f2370e2244e1cc39fa09049ebc6a6f5aff78d1`

**Scope.** The computations share mathematical inputs. The finite examples illustrate the general proofs. The integer sign certificates establish the claims on infinite ranges.

## What the observations determine

The binary construction in [2] records whether any choice exists. The five-symbol construction in [1] records an actual outcome and the choice set of the following block. Here the observation is the cardinality of just one set. After $c,1$ this number can grow without bound. The extra digit before $c,1$ controls the incoming sum well enough to select an exact integer.

The two limiting regimes answer different questions. Starting at $[0;5,200000]$ and resetting the prefix for each row gives the following examples.

| $c$ | $\min I_c$ | $\max I_c$ | $w_c$ |
|---|---|---|---|
| 1 | 3 | 3 | 1 |
| 2 | 3 | 5 | 3 |
| 3 | 5 | 7 | 3 |
| 4 | 7 | 10 | 4 |
| 5 | 8 | 13 | 6 |
| 10 | 18 | 27 | 10 |
| 1,000 | 2,000 | 2,997 | 998 |
| 1,000,001 | 2,002,830 | 3,000,000 | 997,171 |

The first six rows meet the sufficient condition in (5). The last two fall outside it. Holding $r$ fixed exposes the loss in the limiting slope. Growing $r$ first, as in the coding construction, keeps the rounding error small enough to prescribe the count.


## References

[1] Okino, K. (2026). Generative Structural Theory v2.111 — Admissible Continuations after Partial Quotient Two, the Sharp Threshold 3/32, Realization of Arbitrary Five-Symbol Sequences, and Shortest-Chain Counts for Every 157-Arm Pool. Zenodo. DOI 10.5281/zenodo.24833092

[2] Okino, K. (2026). Generative Structural Theory v2.110 — Two Successive Partial Quotients for Simultaneous Record Runs, Eventual Admissibility at Algebraic Slopes, Binary Coding, and Shortest-Chain Counts for Every 155-Arm Pool. Zenodo. DOI 10.5281/zenodo.24802417

[3] Okino, K. (2026). Generative Structural Theory v2.109 — Admissible Next Partial Quotients for Simultaneous Upper and Lower Record Runs, a Sharp Asymptotic Bound on Their Number, and Shortest-Chain Counts for Every 153-Arm Pool. Zenodo. DOI 10.5281/zenodo.24802373

[4] Roth, K. F. (1955). Rational approximations to algebraic numbers. Mathematika, 2(1), 1–20. [https://doi.org/10.1112/S0025579300000644](https://doi.org/10.1112/S0025579300000644)

[5] Okino, K. (2026). Generative Structural Theory v2.37. Counting Shortest Chains on Odd Unit-Arm Stars, with Exact Weights for Seven and Nine Arms. Zenodo. DOI 10.5281/zenodo.24575476

© 2026 Koji Okino · [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/).

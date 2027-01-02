# Generative Structural Theory v2.113 — Recovering the Denominator from Admissible-Count Increments, Sharp Bounds and the Distribution of Least Eventual Periods, and Shortest-Chain Counts for Every 161-Arm Pool

Koji Okino · SD Lab LLC · 2026-12-05 · ORCID 0009-0003-9273-9813  
DOI 10.5281/zenodo.24833170

**Abstract.** Fix a continued-fraction prefix beginning with 5. Append $c,1$ and count the admissible next partial quotients. As $c$ increases, the increments of this count eventually form a periodic binary word. Its least period and its number of zeros determine the last denominator $r\ge10^6$ of the fixed prefix. We derive the inverse and exhibit two different histories giving identical admissible intervals for every positive $c$. We also identify the exceptional periods of order $\sqrt r$, prove a sharp lower bound off this family and determine the limiting distribution over integer denominators. An integer certificate gives $K(63)=2275$. We supply exact shortest-chain counts for every fixed pool on 161 arms.

## 1. What the observer sees

On a star with $2m+1$ unit arms, rank the interior backward-chord spans $1,\ldots,D$, $D=2m-3$, by decreasing absolute error (§6). Let $K(j)$ be the least odd size from which the $j$ longest spans permanently occupy the first $j$ places in strict order, longest first. Read the eventual increments 36 and 38 as two letters [1, §1].

Starting at a rank, read overlapping patterns of length $h$. Each time a new pattern appears, record how many increments have been read. Let $S(h)$ count distinct arrival-time vectors of positive limiting frequency over starting ranks, ignoring the pattern names. Put

$$
 A(H)=\sum_{h=1}^H S(h),\qquad A(0)=0,\qquad R(H)=A(H)/H^2.
$$

A window qualifies if the positions of strict upper records of $R$ form exactly two runs and the positions of strict lower records also form exactly two runs. Each record beats all earlier values since the start. Exclude the first position and ties. Runs are maximal intervals of consecutive positions.

**The inverse question.** Earlier constructions prescribe outputs by choosing digits successively [1–3]. Here every trial restarts at the same prefix. For $[0;5,200000]$ a period of length 2,824,006,257 contains 7,993,142 zero increments. Those two integers alone recover $r=1{,}000{,}001$.

## 1.1. The admissible interval

For general continued fractions $[0;5,\ldots]$ we use the block law of [1, §1.1] as a definition, without assuming a graph realization. Preserve specified terminal ones. Fix consecutive denominators $s<r$, $r\ge10^6$, and $V=A(r-1)$. Appending $c,1,v$ gives

$$
 p=cr+s,\qquad q=p+r,\qquad Q=vq+p,\qquad W=A(p-1),\quad T=A(q-1).
$$

Let $I_c$ contain the positive integers $v$ for which $[q,Q-1]$ contains a qualifying window. Write $w_c=|I_c|$. Both the block and its counts depend on the trial digit $v$.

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

**Strict boundaries.** The interval theorem [4] and its specialization [1, §§2–3] give the following tests. Put $n=q+p-2$, $S_0=p+n-2$, $A_0=T+(p-1)(2p+q+n-4)/2$, $g_0=nS_0-2A_0$. Define $F_y=N_y/D_y$, $U=N_U/D_U$ by

$$
\begin{aligned}
 N_y&=(2A_0-n^2)y^2-(2g_0+3n)ny+2(q-1)n^2,\\
 D_y&=2qy(nr-(p-1)y),\\
 N_U&=4n(A_0-S_0)-(n-1)^2(2S_0+3-q),\qquad D_U=2q(nr+1).
\end{aligned}
$$

For $v\ge3$ the tests are $v<U$ and $v>F_y$ for some integer $2\le y\le r+1$. The denominators are positive. The digit 1 fails. For 2 retain $2<U$ and test $n^2(S_2+2)y-A_2y(2n+y)>(q-1)n^2$ for some such $y$, where $S_2=S_0+2q$ and $A_2=A_0+2q(p-1)$. For $c\ge2$ this digit fails and the nonempty interval has endpoints $\lfloor\min_y F_y\rfloor+1$ and $\lceil U\rceil-1$.

## 2. The complete order of the increments

Let $Y$ be the least integer $y\ge2$ with $y^2+3y+1>2r$. Equivalently $Y^2+Y\le2r\le Y^2+3Y$. Put

$$
 H=Y(2r-Y),\quad G=\gcd(4r(Y+1),H),\quad
 \lambda_r=\frac{4r(Y+1)}{H}=2+\frac aB,\quad B=H/G .
$$

Here $H$ is local notation for the unreduced denominator. We have $0<a<B$ and $\gcd(a,B)=1$. The letter $a$ always counts zeros in the present section.

**Theorem 1.** For an integer $P$ determined by the history and all sufficiently large $c$,

$$
 \boxed{\displaystyle w_c=c-\left\lfloor\frac{ac+P}{B}\right\rfloor .}
$$

The increments $\Delta_c=w_{c+1}-w_c$ are eventually binary with least period $B$. A period has $a$ zeros and $B-a$ ones. Different histories with the same $r$ give rotations of the same periodic word.

**Proof.** The leading slopes of $F_y$ and $U$ are $4r(y+1)/(y(2r-y))$ and 3, by §1.1. The sign of the forward difference in the first slope is the sign of $y^2+3y+1-2r$, an odd integer. Thus $Y$ uniquely minimizes the slope. The range is finite, so $F_Y$ eventually gives the lower boundary. Divide the rational functions to obtain

$$
 F_Y=(2+a/B)c+\beta+\epsilon(c),\qquad U=3c+\gamma+\eta(c).
$$

Each remainder tends to zero and is eventually of constant sign or identically zero. Take $P_0=\lfloor B\beta\rfloor$, subtracting one only if $B\beta$ is integral and $\epsilon$ is eventually negative. Take $J=\lfloor\gamma\rfloor$, subtracting one only if $\gamma$ is integral and $\eta$ is eventually nonpositive. On the finitely many residue classes modulo $B$ this gives

$$
 \lfloor F_Y\rfloor=2c+\lfloor(ac+P_0)/B\rfloor,\qquad
 \lceil U\rceil-1=3c+J.
$$

Subtract to obtain $P=P_0-BJ$. The floor increases by zero or one. Summing the increments over $B$ steps gives $B-a$. Any period $T$ must have $Ta/B$ zeros by its mean, so $B\mid T$. Since $a$ is invertible modulo $B$, a shift of the index absorbs any change of phase modulo $B$.

**Positions and gaps.** A zero means $ac+P<jB\le a(c+1)+P$, hence $c_j=\lfloor(jB-P-1)/a\rfloor$. If $B=La+R_0$ with $0\le R_0<a$, the gaps are $L$ or $L+1$. As $c_{j+a}=c_j+B$, their cyclic counts are $a-R_0$ and $R_0$. Telescoping over any $h$ successive tail increments gives either $\lfloor ha/B\rfloor$ or $\lceil ha/B\rceil$ zeros.

## 2.1. Recovering the denominator

**Theorem 2.** The least eventual period $B$ and the number $a$ of zero increments in one such period uniquely determine the original denominator. The inverse is

$$
 \boxed{\displaystyle
 Y=\left\lfloor\frac{4B}{a}+\frac12\right\rfloor,\quad
 d=Ya-4B,\quad M=\frac{2dY(Y+1)}{aY+d},\quad
 r=\frac{Y(Y+2)-M}{2}.}
$$

**Proof.** Starting from the forward map, set $M=Y(Y+2)-2r$. The block inequalities give $|M|\le Y$ and $M\equiv Y\bmod 2$. Substitution yields

$$
 \frac da=Y-\frac{4B}{a}=\frac{YM}{2Y(Y+1)-M},\qquad
 \frac{|d|}{a}\le\frac{Y}{2Y+1}<\frac12.
$$

The nearest integer is therefore unique. Solving the identity gives $M$ and then $r$. If the observed block is a known multiple of a period, first reduce its zero fraction. An arbitrary finite sample carries no such guarantee.

**Example.** With $B=2{,}824{,}006{,}257$ and $a=7{,}993{,}142$ the successive values are $Y=1413$, $d=-1{,}715{,}382$, $M=-607$ and $r=1{,}000{,}001$. The same computation works across the short and long periods below.

| $r$ | $Y$ | $M$ | $B$ | $a$ |
|---:|---:|---:|---:|---:|
| 1,000,000 | 1,413 | −605 | 2,824,003,431 | 7,993,138 |
| 1,000,001 | 1,413 | −607 | 2,824,006,257 | 7,993,142 |
| 1,001,112 | 1,414 | 0 | 707 | 2 |
| 1,003,944 | 1,416 | 0 | 354 | 1 |
| 1,279,011 | 1,598 | −1,222 | 35,564 | 89 |
| 2,187,075 | 2,090 | −1,870 | 44,422 | 85 |
| 10,000,000 | 4,471 | −1,217 | 89,400,010,159 | 79,979,682 |

**Every denominator occurs.** The number of integers $v$ in $(r/6,r/5)$ coprime to $r$ differs from $\varphi(r)/30$ by at most $2^{\omega(r)}$ by inclusion–exclusion. Integral endpoints cannot be coprime. With $m=\omega(r)$, the number of distinct prime factors, $\varphi(r)/2^m\ge r/4^m>30$. For $m\le7$ use $r\ge10^6$. For $m\ge8$ use the product of the first eight primes and the fact that each subsequent prime exceeds 4. Thus some reduced $v/r$ has a finite continued fraction starting with $[0;5,\ldots]$. Continue it with any infinite tail.

## 2.2. Two histories with the same observations

**Corollary to Theorem 2.** Even knowing the entire sequence of admissible sets $(I_c)_{c\ge1}$ does not in general determine either $s$ or $V$. The following two prefixes have the same last denominator $r=1{,}003{,}944$.

| Prefix | $s$ | $V=A(r-1)$ | $P_0$ | $J$ |
|:---|---:|---:|---:|---:|
| $[0;5,1,79,1,2069]$ | 485 | 1,511,365,019,359 | −1,062 | −3 |
| $[0;5,1,94,1,1745]$ | 575 | 1,511,274,710,575 | −1,062 | −3 |

Both give the following common interval. Start with

$$
 \ell_c=2c+\lfloor c/354\rfloor-2,\qquad u_c=3c-3.
$$

Add the indicated corrections to the two endpoints. All unlisted corrections vanish.

| Indices $c$ | Lower correction | Upper correction |
|:---|---:|---:|
| 1 | 3 | 3 |
| 2 | 1 | 2 |
| 3, 4 | 1 | 1 |
| 5 through 9 | 0 | 1 |
| 349 through 353, 706, 707, 1061, 1415, 1769 | 1 | 0 |

**Finite part of the proof.** Starting at $(1,5,23)$, the sums in §1.1 give the two histories. For each $1\le c<4096$ and each history, test the corrected endpoints and their exterior neighbours. Only the endpoints pass. Since the admissible set is an integer interval [4], this proves the finite claim. The 32,760 tests count the two endpoint roles separately when they coincide. The archive contains both endpoint columns for every index and a second check using qualifying windows.

**Infinite part.** For both histories $Y=1416$, $a=1$, $B=354$. Write each boundary as $N/D=kc+\beta+J_*/(gD)$, where $g$ is the least common denominator of $k,\beta$. Set $e=g/\operatorname{den}(k)$ and $h=e-(g\beta\bmod e)$. In units of $1/g$ the next larger integer is at least $h$ away. Let $h^-=e-h$ if $h<e$, and $e$ otherwise.

At $4096$ the two cross products $N_{Y\pm1}D_Y-N_YD_{Y\pm1}$ and, for each boundary, $hD-J_*$, $h^-D+J_*$ and $J_*$ have positive initial values and nonnegative forward differences through order five. These eight polynomials have degree at most five. Newton expansion proves positivity for every later integer. The quadratic $N_y-F_YD_y$ vanishes at $Y$ and is positive at both neighbours, hence at every other integer in range. The rounding margins now give the displayed $P_0,J$ and the uncorrected interval forever. In particular $w_c=c-\lfloor c/354\rfloor$ from $c=1770$ onward.

## 3. A sharp separation of period sizes

**Theorem 3.** The case $M=0$ is exactly $r=2u(u+1)$ with $u$ a positive integer. Then $Y=2u$ and $B=Y/\gcd(Y,4)$. For every other denominator,

$$
 \boxed{6B^2>Y^3},\qquad
 \liminf_{\substack{r\to\infty\\M\ne0}}\frac B{Y^{3/2}}=\frac1{\sqrt6},\qquad
 \liminf_{\substack{r\to\infty\\M\ne0}}\frac B{r^{3/4}}=\frac{2^{3/4}}{\sqrt6}.
$$

**Proof.** When $M=0$, parity forces $Y$ even and $a/B=4/Y$. Conversely $Y=2u$ satisfies the block inequalities for $r=2u(u+1)$. Now assume $M\ne0$. The integer $d=Ya-4B$ is even. Indeed for odd $Y$, $H$ is odd, so the numerator of $\lambda_r$ stays even after reduction and $a$ is even. In either parity $a^2M$ is even. The inverse identity gives

$$
 \frac{2d^2(a-d)}{aY+d}=2d(aY+a-d)-a^2M .
$$

Thus $k=d^2(a-d)/(aY+d)$ is a positive integer. With $x=d/a$ we obtain

$$
 B^2=\frac{k(Y+x)(Y-x)^2}{16x^2(1-x)},\qquad 0<|x|<1/2.
$$

For $x<0$ the product $(Y+x)(Y-x)^2$ exceeds $Y^3$ and the denominator is less than 6. For $x>0$ the denominator is less than 4 and the product exceeds $Y(Y-1/2)^2>2Y^3/3$ since $Y\ge1413$. This proves the strict bound and excludes any further case of $B=Y/\gcd(Y,4)$.

**Attaining the lower limit.** For even $\ell\ge4$ put

$$
\begin{gathered}
 b=\ell^2+1,\quad t=2b+\ell,\quad a=4b+4\ell+1,\quad Y=t(t+b),\\
 M=-2b(t+b),\qquad B=(aY+t)/4,\qquad r=(Y(Y+2)-M)/2.
\end{gathered}
$$

Then $ab=t^2+1$, $t$ is even and $a$ is odd. We have $|M|<Y$ and $M\equiv Y\bmod 2$, so the block is correct. The expression $4B=t[t(a+t)+2]$ is divisible by 4 and $\gcd(a,4B)=\gcd(a,t)=1$. Now $d=-t$, $aY+d=t^2(a+t)$ and $Y+1=b(a+t)$. These identities verify the inverse equation, hence the forward fraction, with $k=1$. As $\ell\to\infty$, $x\to-1/2$. Finally $Y/\sqrt{2r}\to1$. For $\ell=4$ this gives $r=2{,}187{,}075$ and $B=44{,}422$.

## 4. The limiting distribution of the period

**Upper envelope.** We have $B\le Y(Y^2+2Y-2)$. At $2r=Y^2+3Y$, a factor $Y$ cancels, giving strict inequality. Otherwise $H$ itself satisfies the bound. Equality requires $2r=Y^2+3Y-2$ and $G=1$. On that row an even $Y$ gives an even common factor. For odd $Y$, $H$ is odd, $\gcd(Y,2r)=1$ and $\gcd(2r-Y,2r)=1$. The only possible common factor with $Y+1$ divides 3 since $2r-Y=(Y+1)^2-3$. Thus equality holds precisely on that row with $Y$ odd and $Y\not\equiv2\bmod 3$. In particular $\limsup B/(2r)^{3/2}=1$.

**Theorem 4.** Count each integer $10^6\le r\le X$ once and let $X\to\infty$. For each prime $p$ put $T_p(0)=1$. For $i\ge1$ put

$$
 T_p(i)=\begin{cases}
 p^{-i-\lceil i/2\rceil}+p^{-2i} & p>2,\\
 2^{-1-j-\lceil j/2\rceil},\quad j=\max(0,i-2) & p=2 .
 \end{cases}
$$

The natural density of $G=g$ is

$$
 \boxed{\displaystyle \mu_g=\prod_p\big[T_p(v_p(g))-T_p(v_p(g)+1)\big].}
$$

It is positive exactly when $g\not\equiv2\bmod 4$. The normalized period $B/(2r)^{3/2}$ has limiting probability mass $\mu_g$ at $1/g$.

**Proof of the local factors.** Each $Y$ contributes the $Y+1$ integers from $Y(Y+1)/2$ through $Y(Y+3)/2$. For a fixed modulus $m$, each residue of $r$ occurs $(Y+1)/m+O(1)$ times in a full block. Summing these weights for each residue of $Y$ gives $X/m^2+O_m(\sqrt X)$ pairs per residue pair, including the error from a partial last block.

For odd $p\mid G$ the pair $(Y,r)$ modulo $p$ is $(0,0)$ or $(-1,-1/2)$. In the first case $p^i\mid G$ requires and suffices that $p^i\mid r$ and $p^{\lceil i/2\rceil}\mid Y$, since $Y(2r-Y)\equiv-Y^2\bmod p^i$ once $p^i\mid r$. In the second case require $p^i\mid Y+1$ and $p^i\mid2r-Y$. These disjoint cases give the two terms above.

For odd $Y$ the factor $G$ is odd. For $Y=2z$ we have $G=4\gcd(r(2z+1),z(r-z))$. The residual divisibility conditions are $2^j\mid r$ and $2^{\lceil j/2\rceil}\mid z$. Thus $G\equiv2\bmod4$ is impossible. The Chinese remainder theorem gives the product for any finite collection of valuations.

## 4.1. From local factors to natural density

**Controlling large primes.** Set $N=\lfloor\sqrt{2X}\rfloor$. If $p>L>2$ divides $G$, it divides $Y(Y+1)$, so $p\le N+1$. There are at most $2(N/p+1)$ candidate values of $Y$. For each, the allowable $r$ occupy one residue class modulo $p$ and contribute at most $(N+1)/p+1$ integers. Summing over all integers in place of primes bounds the exceptional count by

$$
 O\!\left(N^2/L+N\log N\right).
$$

Divide by $X$, let $X$ grow and then let $L$ grow. The contribution disappears. For the remaining finite set of primes the high powers have vanishing tails because $T_p(i)\to0$. This proves the density formula and total mass one. Every allowed product is positive since its remaining factors are $1-2/p^2$ and $\sum_p p^{-2}$ converges.

Since $H/(2r)^{3/2}\to1$, the normalized period differs from $1/G$ by a quantity tending to zero uniformly in $G\ge1$. Its accumulation points are precisely

$$
 \{0\}\ \cup\ \{1/g:g\ge1,\ g\not\equiv2\bmod4\}.
$$

Every positive point occurs as a limit by positive density. Zero is attained as a limit along $r=2u(u+1)$ and carries no probability mass. A subsequence with a positive limit has bounded $G$, hence a further subsequence with constant $G$. This finishes the proof.

**The unreduced fraction.** In particular,

$$
 \operatorname{dens}(G=1)=\frac12\prod_{p>2,\ p\ {\rm prime}}(1-2/p^2)
 \ \in\ (0.32263349,\ 0.32263415).
$$

The program rounds the partial product down and up on the grid $10^{-24}$ after each prime through $10^6$. The remaining product is at least $1-2\sum_{n>10^6}n^{-2}\ge1-2/10^6$. Enumeration of 1,517,885 residue pairs over 26 prime powers also verifies the local formulas.

| Upper endpoint $X$ | Denominators | $M=0$ | $G=1$ | Largest $B$ |
|---:|---:|---:|---:|---:|
| 1,100,000 | 100,001 | 35 | 31,965 | 3,252,748,439 |
| 2,000,000 | 1,000,001 | 293 | 322,369 | 7,992,003,999 |
| 5,000,000 | 4,000,001 | 874 | 1,289,491 | 31,600,008,079 |
| 10,000,000 | 9,000,001 | 1,529 | 2,902,482 | 89,400,010,159 |

The last row gives 32.2498% without cancellation. The smallest nonexceptional period there is 35,564 at $r=1{,}279{,}011$. The distribution along the actual convergents of the fixed algebraic GST slope remains open.

## 5. An exact starting index for the floor formula

For $[0;5,200000]$, the history is $(5,1{,}000{,}001,1{,}499{,}994{,}700{,}008)$. Here $Y=1413$, $P_0=-8{,}474{,}011{,}895$ and $J=-3$. Theorem 1 specializes to

$$
 \boxed{\displaystyle w_c=c-\left\lfloor\frac{7993142c-1993124}{2824006257}\right\rfloor
 \quad(c\ge22{,}765{,}084{,}407).}
$$

The preceding count is one smaller than this expression predicts. Each period contains 2,816,013,115 ones. The cyclic gaps between zeros are 353 in 5,566,011 cases and 354 in 2,427,131 cases. The first seven zero positions in the indicated range are as follows.

| Index | $c$ | Gap from previous zero |
|---:|---:|---:|
| 1 | 22,765,084,759 | — |
| 2 | 22,765,085,112 | 353 |
| 3 | 22,765,085,465 | 353 |
| 4 | 22,765,085,819 | 354 |
| 5 | 22,765,086,172 | 353 |
| 6 | 22,765,086,525 | 353 |
| 7 | 22,765,086,879 | 354 |

**Proof of the cutoff.** We reuse and regenerate the certificate of [1, §3.1]. With the notation of §2.2 the lower boundary has

$$
 g=5644033485199214171373,\quad e=1998590998589,\quad h=1129603115870.
$$

Its smallest upward gap occurs exactly at $c\equiv173034350\bmod B$, by solving $g(\lambda_rc+\beta)\equiv-h\bmod g$. Write $c_*=22{,}765{,}084{,}406$, which lies in this class. At $c_*$ the two neighbour cross products, the two scaled remainders $J_*$, the upper upward margin and the lower second-gap margin $(h+e)D_Y-J_{*,Y}$ all have positive initial values and nonnegative differences through order five. The same holds for $hD_Y-J_{*,Y}$ at $c_*+B$.

Consequently every later index rounds as in Theorem 1. At $c_*$ the nearest margin is strictly negative, so the lower boundary crosses one integer. The upper affine intercept is $-2500000999998/1000002000001$, which is nonintegral. Direct evaluation gives $w_{c_*}=22{,}700{,}649{,}509$ and $w_{c_*+B}=25{,}516{,}662{,}625$. Their difference exceeds $B-a$ by one. The generic doubling test gives the larger sufficient index 34,359,738,368.

## 6. The exact threshold at rank 63

**Theorem 5.** $K(63)=2275$, an increase of 36 arms from $K(62)=2239$ [1, Theorem 4].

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

| **$s$** | **Pairs $(j,N_j)$** | **$s$** | **Pairs $(j,N_j)$** |
|---|---|---|---|
| 4 | $(2,-12),(3,-48)$ | 7 | $(4,320),(5,600)$ |
| 5 | $(3,54)$ | 8 | $(4,120),(5,1800),(6,2304)$ |
| 6 | $(3,12),(4,128)$ |  |  |

**Boundary witnesses.** The all-span binomial moments [1, §6] give the following exact rankings. The strict prefix counts the longest spans already in their required places. The archive includes the reduced rational differences $|E_{62}|-|E_{D-2}|$.

| Arms | Spans tested | $D-62$ | Candidate rank | Span-two rank | Strict prefix |
|---:|---:|---:|---:|---:|---:|
| 2,267 | 2,263 | 2,201 | 64 | 63 | 62 |
| 2,269 | 2,265 | 2,203 | 64 | 63 | 62 |
| 2,271 | 2,267 | 2,205 | 64 | 63 | 62 |
| 2,273 | 2,269 | 2,207 | 64 | 63 | 62 |
| 2,275 | 2,271 | 2,209 | 63 | 64 | 63 |
| 2,277 | 2,273 | 2,211 | 63 | 64 | 63 |
| 2,279 | 2,275 | 2,213 | 63 | 64 | 63 |

Direct sums agree with binomial moments on all 15,883 spans. Failure at 2,273 gives the lower bound. The scan proves success at 2,275. The certificate starts at 2,277 and overlaps the last two rows.

## 7. A certificate from 2,277 arms onward

In Sections 7 and 8, $q$ denotes a span offset. Fix $q=62$ and $m\ge1138$. We must prove $E_0>E_1>\cdots>E_q>0$ and $E_q>|E_{2m-s}|$ for every $4\le s<2m-q$. Write $(x)_i$ for the falling factorial, with $(x)_0=1$.

**A fixed offset.** For $0\le p\le q$, set $s=2m-p$ in §6 and substitute $j=m-i$. Only $0\le i\le\lfloor p/2\rfloor$ can contribute. Now $a=p-2i$ and complementing the three binomials gives lower indices $a-2,a-1,a$. The binomial $\binom mj$ becomes $\binom mi$. Each term of $N$ is polynomial in $m$ of degree at most $i+3+a\le p+3$. Since $(2m)_{p+3}=p!B$ at this offset, the formula of [1, §7] gives

$$
L_p=(2m+p)^4(2m)_{p+3},\qquad P_p=4mL_p E_p,\qquad \deg P_p\le p+8.
$$

Thus $P_q$ is recovered exactly from 71 consecutive integer arguments beginning at 1138. All denominators are positive on the ray.

**Adjacent comparisons.** For $0\le p<62$, a common denominator for $E_p-E_{p+1}$ is

$$
4m(2m)_{p+4}(2m+p)^4(2m+p+1)^4.
$$

Both cleared polynomials have degree at most $p+13$. Interpolate the numerator, cancel common linear factors and write $m=1138+y$. In every one of the 62 pairs, numerator and denominator have positive constant terms and all remaining coefficients are nonnegative. This proves strict signed order down to $E_q$.

**Comparing both signs.** Put $L=L_q$, $P=P_q$ and $X=(2m-s)_q$. For $4\le s\le2m-q$, multiplication by $4mLw^4BX>0$ turns $E_q\pm E_{2m-s}$ into

$$
V_\pm=X\left[Pw^4 B\ \pm\ L(UB-4mw^4N)\right]=\sum_j c_j^\pm(s)\binom mj.
$$

The multipliers of $B$ and $N$ have total degree at most $\nu=2q+12=136$ in $m,s$. When computing a row, multiplying by $Am+C$ replaces the coefficient $c_j$ by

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

For $B$ the remaining factor has degree three. For $N$, division by the shifted binomial leaves a numerator of degree at most six over $(j-\ell-1)_3$, which cancels against $(j-1)_{\nu+3}$. The falling factorials vanish outside the original support. In either case the total degree is at most $3\nu+6=414$.

At each base take mixed forward differences of orders $(i,k)$ with $i+k\le414$. These $\binom{416}{2}=86{,}320$ entries per sign are all coefficients of the Newton expansion in the products $\binom{a-a_0}i\binom{b-b_0}k$. The products are nonnegative at integer points in the quadrant.

| **Base $(a_0,b_0)$** | **Sign** | **Positive** | **Zero** | **Negative** |
|---|---|---|---|---|
| $(0,600)$ | $+$ | 61,773 | 24,547 | 0 |
| $(0,600)$ | $-$ | 61,422 | 24,898 | 0 |
| $(1200,-136)$ | $+$ | 82,713 | 3,607 | 0 |
| $(1200,-136)$ | $-$ | 82,650 | 3,670 | 0 |

The 345,280 mixed differences are nonnegative. At the first base the first positive horizontal orders are 62 for plus and 63 for minus. For even $s$ choose $a=62,64$ respectively, and for odd $s$ choose 63 for both signs. Plus is needed for $2m-s\ge62$ and minus for $2m-s\ge63$. By parity $a\le2m-s$, so $j=(s+a)/2\le m$ and $b=(s-a)/2\ge600$. The positive horizontal term makes the selected coefficient strictly positive.

**Remaining spans.** For $4\le s\le2397$ put $m_0=\max(1138,\lceil(s+62)/2\rceil)$. Of 4,788 signed rows, 3,718 have nonnegative coefficients. For the other 1,070, Vandermonde translation gives nonnegative coefficients $\sum_j c_j^\pm(s)\binom{m_0}{j-i}$ in the basis $\binom{m-m_0}i$. Only 92 minus rows vanish at the base, all at $s=2m_0-62$ with positive first difference. All other base values are positive.

At equality of spans, plus proves $2E_q>0$. Below the endpoint both signs are strict. This completes the proof of Theorem 5.

## 9. Shortest chains for every 161-arm pool

Number the leaves modulo 161. The allowed arcs comprise the directed rim, both hub spokes at each leaf and a fixed pool $S$ of optional directed arcs between distinct leaves, excluding rim arcs. A state is a spanning inclusion-minimal strongly connected subgraph. A move changes the state, deletes at most two arcs and may add allowed arcs simultaneously. The initial state consists of the rim and the two spokes at a prescribed leaf $b$. The target consists of all spokes. We count sequences of states.

**Theorem 6.** For every starting leaf and every one of the $2^{25599}$ pools the distance is 81 moves. Put $C_0=160!/2^{80}$. If $w(u,v)$ counts shortest chains using $u\to v$ at start zero, the number of shortest chains is

$$
N_b(S)=3C_0+\sum_{(u,v)\in S}w\big((u-b)\bmod161,(v-b)\bmod161\big).
$$

**Proof.** Each of the 161 rim arcs must be deleted, requiring at least 81 moves. The empty-pool construction attains this bound, with exactly $3C_0$ chains [5, Theorem 1]. A shortest chain has 162 deletion slots. Each optional arc introduced must be removed by the end, so at most one can occur, once introduced and once removed. Inclusion-minimality depends only on the arcs present. The chains using a given optional arc therefore remain exactly the same in every pool containing it. Add the disjoint classes and rotate the labels to start zero [5, Theorem 2].

**Timing counts.** There are $161\cdot159=25{,}599$ optional arcs. For each, the introduction and removal times satisfy $1\le i<j\le81$, giving $\binom{81}{2}=3240$ bins. The timing formulas [1, §9 and the references there] assign one profile to each family and span. For an incident arc use span $(v-u)\bmod161$, otherwise $|v-u|$. The weight is the sum of its profile. Positive and zero counts include labelled arc multiplicities at start zero. First separate arcs incident with zero. Among the rest, forward arcs have $u<v$. A backward arc makes one contact for each true condition $u=160$ and $v=1$. Zero contacts give the interior family.

| Family | Arcs | Profiles | Positive bins | Zero bins |
|:---|---:|---:|---:|---:|
| Start-incident | 318 | 159 | 12,800 | 1,017,520 |
| Forward | 12,561 | 158 | 40,685,079 | 12,561 |
| Interior backward | 12,403 | 157 | 39,193,480 | 992,240 |
| One boundary contact | 316 | 158 | 360,240 | 663,600 |
| Both boundary contacts | 1 | 1 | 80 | 3,160 |
| **Total** | 25,599 | 633 | 80,251,679 | 2,689,081 |

The empty pool gives $3C_0$. For the singleton $b\to b+2$ the count is $3C_0+C_0/12720$. Allowing all optional arcs gives the reduced ratio

$$
\frac{N_b(S_{\rm full})}{C_0}=\frac{1401383010813749679638832109750516752705380217110229227639618235274081}{83054739898293248756275279249973660323961252825480816557009260000}.
$$

## 9.1. Reconstructing the labelled counts

Here are the timing rules used for the numerical specialization of [1, §9]. Let $x_{ij}$ denote $2^{80}$ times the count at introduction $i$ and removal $j$ for one arc of span $d$. Write $L_t=162-2t$ and $f(n,k)=(n)_k$ for $0\le k\le n$, zero otherwise. Empty sums vanish. For each family $w(u,v)=2^{-80}\sum_{i<j}x_{ij}$.

**Start-incident.** Only $i=1$ contributes. With $k=2(j-2)$,

$$
 x_{1j}=2(158-k)!\,f(d-2,k).
$$

In particular $d=2$ leaves only $j=2$, giving $2\cdot158!/160!=1/12720$ after division by the baseline $C_0$.

**Forward.** For the first row sum over $0\le t\le j-3$ with $2t\le d-2$. For later introductions the count is constant along the row.

$$
 x_{1j}=4\sum_t f(d-2,2t)(157-2t)!,\qquad
 x_{ij}=(16(81-i)-4)\,157!\quad(i>1).
$$

**Two boundary contacts.** Only $i=1$ contributes, with $x_{1j}=4\cdot159!$.

**One boundary contact.** Write $U_j=f(L_j,d-1)$ and $V_t=f(L_t,d)+2(t-2)(d-1)f(L_t-1,d-2)$. Then

$$
 \begin{aligned}
 x_{1j}&=2d(158-d)!\left[(159-d)U_j+2\sum_{t=2}^{j-1}V_t\right],\\
 x_{ij}&=4d(158-d)!\,U_j\qquad(i>1).
 \end{aligned}
$$

**Interior backward.** The first row vanishes. For $i>1$, put $z=L_i-1$, $P=f(157,d)$ and $B_i=4(P-f(z,d))+8z(P-f(z-1,d))$. Then

$$
 \begin{aligned}
 T_{it}&=2f(L_t,d)+(d-1)(4(t-i)-3)f(L_t-1,d-2),\\
 x_{ij}&=(157-d)!\left[B_i+8d(158-d)U_j+8d\sum_{t=i+1}^{j-1}T_{it}\right].
 \end{aligned}
$$

For $i\ge2$ the difference $x_{i,j+1}-x_{ij}$ is affine in $i$ at fixed $j$. The archive stores the first row, diagonal $j=i+1$, differences at $i=2$ and slopes. The decoder recovers each later row by addition. All 2,050,920 decoded integers agree with the formulas.

## 10. Reproducing the calculations

Run **python -B verify.py** in the extracted directory with 64-bit Python 3.10 or later and Node.js 18 or later. The Windows launcher limits the process tree to 27,500,000,000 bytes. The recorded runs used Linux. The two routes share mathematical inputs.

**Intervals and periods.** The tests cover 156 prefixes, 7,020 endpoint pairs, 3,120 zero positions, 5,082 widths for the seven inverse examples and 2,500 consecutive widths in §5. The sharpness construction is tested at 1,005 parameters. All 9,000,001 integer denominators in §4.1 pass the inverse, separation and equality checks. The two histories in §2.2 also have separate tail certificates.

**Rank and timing.** The full run regenerates the 62 adjacent comparisons, both quadrants and the 4,788 signed rows. For the translated rows, add a power of two $C>\max_j|c_j|$ and convolve with the reversed binomial row. A radix exceeding $2C\,2^{m_0}$ prevents carries. Subtract the known offsets. Both 159-arm tables match [1] byte for byte. The direct Node.js stream and decoded Python stream each contain 82,940,760 data rows and 21,758,131,922 bytes including the header. Their common SHA-256 is

    ec02c9b5555b5f80de8348ebc490574c7773703e1288cf73ae7174bea2e889c4

## References

[1] Okino, K. (2026). Generative Structural Theory v2.112 — Admissible Counts after Partial Quotient One, Optimal Three-Digit Coding of Arbitrary Nonnegative Integer Sequences, and Shortest-Chain Counts for Every 159-Arm Pool. Zenodo. DOI 10.5281/zenodo.24833138

[2] Okino, K. (2026). Generative Structural Theory v2.111 — Admissible Continuations after Partial Quotient Two, the Sharp Threshold 3/32, Realization of Arbitrary Five-Symbol Sequences, and Shortest-Chain Counts for Every 157-Arm Pool. Zenodo. DOI 10.5281/zenodo.24833092

[3] Okino, K. (2026). Generative Structural Theory v2.110 — Two Successive Partial Quotients for Simultaneous Record Runs, Eventual Admissibility at Algebraic Slopes, Binary Coding, and Shortest-Chain Counts for Every 155-Arm Pool. Zenodo. DOI 10.5281/zenodo.24802417

[4] Okino, K. (2026). Generative Structural Theory v2.109 — Admissible Next Partial Quotients for Simultaneous Upper and Lower Record Runs, a Sharp Asymptotic Bound on Their Number, and Shortest-Chain Counts for Every 153-Arm Pool. Zenodo. DOI 10.5281/zenodo.24802373

[5] Okino, K. (2026). Generative Structural Theory v2.37. Counting Shortest Chains on Odd Unit-Arm Stars, with Exact Weights for Seven and Nine Arms. Zenodo. DOI 10.5281/zenodo.24575476

© 2026 Koji Okino · [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/).

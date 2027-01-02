# Generative Structural Theory v2.109 — Admissible Next Partial Quotients for Simultaneous Upper and Lower Record Runs, a Sharp Asymptotic Bound on Their Number, and Shortest-Chain Counts for Every 153-Arm Pool

Koji Okino · SD Lab LLC · 2026-12-05 · ORCID 0009-0003-9273-9813  
DOI 10.5281/zenodo.24802373

**Abstract.** Between successive convergent denominators, strict upper and lower records of a quadratically normalized cumulative count each form at most two runs. We fix the continued-fraction prefix and ask which next partial quotients allow a window attaining both bounds. They form a finite integer interval, possibly empty. Its endpoints take a constant number of arithmetic operations. For prefixes beginning with 5, the sharp upper limit of the number of admissible choices divided by the current denominator is $25/1794$. Along every fixed infinite continued fraction in this class the ratio tends to zero. Among 223 blocks of the GST slope, 218 admit a choice and 33 admit the actual digit. We also prove $K(59)=2131$ and give shortest-chain counts for every fixed pool on 153 arms.

## 1. Which digits permit two runs of each kind?

On a star with $2m+1$ unit arms, order the interior backward-chord spans $1,\ldots,D$, $D=2m-3$, by decreasing absolute error (§4). Let $K(r)$ be the least odd size from which the $r$ longest spans permanently occupy the first $r$ places in order from longest to shortest, with every required comparison strict. The increments eventually take the values 36 and 38. Encode them by 0 and 1.

Starting at any rank, read overlapping words of length $h$. Each time a new word appears, record how many increments have been read. There are $h+1$ recurring words [7]. Let $S(h)$ count distinct vectors of discovery times with positive limiting frequency over starts, ignoring word identities. Put
$$
 A(0)=0,\qquad A(H)=\sum_{h=1}^H S(h),\qquad B(H)=A(H)/H^2 .
$$
On $[L,R]$, initialize both records at $B(L)$. Each later value strictly above or below all preceding values since $L$ sets an upper or lower record. A run is a maximal string of consecutive record positions of one kind. Ties and $L$ are excluded.

In a denominator block $[q,Q-1]$ each kind has at most two runs [8]. A window qualifies if it lies in the block and attains both bounds. For example, when $q=100$, the actual next digit 2 fails. Only 8 and 9 work. At $q=1216$, only 2 works and it is the actual digit. We explain how a change in one digit controls the two rises and the intervening low.

## 2. The count law and the decreasing tail

The GST slope is $\alpha=(\lambda-36)/2=0.1899668618192\ldots$, where $\lambda$ is the unique positive root of
$$
 f(X)=X^6-30X^5-232X^4-2X^3-61X^2-24X-4 .
$$
We also apply the count law [2, Theorem 1] to every finite continued-fraction prefix $[0;5,\ldots]$. The digits are a specified list, so a terminal 1 is retained. This defines a family of sequences without assuming a graph realization at each slope. Fix the last two denominators $p<q$ and $T=A(q-1)$. For each positive integer $a$ put $Q=aq+p$. Earlier counts stay fixed. Call $a$ admissible if some $q\le L<R<Q$ qualifies. Write $C(p,q,T)$ for the number of such choices.

The initial block $[1,4]$ has counts $5,6,7,5$. For $q>1$ the last count is $S(Q-1)=Q$. On $q\le h\le Q-2$, the count for $a=1$ is $Q+q-2$. For $a\ge2$ it is
$$
 S(h)=\begin{cases}
 Q+h-2 & q\le h\le q+p-2,\\
 Q+h-1-(q-1)\mathbf1_{\{q\mid h+1-p\}} & q+p-1\le h\le Q-q-1,\\
 2Q-q-2 & Q-q\le h\le Q-2 .
 \end{cases} \tag{1}
$$
Empty ranges contribute zero. With affine counts $S(h)=sh+c$ on $l<h\le u$, we have $2A(h)=sh^2+vh+w$ on $[l,u]$, with $v=s+2c>0$. The derivative of $B$ is $-(vh+2w)/(2h^3)$. Each piece rises then falls, allowing a missing side or one tie at the peak. The final step decreases since $S(h)\ge h+1$ implies $(2Q-3)B(Q-2)>Q$. This excludes $a=1$.

**Tail estimate.** For $a\ge2$ put $n=q+p-2$, $t=n+1$. The first piece ends at $n$. The second begins at $t$ and has affine counts on $t<h\le2q-1$. We verify strict decrease from $2q-1$ onward for the whole family. It suffices to prove
$$
 J_h=2(2h-1)A(h-1)-2(h-1)^2S(h)>0\qquad(h\ge2q).
$$
For $a\ge3$ and $2q\le h\le Q-q$, at most $(h-1)/q$ exceptions before $h$ lower the line $Q+i-2$ by at most $q-2$ each. Thus $2A(h-1)\ge(q-1)(q+2)+(h-q)(2Q+h+q-5)-2(h-1)$. Using $S(h)\le Q+h-1$, $u=h-2q$ and $v=Q-2q$ gives
$$
 \begin{aligned}
 J_h\ge{}&(4q+2v-9)u^2+(8q^2+4qv-20q+2v+1)u\\
 &+(6q-2)v-8q+2>0 .
 \end{aligned}
$$
For $a=2$ and $p\ge2$, sum (1) with $2T\ge(q-1)(q+2)$ to get $J_{2q}\ge4q(q^2-p^2)+p^2+(8q-3)p+13q^2-9q+2>0$. For $a=2$ and $p=1$ only the final step remains at $2q$. Once the count is constant, decrease persists by the derivative test. The final step completes the proof.

## 2.1. Two strict comparisons suffice

The initial block is decreasing. If $p\le2$, the first piece offers no upper record after a start in the block. Assume $p\ge3$ and $a\ge2$. Write
$$
 d=q-p,\qquad M=B(n),\qquad V=B(t),\qquad S=S(n)=Q+n-2 .
$$

**Lemma.** A digit is admissible exactly when
$$
 \boxed{B(n-1)>V,\qquad \max_{2\le y\le d+1}B(n+y)>M.} \tag{2}
$$
For each admissible digit the window $[n-1,Q-1]$ qualifies.

**Proof.** The preceding block has counts at least $q$. Hence $T\ge(q-p)q+(p-1)(p+2)/2$. Summing (1) gives
$$
 2(A(n)-T)=(p-1)(2Q+q+n-4),\qquad A(n)-n^2\ge p^2+q-2 .
$$
In particular $M>1$. If $B(n)\le B(n-1)$, then $S\le(2n-1)M$. The next counts are $S+3-q$ and at most $S+3$. Both are strictly below $(2h-1)M$ at their respective indices, and subsequent counts rise by at most one per step through $2q-1$. Summation and the tail estimate preclude any later value above $M$. Two upper runs would then be impossible.

Thus two upper runs require strict increase through $n$, with $L<n$. The first lower run must start at $t$ because the second piece has only one peak and must exceed $M$ before its descent. This forces $B(n-1)\ge B(L)>V$. Since $n+d+1=2q-1$, (2) is necessary. Conversely the second test forces the last rise, and the first gives the low at $t$ for $L=n-1$. It remains to show that the final descent crosses below $V$.

Put $E=Q-1$, $U=A(E)-A(t)$. The first test gives $4nV>2S+3-q$ by comparing the two-step increment with $t^2-(n-1)^2$. Summing (1) gives
$$
 2(A(E)-T)=3Q^2-2Qq-2q^2-7Q+6q+2a+4 .
$$
With $z=a-2$, substitution of $A(t)=A(n)+S+3-q$ yields
$$
 \begin{aligned}
 &(2S+3-q)(E^2-t^2)-4nU\\
 &\quad=2q^3z^3+(2pq^2+7q^3+3q^2)z^2\\
 &\qquad +(2pq^2+12pq-4p+6q^3+20q^2-22q+8)z\\
 &\qquad +4p^2+2pq^2+14pq-16p+3q^3+11q^2-22q+16>0 .
 \end{aligned}
$$
Consequently $U<V(E^2-t^2)$, giving $B(E)<V$. This last implication uses the complete block. A prescribed earlier cutoff still needs its own descent test.

## 2.2. Computing both endpoints

**Theorem 1.** The admissible partial quotients form the empty set or one finite integer interval $[a_-,a_+]$. Given $p,q,T$, its endpoints take $O(1)$ arithmetic operations, counting integer square root, floor division and comparison at unit cost. This excludes bit costs and construction of the prefix. As the admissible digit increases, the set of possible starts can only shrink.

**Upper endpoint.** The first comparison in (2) is $F(a)>0$, where
$$
 F(a)=4n(A(n)-S)-(n-1)^2(2S+3-q).
$$
Its forward difference is $-2q(nd+1)$. Since all values are integers,
$$
 a_+=2+\left\lfloor\frac{F(2)-1}{2q(nd+1)}\right\rfloor .
$$
If $a_+<2$ the set is empty. The subtraction of one excludes equality.

**Lower endpoint.** For $2\le y\le d+1$ let $G_y(a)=n^2A(n+y)-(n+y)^2A(n)$. The second comparison asks whether any $G_y(a)>0$. From (1),
$$
 A(n+y)-A(n)=yS+3-q+
 \begin{cases}2(y-1)&a=2,\\ (y-1)(y+4)/2&a\ge3.\end{cases}
$$
For $a\ge3$ the forward difference of $G_y$ is $qy\{nd-(p-1)y\}$. The expression in braces is at least $d(q-1)-(p-1)>0$. The step from 2 to 3 is at least this large after multiplication by $qy$. Thus recovery persists once it occurs.

For $a=2$, $G_y$ is a concave quadratic in $y$. Test the floor of its vertex $[n^2(S+2)-2nA(n)]/[2A(n)]$ and the next integer, clipping both to the feasible range. Success gives $a_-=2$. Otherwise put $S_0=p+n-2$, $A_0=T+(p-1)(2p+q+n-4)/2$. For $a\ge3$,
$$
 \begin{aligned}
 P(y)&=(2A_0-n^2)y^2+[4nA_0-(2S_0+3)n^2]y+2(q-1)n^2,\\
 D(y)&=2qy\{nd-(p-1)y\},\qquad 2G_y(a)=aD(y)-P(y).
 \end{aligned}
$$
Hence $a_-=\max(3,1+\lfloor\min_y P(y)/D(y)\rfloor)$. The derivative numerator $P'D-PD'$ has degree at most two. Test both endpoints and the integers bracketing each real root. For a quadratic, using the integer square root of the discriminant changes either root by less than one. Test offsets $-1,0,1,2$ from the resulting floor, keeping feasible points. A linear equation uses floor division. A constant derivative numerator needs only the endpoints. Reject if $a_->a_+$.

**Nested starts.** By the lemma the starts are exactly $q\le L<n$ with $B(L)>B(t)$. On $[q,t]$ the slope of $B(h)$ in $a$ is $q(h-q+1)/h^2$, strictly increasing up to $t\le2q-2$. Each start can therefore be lost only once.

## 3. A sharp bound across prefixes

**Theorem 2.** Over all prefixes beginning $[0;5,\ldots]$ with last denominator $q$,
$$
 \limsup_{q\to\infty}\frac{C(p,q,T)}q=\frac{25}{1794}.
$$
Along the prefixes of any one infinite continued fraction in this class, $C/q\to0$.

**Reduction to a fixed gap.** Since $S(h)\le q+h-1$ for $h<q$, we have $T\le(q-1)(3q-2)/2$. At $a=2$ the counts through $n$ in this block are below $5q$. Thus $F(2)<52q^3$ and $C\le1+26q/d$, using $n\ge q$ in the nontrivial case. Along a single expansion $d=q-p$ is at least the denominator before $p$, which tends to infinity.

To study any positive subsequential limit we may therefore pass to a fixed $d$. Eventually $q=p+d<2p$, so the last digit is 1 and the denominator before $p$ is $d$. In particular $d\ge5$ for arbitrarily large $q$, since $d=1$ here would force $p=5$. Apply the block sum in §2.1 to $[d,p-1]$, whose digit grows with $p$. The incoming sum is $O_d(1)$ and the next $d$ counts are $O(q)$ each. Hence $T=3q^2/2+O_d(q)$.

Substituting $p=q-d$ in §2.2, uniformly for $3\le a=O_d(q)$ and $2\le y\le d+1$, gives
$$
 \begin{aligned}
 F(a)/q^3&=12-4d(a/q)+O_d(1/q),\\
 G_y(a)/q^3&=y(2d-y)(a/q)-4(y+1)+O_d(1/q).
 \end{aligned}
$$
All limiting slopes are nonzero. The affine cutoffs thus differ by $O_d(1)$ in $a$ from their leading terms. Rounding and testing 2 separately preserve this error. Writing $[x]_+=\max(x,0)$ gives
$$
 C=q c_d+O_d(1),\qquad c_d=\left[\frac3d-\min_{2\le y\le d+1}\frac{4(y+1)}{y(2d-y)}\right]_+ . \tag{3}
$$
Positivity requires $3y^2-2dy+4d<0$. This is impossible for $d\le12$ and holds at $y=4$ for $d>12$.

**The two candidates.** For $d\ge216$, $c_d\le1/72$. Otherwise $c_d>1/72$ requires
$$
 -2d^2+(144+y-288/y)d-216y>0 .
$$
The discriminant requires $H(y)=(144+y-288/y)/\sqrt y>\sqrt{1728}$. On $[2,5]$ and $[7,216]$ its maximum is among $5,7,216$, since $H'$ has the sign of $y^2-144y+864$. Each of those three values has square below 1728. Only $y=6$ remains, giving $-2(d-24)(d-27)>0$. Thus only 25 and 26 can beat $1/72$.

## 3.1. Attaining the bound and testing the GST digits

At $d=25,26$ only $y=6$ beats the comparison level. The respective widths are $23/1650$ and $25/1794$. The larger one is impossible here. Every convergent after the leading zero lies in $[1/6,1/5]$, and the only fraction in this interval with denominator 25 is $5/25$, which is not reduced.

The prefixes $[0;5,5,k,1]$ have $p=26k+5$ and $q=26k+31$. They realize $d=26$, with lower and upper endpoint slopes $7/69$ and $3/26$ in $q$. Their difference is $25/1794$, proving sharpness. For $k\ge2$ the block sums give $T=1014k^2+950k+988$.

| $k$ | $q$ | $a_-$ | $a_+$ | $C$ |
|---:|---:|---:|---:|---:|
| 10 | 291 | 24 | 28 | 5 |
| 100 | 2,631 | 261 | 297 | 37 |
| 1,000 | 26,031 | 2,635 | 2,997 | 363 |
| 1,000,000 | 26,000,031 | 2,637,679 | 2,999,997 | 362,319 |

**The GST prefix.** Select all 223 blocks with $q\le10^{100}$. We include the fixed initial block as a failure. At each other block we change only its next digit, keeping the actual history. Each trial uses the full block through $aq+p-1$, even when this exceeds the selection cutoff.

| $q$ | Actual digit | Admissible digits | Actual outcome |
|---:|---:|---:|---|
| 100 | 2 | 8–9 | Below |
| 279 | 4 | 2 | Above |
| 1,216 | 2 | 2 | Inside |
| 2,711 | 1 | 2–3 | Below |
| 3,927 | 1 | 4–5 | Below |
| 6,638 | 4 | 3 | Above |

At $(p,q,T)=(79,100,11120)$ both choices require $L=176$. The end ranges are $[191,878]$ for 8 and $[194,978]$ for 9. At $q=1216$ the actual digit gives the first qualifying rectangle of [1], with $1487\le L\le1492$ and $1614\le R\le2710$. This gives $6\cdot1097=6582$ windows.

**Census.** Five blocks admit no digit, 109 admit exactly one and 109 admit several. The 218 nonempty intervals give 842 pairs of prefix and digit. The actual digit lies below 124 intervals, inside 33 and above 61. The largest interval, at block 214, has 144 choices from 285 to 428, while the actual digit is 50.

The 33 successes agree with [1]. These counts describe a finite search. The limit along a fixed expansion concerns the number of available choices relative to $q$. It leaves open whether the GST digits themselves succeed infinitely often.

## 4. The exact threshold at rank 59

**Theorem 3.** $K(59)=2131$, an increase of 36 arms from $K(58)=2095$ [1, Theorem 3].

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

**Boundary witnesses.** The all-span binomial moments [4, §7] give the following exact rankings. The strict prefix counts the longest spans already in their required places. The archive includes the reduced rational differences $|E_{58}|-|E_{D-2}|$.

| Arms | Spans tested | $D-58$ | Candidate rank | Span-two rank | Strict prefix |
|---|---|---|---|---|---|
| 2,123 | 2,119 | 2,061 | 60 | 59 | 58 |
| 2,125 | 2,121 | 2,063 | 60 | 59 | 58 |
| 2,127 | 2,123 | 2,065 | 60 | 59 | 58 |
| 2,129 | 2,125 | 2,067 | 60 | 59 | 58 |
| **2,131** | **2,127** | **2,069** | **59** | **60** | **59** |
| 2,133 | 2,129 | 2,071 | 59 | 60 | 59 |

Failure at 2,129 gives the lower bound. The scan proves success at 2,131. The certificate starts at 2,133, overlapping the last row.

## 5. A certificate from 2,133 arms onward

In Sections 5 and 6, $q$ denotes a span offset. Fix $q=58$ and $m\ge1066$. We must prove $E_0>E_1>\cdots>E_q>0$ and $E_q>|E_{2m-s}|$ for every $4\le s<2m-q$. Write $(x)_i$ for the falling factorial, with $(x)_0=1$.

**A fixed offset.** For $0\le p\le q$, set $s=2m-p$ in §4 and substitute $j=m-i$. Only $0\le i\le\lfloor p/2\rfloor$ can contribute. Now $a=p-2i$ and complementing the three binomials gives lower indices $a-2,a-1,a$. The binomial $\binom mj$ becomes $\binom mi$. Each term of $N$ is polynomial in $m$ of degree at most $i+3+a\le p+3$. Since $(2m)_{p+3}=p!B$ at this offset, the formula of [5, §2] gives

$$
L_p=(2m+p)^4(2m)_{p+3},\qquad P_p=4mL_p E_p,\qquad \deg P_p\le p+8.
$$

Thus $P_q$ is recovered exactly from 67 consecutive integer arguments beginning at 1066. All denominators are positive on the ray.

**Adjacent comparisons.** For $0\le p<58$, a common denominator for $E_p-E_{p+1}$ is

$$
4m(2m)_{p+4}(2m+p)^4(2m+p+1)^4.
$$

Both cleared polynomials have degree at most $p+13$. Interpolate the numerator, cancel common linear factors and write $m=1066+y$. In every one of the 58 pairs, numerator and denominator have positive constant terms and all remaining coefficients are nonnegative. This proves strict signed order down to $E_q$.

**Comparing both signs.** Put $L=L_q$, $P=P_q$ and $X=(2m-s)_q$. For $4\le s\le2m-q$, multiplication by $4mLw^4BX>0$ turns $E_q\pm E_{2m-s}$ into

$$
V_\pm=X\left[Pw^4 B\ \pm\ L(UB-4mw^4N)\right]=\sum_j c_j^\pm(s)\binom mj.
$$

The multipliers of $B$ and $N$ have total degree at most $\nu=2q+12=128$ in $m,s$. When computing a row, multiplying by $Am+C$ replaces the coefficient $c_j$ by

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

For $B$ the remaining factor has degree three. For $N$, division by the shifted binomial leaves a numerator of degree at most six over $(j-\ell-1)_3$, which cancels against $(j-1)_{\nu+3}$. The falling factorials vanish outside the original support. In either case the total degree is at most $3\nu+6=390$.

At each base take mixed forward differences of orders $(i,k)$ with $i+k\le390$. These $\binom{392}{2}=76{,}636$ entries per sign are all coefficients of the Newton expansion in the products $\binom{a-a_0}i\binom{b-b_0}k$. The products are nonnegative at integer points in the quadrant.

| Base $(a_0,b_0)$ | Sign | Positive | Zero | Negative |
|---|---|---|---|---|
| $(0,600)$ | $+$ | 54,943 | 21,693 | 0 |
| $(0,600)$ | $-$ | 54,612 | 22,024 | 0 |
| $(1200,-128)$ | $+$ | 73,367 | 3,269 | 0 |
| $(1200,-128)$ | $-$ | 73,308 | 3,328 | 0 |

At the first base the first positive horizontal orders are 58 for plus and 59 for minus. For even $s$ take $a=58,60$ respectively, and for odd $s$ take $a=59$ for both. Plus is needed for $2m-s\ge58$ and minus for $2m-s\ge59$. By parity $a\le2m-s$, so $j=(s+a)/2\le m$ and $b=(s-a)/2\ge600$. In each case the first positive horizontal term makes the selected coefficient strictly positive.

**Remaining spans.** For $4\le s\le2397$ put $m_0=\max(1066,\lceil(s+58)/2\rceil)$. Of 4,788 signed rows, 3,787 have nonnegative coefficients. For the other 1,001, Vandermonde translation gives nonnegative coefficients $\sum_j c_j^\pm(s)\binom{m_0}{j-i}$ in the basis $\binom{m-m_0}i$. Only 162 minus rows vanish at the base, all at $s=2m_0-58$ with positive first difference. All other base values are positive.

At equality of spans, plus proves $2E_q>0$. Below the endpoint both signs are strict. Combining Sections 4–6 proves Theorem 3.

## 7. Shortest chains for every 153-arm pool

Number the leaves modulo 153. The allowed arcs comprise the directed rim, both hub spokes at each leaf and a fixed pool $S$ of optional directed arcs between distinct leaves, excluding rim arcs. A state is a spanning inclusion-minimal strongly connected subgraph. A move changes the state, deletes at most two arcs and may add allowed arcs simultaneously. The initial state consists of the rim and the two spokes at a prescribed leaf $b$. The target consists of all spokes. We count sequences of states.

**Theorem 4.** For every starting leaf and every one of the $2^{23103}$ pools the distance is 77 moves. Put $C_0=152!/2^{76}$. If $w(u,v)$ counts shortest chains using $u\to v$ at start zero, the number of shortest chains is

$$
N_b(S)=3C_0+\sum_{(u,v)\in S}w\big((u-b)\bmod153,(v-b)\bmod153\big).
$$

**Proof.** Each of the 153 rim arcs must be deleted, requiring at least 77 moves. The empty-pool construction attains this bound, with exactly $3C_0$ chains [6, Theorem 1]. A shortest chain has 154 deletion slots. Each optional arc introduced must be removed by the end, so at most one can occur, once introduced and once removed. Inclusion-minimality depends only on the arcs present. The chains using a given optional arc therefore remain exactly the same in every pool containing it. Add the disjoint classes and rotate the labels to start zero [6, Theorem 2].

**Timing counts.** There are $153\cdot151=23{,}103$ optional arcs. For each, the introduction and removal times satisfy $1\le i<j\le77$, giving $\binom{77}{2}=2926$ bins. The timing formulas [4, §5 and the references there] assign one profile to each family and span. For an incident arc use span $(v-u)\bmod153$, otherwise $|v-u|$. The weight is the sum of its profile. Positive and zero counts include labelled arc multiplicities at start zero. First separate arcs incident with zero. Among the rest, forward arcs have $u<v$. A backward arc makes one contact for each true condition $u=152$ and $v=1$. Zero contacts give the interior family.

| Family | Arcs | Profiles | Positive bins | Zero bins |
|---|---|---|---|---|
| Start-incident | 302 | 151 | 11,552 | 872,100 |
| Forward | 11,325 | 150 | 33,125,625 | 11,325 |
| Interior backward | 11,175 | 149 | 31,848,750 | 849,300 |
| One boundary contact | 300 | 150 | 309,700 | 568,100 |
| Both boundary contacts | 1 | 1 | 76 | 2,850 |
| Total | 23,103 | 601 | 65,295,703 | 2,303,675 |

The empty pool gives $3C_0$. For the singleton $b\to b+2$ the count is $3C_0+C_0/11476$. Allowing all optional arcs gives the reduced ratio

$$
\frac{N_b(S_{\rm full})}{C_0}=\frac{166964764784217195552906679351926780290035477774954732775578106189}{10970712361862018884505080808819878458309423213216661086828000}.
$$

## 8. Reproduction and scope of the checks

From the extracted archive run `python -B verify.py` with 64-bit Python 3.10 or later and Node.js 18 or later. The launcher checks the manifest and runs each calculation in turn. On Windows it applies a job memory limit of 27,500,000,000 bytes. The recorded computations used Linux.

**Certifying the 223 blocks.** With $D_0=10^{256}$, integer bisection locates consecutive integers $z$ giving opposite signs of $D_0^6 f(36+2z/D_0)$. The polynomial in §2 has one sign change, hence exactly one positive root given this bracket. Both rational endpoints for $\alpha$ have the same continued-fraction digits through the first denominator above $10^{100}$. All intervening values share that prefix. The archive gives both bounds and the prefix in `data/prefix.json`. In the initial row $p=1$ is a placeholder and the first digit is fixed at 5.

**Testing the interval.** On actual histories with $q>5$, we tested every digit from 2 through the first failure of $F(a)>0$ against the rectangle algorithm [1]. The 2,074 tests produced 842 rectangles. For each, a second summation formula checked the start and end crossings. We also generated all 3,246 prefixes beginning with 5 through denominator 400. After the base prefix, we tested digits from 1 through at least 12 and two past the upper endpoint when larger. All 44,388 decisions agreed.

For 696 generated blocks with $q\le65$, $p>1$ and $a\le8$, we tracked both records at each successive endpoint. All 16,155,384 pairs agreed with rectangle membership. Exact rational comparisons of (3) for $2\le d\le215$ appear in `data/limits.tsv`. The endpoint tests include 35 distinct trials across nine members of the family in §3.1.

**Rank certificate.** Direct sums and binomial moments agree on all 12,744 spans. The certificate regenerates 58 adjacent comparisons, 306,544 mixed differences and 4,788 signed rows. For translation add a power of two $c>\max_j|c_j|$ to every coefficient. Convolution with the reversed binomial row then has entries below $2c\,2^{m_0}$. A larger radix prevents carries. Subtracting the known offsets recovers the exact signed coefficients.

**Timing data.** Five-arm enumeration checks 45 bins. The 153-arm interior check covers 149 spans and 11,175 arcs. All 1,758,526 decoded integers agree term by term with a separate implementation of the timing formulas. Both 151-arm tables from [1] were reproduced byte for byte. The direct Node.js and decoded Python streams each have 67,599,378 data rows and 16,631,932,456 bytes including the header. Their common SHA-256 is

`f697ac6441b8dc5e04826679559cb15a5d13fe44b47c1182e82db4c5a5d85f49`

## Relation to earlier work

The recurring increment words in [7] give rise to the discovery vectors counted in [2]. Their cumulative count has growth exponent two, while its quadratic normalization oscillates [3]. Reference [9] locates the extrema. Reference [8] bounds the number of record runs, and [1] classifies the corresponding observation windows.

Here the preceding history is fixed and the next partial quotient varies. Theorem 1 replaces a search over possible digits with two arithmetic cutoffs. Theorem 2 distinguishes a family of prefixes from a single infinite expansion. The extremizing prefixes have a fixed gap of 26, whereas the gaps along the GST expansion tend to infinity.

The rank and pool calculations specialize [4–6]. The first two theorems do not depend on these finite computations. The checks share mathematical inputs and were performed during preparation of this work.

## References

[1] Okino, K. (2026). Generative Structural Theory v2.108 — Classification and Rarity of Observation Windows Attaining Both Two-Interval Record Bounds for Quadratically Normalized Cumulative Counts of Full Collection Processes, and Shortest-Chain Counts for Every 151-Arm Pool. Zenodo. DOI 10.5281/zenodo.24802331

[2] Okino, K. (2026). Generative Structural Theory v2.104 — Extrema, Growth and Cumulative Counts of Full Collection Processes for Increment Patterns of the Least Stabilization Threshold, and Shortest-Chain Counts for Every 143-Arm Pool. Zenodo. DOI 10.5281/zenodo.24763604

[3] Okino, K. (2026). Generative Structural Theory v2.105 — The Growth Exponent of Cumulative Counts of Full Collection Processes, Oscillation after Quadratic Normalization, and Shortest-Chain Counts for Every 145-Arm Pool. Zenodo. DOI 10.5281/zenodo.24784789

[4] Okino, K. (2026). Generative Structural Theory v2.88. The Exact 1,367-Arm Threshold for the Thirty-Eighth-Largest Interior Backward-Chord Error and Shortest-Chain Counts for Every 111-Arm Pool. Zenodo. DOI 10.5281/zenodo.24707377

[5] Okino, K. (2026). Generative Structural Theory v2.90. Computing the Least Stabilization Threshold at Any Fixed Rank and Counting Shortest Chains for Every 115-Arm Pool. Zenodo. DOI 10.5281/zenodo.24707408

[6] Okino, K. (2026). Generative Structural Theory v2.37. Counting Shortest Chains on Odd Unit-Arm Stars, with Exact Weights for Seven and Nine Arms. Zenodo. DOI 10.5281/zenodo.24575476

[7] Okino, K. (2026). Generative Structural Theory v2.95. Finite Patterns and Frequencies of 36- and 38-Arm Increments in the Least Stabilization Threshold and Shortest-Chain Counts for Every 125-Arm Pool. Zenodo. DOI 10.5281/zenodo.24715546

[8] Okino, K. (2026). Generative Structural Theory v2.107 — A Sharp Two-Interval Bound for Upper and Lower Records of Quadratically Normalized Cumulative Counts of Full Collection Processes, and Shortest-Chain Counts for Every 149-Arm Pool. Zenodo. DOI 10.5281/zenodo.24784830

[9] Okino, K. (2026). Generative Structural Theory v2.106 — Exact Extrema and Record Values of Quadratically Normalized Cumulative Counts of Full Collection Processes, and Shortest-Chain Counts for Every 147-Arm Pool. Zenodo. DOI 10.5281/zenodo.24784807

© 2026 Koji Okino · Creative Commons Attribution 4.0 International.

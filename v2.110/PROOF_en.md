# Generative Structural Theory v2.110 — Two Successive Partial Quotients for Simultaneous Record Runs, Eventual Admissibility at Algebraic Slopes, Binary Coding, and Shortest-Chain Counts for Every 155-Arm Pool

Koji Okino · SD Lab LLC · 2026-12-05 · ORCID 0009-0003-9273-9813  
DOI 10.5281/zenodo.24802417

**Abstract.** For the GST slope, every sufficiently late denominator block admits a choice of the next partial quotient that produces two runs of upper records and two of lower records in the same window. We prove this by classifying two successive partial quotients and applying Roth’s theorem. The sharp transition for consecutive denominators occurs at $q/p^2=1/6$. At this limit any binary sequence can describe the availability of a choice. In a separate construction the digits 2 and 3 encode any sequence of actual successes. Of 1,976 GST blocks with $q\le10^{1000}$, exactly 1,971 admit a choice and 270 admit the actual digit. We also prove $K(60)=2167$ and give the shortest-chain count for every fixed pool on 155 arms.

## 1. When does a successful choice exist?

On a star with $2m+1$ unit arms, order interior backward-chord spans $1,\ldots,D$, $D=2m-3$, by decreasing absolute error (§4). Let $K(r)$ be the least odd size from which the $r$ longest spans permanently hold the first $r$ places, longest first, with strict comparisons. Its increments eventually take the values 36 and 38. Encode them by 0 and 1.

Read overlapping words of length $h$ starting at a given rank. On each new discovery, record the number of increments read. There are $h+1$ recurring words [7]. Let $S(h)$ count the distinct vectors of discovery times with positive limiting frequency over starting ranks, ignoring word identities [6]. Put

$$
A(0)=0,\qquad A(H)=\sum_{h=1}^{H}S(h),\qquad B(H)=A(H)/H^2 .
$$

In $[L,R]$, an upper or lower record strictly exceeds or falls below all earlier values of $B$ since $L$. The initial value and ties are excluded. A run is a maximal string of consecutive record positions of one kind. In a block between successive convergent denominators, each kind has at most two runs [8]. A window inside the block qualifies if both bounds are attained [9].

At $q=100$, only the next digits 8 and 9 work, while the actual digit is 2. At $q=1216$, only 2 works and it is the actual digit. Our finiteness theorem concerns the existence of a choice. Whether the GST digits themselves succeed infinitely often remains open.

## 2. Two successive partial quotients

Apply the count law [6] to every prefix $[0;5,\ldots]$, retaining any terminal 1. This defines a family of sequences without assuming a graph realization for each slope. Fix its last denominators $r<p$ and $W=A(p-1)$. Append positive integers $b,a$ in that order, giving

$$
q=bp+r,\qquad Q=aq+p,\qquad T=A(q-1).
$$

Let $I(b)$ consist of those $a$ for which some $q\le L<R<Q$ qualifies. By [1], $I(b)$ is empty or a finite integer interval. Put $C(p,q,T)=|I(b)|$ and $J=\{b\ge1:I(b)\ne\varnothing\}$.

**Theorem 1.** For $p\ge10^6$, set $w=W/p^2$, $\rho=r/p$ and

$$
X=p/6+7/3-4w-\rho,\qquad j=\lfloor X+1/2\rfloor .
$$

Then $J$ is the nonempty integer interval

$$
\boxed{J=[1+\mathbf1_{\{r<13\}},\ j-1+\mathbf1_{\{2\in I(j)\}}]\cap\mathbb Z.} \tag{1}
$$

One test at $(j,2)$ suffices. Section 2.2 evaluates it without a square root. We give a sufficient cutoff for $p$ and leave its optimal value open.

**Counts and sums.** The first four counts are $5,6,7,5$. For $q>1$ we have $S(Q-1)=Q$. On $q\le h\le Q-2$ the value is $Q+q-2$ if $a=1$. For $a\ge2$ it is

$$
S(h)=\begin{cases}
Q+h-2 & q\le h\le q+p-2,\\
Q+h-1-(q-1)\mathbf1_{\{q\mid h+1-p\}} & q+p-1\le h\le Q-q-1,\\
2Q-q-2 & Q-q\le h\le Q-2 .
\end{cases}
$$

For $h<p$ use $h+1\le S(h)\le p+h-1$. Hence $(p-1)(p+2)\le2W\le(p-1)(3p-2)$ and $1/2\le w\le3/2$. The same bounds hold for $T,q$. Summing the preceding block gives

$$
T-W=\begin{cases}
q^2-p^2-p-2r+2 & b=1,\\
(3q^2-2qp-2p^2-7q+6p+2b+4)/2 & b\ge2 .
\end{cases}
$$

**Record comparisons.** Set $d=q-p$, $n=q+p-2$, $S=S(n)=Q+n-2$ and $A=A(n)=T+(p-1)(2Q+q+n-4)/2$ for $a\ge2$. Write $M=A/n^2$, $g=nS-2A$, $z=g/n$. Reference [1, §§2.1–2.2] excludes $a=1$. For $a\ge2$ its two tests are $B(n-1)>B(n+1)$ and $B(n+y)>M$ for some integer $2\le y\le d+1$. Equivalently,

$$
z<\frac{(q-3)(n-1)^2}{2n^2}-\frac{S}{n^2}, \tag{2}
$$

$$
\max_{2\le y\le d+1,\ y\in\mathbb Z}H_a(y)>0,\quad
H_a(y)=\begin{cases}
(z+2)y-My^2-q+1 & a=2,\\
(z+3/2)y-(M-1/2)y^2-q+1 & a\ge3 .
\end{cases} \tag{3}
$$

Indeed $H_a(y)=A(n+y)-(n+y)^2M$. The qualifying window can be taken as $[n-1,Q-1]$. The first comparison puts the low at $n+1$ below the starting value. The second forces a new high after this low. The final descent below $B(n+1)$ follows from the full-block sum in [1, §2.1].

## 2.1. The lower endpoint and the interior

The preceding block has counts at least $q$, so $T\ge(q-p)q+(p-1)(p+2)/2$. Substitution gives $A-n^2\ge p^2+q-2$ and $M>1$ [1, §2.1]. Thus (3) forces $z>0$, since for $z\le0$ even the larger quadratic in (3) is negative on the test range. For fixed $b$, $z$ increases by $qd/n$ per unit increase of $a$. Write $z_i=z|_{a=i}$ and let $g_0$ denote the affine extrapolation to zero. Substitution gives

$$
\begin{aligned}
g_0&=-2T-p^2+pq+p+q^2-4q+2\ge-2q^2-4q,\\
nz_2&=\begin{cases}
q(q-p)-(2w-1)p^2-p-2 & b=1,\\
pq-(2w-1)p^2-5p+3q-2b-2 & b\ge2 .
\end{cases}
\end{aligned}\tag{4}
$$

**Case 1.** Suppose $q\le5p/2$ and $d\ge13$. In (4), $p/q>1/2$ for $b=1$ and $p/q<1/2$ otherwise. Both cases give $z_2\le q/3+4$. Choose the largest integer $a\ge2$ with $z\le q/2-4$. Since $aqd=nz-g_0$, we have

$$
q/2-4-qd/n<z\le q/2-4,\qquad aq\le(3q^2+4q)/d .
$$

Now $d\le3q/5$ implies $qd/n<0.43q$ and $z>0$. We have $S\le(3q^2+4q)/d+3q$ and $n\ge q$, so $S/n^2<1$. The right side of (2) exceeds $q/2-4$. Also

$$
M=\frac{S-z}{2n}\le\frac{3q}{4d}+3,\qquad
\frac{3q^2}{2nd}-\frac{3q}{4d}=\frac{3q(d+2)}{4nd}.
$$

The first quadratic in (3) bounds both cases from below. If $d\le q/100$, use $y=4$ to get $H_a(4)>q-12q/d-4qd/n-55>0$, using $d/n<0.0051$. Otherwise $M\le78$ and $z>0.07q-4$. The feasible choice $y=24$ gives $H_a(24)>0$.

**Case 2.** If $d<13$, then $b=1$ and $d=r$. The possible $r$ are $5,6,11$. Indeed $r=1$ forces $p=5$, and the reduced fractions in $[1/6,1/5]$ with denominator at most 12 are $1/6,2/11,1/5$. The digit leading to $p$ is at least 2, so the sum on $[r,p-1]$ gives $2W\ge3p^2-2pr-2r^2-7p$. By (4), $-g_0\ge2q^2-80q$.

A successful digit would give $0<z<q/2$. Since $n=2q-r-2$, we get $M\ge a/4=(nz-g_0)/(4qr)\ge(q+z)/(2r)-22$. The real maximum of the larger quadratic gives

$$
H_a(y)\le\frac{r(z+3/2)^2}{2(q+z-45r)}-q+1
\le\frac{11(q/2+3/2)^2}{2(3q/2-495)}-q+1<0.
$$

The fraction increases in $r$ and $z$ on this range. This contradiction settles the lower endpoint.

**Case 3.** For $5p/2<q\le p^2/12$ take $a=2$. By (4), $z_2<q/3+4$, so (2) holds. If $q\le100p$, (4) gives $z_2>0.14p$ and $M<3$, so $y=\lfloor p/50\rfloor$ works in (3). For $q>100p$ we get $z_2>0.97p$ and $M<1.52$. Now $y=\lfloor p/3\rfloor$ gives $H_2(y)>0$ since $0.97/3-1.52/9>1/12$ with room for rounding. Both choices lie in $[2,d+1]$.

For clarity, the lower estimates in this case follow by discarding $3q-2b-2>0$ from (4). With $k=q/p$ this gives

$$
\frac{z_2}{p}>\frac{k-2-5/p}{k+1},\qquad
M<\frac{3q+2p-4}{2(q+p-2)} .
$$

The first bound increases in $k$. At $k=5/2$ and $100$ it already exceeds the two constants used above.

## 2.2. Only one boundary value needs testing

Suppose $q\ge p^2/12$. Now $0<z_2<q/3+4$ by (4), and $qd/n>q/2$. Thus (2) holds for $a=2$ and fails for every larger digit. In this section take $a=2$. Put $R=2w-1$ and $U=g+2n$. The two quantities needed for (3) are

$$
\begin{aligned}
U&=pq+5q-2q/p-Rp^2-3p+2\rho-6,\\
A&=3q^2/2+2pq+(w+1/2)p^2-3p/2-13q/2-\rho+5+q/p .
\end{aligned}
$$

The integer test is

$$
n^2H_2(y)=-Ay^2+nUy-(q-1)n^2>0,\qquad v=\frac{nU}{2A}.
$$

The vertex satisfies $p/5<v<p/2$ by $p-20<U/q<p+6$, $1.49<A/q^2<1.51$ and $1\le n/q\le1+12/p$. Both $\lfloor v\rfloor$ and $\lfloor v\rfloor+1$ are feasible. They suffice for the test.

**Locating the transition.** Put $D=U^2-4A(q-1)$. The real maximum is $n^2D/(4A)$, and rounding to a nearest integer costs at most $A/4$. Thus $D\le0$ excludes success, whereas $D>A^2/n^2$ guarantees it. Define

$$
q_c=p^2/6+(7/3-4w)p,\qquad \Delta=q-p^2/6 .
$$

Uniformly throughout this range,

$$
\left|D/q^2-6(q_c-q)\right|\le600+576|\Delta|/p. \tag{5}
$$

To see this, write $U/q=p+5-Rp^2/q+e$, where $|e|\le39/p$ and $|5-Rp^2/q|\le19$. Squaring leaves an error below 450 after removing $p^2+10p-2Rp^3/q$. In $4A(q-1)/q^2$ the terms beyond $6q+8p$ have absolute sum below 130, using $p^2/q\le12$. Finally,

$$
|-2Rp^3/q+12Rp|=12Rp|\Delta|/q\le576|\Delta|/p .
$$

Here $10-8-12R=14-24w$, giving (5). If $h=|q-q_c|\ge p/2$, then $|\Delta|\le h+4p$ and $600+576|\Delta|/p<h$. Below $q_c$ this yields $D/q^2>5p/2>A^2/(n^2q^2)$. Above $q_c$ it yields $D<0$.

**Rounding in the first digit.** We have $q-q_c=p(b-X)$. Every $b\le j-1$ lies at least half a step below the transition and every $b\ge j+1$ at least half a step above. Combining the preceding cases leaves only $b=j$, for which $jp+r\ge p^2/12$. The single test at $(j,2)$ settles (1). In particular $j-1\ge2$, so the interval is nonempty.

Given $r,p,W$, one may compute $j$ directly by floor division,

$$
j=\left\lfloor\frac{p^3+17p^2-24W-6pr}{6p^2}\right\rfloor .
$$

The operation count is bounded independently of the prefix length. Integer bit costs and the construction of the prefix are separate.

## 3. Eventual admissibility and two binary constructions

**Theorem 2.** Along any fixed infinite expansion $[0;5,\ldots]$, let $p,q$ run over successive denominators. If $\limsup q/p^2<1/6$, then $C(p,q,T)\ge1$ eventually. If $\limsup q/p^2>1/6$, then $C(p,q,T)=0$ infinitely often. When $q/p^2\to1/6$, any prescribed binary sequence of nonemptiness is possible after a common prefix.

**Proof.** Eventually $r\ge13$. By (1) the largest successful $q=bp+r$ is $p^2/6+O(p)$ uniformly in the history. A fixed positive separation from $1/6$ on either side therefore decides availability for large $p$. At the boundary start, for example, with $[0;5,5,40000]$. At each step recompute $j$ and take $b=j-1$ for a 1 or $b=j+1$ for a 0. Replace $(r,p,W)$ by $(p,q,T)$ and repeat. In both cases $q=p^2/6+O(p)$, so the required limit holds. Section 2.2 gives $I(b)=\{2\}$ in the first case and $I(b)=\varnothing$ in the second.

**Corollary for algebraic slopes.** Let $\alpha$ be algebraic and irrational in this family. For a convergent $u/p$ followed by denominator $q$, Roth’s theorem [2] with exponent $5/2$ gives, eventually,

$$
p^{-5/2}\le|\alpha-u/p|<1/(pq).
$$

Thus $q<p^{3/2}$ and $q/p^2\to0$. Only finitely many blocks admit no choice. For GST, $\alpha=(\lambda-36)/2$, where $\lambda\in(36,37)$ is the positive root of

$$
f(X)=X^6-30X^5-232X^4-2X^3-61X^2-24X-4 .
$$

This nonintegral root of a monic integer polynomial is irrational. The conclusion applies, but gives no effective last exception.

**Theorem 3.** If $p\ge10^6$ and the last five digits leading to $q$ belong to $\{2,3\}$, then $I(b)=\{2\}$. After a common prefix any infinite binary sequence of actual successes is possible.

**Proof.** Write $s,r,p,q$ for consecutive denominators and $u=s/r$, $t=r/p$, $x=p/q$. The maps $v\mapsto1/(c+v)$ with $c=2,3$ take $[0,1]$ into $[1/4,1/2]$, then into $[2/7,4/9]$. Iterating gives $2/7\le u\le7/16$, $t\ge16/55$ and $2/7\le x\le55/126$. For the two sums ending at $r-1,p-1$, the lower-order terms are negative since $r>2s$, $p>2r$ and the digits are at most 3. Hence

$$
\frac{A(r-1)}{r^2}\le\frac32-u+\frac{u^2}2\le\frac{123}{98},\qquad
R=2w-1\le2-2t+\frac{25}{49}t^2\le\frac{43322}{29645}.
$$

By (4), $z_2/q$ and $z_3/q$ differ from $(x-Rx^2)/(1+x)$ and $(1-Rx^2)/(1+x)$ by less than $20/q$ each. In both fractions add $(-5p+3q-2b-2)/q^2$ to the numerator and subtract $2/q$ from the denominator to get the exact values.

Thus $0.06q<z_2<0.34q$ and $M|_{a=2}<3$, so (2) holds and $H_2(40)>0$. Also $Rx^2/(1-x)\le108305/219177<0.495$. The second approximation exceeds $1/2$ by more than $0.005(1-x)/(1+x)>0.001$. Therefore $z_3>q/2$ and (2) excludes all $a\ge3$.

## 3.1. Examples and the GST census

**Coding actual outcomes.** Start with 5 followed by fifteen copies of 2 after the initial zero. This gives $(p,q)=(1055907,2549185)$. For each desired outcome append 2 for success or 3 for failure. The five-digit hypothesis still holds at the next step. Induction completes the proof of Theorem 3.

| Desired outcome | 1 | 0 | 1 | 1 | 0 | 0 | 1 | 0 |
|:---|---:|---:|---:|---:|---:|---:|---:|---:|
| Next partial quotient | 2 | 3 | 2 | 2 | 3 | 3 | 2 | 3 |

Every step here admits a choice. In Theorem 2 the prescribed bit instead decides whether a choice exists at all. Both constructions vary the continued fraction within the family defined by the count law.

**Both endpoint decisions occur.** For the first prefix below $2\in I(j)$, while for the second $I(j)$ is empty. The preceding denominator $r$ also changes the lower endpoint.

| Prefix | $r$ | $p$ | $j$ | Integer interval $J$ |
|:---|---:|---:|---:|---:|
| $[0;5,200000]$ | 5 | 1,000,001 | 166,663 | $[2,166663]$ |
| $[0;5,5,40000]$ | 26 | 1,040,005 | 173,331 | $[1,173330]$ |

For the second prefix $I(1)=[105505,119997]\cap\mathbb Z$, giving 14,493 choices. Both examples have $I(2)=\{3\}$ and only the digit 2 works at the largest admissible $b$.

**Actual GST history.** Select blocks by the left denominator $q$. In each trial retain the true history through $q$ and use the entire new block ending at $aq+p-1$, even if this exceeds the cutoff. Count the fixed initial block as a failure. The pairs column sums $|I(b)|$ over histories. A hit means the actual digit belongs to the interval.

| Limit on $q$ | Blocks | Empty | One | Several | Pairs | Hits |
|:---|---:|---:|---:|---:|---:|---:|
| $10^{100}$ | 223 | 5 | 109 | 109 | 842 | 33 |
| $10^{200}$ | 404 | 5 | 213 | 186 | 1,913 | 56 |
| $10^{500}$ | 992 | 5 | 520 | 467 | 8,878 | 133 |
| $\mathbf{10^{1000}}$ | **1,976** | **5** | **1,019** | **952** | **23,758** | **270** |

The only empty cases in this range have $q=1,5,16,21,79$. Of the 1,971 nonempty intervals, the actual digit lies below the interval in 1,122 cases, inside it in 270 and above it in 579. Block 1,060 has the widest interval, from 8,211 through 12,317 inclusive. Its actual digit is 1.

In the 1,959 histories with $p\ge10^6$, the upper endpoint in (1) is $j$ in 964 cases and $j-1$ in 995. The census leaves open whether there are further empty cases.

## 4. The exact threshold at rank 60

**Theorem 4.** $K(60)=2167$, an increase of 36 arms from $K(59)=2131$ [1, Theorem 3].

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
|:---|---:|---:|---:|
| 4 | $(2,-12),(3,-48)$ | 7 | $(4,320),(5,600)$ |
| 5 | $(3,54)$ | 8 | $(4,120),(5,1800),(6,2304)$ |
| 6 | $(3,12),(4,128)$ |  |  |

**Boundary witnesses.** The all-span binomial moments [4, §7] give the following exact rankings. The strict prefix counts the longest spans already in their required places. The archive includes the reduced rational differences $|E_{59}|-|E_{D-2}|$.

| Arms | Spans tested | $D-59$ | Candidate rank | Span-two rank | Strict prefix |
|:---|---:|---:|---:|---:|---:|
| 2,159 | 2,155 | 2,096 | 61 | 60 | 59 |
| 2,161 | 2,157 | 2,098 | 61 | 60 | 59 |
| 2,163 | 2,159 | 2,100 | 61 | 60 | 59 |
| 2,165 | 2,161 | 2,102 | 61 | 60 | 59 |
| **2,167** | **2,163** | **2,104** | **60** | **61** | **60** |
| 2,169 | 2,165 | 2,106 | 60 | 61 | 60 |

Failure at 2,165 gives the lower bound. The scan proves success at 2,167. The certificate starts at 2,169, overlapping the last row.

## 5. A certificate from 2,169 arms onward

In Sections 5 and 6, $q$ denotes a span offset. Fix $q=59$ and $m\ge1084$. We must prove $E_0>E_1>\cdots>E_q>0$ and $E_q>|E_{2m-s}|$ for every $4\le s<2m-q$. Write $(x)_i$ for the falling factorial, with $(x)_0=1$.

**A fixed offset.** For $0\le p\le q$, set $s=2m-p$ in §4 and substitute $j=m-i$. Only $0\le i\le\lfloor p/2\rfloor$ can contribute. Now $a=p-2i$ and complementing the three binomials gives lower indices $a-2,a-1,a$. The binomial $\binom mj$ becomes $\binom mi$. Each term of $N$ is polynomial in $m$ of degree at most $i+3+a\le p+3$. Since $(2m)_{p+3}=p!B$ at this offset, the formula of [5, §2] gives

$$
L_p=(2m+p)^4(2m)_{p+3},\qquad P_p=4mL_p E_p,\qquad \deg P_p\le p+8.
$$

Thus $P_q$ is recovered exactly from 68 consecutive integer arguments beginning at 1084. All denominators are positive on the ray.

**Adjacent comparisons.** For $0\le p<59$, a common denominator for $E_p-E_{p+1}$ is

$$
4m(2m)_{p+4}(2m+p)^4(2m+p+1)^4.
$$

Both cleared polynomials have degree at most $p+13$. Interpolate the numerator, cancel common linear factors and write $m=1084+y$. In every one of the 59 pairs, numerator and denominator have positive constant terms and all remaining coefficients are nonnegative. This proves strict signed order down to $E_q$.

**Comparing both signs.** Put $L=L_q$, $P=P_q$ and $X=(2m-s)_q$. For $4\le s\le2m-q$, multiplication by $4mLw^4BX>0$ turns $E_q\pm E_{2m-s}$ into

$$
V_\pm=X\left[Pw^4 B\ \pm\ L(UB-4mw^4N)\right]=\sum_j c_j^\pm(s)\binom mj.
$$

The multipliers of $B$ and $N$ have total degree at most $\nu=2q+12=130$ in $m,s$. When computing a row, multiplying by $Am+C$ replaces the coefficient $c_j$ by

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

For $B$ the remaining factor has degree three. For $N$, division by the shifted binomial leaves a numerator of degree at most six over $(j-\ell-1)_3$, which cancels against $(j-1)_{\nu+3}$. The falling factorials vanish outside the original support. In either case the total degree is at most $3\nu+6=396$.

At each base take mixed forward differences of orders $(i,k)$ with $i+k\le396$. These $\binom{398}{2}=79{,}003$ entries per sign are all coefficients of the Newton expansion in the products $\binom{a-a_0}i\binom{b-b_0}k$. The products are nonnegative at integer points in the quadrant.

| Base $(a_0,b_0)$ | Sign | Positive | Zero | Negative |
|:---|---:|---:|---:|---:|
| $(0,600)$ | $+$ | 56,613 | 22,390 | 0 |
| $(0,600)$ | $-$ | 56,277 | 22,726 | 0 |
| $(1200,-130)$ | $+$ | 75,651 | 3,352 | 0 |
| $(1200,-130)$ | $-$ | 75,591 | 3,412 | 0 |

At the first base the first positive horizontal orders are 59 for plus and 60 for minus. For even $s$ take $a=60$ for both, and for odd $s$ take $a=59,61$ respectively. Plus is needed for $2m-s\ge59$ and minus for $2m-s\ge60$. By parity $a\le2m-s$, so $j=(s+a)/2\le m$ and $b=(s-a)/2\ge600$. In each case the first positive horizontal term makes the selected coefficient strictly positive.

**Remaining spans.** For $4\le s\le2397$ put $m_0=\max(1084,\lceil(s+59)/2\rceil)$. Of 4,788 signed rows, 3,770 have nonnegative coefficients. For the other 1,018, Vandermonde translation gives nonnegative coefficients $\sum_j c_j^\pm(s)\binom{m_0}{j-i}$ in the basis $\binom{m-m_0}i$. Only 145 minus rows vanish at the base, all at $s=2m_0-59$ with positive first difference. All other base values are positive.

At equality of spans, plus proves $2E_q>0$. Below the endpoint both signs are strict. Combining Sections 4–6 proves Theorem 4.

## 7. Shortest chains for every 155-arm pool

Number the leaves modulo 155. The allowed arcs comprise the directed rim, both hub spokes at each leaf and a fixed pool $S$ of optional directed arcs between distinct leaves, excluding rim arcs. A state is a spanning inclusion-minimal strongly connected subgraph. A move changes the state, deletes at most two arcs and may add allowed arcs simultaneously. The initial state consists of the rim and the two spokes at a prescribed leaf $b$. The target consists of all spokes. We count sequences of states.

**Theorem 5.** For every starting leaf and every one of the $2^{23715}$ pools the distance is 78 moves. Put $C_0=154!/2^{77}$. If $w(u,v)$ counts shortest chains using $u\to v$ at start zero, the number of shortest chains is

$$
N_b(S)=3C_0+\sum_{(u,v)\in S}w\big((u-b)\bmod155,(v-b)\bmod155\big).
$$

**Proof.** Each of the 155 rim arcs must be deleted, requiring at least 78 moves. The empty-pool construction attains this bound, with exactly $3C_0$ chains [3, Theorem 1]. A shortest chain has 156 deletion slots. Each optional arc introduced must be removed by the end, so at most one can occur, once introduced and once removed. Inclusion-minimality depends only on the arcs present. The chains using a given optional arc therefore remain exactly the same in every pool containing it. Add the disjoint classes and rotate the labels to start zero [3, Theorem 2].

**Timing counts.** There are $155\cdot153=23{,}715$ optional arcs. For each, the introduction and removal times satisfy $1\le i<j\le78$, giving $\binom{78}{2}=3003$ bins. The timing formulas [4, §5 and the references there] assign one profile to each family and span. For an incident arc use span $(v-u)\bmod155$, otherwise $|v-u|$. The weight is the sum of its profile. Positive and zero counts include labelled arc multiplicities at start zero. First separate arcs incident with zero. Among the rest, forward arcs have $u<v$. A backward arc makes one contact for each true condition $u=154$ and $v=1$. Zero contacts give the interior family.

| Family | Arcs | Profiles | Positive bins | Zero bins |
|:---|---:|---:|---:|---:|
| Start-incident | 306 | 153 | 11,858 | 907,060 |
| Forward | 11,628 | 152 | 34,907,256 | 11,628 |
| Interior backward | 11,476 | 151 | 33,578,776 | 883,652 |
| One boundary contact | 304 | 152 | 321,860 | 591,052 |
| Both boundary contacts | 1 | 1 | 77 | 2,926 |
| **Total** | **23,715** | **609** | **68,819,827** | **2,396,318** |

The empty pool gives $3C_0$. For the singleton $b\to b+2$ the count is $3C_0+C_0/11781$. Allowing all optional arcs gives the reduced ratio

$$
\frac{N_b(S_{\rm full})}{C_0}=\frac{50151434597983495994331211141170442247234711445675710570991458789671}{3209773269864054314602067691768251528562556886009888555983557600}.
$$

## 8. Reproducing the calculations

Run `python -B verify.py` from the extracted archive with 64-bit Python 3.10 or later and Node.js 18 or later. The launcher verifies the manifest and selected document values before running the programs sequentially. On Windows it limits the job to 27,500,000,000 bytes. The reported runs used Linux. The archive contains the programs and compact tables needed to repeat the checks.

**Certifying the prefix.** With $D_0=10^{2064}$, integer bisection finds successive integers $z,z+1$ giving opposite signs of $D_0^6f(36+2z/D_0)$. The polynomial has one sign change and the bracket contains its unique positive root. Both rational bounds on $\alpha$ have the same continued-fraction digits through the first denominator above $10^{1000}$. A fixed prefix defines an interval, so every intervening point shares it. The bounds are in `data/bracket.json`. The first 223 histories agree with [1].

**Digit tests.** A second summation formula and the rectangle algorithm [9] confirm all 1,976 actual decisions. For the 1,974 histories with $p\ge3$, we also test every $a$ from 2 through the first failure of (2). We maximize $B$ directly on the second piece and verify the final descent for each success. The 67,001 trials recover all 23,758 accepted pairs. On 696 smaller generated blocks, tracking both records at every endpoint agrees with rectangle membership for all 16,155,384 windows.

For 3,110 generated prefixes we tested 52,870 values of $b$ and made 21,762 rectangle checks. On the five examples in `data/examples.tsv`, testing every $1\le b\le j+2$ adds 839,995 comparisons. All 256 eight-bit schedules at the threshold passed at every one of their 2,048 positions. The bounded-digit checks cover 32,768 prefixes with two next digits each, plus 160 prefixes with other initial histories.

**Integer certificate.** Across six sizes, direct sums agree with binomial moments on all 12,960 spans. The program regenerates all 59 adjacent comparisons, 316,012 mixed differences and 4,788 signed rows. For each translation, add a power of two $c>\max_j|c_j|$ to each coefficient. Convolution with the reversed binomial row has entries below $2c\,2^{m_0}$. A larger radix prevents carries. Subtract the known offsets to recover the signed coefficients.

**Timing tables.** Five-arm enumeration checks 45 bins. The 155-arm interior calculation covers 151 spans and 11,476 arcs. All 1,828,827 decoded integers agree with the timing formulas. Both 153-arm tables from [1] were reproduced byte for byte. The Node.js direct stream and the Python decoded stream each contain 71,216,145 data rows and 17,806,326,952 bytes including the header. Both give the following SHA-256 digest.

`c84f97480486b621d95d5b66574df8d4b47f61913dd04097adebd4653dd352e2`

## Relation to earlier work and open questions

The recurring increment words of [7] lead to the count law [6]. Reference [8] bounds the number of record runs, [9] describes the qualifying windows and [1] classifies the next digit for a fixed history. Here the first digit of a new pair changes both the denominator and the incoming sum for the second. Theorem 1 determines precisely which changes leave a successful continuation.

For the GST slope the main conclusion is eventual availability. An effective bound for the last empty block would help decide whether the five observed cases exhaust the exceptions. A separate question asks whether the actual digits succeed infinitely often. Theorem 3 shows the freedom available when the slope can vary.

The rank and pool theorems specialize the methods of [3–5]. The proofs of Theorems 1–3 do not rely on the finite census or the rank certificate. The reproduction checks share the underlying mathematical formulas.

## References

[1] Okino, K. (2026). Generative Structural Theory v2.109 — Admissible Next Partial Quotients for Simultaneous Upper and Lower Record Runs, a Sharp Asymptotic Bound on Their Number, and Shortest-Chain Counts for Every 153-Arm Pool. Zenodo. DOI 10.5281/zenodo.24802373

[2] Roth, K. F. (1955). Rational approximations to algebraic numbers. Mathematika, 2(1), 1–20. [https://doi.org/10.1112/S0025579300000644](https://doi.org/10.1112/S0025579300000644)

[3] Okino, K. (2026). Generative Structural Theory v2.37. Counting Shortest Chains on Odd Unit-Arm Stars, with Exact Weights for Seven and Nine Arms. Zenodo. DOI 10.5281/zenodo.24575476

[4] Okino, K. (2026). Generative Structural Theory v2.88. The Exact 1,367-Arm Threshold for the Thirty-Eighth-Largest Interior Backward-Chord Error and Shortest-Chain Counts for Every 111-Arm Pool. Zenodo. DOI 10.5281/zenodo.24707377

[5] Okino, K. (2026). Generative Structural Theory v2.90. Computing the Least Stabilization Threshold at Any Fixed Rank and Counting Shortest Chains for Every 115-Arm Pool. Zenodo. DOI 10.5281/zenodo.24707408

[6] Okino, K. (2026). Generative Structural Theory v2.104 — Extrema, Growth and Cumulative Counts of Full Collection Processes for Increment Patterns of the Least Stabilization Threshold, and Shortest-Chain Counts for Every 143-Arm Pool. Zenodo. DOI 10.5281/zenodo.24763604

[7] Okino, K. (2026). Generative Structural Theory v2.95. Finite Patterns and Frequencies of 36- and 38-Arm Increments in the Least Stabilization Threshold and Shortest-Chain Counts for Every 125-Arm Pool. Zenodo. DOI 10.5281/zenodo.24715546

[8] Okino, K. (2026). Generative Structural Theory v2.107 — A Sharp Two-Interval Bound for Upper and Lower Records of Quadratically Normalized Cumulative Counts of Full Collection Processes, and Shortest-Chain Counts for Every 149-Arm Pool. Zenodo. DOI 10.5281/zenodo.24784830

[9] Okino, K. (2026). Generative Structural Theory v2.108 — Classification and Rarity of Observation Windows Attaining Both Two-Interval Record Bounds for Quadratically Normalized Cumulative Counts of Full Collection Processes, and Shortest-Chain Counts for Every 151-Arm Pool. Zenodo. DOI 10.5281/zenodo.24802331

© 2026 Koji Okino · [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/).

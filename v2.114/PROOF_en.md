# Generative Structural Theory v2.114 — Recovering Continued-Fraction Histories from Indexed Increments, a Square-Root Law for Indistinguishable Histories, and Shortest-Chain Counts for Every 163-Arm Pool

Koji Okino · SD Lab LLC · 2026-12-05 · ORCID 0009-0003-9273-9813  
DOI 10.5281/zenodo.24850287

**Abstract.** Can the pattern of changes in an admissible count identify a continued-fraction prefix? For integer denominators $r\ge10^6$ in a set of natural density one, the answer is yes. The sum of the zero indices modulo the least period recovers the phase. Together with the period and its zero count, it gives a finite inverse. For exceptional denominators, even the entire sequence of admissible intervals can leave many histories indistinguishable. The largest such class up to $X$ has order $\sqrt X$. We find exactly four histories for a previous example and at least 26,590 for another. We also certify $K(64)=2313$ and count shortest chains for every fixed pool on 163 arms.

## 1. What the observer sees

On a star with $2m+1$ unit arms, rank the interior backward-chord spans $1,\ldots,D$, $D=2m-3$, by decreasing absolute error (§6). Let $K(j)$ be the least odd size from which the $j$ longest spans permanently occupy the first $j$ places in strict order, longest first. Read the eventual increments 36 and 38 as two letters [1, §1].

Starting at a rank, read overlapping patterns of length $h$. Each time a new pattern appears, record how many increments have been read. Let $S(h)$ count distinct arrival-time vectors of positive limiting frequency over starting ranks, ignoring the pattern names. Put

$$
 A(H)=\sum_{h=1}^H S(h),\qquad A(0)=0,\qquad R(H)=A(H)/H^2.
$$

A window qualifies if the positions of strict upper records of $R$ form exactly two runs and the positions of strict lower records also form exactly two runs. Each record beats all earlier values since the start. Exclude the first position and ties. Runs are maximal intervals of consecutive positions.

**The experiment.** Earlier results [2, 3] describe how to choose successive partial quotients. Here we restart each trial at the same prefix. The period and its zero count determine the final denominator [1]. Keeping the trial indices lets us ask which earlier digits can still be recovered.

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

## 1.2. Three observations and a finite inverse

Each trial begins with the same history. Write $\Delta_c=w_{c+1}-w_c$. We compare two tails at the same values of $c$. A cyclic shift would lose precisely the information used below. The input consists of the least eventual period $B$, its zero count $a$, and the sum $S$ of the actual indices of the zeros in any complete period in the tail. Only $S\bmod B$ matters.

**Recovering the last denominator.** Let $Y$ be the unique integer with $Y^2+Y\le 2r\le Y^2+3Y$. Temporarily use $H$ for an integer and $m$ for a modulus. Put

$$
 H=Y(2r-Y),\quad m=4(Y+1),\quad G=\gcd(mr,H),\quad B=H/G,\quad mr/G=2B+a.
$$

By [1, Theorems 1–2], these are the observed $B,a$, with $0<a<B$ and $\gcd(a,B)=1$. The denominator is obtained in four steps.

$$
 Y=\left\lfloor4B/a+1/2\right\rfloor,\quad d=Ya-4B,\quad
 M=\frac{2dY(Y+1)}{aY+d},\quad r=\frac{Y(Y+2)-M}{2}.
$$

**Theorem 1 (indexed recovery).** Choose $0\le j<B$ by the congruence

$$
 \boxed{\displaystyle j\equiv a^{-1}\left(-\frac{a(a+1)}2\right)-S\pmod B.}
$$

Divide the integer product by two before reducing modulo $B$. The inverse is that of $a$ alone. To describe the candidates set $g=m/G$, $\theta=B\beta_0$, where

$$
\begin{aligned}
 D_0&=rY(2r-Y)^2,\\
 D_0\beta_0&=-2\big(6r^3Y-2r^3-4r^2Y^2+20r^2Y+8r^2\\
 &\hspace{53pt}{}+rY^3-9rY^2-8rY+2Y^2\big).
\end{aligned}
$$

For at most three integers $k$, enumerate the integers $s$ in the half-open interval specified by

$$
 1\le s<r,\qquad j+kB\le\theta+gs<j+kB+1.
$$

Keep exactly the pairs $(s,r)$ that reach $(1,5)$ under reverse Euclidean division. Each survivor gives one prefix and one value of $V$. These are all the histories with the given indexed tail.

**Scope.** The theorem assumes observations from the model and a known least period in the periodic range. Three statistics cannot authenticate an arbitrary input word. A finite sample with an unknown onset need not determine its tail.

## 1.3. Why the phase survives rounding

**Proof of Theorem 1.** For fixed $r$, the slopes of $F_y$ in $c$ are $4r(y+1)/(y(2r-y))$. The sign of the next difference is the sign of $y^2+3y+1-2r$, which never vanishes. Hence $Y$ uniquely minimizes the slope. There are only finitely many $y$, so $F_Y$ eventually gives the minimum.

For $c\ge2$, put $z=c+s/r$ and $V'=V-s/r$. In the polynomial formulas of §1.1 replace $(s,c,V)$ by $(0,z,V')$. Both numerators and both denominators are unchanged because $p=rz$ and $2V+2c=2V'+2z$. Polynomial division gives affine parts

$$
 F_Y\colon\quad (2+a/B)z+\beta_0,\qquad
 U\colon\quad 3z-5/2-11/r+1/(2r^2).
$$

**Remainder signs.** For either quotient write the residual numerator as $N-(k_0z+\beta)D$. It has degree one in $z$. Multiply its linear coefficient by $(2r-Y)^2$ for $F_Y$ and by $r$ for $U$. Substitute $r=Y(Y+1)/2+t$ and $Y=1413+x$. The resulting polynomials in $x,t,V'$ have 62 and 34 nonzero terms. Every nonzero coefficient is positive, including the constant. The exact expansions are checked by audit114.py. Here $x,t\ge0$ and $V'>0$ since $V\ge23$. Both remainders tend to zero from above, since the denominators are quadratic with positive leading coefficients.

Consequently, on the finitely many residue classes of $c$ modulo $B$, strict rounding eventually gives

$$
\begin{aligned}
 P_0&=\lfloor\theta+gs\rfloor,\qquad J=\lfloor3s/r-5/2-11/r+1/(2r^2)\rfloor,\\
 I_c&=\left[2c+\left\lfloor(ac+P_0)/B\right\rfloor+1,\ 3c+J\right].
\end{aligned}
$$

In particular, an integral affine upper boundary is included because the true boundary is slightly larger. A zero increment occurs exactly when $(ac+P_0)\bmod B$ lies in $\{B-a,\ldots,B-1\}$. Each residue occurs once in a period. Summing the selected residues gives

$$
 aS+aP_0\equiv-a(a+1)/2\pmod B.
$$

Thus $j=P_0\bmod B$, and this residue also determines the entire aligned periodic word. The range of $\theta+gs$ has length $g(r-2)<2B+a<3B$, so the floor can assume at most three values of the given residue. Reverse $(s,r)$ to $(r\bmod s,s)$, recording $\lfloor r/s\rfloor$ at each step until $s=1$ or a zero remainder intervenes. Reverse the recorded digits after the initial 5 and recompute the sums from $(1,5,23)$. This proves both directions.

## 2. Unique recovery at density one

**Theorem 2.** Write $\|u\|_m=\min_{k\in\mathbb Z}|u-km|$. The following sufficient condition makes every history ending at $r$ uniquely recoverable from the indexed tail.

$$
 \boxed{G\le m,\qquad \|H\|_m\ge G,\qquad \|2H\|_m\ge G.}
$$

The set of integer denominators passing this test has natural density one. Every $r\ge10^6$ occurs as a denominator of a prefix starting with 5 [1, §2.1].

**Proof.** Suppose $s_1<s_2$ give the same phase. Their floors differ by $nB$ for $n=0,1,2$, by Theorem 1. Subtract and multiply by $G$ to get

$$
 |m(s_2-s_1)-nH|<G.
$$

For $n=0$ this contradicts $m\ge G$. For $n=1,2$ it contradicts the corresponding distance bound. This argument even separates the candidate integers before testing their prefixes.

Fix a positive integer $L$ and restrict to $G\le L$. Ignore the finitely many $Y$ with $m\le L$. In each remaining block a failure requires, for $n=1$ or 2 and an integer $|e|<L$,

$$
 2nYr\equiv nY^2+e\pmod{4(Y+1)}.
$$

Since $\gcd(2nY,4(Y+1))\le8$, each congruence gives at most eight residues. A block contains $Y+1<m$ successive integers. There are $O(\sqrt X)$ blocks through $X$, so only $O_L(\sqrt X)$ failures have $G\le L$. By [1, Theorem 4] the limiting masses of $G$ sum to one. The upper density of $G>L$ tends to zero as $L\to\infty$. Taking the limits in that order proves the claim.

**A finite census.** Count each integer from 1,000,000 through the indicated endpoint once. The last column records all failures of the sufficient test.

| Through | Examined | Certified unique | Undecided |
|---:|---:|---:|---:|
| 1,100,000 | 100,001 | 98,823 | 1,178 |
| 2,000,000 | 1,000,001 | 989,308 | 10,693 |
| 5,000,000 | 4,000,001 | 3,965,414 | 34,587 |
| 10,000,000 | 9,000,001 | 8,935,640 | 64,361 |

The test certifies 99.2848778572% in the full range. Some undecided denominators may also allow unique recovery. The density along the convergent denominators of the fixed GST slope remains open.

## 3. One recovered prefix and a class of four

**A unique inverse.** Starting at $c=22{,}765{,}084{,}407$ in the example of [1, §5], the period has length $B=2{,}824{,}006{,}257$ and $a=7{,}993{,}142$ zeros. Summing their indices yields

$$
 S=193{,}250{,}895{,}217{,}694{,}957,\quad S\bmod B=1{,}409{,}999{,}681,\quad j=2{,}822{,}013{,}133.
$$

Theorem 1 returns only $[0;5,200000]$, with $(s,r,V)=(5,1000001,1499994700008)$.

**Theorem 3.** Exactly four prefixes give the full interval sequence of [1, §2.2]. The full count sequence has the same four solutions. All end at $r=1{,}003{,}944$.

| Prefix | $s$ | $V=A(r-1)$ |
|:---|---:|---:|
| $[0;5,1,79,1,2069]$ | 485 | 1,511,365,019,359 |
| $[0;5,1,15,1,1,2,2036]$ | 493 | 1,511,356,905,032 |
| $[0;5,2,1,1,2,6,1,1941]$ | 517 | 1,511,332,850,358 |
| $[0;5,1,94,1,1745]$ | 575 | 1,511,274,710,575 |

**Proof.** The reference interval is $[3,3]$ at $c=1$. For $c\ge2$ begin with $[2c+\lfloor c/354\rfloor-2,3c-3]$. Raise the lower endpoint by one at $2,3,4$, at $349$ through $353$, and at $706,707,1061,1415,1769$. Raise the upper endpoint by two at 2 and by one from 3 through 9.

Every solution must share $(B,a,j)=(354,1,0)$. Apply Theorem 1. Since $ac$ covers every residue, two distinct integer constants in the floor give different values somewhere in each period. Thus equality of the tail counts requires and suffices that $P_0-BJ=0$. Equality of both endpoints requires and suffices that $(P_0,J)=(-1062,-3)$.

| Observation | Aligned increments | Counts | Intervals |
|:---|---:|---:|---:|
| Eventual equality | 70 | 32 | 23 |
| Equality from $c=1$ | Unexamined | 4 | 4 |

For each surviving test compare through $\max(C,1770)-1$, where $C$ certifies the candidate tail. Stop a test at its first mismatch. This takes 35,829 interval evaluations. The four survivors have $C=4096$. For each, a second computation tests both endpoints and their two exterior neighbours against the window criterion at all 4,095 earlier indices. These 65,520 tests count coincident endpoints twice.

**Tail check.** For a boundary $N/D=kc+\beta+J_*/(g_*D)$ use the least common denominator $g_*$ of $k,\beta$. Set $e=g_*/\operatorname{den}(k)$ and $h=e-(g_*\beta\bmod e)$. At 4096 the two neighbour cross products of §4.1 and, for each boundary, $hD-J_*$, $(e-h)D+J_*$ and $J_*$ have positive initial values and nonnegative forward differences through order five. Here both residues are nonzero. Degrees are at most five, so Newton expansion ensures the same rounding thereafter [1, §2.2].

## 4. A family with identical intervals at every index

**Theorem 4.** Fix an integer $b$ and consider every genuine history satisfying

$$
 r=8b^2+4b,\qquad 100\le s\le b/100.
$$

All these histories give exactly the same $I_c$ for every positive integer $c$. Here $Y=4b$, $B=b$ and $a=1$. The intervals for $c=1,\ldots,9$ in order are

$$
 [3,3],\ [3,5],\ [5,7],\ [7,10],\ [8,13],\ [10,16],\ [12,19],\ [14,22],\ [16,25].
$$

For $c\ge10$, write $I_c=[\ell_c,u_c]$. Then

$$
 \ell_c=2c+\lfloor c/b\rfloor-2+\delta_c,\qquad u_c=3c-3.
$$

| Condition | $\delta_c$ |
|:---|---:|
| $b-4\le c\le b-1$ or $2b-2\le c\le2b-1$ | $1$ |
| $c=3b-1$ or $c=4b-1$ | $1$ |
| $c\ge21b$ and $b\mid c$ | $-1$ |
| All remaining indices | $0$ |

**Proof.** Substitution gives $2r=Y(Y+2)$ and $mr/H=2+1/b$. To remove dependence on earlier digits, write $r=ks+t_0$ with $0<t_0<s$ and set $V_s=A(s-1)$. Since $k\ge2$, the block sum in §1.1 gives

$$
 2V=3r^2-2rs+2V_s-2s^2-7r+6s+2k+4.
$$

Each earlier count satisfies $S(h)\le s+h-1$, so $0<2V_s\le3s^2$. Since $r\ge80000s^2$ and $k\le r/s$, it follows that $2V=3r^2-2rs+Er$ with $-10\le E\le0$. We prove the endpoint claims throughout this larger range.

**A quadratic test.** For $v\ge2$ let $P_v(y)=Ay^2+Ly+C$ with

$$
\begin{aligned}
 A&=2A_0-\mathbf{1}_{v\ge3}n^2+2q(p-1)v,\qquad C=2(q-1)n^2,\\
 L&=-[2g_0+(3+\mathbf{1}_{v=2})n]n-2qnrv.
\end{aligned}
$$

By §1.1 the tests are $v<U$ and $P_v(y)<0$ for some integer $2\le y\le r+1$. For $v\ge3$, $P_v=N_y-vD_y$ decreases with $v$. Both $U$ and $P_v(y)$ increase with $V$, so the extreme values of $E$ suffice. We use the separate quadratic for 2 whenever $\ell_c=3$.

## 4.1. A certificate for the unbounded family

**The range below $21b$.** Take the first nine indices separately. For $1\le i\le21$ put $n_i=4,2,1,1$ for the first four values and zero thereafter. Use the intervals

$$
 [\max(10,(i-1)b),ib-n_i-1],\qquad [ib-n_i,ib-1]\quad(n_i>0\text{ for the second}).
$$

On each piece the corrections to $2c$ and $3c$ are constant. Write $\ell=\ell_c$ and $u=u_c$. Verify five strict inequalities on each piece.

**Upper endpoint.** At $E=-10$ show $N_U-uD_U>0$. At $E=0$ show $(u+1)D_U-N_U>0$. Thus $u<U<u+1$ everywhere.

**Lower endpoint.** At $E=-10$ use $P_{\ell-1}$ and check $A>0$ and either $L>0$ or $4AC-L^2>0$. Since $C>0$, failure holds for all positive $y$. At $E=0$ check $-P_{\ell}(4b)>0$. The test point lies in range. The interval theorem, together with exclusion of 1 and the separate rule for 2, gives both endpoints.

**Polynomial reduction.** Put $s=100+x$ and $b=100s+z$. For a nonsingleton range $[l,h]$ substitute $c=(l+ht)/(1+t)$ and clear positive denominators. As $t$ runs over nonnegative reals the image is $[l,h)$. Test $h$ separately. This parameterization proves the signs for the integer trials using the specified affine endpoints. With $k=1+t$ the upper margins, quadratic coefficients and success margin are scaled by $k^3$, and the discriminant margin by $k^6$. There are 34 pieces, of which 23 need a separate right endpoint, giving $5(34+23)=285$ tests.

**The tail.** Put $c=21b+t$ and $D_*=2c+c/b-3$. Repeat the two upper tests. Check $F_Y>D_*-1/b$ at $E=-10$ and $F_Y<D_*$ at $E=0$. At $E=-10$ verify positivity of both neighbour values and the quadratic coefficient of

$$
 N_yD_Y-N_YD_y.
$$

This quadratic vanishes at $Y$. Its other root, if distinct, lies strictly between $Y-1$ and $Y+1$. Thus $F_Y$ is minimal over integers at the lower extreme of $E$. Monotonicity transfers the lower bound to all $E$, while $Y$ witnesses the upper bound. Hence

$$
 D_*-1/b<\min_y F_y<D_*.
$$

Only an integral $D_*$ lowers the floor by one relative to $\lfloor D_*\rfloor$. This gives precisely the last correction. The seven tail tests bring the total to 292. Expansion over the integers gives 51,166 nonzero coefficients, all positive, with a positive constant in every polynomial and maximum total degree 22. This proves Theorem 4.

## 5. The largest indistinguishable classes

**Theorem 5.** Among histories with $10^6\le r\le X$, let $M_I(X)$ denote the largest number sharing all intervals, $M_w(X)$ the largest sharing all counts, and $M_\Delta(X)$ the largest sharing an aligned increment tail. Then

$$
 \boxed{M_I(X)\le M_w(X)\le M_\Delta(X),\qquad
 M_I(X),\ M_w(X),\ M_\Delta(X)\ \text{are each }\Theta(\sqrt X).}
$$

**Upper bound.** The inclusions follow by taking counts and then increments. Within any tail class, [1, Theorem 2] fixes $r$. Theorem 1 bounds its size by

$$
 3\lceil G/m\rceil=3\lceil r/(2B+a)\rceil.
$$

By [1, Theorem 3], $B\ge Y/4$ and $Y\sim\sqrt{2r}$. Outside the family $r=2u(u+1)$ we have $6B^2>Y^3$, which improves the per-class bound to $O(r^{1/4})$.

**When does a prefix exist?** Let $100\le s<r$, $\gcd(s,r)=1$, and $u$ be the least positive inverse of $r$ modulo $s$. A prefix beginning with 5 and ending in denominators $s,r$ exists precisely when

$$
 s/6<\min(u,s-u)<s/5.
$$

Indeed the penultimate numerator lies in this open interval and is congruent to $\pm u$ by the determinant identity. Conversely let $v=\min(u,s-u)$ lie in the interval. The two finite expansions of $v/s$ both start with 5. Their preceding denominators are complementary modulo $s$, by the last-digit split and the determinant identity. Choose the one with predecessor $r\bmod s$ and append $\lfloor r/s\rfloor$.

The two possible final expansions matter here. A convention identifying a terminal 1 with the preceding digit increased by one would discard a possible predecessor.

**A finite covering.** For the prime $P=601$ form the following set of residues modulo $P$.

$$
 R=\{(8i^2+4i)^{-1}:0\le i<P,\quad 8i^2+4i\not\equiv0\pmod P\}.
$$

There are 300 residues. For each $j=1,\ldots,600$ sort $jR$ modulo $P$, append its first element plus $P$, and take the largest adjacent difference. The maximum over the 600 multipliers is 16, attained for example at $j=3$. Translations preserve the gaps. Since $16<P/30$, every open interval of length $P/30$ meets each periodically extended translate. The function cover in audit114.py reproduces this finite computation.

## 5.1. Enough histories for the lower bound

Take a large integer $L$, let $L\le b<2L$ and set $T=\lfloor L/(100P)\rfloor$. For $1\le n\le T$ with $\gcd(n,210P)=1$, put $s=Pn$. Then $100\le s\le b/100$. The number of residues of $b$ modulo $n$ for which $r=8b^2+4b$ is a unit equals $nf(n)$, where

$$
 f(n)=\prod_{p\mid n}(1-2/p).
$$

Each odd prime divisor excludes two distinct roots. Fix a surviving residue, so the inverse of $r$ modulo $n$ has a fixed representative $0\le u_0<n$ (use zero for $n=1$). As $b$ varies modulo $P$ through the allowed residues, the inverse $u=u_0+nh$ modulo $s$ has

$$
 h\bmod P\ \in\ n^{-1}(R-u_0).
$$

All these values occur by the Chinese remainder theorem. The open interval of $h$ giving $s/6<u<s/5$ has length $P/30$. The covering supplies at least one choice for each surviving residue modulo $n$. Each of the resulting $nf(n)$ or more residues modulo $Pn$ occurs at least $L/(2Pn)$ times in $[L,2L)$, since $Pn\le L/100$.

Using $f(n)\ge1-\sum_{p\mid n}2/p$ and counting multiples of each prime gives

$$
\begin{aligned}
 \sum_{\substack{n\le T\\(n,210P)=1}} f(n)
 &\ge \frac{\varphi(210P)}{210P}T-O(1)-2T\sum_{k\ge11} k^{-2}\\
 &\ge \left(\frac{48}{210}\frac{600}{601}-\frac15\right)T-O(1)
 =\frac{593}{21035}T-O(1).
\end{aligned}
$$

Here $\sum_{k\ge11}k^{-2}\le1/10$ by integration. Summing over $n$ gives $\gg LT$ pairs $(b,s)$. Some $b$ therefore admits $\gg T\gg L$ distinct predecessors. Their intervals agree by Theorem 4. For every sufficiently large $X$ take $L=\lfloor\sqrt X/6\rfloor$, so $8b^2+4b\le X$. This proves the lower bound for $M_I$ and finishes Theorem 5.

| $b$ | $r$ | Histories in the band | Sample comparisons |
|---:|---:|---:|---:|
| 20,000 | 3,200,080,000 | 2 | 426 |
| 50,000 | 20,000,200,000 | 14 | 618 |
| 1,000,003 | 8,000,052,000,084 | 245 | 4,314 |
| 10,000,019 | 800,003,080,002,964 | 3,361 | 54,170 |
| 100,000,007 | 80,000,011,600,000,420 | 26,590 | 425,834 |

Enumeration exhausts the band only. Within each row all $V$ values differ. The 485,362 sample comparisons illustrate the exact identity proved in §4.

## 6. The exact threshold at rank 64

**Theorem 6.** $K(64)=2313$, an increase of 38 arms from $K(63)=2275$ [1, Theorem 5].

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

**Boundary witnesses.** The all-span binomial moments [1, §6] give the following exact rankings. The strict prefix counts the longest spans already in their required places. The archive includes the reduced rational differences $|E_{63}|-|E_{D-2}|$.

| Arms | Spans tested | $D-63$ | Candidate rank | Span-two rank | Strict prefix |
|---:|---:|---:|---:|---:|---:|
| 2,305 | 2,301 | 2,238 | 65 | 64 | 63 |
| 2,307 | 2,303 | 2,240 | 65 | 64 | 63 |
| 2,309 | 2,305 | 2,242 | 65 | 64 | 63 |
| 2,311 | 2,307 | 2,244 | 65 | 64 | 63 |
| 2,313 | 2,309 | 2,246 | 64 | 65 | 64 |
| 2,315 | 2,311 | 2,248 | 64 | 65 | 64 |
| 2,317 | 2,313 | 2,250 | 64 | 65 | 64 |

Direct sums agree with binomial moments on all 16,149 spans. Failure at 2,311 gives the lower bound. The scan proves success at 2,313. The certificate starts at 2,315 and overlaps the last two rows.

## 7. A certificate from 2,315 arms onward

In Sections 7 and 8, $q$ denotes a span offset. Fix $q=63$ and $m\ge1157$. We must prove $E_0>E_1>\cdots>E_q>0$ and $E_q>|E_{2m-s}|$ for every $4\le s<2m-q$. Write $(x)_i$ for the falling factorial, with $(x)_0=1$.

**A fixed offset.** For $0\le p\le q$, set $s=2m-p$ in §6 and substitute $j=m-i$. Only $0\le i\le\lfloor p/2\rfloor$ can contribute. Now $a=p-2i$ and complementing the three binomials gives lower indices $a-2,a-1,a$. The binomial $\binom mj$ becomes $\binom mi$. Each term of $N$ is polynomial in $m$ of degree at most $i+3+a\le p+3$. Since $(2m)_{p+3}=p!B$ at this offset, the formula of [1, §7] gives

$$
L_p=(2m+p)^4(2m)_{p+3},\qquad P_p=4mL_p E_p,\qquad \deg P_p\le p+8.
$$

Thus $P_q$ is recovered exactly from 72 consecutive integer arguments beginning at 1157. All denominators are positive on the ray.

**Adjacent comparisons.** For $0\le p<63$, a common denominator for $E_p-E_{p+1}$ is

$$
4m(2m)_{p+4}(2m+p)^4(2m+p+1)^4.
$$

Both cleared polynomials have degree at most $p+13$. Interpolate the numerator, cancel common linear factors and write $m=1157+y$. In every one of the 63 pairs, numerator and denominator have positive constant terms and all remaining coefficients are nonnegative. This proves strict signed order down to $E_q$.

**Comparing both signs.** Put $L=L_q$, $P=P_q$ and $X=(2m-s)_q$. For $4\le s\le2m-q$, multiplication by $4mLw^4BX>0$ turns $E_q\pm E_{2m-s}$ into

$$
V_\pm=X\left[Pw^4 B\ \pm\ L(UB-4mw^4N)\right]=\sum_j c_j^\pm(s)\binom mj.
$$

The multipliers of $B$ and $N$ have total degree at most $\nu=2q+12=138$ in $m,s$. When computing a row, multiplying by $Am+C$ replaces the coefficient $c_j$ by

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

For $B$ the remaining factor has degree three. For $N$, division by the shifted binomial leaves a numerator of degree at most six over $(j-\ell-1)_3$, which cancels against $(j-1)_{\nu+3}$. The falling factorials vanish outside the original support. In either case the total degree is at most $3\nu+6=420$.

At each base take mixed forward differences of orders $(i,k)$ with $i+k\le420$. These $\binom{422}{2}=88{,}831$ entries per sign are all coefficients of the Newton expansion in the products $\binom{a-a_0}i\binom{b-b_0}k$. The products are nonnegative at integer points in the quadrant.

| **Base $(a_0,b_0)$** | **Sign** | **Positive** | **Zero** | **Negative** |
|---|---|---|---|---|
| $(0,600)$ | $+$ | 63,543 | 25,288 | 0 |
| $(0,600)$ | $-$ | 63,187 | 25,644 | 0 |
| $(1200,-138)$ | $+$ | 85,137 | 3,694 | 0 |
| $(1200,-138)$ | $-$ | 85,073 | 3,758 | 0 |

The 355,324 mixed differences are nonnegative. At the first base the first positive horizontal orders are 63 for plus and 64 for minus. For even $s$ choose $a=64$ for both signs, and for odd $s$ choose 63 and 65 respectively. Plus is needed for $2m-s\ge63$ and minus for $2m-s\ge64$. By parity $a\le2m-s$, so $j=(s+a)/2\le m$ and $b=(s-a)/2\ge600$. The positive horizontal term makes the selected coefficient strictly positive.

**Remaining spans.** For $4\le s\le2397$ put $m_0=\max(1157,\lceil(s+63)/2\rceil)$. Of 4,788 signed rows, 3,700 have nonnegative coefficients. For the other 1,088, Vandermonde translation gives nonnegative coefficients $\sum_j c_j^\pm(s)\binom{m_0}{j-i}$ in the basis $\binom{m-m_0}i$. Only 74 minus rows vanish at the base, all at $s=2m_0-63$ with positive first difference. All other base values are positive.

At equality of spans, plus proves $2E_q>0$. Below the endpoint both signs are strict. This completes the proof of Theorem 6.

## 9. Shortest chains for every 163-arm pool

Number the leaves modulo 163. The allowed arcs comprise the directed rim, both hub spokes at each leaf and a fixed pool $S$ of optional directed arcs between distinct leaves, excluding rim arcs. A state is a spanning inclusion-minimal strongly connected subgraph. A move changes the state, deletes at most two arcs and may add allowed arcs simultaneously. The initial state consists of the rim and the two spokes at a prescribed leaf $b$. The target consists of all spokes. We count sequences of states.

**Theorem 7.** For every starting leaf and every one of the $2^{26243}$ pools the distance is 82 moves. Put $C_0=162!/2^{81}$. If $w(u,v)$ counts shortest chains using $u\to v$ at start zero, the number of shortest chains is

$$
N_b(S)=3C_0+\sum_{(u,v)\in S}w\big((u-b)\bmod163,(v-b)\bmod163\big).
$$

**Proof.** Each of the 163 rim arcs must be deleted, requiring at least 82 moves. The empty-pool construction attains this bound, with exactly $3C_0$ chains [4, Theorem 1]. A shortest chain has 164 deletion slots. Each optional arc introduced must be removed by the end, so at most one can occur, once introduced and once removed. Inclusion-minimality depends only on the arcs present. The chains using a given optional arc therefore remain exactly the same in every pool containing it. Add the disjoint classes and rotate the labels to start zero [4, Theorem 2].

**Timing counts.** There are $163\cdot161=26{,}243$ optional arcs. For each, the introduction and removal times satisfy $1\le i<j\le82$, giving $\binom{82}{2}=3321$ bins. The timing formulas [1, §9 and the references there] assign one profile to each family and span. For an incident arc use span $(v-u)\bmod163$, otherwise $|v-u|$. The weight is the sum of its profile. Positive and zero counts include labelled arc multiplicities at start zero. First separate arcs incident with zero. Among the rest, forward arcs have $u<v$. A backward arc makes one contact for each true condition $u=162$ and $v=1$. Zero contacts give the interior family.

| Family | Arcs | Profiles | Positive bins | Zero bins |
|:---|---:|---:|---:|---:|
| Start-incident | 322 | 161 | 13,122 | 1,056,240 |
| Forward | 12,880 | 160 | 42,761,600 | 12,880 |
| Interior backward | 12,720 | 159 | 41,212,800 | 1,030,320 |
| One boundary contact | 320 | 160 | 373,680 | 689,040 |
| Both boundary contacts | 1 | 1 | 81 | 3,240 |
| **Total** | 26,243 | 641 | 84,361,283 | 2,791,720 |

The empty pool gives $3C_0$. For the singleton $b\to b+2$ the count is $3C_0+C_0/13041$. Allowing all optional arcs gives the reduced ratio

$$
\frac{N_b(S_{\rm full})}{C_0}=\frac{41222962478853281964386027441087571489824823522634970890686906155082544381}{2382857098630012965467289016737594309426513135813609723183907071252000}.
$$

## 9.1. Reconstructing the labelled counts

Here are the timing rules used for the numerical specialization of [1, §9]. Let $x_{ij}$ denote $2^{81}$ times the count at introduction $i$ and removal $j$ for one arc of span $d$. Write $L_t=164-2t$ and $f(n,k)=(n)_k$ for $0\le k\le n$, zero otherwise. Empty sums vanish. For each family $w(u,v)=2^{-81}\sum_{i<j}x_{ij}$.

**Start-incident.** Only $i=1$ contributes. With $k=2(j-2)$,

$$
 x_{1j}=2(160-k)!\,f(d-2,k).
$$

In particular $d=2$ leaves only $j=2$, giving $2\cdot160!/162!=1/13041$ after division by the baseline $C_0$.

**Forward.** For the first row sum over $0\le t\le j-3$ with $2t\le d-2$. For later introductions the count is constant along the row.

$$
 x_{1j}=4\sum_t f(d-2,2t)(159-2t)!,\qquad
 x_{ij}=(16(82-i)-4)\,159!\quad(i>1).
$$

**Two boundary contacts.** Only $i=1$ contributes, with $x_{1j}=4\cdot161!$.

**One boundary contact.** Write $U_j=f(L_j,d-1)$ and $V_t=f(L_t,d)+2(t-2)(d-1)f(L_t-1,d-2)$. Then

$$
 \begin{aligned}
 x_{1j}&=2d(160-d)!\left[(161-d)U_j+2\sum_{t=2}^{j-1}V_t\right],\\
 x_{ij}&=4d(160-d)!\,U_j\qquad(i>1).
 \end{aligned}
$$

**Interior backward.** The first row vanishes. For $i>1$, put $z=L_i-1$, $P=f(159,d)$ and $B_i=4(P-f(z,d))+8z(P-f(z-1,d))$. Then

$$
 \begin{aligned}
 T_{it}&=2f(L_t,d)+(d-1)(4(t-i)-3)f(L_t-1,d-2),\\
 x_{ij}&=(159-d)!\left[B_i+8d(160-d)U_j+8d\sum_{t=i+1}^{j-1}T_{it}\right].
 \end{aligned}
$$

For $i\ge2$ the difference $x_{i,j+1}-x_{ij}$ is affine in $i$ at fixed $j$. The archive stores the first row, diagonal $j=i+1$, differences at $i=2$ and slopes. The decoder recovers each later row by addition. All 2,128,761 decoded integers agree with the formulas.

## 10. Reproducing the calculations

Run **python -B verify.py** in the extracted directory using 64-bit Python 3.10 or later, SymPy 1.14.0 and Node.js 18 or later. The Windows launcher limits the process tree to 27,500,000,000 bytes. The recorded calculations used Linux. All checks are author-side computations with shared mathematical inputs.

**Recovery.** Run **python -B recover114.py 2824006257 7993142 --sum 1409999681** for the unique example. The inverse uses exact rationals. The census tests every integer in §2. The classification in §3 includes mismatch witnesses and four tail certificates.

**Family.** The file data/coeff114.tsv contains the exponent triples and integer coefficients for all 292 polynomials. Run **python -B coeff114.py** to check signs and coefficient digests using only the standard library. The full run rebuilds the polynomials and enumerates the five bands. Two supplementary scripts, cross114.py and endpoints114.py, check 2,336 rational evaluations and the 65,520 window tests in §3.

**Rank and timing.** The integer checks cover all 63 adjacent comparisons, both quadrants and 4,788 signed rows. For translated rows, add a power of two $C>\max_j|c_j|$ and convolve with the reversed binomial row in a radix exceeding $2C\,2^{m_0}$. Subtract the offsets. Both 161-arm tables agree byte for byte with [1]. The direct and decoded streams each contain 87,153,003 data rows and 23,232,195,510 bytes including the header. Their common SHA-256 is

    8e2b2878a3d954a47ffc806633245e05e2166fe68c1cee4255ae1fbda8dcc216

## References

[1] Okino, K. (2026). Generative Structural Theory v2.113 — Recovering the Denominator from Admissible-Count Increments, Sharp Bounds and the Distribution of Least Eventual Periods, and Shortest-Chain Counts for Every 161-Arm Pool. Zenodo. DOI 10.5281/zenodo.24833170

[2] Okino, K. (2026). Generative Structural Theory v2.112 — Admissible Counts after Partial Quotient One, Optimal Three-Digit Coding of Arbitrary Nonnegative Integer Sequences, and Shortest-Chain Counts for Every 159-Arm Pool. Zenodo. DOI 10.5281/zenodo.24833138

[3] Okino, K. (2026). Generative Structural Theory v2.109 — Admissible Next Partial Quotients for Simultaneous Upper and Lower Record Runs, a Sharp Asymptotic Bound on Their Number, and Shortest-Chain Counts for Every 153-Arm Pool. Zenodo. DOI 10.5281/zenodo.24802373

[4] Okino, K. (2026). Generative Structural Theory v2.37. Counting Shortest Chains on Odd Unit-Arm Stars, with Exact Weights for Seven and Nine Arms. Zenodo. DOI 10.5281/zenodo.24575476

© 2026 Koji Okino · [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/).

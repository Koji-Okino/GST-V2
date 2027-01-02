# Generative Structural Theory v2.103 — An Explicit Continued-Fraction Classification and Count of Full Collection Processes for Increment Patterns of the Least Stabilization Threshold, and Shortest-Chain Counts for Every 141-Arm Pool

Koji Okino · SD Lab LLC · ORCID 0009-0003-9273-9813  
4 December 2026 · DOI 10.5281/zenodo.24763597

**Abstract.** The full collection process of length-$h$ increment patterns is determined by the position and duration of its unique possible stall. We give their joint distribution using three consecutive continued-fraction denominators and two approximation errors. The admissible stall positions form an interval whose lower endpoint changes from the preceding denominator to the current denominator at an explicit length. We also count distinct first-arrival vectors without enumerating them. At lengths 177 and 178 the counts are 454 and 357; at length $10^{12}$ the formula gives 2,121,419,311,430 vectors. We prove $K(53)=1913$, a 38-arm increase, and count shortest chains for every fixed pool on 141 arms.

## 1. From one stall to an explicit classification

For a unit-arm star on $2m+1$ leaves, rank interior backward-chord spans $d=1,\ldots,D$, $D=2m-3$, once each by absolute error (Section 4). Let $K(r)$ be the least odd size from which the $r$ longest spans permanently occupy the first $r$ places in strict descending order of span; ties and missing spans fail the test. Eventually its increments are 36 or 38, encoded by 0 and 1 [2,15].

Fix $h\ge1$. There are $h+1$ recurring length-$h$ patterns. Count overlapping occurrences from a starting rank. Let $F_{h,j}$ be the number of increments read when the $j$th distinct pattern first appears. The one-stall theorem [15] gives
$$F_{h,j}=h+j-1+E\mathbf1_{j>J},\qquad 1\le j\le h+1.$$
Here $E\ge1$ is the number of repeats in the sole stall, after discovery $J\le h$. No stall is encoded by $(J,E)=(h+1,0)$. Distinct pairs give distinct arrival vectors.

Put $\alpha=(\lambda-36)/2$, where $\lambda$ is the unique positive root of
$$x^6-30x^5-232x^4-2x^3-61x^2-24x-4=0.$$
Its value is $36.3799337236384\ldots$. Let $p,q,Q$ be consecutive continued-fraction denominators of $\alpha$, with $q\le h<Q$. On the first interval $1\le h<5$, set $p=q=1$, $Q=5$.

**Stall positions.** Exactly the following positions have positive limiting frequency:
$$\boxed{\begin{cases}J=p,p+1,\ldots,h,&q\le h\le p+q-2,\\J=q,q+1,\ldots,h,&p+q-1\le h<Q.\end{cases}}$$
Thus there are no missing positions between the first possible stall and the last discovery. At $p=79,q=100,Q=279$, the first possible position is 79 for $100\le h\le177$, then 100 for $178\le h\le278$.

All probabilities are limiting proportions of starting ranks for fixed $h$. The finite-word model [2] justifies this interpretation; a common phase for an infinite increment tail and an effective starting-rank bound are not asserted.

<!-- page -->
## 2. The explicit joint distribution

Use the following notation throughout Sections 2–3:
$$\delta=\|q\alpha\|,\quad\varepsilon=\|Q\alpha\|,\quad
t=h-q+1,\quad B=Q-h-1,$$
$$u=\max\{p-t,0\},\qquad \rho=B\bmod q,\qquad j_*=t+\rho.$$
The errors satisfy $Q\delta+q\varepsilon=1$ and $0<\varepsilon<\delta$. Empty integer ranges contribute nothing.

**Theorem 1 (positive atoms).** The no-stall mass is
$$p_h(h+1,0)=\begin{cases}1-(Q-1)\varepsilon,&B=0,\\(q+1)\delta,&B>0,\ \rho=0,\\2\delta,&B>0,\ \rho>0.\end{cases}$$
All other masses $p_h(j,e)=\Pr(J=j,E=e)$ are given by the table below. **Add contributions when the same pair occurs in more than one row.** Every unlisted pair has mass zero.

| Condition | Position $j$ | Excess $e$ | Contribution |
|:---|:---|:---|:---|
| Always | $q$ | $1,\ldots,B$ | $\delta$ |
| Always | $q$ | $B+1,\ldots,B+q$ | $\varepsilon$ |
| $u>0$ | $q$ | $u$ | $\delta$ |
| $u>0$ | $p$ | $1,\ldots,u$ | $\delta$ |
| $u>0$ | $p+1,\ldots,q-1$ | $u$ | $\delta$ |
| $B>0$ | $q+1,\ldots,h$ | $B$ | $\delta-\varepsilon$ |
| Always | $q+1,\ldots,h$ | $B+q$ | $\varepsilon$ |
| $\rho>0,\ j_*>q$ | $j_*$ | $1,\ldots,\rho$ | $\delta$ |
| $\rho>0$ | $\max(q,j_*)+1,\ldots,h$ | $\rho$ | $\delta$ |

**Position marginal.** Write $P_j=\Pr(J=j)$. In addition to the no-stall mass, the positive terms are
$$P_p=u\delta\quad(u>0),\qquad P_j=\delta\quad(p<j<q,\ u>0),$$
$$P_q=(B+\mathbf1_{u>0})\delta+q\varepsilon.$$
For $q<j\le h$,
$$P_j=\begin{cases}\delta,&B>0,\\\varepsilon,&B=0\end{cases}
+\rho\delta\mathbf1_{\rho>0,\ j=j_*}
+\delta\mathbf1_{\rho>0,\ j>\max(q,j_*)}.$$
The no-stall mass is always positive. So are all displayed contributions. This proves the stall-position statement once Theorem 1 is established, since $u>0$ is equivalent to $h\le p+q-2$.

<!-- page -->
## 2.1. Proof: reducing all shorter lengths

Let $T_d$ be the number of increments needed for complete collection at length $d$, $T_0=0$. Write $L_j=T_j-\max(2j-1,T_{j-1})$ for the last wait at length $j$. The pointwise input from [15, Theorems 1–2] is
$$G_{h,j}=\max\{1,L_j-(h-j)\},\qquad
p_h(j,e)=\Pr(L_j=h-j+e+1).$$
It follows from partial collection $F_{h,j}=\max(h+j-1,T_{j-1})$ [8] and the earliest-penultimate-arrival property when $L_j>1$ [12]. The former uses finite Sturmian factor complexity [13,14]; the latter uses the unique branching vertex of the Rauzy graph [11]. The same argument shows there is at most one stall. We now simplify the resulting law, rather than assume independence between different lengths.

**Last-wait input [12].** At a length $j$, denote its consecutive denominators by $v\le j<V$, their errors by $d,e'$, and its preceding denominator by $r$. Set $b=V-j$, $a=1+((b-1)\bmod v)$. For $g\ge2$, the positive contributions to $\Pr(L_j=g)$ are as follows; coincidences add.

| Length | Wait $g$ | Contribution |
|:---|:---|:---|
| $j=v$ | $2,\ldots,b$ | $d$ |
| $j=v$ | $r$ (if $r\ge2$) | $d$ |
| $j=v$ | $b+1,\ldots,V$ | $e'$ |
| $j>v,\ a=v$ | $2,\ldots,v$ | $d$ |
| $j>v,\ a<v$ | $a$ (if $a\ge2$) | $d$ |
| $j>v$ | $b$ (if $b\ge2$) | $d-e'$ |
| $j>v$ | $v+b$ | $e'$ |

This is the finite difference of the complete-collection law [1]: for $g\ge2$, the tail is $C_{j-1}(2j+g-3)-C_j(2j+g-2)$, where $C_j(W)=\Pr(T_j\le W)$. The table also gives $L_j\le v+V-j$.

**Before $p$.** If $j<p$, both denominators for $j$ are at most the denominator before $p$ and $p$. Their sum is at most $q$. Consequently $L_j\le q-j<h-j+2$, so no positive excess survives. This range is empty when $p=1$.

**From $p$ to $q-1$.** Here the denominator pair is $(p,q)$ and its second error is $\delta$. For $j=p$, only the upper interval of waits survives the strict cutoff $g>h-p+1$, giving $e=1,\ldots,u$, each with mass $\delta$. The isolated preceding-denominator term cannot survive because $q$ is at least the sum of the two preceding denominators. For $p<j<q$, only the largest wait $p+q-j$ can survive, giving excess $u$ and mass $\delta$ when $u>0$; all residue waits are at most $q-j<h-j+2$.

**At $q$.** Substitute $g=t+e$ in the boundary case $j=v=q$. The three contributions become $e=1,\ldots,B$ with mass $\delta$, $e=u$ with mass $\delta$ if $u>0$, and $e=B+1,\ldots,B+q$ with mass $\varepsilon$.

<!-- page -->
## 2.2. Proof: residues and the support count

**After $q$.** For $q<j\le h$, the bulk wait $Q-j$ gives $e=B$ with mass $\delta-\varepsilon$ if $B>0$. The largest wait $q+Q-j$ gives $e=B+q$ with mass $\varepsilon$.

It remains to treat $a_j=1+((Q-j-1)\bmod q)$. Put $z=h-j\ge0$, so $a_j=1+((B+z)\bmod q)$. If $z\ge q-1$, no residue wait exceeds the cutoff $z+1$. For $z<q-1$, write $B$ modulo $q$ as $\rho$. When $z+\rho=q-1$, one has $a_j=q$ and all surviving excesses are $1,\ldots,\rho$; this occurs precisely at $j=j_*$. When $z+\rho<q-1$, the only surviving excess is $\rho$, and $j>j_*$. When $z+\rho>q-1$, reduction modulo $q$ makes the wait at most $z+1$, so it does not survive. The two residue rows follow.

Finally, the no-stall event is $T_h=2h$. Substituting into the complete-collection CDF [1] gives the three no-stall values in Theorem 1. This finishes its proof and the claimed position marginal.

**Theorem 2 (number of arrival vectors).** Let $S(h)$ count pairs with positive mass, including no stall. If $B=0$, then $S(h)=Q$. If $B>0$, put $m=h-q$ and
$$\eta=\begin{cases}
0,&\rho=0,\\
\rho-1,&0<B<q,\ \rho>0,\ j_*>q,\\
0,&0<B<q,\ \rho>0,\ j_*\le q,\\
m,&B\ge q,\ \rho>0,\ j_*\le q,\\
q-1,&B\ge q,\ \rho>0,\ j_*>q.
\end{cases}$$
Then
$$\boxed{S(h)=Q+h-q+(2q-h-2)\mathbf1_{u>0}+\eta.}$$
Given $p,q,Q$, the formula uses a fixed number of integer operations, including one remainder; its bit cost is not claimed constant. It does not enumerate any arrival vectors.

**Proof.** For $B>0$, count no stall, $B+q$ atoms at $q$, and two at each of the $m$ positions after $q$. This gives $Q+m$. If $u>0$, the atoms before $q$ add $u+q-p-1=2q-h-2$. The extra mass at $(q,u)$ changes no support: $B-u=Q-p-q\ge0$.

When $B<q$, $\rho=B$. The later residue atoms coincide with the bulk atoms, except for $\rho-1$ new atoms at $j_*>q$. When $B\ge q$ and $\rho>0$, all residue atoms are new: there are $m$ if $j_*\le q$, or $\rho+h-j_*=q-1$ otherwise. These are exactly the cases of $\eta$. For $B=0$, $u=\rho=0$; the $q$ atoms at $q$, one at each later position, and no stall total $1+q+h-q=Q$.

<!-- page -->
## 3. Consequences and numerical examples

**Endpoint identities.** For every denominator interval,
$$\boxed{S(Q-1)=Q.}$$
At its left endpoint, if $p\ge2$,
$$\boxed{S(q)=q+Q-2.}$$
Indeed $u=p-1>0$, $\rho=p-1$, and $j_*=p<q$, so $\eta=0$ at $h=q$. The restriction is necessary: $p=1,q=5,Q=16$ gives $S(5)=16$, not 19. On the first interval $p=q=1,Q=5$, one likewise has $S(1)=5$.

**The switch inside $(q,Q)=(100,279)$.** The parameter $p$ equals 79. At $h=177$ there is still a mass at position 79, with $u=1$. At $h=178$, $u=0$, and all positions 79 through 99 disappear. Several excess lengths at other positions change simultaneously, so the support decreases by 97.

| Length $h$ | Positive stall positions $J$ | Arrival vectors $S(h)$ |
|---:|:---|---:|
| 99 | 79–99 | 100 |
| 100 | 79–100 | 377 |
| 177 | 79–177 | 454 |
| 178 | 100–178 | 357 |
| 278 | 100–278 | 279 |
| 279 | 100–279 | 1,493 |

Thus increasing the pattern length need not increase the number of collection processes. At a denominator boundary the number can instead jump upward. These statements concern support size, not the number $h+1$ of patterns being collected.

**Large lengths.** Both rational endpoints of the certified interval for $\alpha$ in Section 8 yield the same convergents through the first denominator exceeding $10^{12}$. Integer evaluation of Theorem 2 gives the following values. These are formula evaluations, not enumerations of all the arrival vectors.

| $h$ | $p$ | $q$ | $Q$ | $S(h)$ |
|---:|---:|---:|---:|---:|
| 10,000 | 3,927 | 6,638 | 30,479 | 40,477 |
| 1,000,000 | 104,713 | 591,161 | 10,154,450 | 11,154,449 |
| $10^9$ | 51,363,411 | 421,061,738 | 1,735,610,363 | 2,735,610,362 |
| $10^{12}$ | 24,247,181,671 | 78,369,437,840 | 1,121,419,311,431 | 2,121,419,311,430 |

For any fixed $h$, the required finite continued-fraction prefix can in principle be certified by refining rational isolating bounds for the algebraic number $\alpha$. Irrationality ensures that this finite certification terminates. The supplied count command certifies inputs up to $10^{12}$.

<!-- page -->
## 4. The exact threshold at rank 53

**Theorem 3.** $K(53)=1913$, an increase of 38 arms from $K(52)=1875$ [15, Theorem 3].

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

**Boundary witnesses.** The all-span binomial moments [4, §7] give the following exact rankings. The strict prefix counts the longest spans already in their required places. The archive includes the reduced rational differences $|E_{52}|-|E_{D-2}|$.

| Arms | Spans tested | $D-52$ | Candidate rank | Span-two rank | Strict prefix |
|---:|---:|---:|---:|---:|---:|
| 1,907 | 1,903 | 1,851 | 54 | 53 | 52 |
| 1,909 | 1,905 | 1,853 | 54 | 53 | 52 |
| 1,911 | 1,907 | 1,855 | 54 | 53 | 52 |
| 1,913 | 1,909 | 1,857 | 53 | 54 | 53 |
| 1,915 | 1,911 | 1,859 | 53 | 54 | 53 |
| 1,917 | 1,913 | 1,861 | 53 | 54 | 53 |

Failure at 1,911 gives the lower bound. The scan proves success at 1,913. The certificate begins at 1,915, overlapping the last two rows.

<!-- page -->

## 5. A certificate from 1,915 arms onward

In Sections 5 and 6, $q$ denotes a span offset. Fix $q=52$ and $m\ge957$. We must prove $E_0>E_1>\cdots>E_q>0$ and $E_q>|E_{2m-s}|$ for every $4\le s<2m-q$. Write $(x)_i$ for the falling factorial, with $(x)_0=1$.

**A fixed offset.** For $0\le p\le q$, set $s=2m-p$ in §4 and substitute $j=m-i$. Only $0\le i\le\lfloor p/2\rfloor$ can contribute. Now $a=p-2i$ and complementing the three binomials gives lower indices $a-2,a-1,a$. The binomial $\binom mj$ becomes $\binom mi$. Each term of $N$ is polynomial in $m$ of degree at most $i+3+a\le p+3$. Since $(2m)_{p+3}=p!B$ at this offset, the formula of [5, §2] gives
$$L_p=(2m+p)^4(2m)_{p+3},\qquad P_p=4mL_p E_p,\qquad \deg P_p\le p+8.$$
Thus $P_q$ is recovered exactly from 61 consecutive integer arguments beginning at 957. All denominators are positive on the ray.

**Adjacent comparisons.** For $0\le p<52$, a common denominator for $E_p-E_{p+1}$ is
$$4m(2m)_{p+4}(2m+p)^4(2m+p+1)^4.$$
Both cleared polynomials have degree at most $p+13$. Interpolate the numerator, cancel common linear factors and write $m=957+y$. In every one of the 52 pairs, numerator and denominator have positive constant terms and all remaining coefficients are nonnegative. This proves strict signed order down to $E_q$.

**Comparing both signs.** Put $L=L_q$, $P=P_q$ and $X=(2m-s)_q$. For $4\le s\le2m-q$, multiplication by $4mLw^4BX>0$ turns $E_q\pm E_{2m-s}$ into
$$V_\pm=X\left[Pw^4 B\ \pm\ L(UB-4mw^4N)\right]=\sum_j c_j^\pm(s)\binom mj.$$
The multipliers of $B$ and $N$ have total degree at most $\nu=2q+12=116$ in $m,s$. When computing a row, multiplying by $Am+C$ replaces the coefficient $c_j$ by
$$(Aj+C)c_j+Ajc_{j-1}.$$
This follows from $m\binom mj=j\binom mj+(j+1)\binom m{j+1}$. The initial rows in §4 and this recurrence specify every integer used below. The extra factor $X$ never vanishes on the comparison domain.

**Why the finite checks suffice.** Each multiplication raises the largest possible row index by at most one. Thus a row at fixed $s$ ends by $j=s+\nu$. For unbounded $s$ we instead control the coefficients as functions of two indices. The next section gives the degree bound that makes this second check finite.

<!-- page -->

## 6. Checking the signs on the infinite domain

**Large spans.** Put $a=2j-s$, $b=s-j$, so $j=a+b$. The row support satisfies $a\ge0$, $b\ge-\nu$. If $s=a+2b\ge2398$, then $b\ge600$ or $a\ge1200$. On the two resulting quadrants normalize as in [4, §3] by setting
$$H^\pm(a,b)=c_j^\pm(s)\frac{2^{2\nu}(b+\nu)!\,a!\,(j-1)_{\nu+3}}{2^a j!}.$$
The factor is positive there. A shift by $\ell$ in §5 contributes $(j)_\ell$ times a polynomial of degree at most $\nu-\ell$. After normalization the shifted binomial contributes, up to a power of two,
$$(b+\nu)_{\nu-\ell}(a)_{2\ell}(j-1)_{\nu+3}.$$
For $B$ the remaining factor has degree three. For $N$, division by the shifted binomial leaves a numerator of degree at most six over $(j-\ell-1)_3$, which cancels against $(j-1)_{\nu+3}$. The falling factorials vanish outside the original support. In either case the total degree is at most $3\nu+6=354$.

At each base take mixed forward differences of orders $(i,k)$ with $i+k\le354$. These $\binom{356}{2}=63{,}190$ entries per sign are all coefficients of the Newton expansion in the products $\binom{a-a_0}i\binom{b-b_0}k$. The products are nonnegative at integer points in the quadrant.

| Base $(a_0,b_0)$ | Sign | Positive | Zero | Negative |
|:---|:---:|---:|---:|---:|
| $(0,600)$ | $+$ | 45,448 | 17,742 | 0 |
| $(0,600)$ | $-$ | 45,147 | 18,043 | 0 |
| $(1200,-116)$ | $+$ | 60,398 | 2,792 | 0 |
| $(1200,-116)$ | $-$ | 60,345 | 2,845 | 0 |

At the first base the first positive horizontal orders are 52 for plus and 53 for minus. Choose the smallest $a$ of the same parity as $s$ at or above each order. For odd $s$ both choices are 53. For even $s$ they are 52 and 54. Plus requires $2m-s\ge52$, and minus is needed only for $2m-s\ge53$. Thus $a\le2m-s$, $j=(s+a)/2\le m$ and $b=(s-a)/2\ge600$. The positive horizontal term gives strict positivity.

**Remaining spans.** For $4\le s\le2397$ put $m_0=\max(957,\lceil(s+52)/2\rceil)$. Of 4,788 signed rows, 3,890 are already nonnegative. For the other 898, Vandermonde translation gives nonnegative coefficients $\sum_j c_j^\pm(s)\binom{m_0}{j-i}$ in the basis $\binom{m-m_0}i$. Only 268 minus rows vanish at the base, all at $s=2m_0-52$ with positive first difference. All other base values are positive.

At equality of spans, plus proves $2E_q>0$. Below the endpoint both signs are strict. Combining Sections 4–6 proves Theorem 3.

<!-- page -->

## 7. Shortest chains for every 141-arm pool

Number the leaves modulo 141. The allowed arcs comprise the directed rim, both hub spokes at each leaf and a fixed pool $S$ of optional directed arcs between distinct leaves, excluding rim arcs. A state is a spanning inclusion-minimal strongly connected subgraph. A move changes the state, deletes at most two arcs and may add allowed arcs simultaneously. The initial state consists of the rim and the two spokes at a prescribed leaf $b$. The target consists of all spokes. We count sequences of states.

**Theorem 4.** For every starting leaf and every one of the $2^{19599}$ pools the distance is 71 moves. Put $C=140!/2^{70}$. If $w(u,v)$ counts shortest chains using $u\to v$ at start zero, the number of shortest chains is
$$N_b(S)=3C+\sum_{(u,v)\in S}w\big((u-b)\bmod141,(v-b)\bmod141\big).$$

**Proof.** Each of the 141 rim arcs must be deleted, requiring at least 71 moves. The empty-pool construction attains this bound, with exactly $3C$ chains [6, Theorem 1]. A shortest chain has 142 deletion slots. Each optional arc introduced must be removed by the end, so at most one can occur, once introduced and once removed. Inclusion-minimality depends only on the arcs present. The chains using a given optional arc therefore remain exactly the same in every pool containing it. Add the disjoint classes and rotate the labels to start zero [6, Theorem 2].

**Timing counts.** There are $141\cdot139=19{,}599$ optional arcs. For each, the introduction and removal times satisfy $1\le i<j\le71$, giving $\binom{71}{2}=2485$ bins. The timing formulas [4, §5 and the references there] assign one profile to each family and span. The weight is the sum of its profile. Positive and zero counts include labelled arc multiplicities at start zero. First separate arcs incident with zero. Among the rest, forward arcs have $u<v$. A backward arc makes one contact for each true condition $u=140$ and $v=1$. Zero contacts give the interior family.

| Family | Arcs | Profiles | Positive bins | Zero bins |
|:---|---:|---:|---:|---:|
| Start-incident | 278 | 139 | 9,800 | 681,030 |
| Forward | 9,591 | 138 | 23,824,044 | 9,591 |
| Interior backward | 9,453 | 137 | 22,828,995 | 661,710 |
| One boundary contact | 276 | 138 | 243,110 | 442,750 |
| Both boundary contacts | 1 | 1 | 70 | 2,415 |
| **Total** | **19,599** | **553** | **46,906,019** | **1,797,496** |

The empty pool gives $3C$. For the singleton $b\to b+2$ the count is $3C+C/9730$. Allowing all optional arcs gives the reduced ratio
$$\frac{N_b(S_{\rm full})}{C}=\frac{9172494153220990842904706544261432907268282048366668668144973}{711138204949998477885182353989765850855734718144395420000}.$$

<!-- page -->

## 8. Reproducing the calculations

Extract the archive and run `python scripts/verify.py` with 64-bit Python 3.10 or later and Node.js 18 or later. The entry point runs sequentially under a Windows process-tree memory limit of 27,500,000,000 bytes. The expanded timing table is streamed into hashes without being written. The README gives count, distribution and fixed-pool queries.

**Exact classification and direct words.** For each $h=1,\ldots,1000$, the new explicit law is compared with the shorter-length law of [15] and with direct binary-word discovery. A tape of floor differences covers all $R(h)+1$ cut cells, where $R(h)=h-1+q+Q$ [3,7,10]. An ordered dictionary maintains first occurrences of actual length-$h$ strings. At every cut cell the program inspects all $h$ adjacent arrival differences, checks the unique-stall and earliest-arrival properties, and sums exact cell lengths by $(J,E)$.

| Check for lengths 1–1,000 | Result |
|:---|---:|
| Phase cells | 1,657,730 |
| Adjacent arrival differences | 1,037,552,705 |
| Positive arrival-vector masses compared | 1,425,245 |
| Cells without a stall | 5,666 |
| Joint-law, support and position disagreements | 0 |
| Position-marginal and completion-CDF disagreements | 0 |

The canonical joint-table digest also equals the v2.102 digest. The archive stores 1,000 classification rows and all atoms for fourteen example lengths, including 177, 178 and 278. It retains the preceding process summaries for comparison. The last-wait verifier regenerates 6,431 wait masses and reproduces the v2.99 coverage and v2.100 guarantee-table digests. These are author-side calculations, not external validation.

**Arithmetic and large inputs.** Probabilities are exact integer pairs $A+B\alpha$. Polynomial signs certify
$$\frac{18996686181920429097722420647103}{10^{32}}<\alpha<
\frac{18996686181920429097722420647104}{10^{32}}.$$
Both endpoints agree on the continued-fraction prefix used for the four large counts. All signs and rounded probabilities agree at both endpoints. Word floors and cut ordering are additionally checked using the separate bracket $3799337236384/(2\cdot10^{13})<\alpha<3799337236385/(2\cdot10^{13})$.

**Ranks and pools.** Direct sums and binomial moments agree on all 11,448 errors in the six rank windows. All 252,760 mixed differences are nonnegative. The 553 decoded timing profiles match all 1,374,205 direct entries. Both expanded streams contain 48,703,515 data rows and 10,816,237,998 bytes including the header, with the same SHA-256. Scope checks explicitly cover 141 arms, 137 interior spans and 9,453 interior arcs; six deliberately incorrect scope records are rejected. Checks also cover all 45 five-arm bins by state enumeration and reproduce both 139-arm tables from [15].

<!-- page -->
## Relation to earlier work

The recurrence bound is classical. Morse and Hedlund [3] give the uniform complete-collection guarantee. Rotondo and Vallée [10, equation (1.1)] state $R(h)=h-1+q+Q$. Their Section 2.1 defines the recurrence function as the maximum of a starting-position waiting time; their principal probability model varies the slope at a fixed factor length. Here the slope is fixed, the start varies, and the observable is the vector of all first discoveries. Their recurrence quotient and its limiting density are consequently different from the joint law in Theorem 1.

Initial non-repetitive complexity [9] counts initial distinct factors before the first repetition. It is exactly $J$ here, including the no-stall convention $J=h+1$. Theorem 1 includes its marginal and adds the stall duration. Bugeaud and Laurent [16] analyze Sturmian structure through slope, intercept and Ostrowski numeration, including repetitions near the beginning of a word. Continued fractions and initial repetitions therefore have an established connection; neither is introduced by this paper.

The inputs within GST are explicit: [2] gives the finite increment language and frequencies, [1] the complete-collection law, [8] partial collection, [12] the last-wait law, and [15] the one-stall theorem and the reduction to all shorter lengths. The new deduction here is the elimination of those shorter-length evaluations. Only the local triple $p,q,Q$ and the two errors are needed for the whole joint law. Counting overlapping support contributions gives Theorem 2 and the exact change in the first possible stall position.

These claims are about an explicit form and its consequences relative to the cited inputs. The comparison does not exclude every equivalent formulation elsewhere in the literature. No general new recurrence theorem or new Sturmian complexity principle is claimed. Sections 4–7 continue the exact rank and fixed-pool calculations of [4–6,15].

<!-- page -->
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

[12] Okino, K. (2026). Generative Structural Theory v2.101 — Waiting for the Last Increment Pattern of the Least Stabilization Threshold and Shortest-Chain Counts for Every 137-Arm Pool. Zenodo. [DOI 10.5281/zenodo.24751088](https://doi.org/10.5281/zenodo.24751088).

[13] de Luca, A. (1999). On the combinatorics of finite words. Theoretical Computer Science, 218(1), 13–39. [DOI 10.1016/S0304-3975(98)00248-5](https://doi.org/10.1016/S0304-3975(98)00248-5).

[14] Bucci, M., De Luca, A. and Fici, G. (2013). Enumeration and structure of trapezoidal words. Theoretical Computer Science, 468, 12–22. [DOI 10.1016/j.tcs.2012.11.007](https://doi.org/10.1016/j.tcs.2012.11.007).

[15] Okino, K. (2026). Generative Structural Theory v2.102 — The Full Collection Process and the Unique Waiting Interval for Increment Patterns of the Least Stabilization Threshold, and Shortest-Chain Counts for Every 139-Arm Pool. Zenodo. [DOI 10.5281/zenodo.24751115](https://doi.org/10.5281/zenodo.24751115).

[16] Bugeaud, Y. and Laurent, M. (2023). Combinatorial structure of Sturmian words and continued fraction expansion of Sturmian numbers. Annales de l’Institut Fourier, 73(5), 2029–2078. [DOI 10.5802/aif.3561](https://doi.org/10.5802/aif.3561). [Author preprint, arXiv:2104.09239](https://arxiv.org/abs/2104.09239).

© 2026 Koji Okino · [Creative Commons Attribution 4.0 International](https://creativecommons.org/licenses/by/4.0/).

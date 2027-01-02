# Generative Structural Theory v2.104 — Extrema, Growth and Cumulative Counts of Full Collection Processes for Increment Patterns of the Least Stabilization Threshold, and Shortest-Chain Counts for Every 143-Arm Pool

Koji Okino · SD Lab LLC · 5 December 2026  
ORCID 0009-0003-9273-9813 · https://doi.org/10.5281/zenodo.24763604

**Abstract.** How many different lists of discovery times can arise when we read successive increments of the least stabilization threshold? At pattern lengths 177, 178 and 179 the answer changes from 454 to 357 to 456. We determine the count $S(h)$ throughout every interval between consecutive convergent denominators. After two initial intervals, $S(h)/h$ is largest at the left endpoint and smallest at the last integer. We sum through $10^{12}$ using 23 denominator intervals. This count grows at most quadratically exactly when the partial quotients are bounded. We also prove $K(54)=1949$ and give exact shortest-chain counts for every fixed pool on 143 arms.

## 1. What the collection process records

On a star with $2m+1$ unit arms let $D=2m-3$. Rank the interior backward-chord spans $1,\ldots,D$ once each by absolute error (§4). Let $K(r)$ be the least odd size from which spans $D,D-1,\ldots,D-r+1$ occupy the first $r$ places in this strict order at every odd size. Missing spans and ties at required comparisons fail the test.

Eventually $K(r+1)-K(r)$ is 36 or 38. Encode these values by 0 and 1. Fix $h\ge1$ and read overlapping length-$h$ patterns from a starting rank. Write $F_{h,j}$ for the number of increments read by the first appearance of the $j$th distinct pattern. There are $h+1$ recurring patterns [2]. For sufficiently late starts at most one interval of repeats intervenes [7], so

$$
 F_{h,j}=h+j-1+E\mathbf1_{\{j>J\}},\qquad j=1,\ldots,h+1.
$$

If $E>0$, exactly $E$ repeats follow discovery $J\le h$. For no repeats use $(J,E)=(h+1,0)$. The vector records times, ignoring pattern identities. It determines $(J,E)$ uniquely. Define

$$
 \boxed{S(h)=\#\{(J,E)\text{ of positive limiting frequency at length }h\}.}
$$

For example, at $h=2$ the pair $(1,2)$ gives $(2,5,6)$, whereas $(2,2)$ gives $(2,3,6)$. The same completion time can arise from different processes.

The slope is $\alpha=(\lambda-36)/2=0.1899668618192\ldots$, with $\lambda$ the unique positive root of

$$x^6-30x^5-232x^4-2x^3-61x^2-24x-4=0.$$

The finite-word frequency theorem [2] permits the rotation model for each fixed window length. We take the limit over starts first and then vary $h$. No uniform starting rank for all lengths is needed.

## 2. Counts between consecutive denominators

Let $p,q,Q$ be consecutive convergent denominators of $\alpha$ with $q\le h<Q$. After the initial interval we have $1\le p<q$ and $Q=aq+p$, $a\ge1$. Integer ranges with the lower endpoint above the upper endpoint are empty.

**Theorem 1 (interval formula).** At $h=Q-1$ we always have $S(h)=Q$. For $q>1$ and $q\le h\le Q-2$, if $a=1$ the count is $Q+q-2$. If $a\ge2$ the count is

$$
 S(h)=\begin{cases}
 Q+h-2 &q\le h\le p+q-2,\\
 Q+h-1-(q-1)\mathbf1_{\{q\mid h+1-p\}} &p+q-1\le h\le Q-q-1,\\
 2Q-q-2 &Q-q\le h\le Q-2.
 \end{cases}
$$

On $1\le h<5$ use $p=q=1,\ Q=5$. The four counts are $5,6,7,5$.

**Proof.** Put $t=h-q+1$, $B=Q-h-1$, $u=\max(p-t,0)$, $\rho=B\bmod q$ and $j_*=t+\rho$. The support formula [1, Theorem 2] gives $Q$ when $B=0$. For $B>0$ it gives

$$
 S(h)=Q+h-q+(2q-h-2)\mathbf1_{\{u>0\}}+\eta,
\quad
 \eta=\begin{cases}
 0 &\rho=0,\\
 (\rho-1)\mathbf1_{\{j_*>q\}} &0<B<q,\ \rho>0,\\
 h-q &B\ge q,\ \rho>0,\ j_*\le q,\\
 q-1 &B\ge q,\ \rho>0,\ j_*>q .
 \end{cases}
$$

For $q=1$, $u=\rho=0$ and the nonterminal value is $Q+h-1$. Assume $q>1$. Since $B=(a-1)q+p-t$, the case $t<p$ gives $u>0$, $\rho=p-t$ and $j_*=p<q$. For $a=1$ this accounts for every nonterminal length and $\eta=0$. For $a\ge2$ one has $B\ge q$ and $\eta=h-q$. Substitution yields the constant and the initial increasing segment, respectively.

Now let $t\ge p$ and $B>0$, which forces $a\ge2$. Here $u=0$. If $B\ge q$, a zero residue occurs exactly at $h+1\equiv p\pmod q$. Otherwise $j_*$ is congruent to $p$ and exceeds $p$, hence exceeds $q$. The correction is therefore either zero or $q-1$, giving the middle line. For $0<B<q$, $j_*=(a-1)q+p>q$ and $\eta=B-1$. This gives the final constant. 

**The other initial interval.** For $(p,q,Q)=(1,5,16)$ the eleven values, in order from $h=5$ to $15$, are

$$16,\ 21,\ 22,\ 23,\ 24,\ 21,\ 25,\ 25,\ 25,\ 25,\ 16.$$

The minimum occurs twice. Both initial intervals must be excluded from the uniqueness assertion below.

## 2.1. Where the extrema occur

**Corollary 1.** Suppose $p\ge2$. The minimum is $Q$, attained only at $Q-1$. The following table lists all maximizers.

| **Condition** | **Maximum of $S(h)$** | **All maximizing lengths** |
|---|---|---|
| $a=1$ | $Q+q-2$ | $q,\ldots,Q-2$ |
| $a\ge2$ | $2Q-q-2$ | $Q-q,\ldots,Q-2$ |

**Proof.** Here $q\ge3$. When $a=1$ the assertion follows from the constant value before the endpoint. For $a\ge2$ the initial segment starts at $Q+q-2>Q$. Even a corrected middle value is $Q+h-q\ge Q+p-1>Q$. The final constant exceeds $Q$ and exceeds the initial maximum by $(a-2)q+2$. The last middle point $Q-q-1$ is corrected, and all earlier middle values are at most $2Q-q-3$. This proves the stated maximum and its exact range. 

**Example.** Take $(p,q,Q)=(79,100,279)$. The middle range consists of a single corrected length. The count drops by 97 and then rises by 99. It stays at 456 for 99 consecutive lengths.

See Figure 1 in the English PDF.
**Figure 1.** The count rises from 377 to 454, drops to 357, stays at 456 for 99 lengths and ends at 279. The two isolated low values at 178 and 278 come from different cases in Theorem 1.

**Why the first drop occurs.** The value at 177 is $279+177-2=454$. At 178 the ordinary middle expression gives 456, but $178+1-79=100$ is divisible by $q$. Subtracting 99 gives 357. The next length starts the plateau $2Q-q-2=456$. At 278 the endpoint identity replaces that plateau by $Q=279$.

Over this block the subtotal is $78(377+454)/2+357+99\cdot456+279=78{,}189$. Adding the previous $11{,}120$ gives $A(278)=89{,}309$.

## 3. Summing over pattern lengths

Count each length separately. Set $A(0)=0$ and $A(H)=\sum_{h=1}^H S(h)$ for integral $H\ge1$. A vector of length $h+1$ belongs only to the term indexed by $h$.

**Theorem 2 (prefix formula).** For each denominator interval $q\le H$, put

$$
 r=\min(H,Q-2),\quad n=\max(0,r-q+1),\quad T(x)=x(x+1)/2.
$$

Its contribution to $A(H)$, including the terminal value when reached, is

$$
 \boxed{n(Q-1)+\frac{n(q+r)}{2}+Q\mathbf1_{\{H\ge Q-1\}}-D_H.}
$$

Here $D_H=0$ in the first interval and $D_H=T(n)$ when $q>1,\ a=1$. For $q>1,\ a\ge2$ use

$$
 \begin{aligned}
 c&=\min\!\left(a-1,\max\!\left(0,\left\lfloor\frac{r+1-p}{q}\right\rfloor\right)\right),\\
 z&=\max(0,r-Q+q+1),\\
 D_H&=\min(n,p-1)+(q-1)c+T(z).
 \end{aligned}
$$

**Proof.** Start by summing $Q+h-1$ over the $n$ nonterminal lengths. For $a=1$ its excess over the constant increases from 1 to $n$. For $a\ge2$ it exceeds the first segment by one at each length. The middle segment contributes a deficit of $q-1$ exactly at $h=kq+p-1$ for $1\le k\le a-1$, of which $c$ have been reached. On the last plateau the deficits are $1,\ldots,z$. Adding the separate endpoint proves the formula. 

Convergent denominators grow at least as fast as the Fibonacci recurrence. Given the prefix through the first denominator greater than $H$, summation takes $O(\log H)$ integer operations. This bound counts arithmetic operations and excludes the cost of obtaining the prefix and the bit cost of large integers.

| **Limit $H$** | **Intervals** | **Cumulative count $A(H)$** | **Check** |
|---|---|---|---|
| $10^3$ | 7 | 1,425,245 | Sequential sum |
| $10^4$ | 11 | 175,299,971 | Sequential sum |
| $10^6$ | 16 | 4,939,374,920,766 | Sequential sum |
| $10^9$ | 19 | 1,661,320,266,050,497,270 | Interval sums |
| $10^{12}$ | 23 | 1,537,940,255,565,805,410,277,452 | Interval sums |

All five values use two equivalent interval formulas. Through $10^6$, each prefix was also checked by adding the pointwise count from [1]. The last two rows use only the interval sums. They require no enumeration of individual vectors.

## 3.1. Growth and normalized extrema

**Corollary 2.** For $p\ge2$ the unique maximum of $S(h)/h$ on $[q,Q)$ occurs at $q$ and its unique minimum at $Q-1$. Their values are

$$
 \frac{Q+q-2}{q}\qquad\text{and}\qquad\frac{Q}{Q-1}.
$$

**Proof.** Theorem 1 gives $Q\le S(h)\le Q+h-1$ throughout the interval. The lower bound and $h\le Q-1$ give the minimum and uniqueness. For $a=1$ the preterminal count is constant, and the terminal count is smaller. For $a\ge2$ and $h\ge q+1$ we have

$$
 \frac{S(h)}h\le1+\frac{Q-1}{q+1}<1+\frac{Q-2}{q}=\frac{S(q)}q,
$$

because $Q>q+2$. Thus division by $h$ moves the maximum to the left endpoint even when the raw maximum is attained near the right. 

**Corollary 3.** For the convergent denominators $q_n$ of the stated slope,

$$
 \boxed{\liminf_{h\to\infty}\frac{S(h)}h=1,\qquad
 \limsup_{h\to\infty}\frac{S(h)}h=1+\limsup_{n\to\infty}\frac{q_{n+1}}{q_n}.}
$$

The second equality is in the extended real numbers. The following three properties are equivalent.

$$
 S(h)=O(h)\quad\Longleftrightarrow\quad A(H)=O(H^2)
 \quad\Longleftrightarrow\quad \sup_n a_n<\infty,
$$

where $a_n$ are the continued-fraction partial quotients.

**Proof.** Discarding two finite intervals leaves $p\ge2$. Apply Corollary 2 to each subsequent block. The minima tend to 1 and the maxima differ from $1+Q/q$ by $-2/q$. Since $Q/q=a+p/q$ with $0<p/q<1$, bounded ratios and bounded partial quotients are equivalent. A linear pointwise bound gives a quadratic cumulative bound by summation.

Conversely, if the ratios are unbounded, take a subsequence with $Q/q\to\infty$ and $Q\ge2q$. Every length $q,\ldots,2q-1$ contributes at least $Q$. Consequently

$$
 \frac{A(2q-1)}{(2q-1)^2}\ \ge\ \frac{qQ}{(2q-1)^2}\ >\ \frac{Q}{4q}.
$$

This rules out a quadratic upper bound along that subsequence. 

Since $S(h)\ge h+1$, we also have $A(H)\ge H(H+3)/2$. Thus bounded partial quotients give $A(H)=\Theta(H^2)$. The finite continued-fraction calculation makes no decision on boundedness for this particular $\alpha$.

## 4. The exact threshold at rank 54

**Theorem 3.** $K(54)=1949$, an increase of 36 arms from $K(53)=1913$ [1, Theorem 3].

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

**Boundary witnesses.** The all-span binomial moments [4, §7] give the following exact rankings. The strict prefix counts the longest spans already in their required places. The archive includes the reduced rational differences $|E_{53}|-|E_{D-2}|$.

| Arms | Spans tested | $D-53$ | Candidate rank | Span-two rank | Strict prefix |
|---|---|---|---|---|---|
| 1,943 | 1,939 | 1,886 | 55 | 54 | 53 |
| 1,945 | 1,941 | 1,888 | 55 | 54 | 53 |
| 1,947 | 1,943 | 1,890 | 55 | 54 | 53 |
| 1,949 | 1,945 | 1,892 | 54 | 55 | 54 |
| 1,951 | 1,947 | 1,894 | 54 | 55 | 54 |
| 1,953 | 1,949 | 1,896 | 54 | 55 | 54 |

Failure at 1,947 gives the lower bound. The scan proves success at 1,949. The certificate begins at 1,951, overlapping the last two rows.

## 5. A certificate from 1,951 arms onward

In Sections 5 and 6, $q$ denotes a span offset. Fix $q=53$ and $m\ge975$. We must prove $E_0>E_1>\cdots>E_q>0$ and $E_q>|E_{2m-s}|$ for every $4\le s<2m-q$. Write $(x)_i$ for the falling factorial, with $(x)_0=1$.

**A fixed offset.** For $0\le p\le q$, set $s=2m-p$ in §4 and substitute $j=m-i$. Only $0\le i\le\lfloor p/2\rfloor$ can contribute. Now $a=p-2i$ and complementing the three binomials gives lower indices $a-2,a-1,a$. The binomial $\binom mj$ becomes $\binom mi$. Each term of $N$ is polynomial in $m$ of degree at most $i+3+a\le p+3$. Since $(2m)_{p+3}=p!B$ at this offset, the formula of [5, §2] gives

$$L_p=(2m+p)^4(2m)_{p+3},\qquad P_p=4mL_p E_p,\qquad \deg P_p\le p+8.$$

Thus $P_q$ is recovered exactly from 62 consecutive integer arguments beginning at 975. All denominators are positive on the ray.

**Adjacent comparisons.** For $0\le p<53$, a common denominator for $E_p-E_{p+1}$ is

$$4m(2m)_{p+4}(2m+p)^4(2m+p+1)^4.$$

Both cleared polynomials have degree at most $p+13$. Interpolate the numerator, cancel common linear factors and write $m=975+y$. In every one of the 53 pairs, numerator and denominator have positive constant terms and all remaining coefficients are nonnegative. This proves strict signed order down to $E_q$.

**Comparing both signs.** Put $L=L_q$, $P=P_q$ and $X=(2m-s)_q$. For $4\le s\le2m-q$, multiplication by $4mLw^4BX>0$ turns $E_q\pm E_{2m-s}$ into

$$V_\pm=X\left[Pw^4 B\ \pm\ L(UB-4mw^4N)\right]=\sum_j c_j^\pm(s)\binom mj.$$

The multipliers of $B$ and $N$ have total degree at most $\nu=2q+12=118$ in $m,s$. When computing a row, multiplying by $Am+C$ replaces the coefficient $c_j$ by

$$(Aj+C)c_j+Ajc_{j-1}.$$

This follows from $m\binom mj=j\binom mj+(j+1)\binom m{j+1}$. The initial rows in §4 and this recurrence specify every integer used below. The extra factor $X$ never vanishes on the comparison domain.

**Why the finite checks suffice.** Each multiplication raises the largest possible row index by at most one. Thus a row at fixed $s$ ends by $j=s+\nu$. For unbounded $s$ we instead control the coefficients as functions of two indices. The next section gives the degree bound that makes this second check finite.

## 6. Checking the signs on the infinite domain

**Large spans.** Put $a=2j-s$, $b=s-j$, so $j=a+b$. The row support satisfies $a\ge0$, $b\ge-\nu$. If $s=a+2b\ge2398$, then $b\ge600$ or $a\ge1200$. On the two resulting quadrants normalize as in [4, §3] by setting

$$H^\pm(a,b)=c_j^\pm(s)\frac{2^{2\nu}(b+\nu)!\,a!\,(j-1)_{\nu+3}}{2^a j!}.$$

The factor is positive there. A shift by $\ell$ in §5 contributes $(j)_\ell$ times a polynomial of degree at most $\nu-\ell$. After normalization the shifted binomial contributes, up to a power of two,

$$(b+\nu)_{\nu-\ell}(a)_{2\ell}(j-1)_{\nu+3}.$$

For $B$ the remaining factor has degree three. For $N$, division by the shifted binomial leaves a numerator of degree at most six over $(j-\ell-1)_3$, which cancels against $(j-1)_{\nu+3}$. The falling factorials vanish outside the original support. In either case the total degree is at most $3\nu+6=360$.

At each base take mixed forward differences of orders $(i,k)$ with $i+k\le360$. These $\binom{362}{2}=65{,}341$ entries per sign are all coefficients of the Newton expansion in the products $\binom{a-a_0}i\binom{b-b_0}k$. The products are nonnegative at integer points in the quadrant.

| Base $(a_0,b_0)$ | Sign | Positive | Zero | Negative |
|---|---|---|---|---|
| $(0,600)$ | $+$ | 46,968 | 18,373 | 0 |
| $(0,600)$ | $-$ | 46,662 | 18,679 | 0 |
| $(1200,-118)$ | $+$ | 62,472 | 2,869 | 0 |
| $(1200,-118)$ | $-$ | 62,418 | 2,923 | 0 |

At the first base the first positive horizontal orders are 53 for plus and 54 for minus. Choose the smallest $a$ of the parity of $s$ at or above the respective order. For odd $s$ take 53 and 55, and for even $s$ take 54 for both. Plus requires $2m-s\ge53$ and minus is needed only for $2m-s\ge54$. By parity $a\le2m-s$, so $j=(s+a)/2\le m$ and $b=(s-a)/2\ge600$. The positive horizontal term gives strict positivity.

**Remaining spans.** For $4\le s\le2397$ put $m_0=\max(975,\lceil(s+53)/2\rceil)$. Of 4,788 signed rows, 3,873 are already nonnegative. For the other 915, Vandermonde translation gives nonnegative coefficients $\sum_j c_j^\pm(s)\binom{m_0}{j-i}$ in the basis $\binom{m-m_0}i$. Only 251 minus rows vanish at the base, all at $s=2m_0-53$ with positive first difference. All other base values are positive.

At equality of spans, plus proves $2E_q>0$. Below the endpoint both signs are strict. Combining Sections 4–6 proves Theorem 3.

## 7. Shortest chains for every 143-arm pool

Number the leaves modulo 143. The allowed arcs comprise the directed rim, both hub spokes at each leaf and a fixed pool $S$ of optional directed arcs between distinct leaves, excluding rim arcs. A state is a spanning inclusion-minimal strongly connected subgraph. A move changes the state, deletes at most two arcs and may add allowed arcs simultaneously. The initial state consists of the rim and the two spokes at a prescribed leaf $b$. The target consists of all spokes. We count sequences of states.

**Theorem 4.** For every starting leaf and every one of the $2^{20163}$ pools the distance is 72 moves. Put $C=142!/2^{71}$. If $w(u,v)$ counts shortest chains using $u\to v$ at start zero, the number of shortest chains is

$$N_b(S)=3C+\sum_{(u,v)\in S}w\big((u-b)\bmod143,(v-b)\bmod143\big).$$

**Proof.** Each of the 143 rim arcs must be deleted, requiring at least 72 moves. The empty-pool construction attains this bound, with exactly $3C$ chains [6, Theorem 1]. A shortest chain has 144 deletion slots. Each optional arc introduced must be removed by the end, so at most one can occur, once introduced and once removed. Inclusion-minimality depends only on the arcs present. The chains using a given optional arc therefore remain exactly the same in every pool containing it. Add the disjoint classes and rotate the labels to start zero [6, Theorem 2].

**Timing counts.** There are $143\cdot141=20{,}163$ optional arcs. For each, the introduction and removal times satisfy $1\le i<j\le72$, giving $\binom{72}{2}=2556$ bins. The timing formulas [4, §5 and the references there] assign one profile to each family and span. The weight is the sum of its profile. Positive and zero counts include labelled arc multiplicities at start zero. First separate arcs incident with zero. Among the rest, forward arcs have $u<v$. A backward arc makes one contact for each true condition $u=142$ and $v=1$. Zero contacts give the interior family.

| Family | Arcs | Profiles | Positive bins | Zero bins |
|---|---|---|---|---|
| Start-incident | 282 | 141 | 10,082 | 710,710 |
| Forward | 9,870 | 140 | 25,217,850 | 9,870 |
| Interior backward | 9,730 | 139 | 24,179,050 | 690,830 |
| One boundary contact | 280 | 140 | 253,470 | 462,210 |
| Both boundary contacts | 1 | 1 | 71 | 2,485 |
| **Total** | **20,163** | **561** | **49,660,523** | **1,876,105** |

The empty pool gives $3C$. For the singleton $b\to b+2$ the count is $3C+C/10011$. Allowing all optional arcs gives the reduced ratio

$$\frac{N_b(S_{\rm full})}{C}=\frac{1892361701286278392487949740170648803449909564980772225563138031}{142585191940997911422712360099321533824720259640633009692000}.$$

## 8. Reproducing the calculations

Extract the ZIP and run python scripts/verify.py with 64-bit Python 3.10 or later and Node.js 18 or later. The entry point checks the manifest, runs the calculations sequentially and checks printed witnesses. On Windows it limits the process tree to 27,500,000,000 bytes. The recorded calculation used Linux. The README documents single-length and pool queries.

**Certifying the denominators.** Write $L=18996686181920429097722420647103$. Substitution of $36+2x$ into the polynomial on page 1 gives opposite signs at the bounds

$$
 \frac{L}{10^{32}}<\alpha<\frac{L+1}{10^{32}} .
$$

There is a single sign change in the polynomial coefficients, and the positive root lies between 36 and 37. It is irrational by the rational root theorem. Both endpoints yield the same convergents through denominator $1{,}121{,}419{,}311{,}431$. A fixed continued-fraction prefix occupies an interval, so the agreement certifies all 23 blocks. The last contributes $1{,}530{,}463{,}426{,}017{,}328{,}125{,}150{,}612$ through $10^{12}$.

**Counts and words.** At $h=1,\ldots,1000$ we compared Theorem 1 with the table and point formula from [1] and counted 1,425,245 positive atoms. For coprime $1\le p<q\le60$, $1\le a\le6$, we checked 796,140 length cases against the unsimplified expression, both summation methods and the applicable extrema. A separate sequential sum checked every prefix to $10^6$.

For 27 lengths listed in data/support_checks.json, a floor-difference tape generates actual binary words. We checked floors and the order of the rotation cuts at both ends of a second bracket with numerators 3799337236384 and 3799337236385 over $2\cdot10^{13}$. Scanning first occurrences across 34,838 phase intervals tested 28,888,765 adjacent arrival gaps. The resulting exact masses, represented as $A+B\alpha$, agreed with [1] for every pair $(J,E)$.

**Ranks and pools.** Direct sums and binomial moments agreed for 11,664 spans. All 261,364 mixed differences were nonnegative. The Python decoder matched 1,433,916 Node.js timing integers. Both expanded streams had 51,536,628 data rows and 11,650,757,500 bytes including the header, with the same SHA-256 digest. The programs check 139 interior spans and 9,730 interior arcs at 143 arms and reject six incorrect coverage records. All 45 five-arm bins agree with state enumeration. The two 141-arm tables reproduce [1] byte for byte.

These are author-side consistency checks. They give finite witnesses and reproducible certificates. The general conclusions use the proofs and the indicated earlier results.

## Relation to earlier work

Morse and Hedlund [3] give the shortest window guaranteeing every length-$h$ factor. In the notation of Rotondo and Vallée [8, equations (1.1)–(1.2)], the recurrence function and recurrence quotient are

$$
 R(h)=h-1+q+Q,\qquad \frac{R(h)+1}{h}=1+\frac{q+Q}{h}.
$$

Their principal model varies the slope at a fixed length. Here the slope is fixed. We count how many different first-arrival vectors have positive frequency as the starting rank varies. For example, from $h=177$ to $178$ the recurrence function increases from 555 to 556, while the vector count decreases from 454 to 357. Even the two normalized quantities differ. At a denominator $q$ with $p\ge2$, the recurrence quotient exceeds $S(q)/q$ by $1+2/q$.

The increment language comes from [2], the single interval of repeats from [7], and its joint law and pointwise support count from [1]. Sections 2–3 derive the complete interval shape, extremizers, cumulative formula and growth criteria from that count. Sections 4–7 specialize the earlier rank and timing methods [4–6] to the next cases. No classification of the infinite partial-quotient sequence is assumed.

## References

[1] Okino, K. (2026). Generative Structural Theory v2.103 — An Explicit Continued-Fraction Classification and Count of Full Collection Processes for Increment Patterns of the Least Stabilization Threshold, and Shortest-Chain Counts for Every 141-Arm Pool. Zenodo. https://doi.org/10.5281/zenodo.24763597

[2] Okino, K. (2026). Generative Structural Theory v2.95. Finite Patterns and Frequencies of 36- and 38-Arm Increments in the Least Stabilization Threshold and Shortest-Chain Counts for Every 125-Arm Pool. Zenodo. https://doi.org/10.5281/zenodo.24715546

[3] Morse, M. and Hedlund, G. A. (1940). Symbolic Dynamics II. Sturmian Trajectories. American Journal of Mathematics, 62(1), 1–42. https://doi.org/10.2307/2371431

[4] Okino, K. (2026). Generative Structural Theory v2.88. The Exact 1,367-Arm Threshold for the Thirty-Eighth-Largest Interior Backward-Chord Error and Shortest-Chain Counts for Every 111-Arm Pool. Zenodo. https://doi.org/10.5281/zenodo.24707377

[5] Okino, K. (2026). Generative Structural Theory v2.90. Computing the Least Stabilization Threshold at Any Fixed Rank and Counting Shortest Chains for Every 115-Arm Pool. Zenodo. https://doi.org/10.5281/zenodo.24707408

[6] Okino, K. (2026). Generative Structural Theory v2.37. Counting Shortest Chains on Odd Unit-Arm Stars, with Exact Weights for Seven and Nine Arms. Zenodo. https://doi.org/10.5281/zenodo.24575476

[7] Okino, K. (2026). Generative Structural Theory v2.102 — The Full Collection Process and the Unique Waiting Interval for Increment Patterns of the Least Stabilization Threshold, and Shortest-Chain Counts for Every 139-Arm Pool. Zenodo. https://doi.org/10.5281/zenodo.24751115

[8] Rotondo, P. and Vallée, B. (2017). The recurrence function of a random Sturmian word. Proceedings of ANALCO 2017, 100–114. https://doi.org/10.1137/1.9781611974775.10

© 2026 Koji Okino · CC BY 4.0.

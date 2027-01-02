# Generative Structural Theory v2.91 — The Asymptotic Growth of the Least Stabilization Threshold and Shortest-Chain Counts for Every 117-Arm Pool

Koji Okino · SD Lab LLC · ORCID 0009-0003-9273-9813  
2 December 2026 · [DOI 10.5281/zenodo.24715440](https://doi.org/10.5281/zenodo.24715440) · Final

**Abstract.** We determine the asymptotic growth of the least odd size $K(r)$ at which the $r$ longest spans stabilize permanently at the top of the absolute-error ranking. The limit of $K(r)/r$ is $36.3799337236384\ldots$. It is the unique positive root of a sextic. The proof derives a uniform error profile for spans proportional to the arm count, then compares its increasing branch with the error at span two. An integer certificate gives $K(41)=1475$. On 117 arms we compute the shortest-chain count for every fixed pool and designated start through 13,455 arc weights and all 23,021,505 introduction–removal counts.

## 1. The least threshold

Put $n=2m$, $k=n+1$. Label the leaves in rim order from the designated start zero. An interior backward chord $u\to v$ has $2\le v<u\le k-2$. Rank each span $d=u-v$ once, write $D=n-3$, and set $s=d+3$, $t=s/n$ and $p=n-s=D-d$. If $R$ is the single-chord weight divided by $(2m)!/2^m$, put [1–3]
$$F=\frac23-\frac4{(d+2)(d+3)}+\frac{d+4}{4m(d+2)},\qquad Z=n(F-R),$$
$$ A=\frac{t^2}{(2-t)^2}-\frac1m\left(\frac{t(48-44t+6t^2-t^3)}{4(2-t)^4}+\frac{\mathbf 1_{s=4}}2\right),\qquad E_p=A-Z.$$
Let $T_r(m)$ mean that offsets $0,\ldots,r-1$ occupy the first $r$ places in this order by strictly decreasing $|E_p|$. A tie with a competitor or an insufficient number of spans fails the test. As in [1], $K(r)$ is the least odd size from which $T_r$ holds at every odd size.

**Theorem 1.** As $r\to\infty$, $K(r)/r\to\lambda$, where $\lambda$ is the unique positive zero of
$$Q(x)=x^6-30x^5-232x^4-2x^3-61x^2-24x-4.$$
In particular, $36r<K(r)<37r$ for all sufficiently large $r$. This gives the explicit upper coefficient 37. The argument leaves the first rank for this inequality open.

![Signed limiting profile and its crossing with the magnitude of the span-two error.](figures/profile.svg)

<!-- page -->
## 2. Coefficients for spans proportional to size

For a series $f$ define
$$\mathcal B_{n,s} f=\frac{[x^s](1+x)^n f(x/(1+x))}{\binom ns}.$$
For each fixed $0<\delta<1$ and $\delta\le t\le1$, the exact generating function of [3, §7] gives, uniformly as $n\to\infty$,
$$ Z=\frac{n^2\mathcal B_{n,s}f_2+n\mathcal B_{n,s}f_1}{s(s-1)}+O_\delta(n^{-5}), $$
$$ f_2(t)=\frac{t^4}{(2-t)^2},\qquad f_1(t)=\frac{t^3(t^2-8t-4)}{2(2-t)^3}.$$

To see this, write $Y=x(2+x)$ and initially sum the two binomial moments over all $j$, giving $M_1=mY(1+Y)^{m-1}$ and $M_2=M_1+m(m-1)Y^2(1+Y)^{m-2}$. The required generating polynomial $G$ in [3] uses these moments with $j<4$ removed, and $Z=[x^s]G/[s(s-1)\binom ns]$ for $s\ge9$. Its numerator $(2+x)^5G$ is the sum, for $\ell=2,3,4$, of
$$2^{4-\ell}x^\ell\{(2+x)[a_\ell M_2+(b_\ell\ell+c_\ell)M_1]+b_\ell x(M_2-4M_1)\},$$
using triples $(1,4,-10),(0,8,-16),(0,4,-11)$ respectively. For the full moments, divide by $(1+x)^n$ and substitute $x=t/(1-t)$. Since $1+Y=(1+x)^2$, simplification gives $n^2f_2+nf_1$. Restoring the omitted terms changes $G$ by a bounded-degree polynomial in $x$ with coefficients $O(n^3)$ divided by $(2+x)^5$. Its coefficient at $s$ is $O(n^3(s+1)^4\,2^{-s})$. On $s\ge\delta n$ this is smaller than every inverse power after normalization.

**Transfer lemma.** For either rational function above, uniformly on $\delta\le t\le1$,
$$\mathcal B_{n,s}f=f+n^{-1}L_1 f+n^{-2}L_2 f+n^{-3}L_3 f+O_\delta(n^{-4}),$$
where $L_3 f$ is smooth on $[\delta,1]$, and
$$L_1 f=\tfrac12t(t-1)f'',\qquad L_2 f=L_1 f+\tfrac13t(t-1)(2t-1)f'''+\tfrac18t^2(t-1)^2 f''''.$$

*Proof.* On a monomial of degree $j\le s$ the operator gives $(s)_j/(n)_j$, with falling factorials. For $j>s$ it gives zero. Factor out $t^j$ in this ratio. The remaining product is
$$P_j(u)=\prod_{i=0}^{j-1}\frac{1-iu/t}{1-iu},\qquad u=1/n.$$
On $|u|\le\delta/[8(j+1)^2]$, the logarithmic series for each factor converges and their absolute sums are bounded by an absolute constant, since $\sum_{i<j} i |u|/\delta\le1/16$. Thus $P_j$ is uniformly bounded there. For $j\le n^{1/8}$, Cauchy's estimate bounds the remainder after the cubic term by $O_\delta((j+1)^8/n^4)$. These indices lie below $s$ for large $n$. The Taylor coefficients of $f$ are $O((3/2)^{-j})$. The omitted tail $j>n^{1/8}$ is negligible both in the exact operator (each monomial value is in $[0,1]$) and for each retained coefficient, whose growth is polynomial in $j$. The linear and quadratic terms in $P_j$ are $(1-1/t)\sum i$ and $\{(1-1/t^2)\sum i^2+[(1-1/t)\sum i]^2\}/2$. Expanding these polynomials in $(j)_a$ gives the displayed operators. The cubic term is likewise polynomial in $j$ with coefficients smooth in $t$, hence gives a smooth $L_3 f$. This proves the lemma up to the endpoint $t=1$.

<!-- page -->
## 3. The limiting profile and its crossing

Expanding $1/[s(s-1)]$ in §2 gives, with a smooth $J$ on each $[\delta,1]$,
$$m^2 E_{n-s}=H(t)+n^{-1}J(t)+O_\delta(n^{-2}),$$
$$H(t)=-\frac{t^6-12t^5+62t^4-12t^3+128t^2-432t+256}{8(2-t)^6}.$$
In detail, let $B_0=f_2$, $B_1=L_1f_2+f_1$, $B_2=L_2f_2+L_1 f_1$. The constant and linear coefficients of $Z$ are $B_0/t^2$ and $B_1/t^2+B_0/t^3$. These equal the corresponding terms in $A$ (as coefficients of $1,n^{-1}$). The next coefficient of $Z$ is $B_2/t^2+B_1/t^3+B_0/t^4=-4H$. The cubic term gives $J$ after multiplication by $m^2=n^2/4$. In particular successive scaled errors in increasing $s$ differ by $H'(t)/n+O_\delta(n^{-2})$. A bound on the error values alone of order $1/n$ would not establish the sign of these differences.

Set $b=9/10$. We need three signs. First, $H>-7/8$ throughout $[0,1]$. Second, $H(b)>0$ and $H'>0$ on $[b,1]$. For each interval $[a,c]$ in the table, substitute $t=(a+cy)/(1+y)$ into the indicated polynomial, multiply by $(1+y)^{\deg}$, then remove a positive constant. The coefficients in ascending powers of $y$ certify positivity, including the two endpoints.

| Polynomial | Interval | Coefficients |
|:---|:---|:---|
| $4(2-t)^6(H+7/8)$ | $[0,1/2]$ | 6144, 22272, 31616, 22192, 8156, 1632, 183 |
| Same | $[1/2,1]$ | 183, 564, 2816, 7056, 7568, 3456, 512 |
| $2(2-t)^7 H'$ | $[9/10,1]$ | 292089, 1099990, 1504900, 877000, 180000 |

Third, $H(t)=7/8$ has exactly one root $\alpha$ on $[0,1]$. Substitution of $t=1-1/x$ gives
$$4x^6(2-t)^6(H(t)-7/8)=Q(x).$$
The function $Q(x)/x^6$ increases strictly from $-\infty$ to 1 on $x>0$. Its zero lies strictly between $36.3799337236384$ and $36.3799337236385$ by rational substitution. Consequently $\alpha=1-1/\lambda=0.9725123193572\ldots$, $H(t)<7/8$ below $\alpha$, and $H(1)=9/8$. It follows that $\max_{[0,b]}|H|<7/8$, and that exact errors are positive and strictly increasing in $s$ throughout $b\le s/n\le1$ for all sufficiently large $n$.

<!-- page -->
## 4. Upper and lower bounds for the least threshold

**Upper bound.** Fix $c>\lambda$ and put $\beta=1-1/c$. If the odd size $k=n+1$ satisfies $k\ge cr$, the last proposed offset $q=r-1$ has $t_q=1-q/n\ge\beta>\alpha$. By §3 its scaled error is at least $H(\beta)-o(1)>7/8$, uniformly in these sizes. All offsets with $s/n\ge b$ have the required positive, strict order. On any fixed interval $[\delta,b]$ the absolute errors scaled by $m^2$ have maximum at most $\max_{[0,b]}|H|+o(1)<7/8$.

For the remaining small values of $s/n$ use the all-span estimate of [2, Theorem 2]. For $m\ge128$ it gives
$$m^2|E_p|\le \frac{9m}{4(2m-1)}-\frac{m(1-t)}{4(m+5)}
              =\frac78+\frac t4+O(m^{-1})$$
uniformly in $t$. Choose $0<\delta<b$ with $\delta/4<H(\beta)-7/8$. The strict margin excludes every span with $t<\delta$, even when $s$ stays bounded. All three comparisons hold simultaneously at every odd $k\ge cr$ once $r$ is large enough. Thus $K(r)$ is at most the least odd integer at least $cr$ and $\limsup K(r)/r\le\lambda$.

**Lower bound.** Fix $c$ with $36<c<\lambda$. At the largest odd size $k\le cr$, the last candidate has $t_q\to1-1/c\in(b,\alpha)$ as $r\to\infty$. Its scaled absolute error tends to $H(1-1/c)<7/8$. Span two, outside the proposed list for large $r$, satisfies $m^2 E_{n-5}\to-7/8$ by the $s=5$ row of [2, §3]. Hence $T_r$ fails at this size, and $K(r)>k$. Taking $c\uparrow\lambda$ gives the reverse bound. This completes the proof of Theorem 1. The limit concerns $K(r)/r$ and does not presume convergence of the individual increments.

<!-- page -->
## 5. The forty-first rank

**Theorem 2.** $K(41)=1475$. At 1,473 arms span two occupies place 41 and span 1,429 is in place 42. At 1,475 arms span 1,431 takes place 41 and span two moves to place 42. The exact all-span scan also identifies the competitors at the two earlier transitions.

| Rank | Last failure | Candidate rank / span-two rank | First settled size | Candidate rank / span-two rank |
|---:|---:|:---:|---:|:---:|
| 39 | 1,401 | 40 / 39 | 1,403 | 39 / 40 |
| 40 | 1,437 | 41 / 40 | 1,439 | 40 / 41 |
| 41 | 1,473 | 42 / 41 | 1,475 | 41 / 42 |

For ranks 38 through 41 the exact values satisfy $K(r)=36r-1$ [1, 3 and the table above], so these four ranks precede the eventual range of $36r<K(r)$ in Theorem 1.

**Certificate for every larger size.** For $m\ge750$ apply the integer certificate of [1, §4] with $q=40$. Write $w=4m-s$, $B=s(s-1)(s-2)\binom{2m}s$, $L=(2m+40)^4(2m)_{43}$ and $J_*=E_{40}$. The fixed-offset binomial sum of [1, §2] clears $J_*$ by $4mL$. For $s\le 2m-40$ clear $J_*\pm E_{n-s}$ by $4mLw^4 B(2m-s)_{40}$, which is positive. In the $\binom mj$ basis multiplication by $am+c$ sends row $v_j$ to $(aj+c)v_j+aj v_{j-1}$. Include the special rows at $s=4,\ldots,8$ from [2, §3].

The multiplier degree bound is $\nu=2q+12=92$. With $a=2j-s$, $h=s-j$, the support has $a\ge0$, $h\ge-\nu$. For $s\ge2398$ it lies on the union of the quadrants based at $(0,600)$ and $(1200,-92)$, since otherwise $s=a+2h\le2397$. As in [2, §4], normalize by $2^{2\nu}(h+\nu)!\,a!\,(j-1)_{\nu+3}/(2^a j!)$. A shift $\ell$ contributes the factors $(h+\nu)_{\nu-\ell}(a)_{2\ell}$. The factor $(j-1)_{\nu+3}$ cancels the three residual denominator factors from the binomial row. The resulting polynomial has total degree at most $3\nu+6=282$. On each quadrant the triangular grid of order 282 gives all 40,186 mixed forward differences for each sign. The numbers of positive entries are as follows. All remaining entries vanish.

| Quadrant base | Plus | Minus |
|:---|---:|---:|
| $(0,600)$ | 29,158 | 28,917 |
| $(1200,-92)$ | 38,240 | 38,199 |

At the first base the horizontal coefficient of order 40 for plus and of order 41 for minus is positive. To see strictness choose $a=40$ for even $s$ and $a=41$ for odd $s$ in the plus row. For the minus row strictly below the endpoint, choose $a=42$ for even $s$ and $a=41$ for odd $s$. Each choice has $h=(s-a)/2\ge600$ and $j=(s+a)/2\le m$. Thus the binomial sum is strictly positive where required. For $4\le s\le2397$ the verifier checks 4,788 sign rows on $m\ge\max(750,\lceil(s+40)/2\rceil)$, translating 690 rows. The only zero base values are the 469 endpoint minus rows, each with positive first forward difference. The adjacent signed differences at $p=0,\ldots,39$ have positive constant and nonnegative higher coefficients after clearing and translating to $m=750+y$. Hence $T_{41}$ holds for every $m\ge750$.

The exact scan of all spans at $736\le m<750$ finds a failure at 736 and success at each $737\le m<750$. A failure at 1,473 arms excludes every smaller proposed permanent threshold. This proves Theorem 2.

<!-- page -->
## 6. Shortest chains on 117 arms

The allowed arcs are the directed rim, the two hub spokes of every leaf, and a fixed pool $S$ of optional non-loop, non-rim leaf arcs. A state is a spanning inclusion-minimal strongly connected digraph. A move changes state and deletes at most two arcs. Initially the rim and both spokes of a prescribed leaf $b$ are present. The target consists of all spokes.

**Theorem 3.** Every one of the $2^{13455}$ pools and each prescribed start has distance 59. With $C_{117}=116!/2^{58}$ the number of shortest state sequences is
$$N_b(S)=3C_{117}+\sum_{(u,v)\in S}w((u-b)\bmod117,(v-b)\bmod117).$$
All 117 rim arcs must be deleted. The empty-pool construction [4] attains the lower bound of 59 moves with any prescribed start. Among the 118 deletion slots just one remains for an optional arc, so every chain using any such arc introduces it once and removes it once. The chains using none contribute $3C_{117}$ by [5]. Rotation and disjointness of the singleton-arc classes give the formula. The integer weights $w$ are in the archive.

| Family at start zero | Labelled arcs | Timing profiles |
|:---|---:|---:|
| Incident with the starting leaf | 230 | 115 |
| Forward | 6,555 | 114 |
| Interior backward | 6,441 | 113 |
| One boundary contact | 228 | 114 |
| Both boundary contacts | 1 | 1 |
| **Total** | **13,455** | **457** |

Each weight sums the counts for $1\le i<j\le59$, or 1,711 introduction–removal pairs. Evaluation of the timing formulas [1, §5; 2, §§5–6] yields **22,002,763 positive and 1,018,742 zero** labelled bins. For the singleton $b\to b+2$ the count is $3C_{117}+C_{117}/6670$. For the full pool,
$$\frac{N_b(S_{\mathrm{full}})}{C_{117}}=
\frac{174393778985565514387823670469619471881397923057198601}
     {19744126436937767326133775006718041495799266027600}.$$

<!-- page -->
## 7. Reproduction

Extract the ZIP and run **python scripts/verify.py**. The verifier checks the symbolic algebra, the rank-41 certificate, the finite all-span comparisons and the timing data. The timing encoder checks each reconstructed profile against the formula. The decoder sums all arc weights and streams all labelled bins through SHA-256. The 4,033,878,362-byte expanded TSV has digest in **data/expanded.json**. Further checks cover the 113 interior-span weights, all 45 single-arc bins by five-arm state enumeration, and the preceding 115-arm tables. The README gives dependencies and the command for counting a user-specified pool.

## References


[1] Okino, K. (2026). Generative Structural Theory v2.90. Computing the Least Stabilization Threshold at Any Fixed Rank and Counting Shortest Chains for Every 115-Arm Pool. Zenodo. [DOI 10.5281/zenodo.24707408](https://doi.org/10.5281/zenodo.24707408).

[2] Okino, K. (2026). Generative Structural Theory v2.89. Eventual Ordering of the Longest Spans at Every Fixed Rank and Shortest-Chain Counts for Every 113-Arm Pool. Zenodo. [DOI 10.5281/zenodo.24707392](https://doi.org/10.5281/zenodo.24707392).

[3] Okino, K. (2026). Generative Structural Theory v2.88. The Exact 1,367-Arm Threshold for the Thirty-Eighth-Largest Interior Backward-Chord Error and Shortest-Chain Counts for Every 111-Arm Pool. Zenodo. [DOI 10.5281/zenodo.24707377](https://doi.org/10.5281/zenodo.24707377).

[4] Okino, K. (2026). Generative Structural Theory v2.36. Optimal Reconfiguration on Unit-Arm Stars and Shortest-Chain Counts for Every Five-Arm Pool. Zenodo. [DOI 10.5281/zenodo.24575464](https://doi.org/10.5281/zenodo.24575464).

[5] Okino, K. (2026). Generative Structural Theory v2.37. Counting Shortest Chains on Odd Unit-Arm Stars, with Exact Weights for Seven and Nine Arms. Zenodo. [DOI 10.5281/zenodo.24575476](https://doi.org/10.5281/zenodo.24575476).

© 2026 Koji Okino · Creative Commons Attribution 4.0 International.

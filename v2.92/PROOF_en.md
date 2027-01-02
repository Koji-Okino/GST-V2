# Generative Structural Theory v2.92 — Bounded Error in the Least Stabilization Threshold and Shortest-Chain Counts for Every 119-Arm Pool

Koji Okino · SD Lab LLC · ORCID 0009-0003-9273-9813  
2 December 2026 · [DOI 10.5281/zenodo.24715488](https://doi.org/10.5281/zenodo.24715488)

**Abstract.** On odd unit-arm stars let $K(r)$ be the least size from which the $r$ longest interior backward-chord spans permanently occupy the top $r$ places by absolute error. We show that $K(r)-\lambda r$ has lower limit $c=-17.0235492504\ldots$ and upper limit $c+2$, where $\lambda=36.3799337236384\ldots$. Thus 18 arms is the smallest integer bound on the eventual absolute discrepancy. The proof extends the error expansion down to spans of vanishing relative size and retains the first correction at the crossing with span two. We certify $K(42)=1511$ by exact arithmetic. For 119 arms we compute the shortest-chain count for every fixed pool and starting leaf, including all 24,643,710 labelled introduction–removal counts.

## 1. The least threshold

Put $n=2m$, $k=n+1$. Label the leaves in rim order from a designated start 0. For an interior backward chord $u\to v$ with $2\le v<u\le k-2$, count its span $d=u-v$ once. Set $D=n-3$, $s=d+3$, $t=s/n$ and $p=D-d=n-s$. If $R$ is its weight divided by $n!/2^m$, the discrepancy of [1, §1] is $E_p=A-Z$, where
$$
 F=\frac23-\frac4{(d+2)(d+3)}+\frac{d+4}{4m(d+2)},\qquad Z=n(F-R),
$$
$$
 A=\frac{t^2}{(2-t)^2}-\frac1m\left(\frac{t(48-44t+6t^2-t^3)}{4(2-t)^4}
 +\frac{\mathbf1_{s=4}}2\right).
$$
Write $T_r(m)$ if the first $r$ offsets occupy the first $r$ places by strictly decreasing $|E_p|$, in order $0,\ldots,r-1$. Missing spans and ties at a required comparison fail the test. Then $K(r)$ is the least odd $k$ from which $T_r$ holds at every odd size.

**Theorem 1.** Let $\lambda$ be the unique positive root of
$$x^6-30x^5-232x^4-2x^3-61x^2-24x-4=0.$$
For the constant $c$ in §4,
$$\liminf_{r\to\infty}(K(r)-\lambda r)=c,\qquad
  \limsup_{r\to\infty}(K(r)-\lambda r)=c+2.$$
In particular, $15<\lambda r-K(r)<18$ for all sufficiently large $r$. The theorem gives an eventual bound and leaves the first rank for this inequality open.

<!-- page -->
## 2. A uniform expansion including small relative spans

Write $\mathcal B_{N,S}f=[x^S](1+x)^N f(x/(1+x))/\binom NS$. For $9\le s\le n$, the full-moment identity of [1, §2] uses
$$f_2(t)=\frac{t^4}{(2-t)^2},\qquad f_1(t)=\frac{t^3(t^2-8t-4)}{2(2-t)^3}.$$
Before restoring the omitted moments, $Z$ equals $(n^2\mathcal B_{n,s}f_2+n\mathcal B_{n,s}f_1)/[s(s-1)]$. To keep this normalization uniform down to small $s$, set $g_i(t)=f_i(t)/t^2$ with its analytic value at zero. The monomial identity $\mathcal B_{n,s}t^j=(s)_j/(n)_j$ for $j\le n$ (zero for $j>s$), where $(x)_j$ falls, gives
$$Z=\frac{n}{n-1}\mathcal B_{n-2,s-2}g_2+
       \frac{1}{n-1}\mathcal B_{n-2,s-2}g_1+O(n^{-6}).$$
Indeed, remove the first two factors from each falling factorial. The omitted-moment coefficient before normalization is $O(n^3(s+1)^4 2^{-s})$ [1, §2]. For $9\le s\le n/2$, $\binom ns\ge\binom n9$ for large $n$. For $s>n/2$ the exponential factor dominates every fixed power of $n$. This proves the stated uniform remainder after division by $s(s-1)\binom ns$.

**Uniform transfer.** For $f=g_1,g_2$, $0\le S\le N$ and $v=S/N$, the expansion of $\mathcal B_{N,S}f$ through $N^{-3}$ has smooth coefficient functions on $[0,1]$ and remainder $O(N^{-4})$. To prove it, for a monomial of degree $j\le N^{1/8}$ expand
$$P_j(v,u)=\prod_{i=0}^{j-1}\frac{v-iu}{1-iu},\qquad u=N^{-1}.$$
At $u=1/N$ this gives the correct zero even for $j>S$. On $|u|\le[8(j+1)^2]^{-1}$ and $|v|\le1$, its modulus is bounded by $\prod_i(1+i|u|)/(1-i|u|)=O(1)$. Cauchy's estimate gives a remainder $O((j+1)^8N^{-4})$. The Taylor coefficients of $f$ are $O((3/2)^{-j})$. Beyond $N^{1/8}$ the exact monomial values lie in $[0,1]$ (zero for $j>N$); their tail and the tails of the retained terms are smaller than every power of $N^{-1}$. Smoothness follows by the same bound on $|v|\le 11/10$ with the extra factor $(11/10)^j$, so the summed coefficient functions are analytic on a neighborhood of $[0,1]$.

In the shifted operators $v=(s-2)/(n-2)=t+2(t-1)/(n-2)$. Taylor expansion back in $1/n$ preserves uniformity. The coefficient functions agree for every $t>0$ with those obtained before shifting [1, §§2–3], by uniqueness of the grid expansion (take $n$ through multiples of a denominator at rational $t$, then use continuity). They therefore extend to $t=0$. This removes the loss of uniformity from division by $t^2$ at the short end.

<!-- page -->
## 3. Which span competes with the last candidate?

Write $W_n(s)=m^2E_{n-s}$. For every $9\le s\le n$, §2 gives
$$W_n(s)=H(t)+J(t)/n+O(n^{-2}),$$
$$H(t)=-\frac{t^6-12t^5+62t^4-12t^3+128t^2-432t+256}{8(2-t)^6},$$
$$J(t)=-\frac{t^8-16t^7+112t^6-446t^5+2116t^4-1856t^3-1968t^2+2432t-384}{8(2-t)^8}.$$

For an explicit check of the cubic coefficient, take $t>0$. In the product of §2 with $v=t$, factor out $t^j$. Let $A_i=(1-t^{-i})\sum_{h=0}^{j-1} h^i/i$ for $1\le i\le3$. The coefficients through degree three of the remaining product are $1,A_1,A_2+A_1^2/2,A_3+A_1A_2+A_1^3/6$. A multiplier $(j)_a$ on the Taylor coefficients of $f$ acts as $t^a f^{(a)}(t)$. Applying these rules to $f_2,f_1$ and expanding $1/[s(s-1)]$ yields the displayed $H,J$; the constant and $1/n$ terms of $Z$ cancel those of $A$. The script profile_algebra.py verifies these identities exactly.

For $4\le s\le8$, put $Z=N_s/[s(s-1)(s-2)\binom ns]$, with $b_i=\binom mi$. The special rows of [3, §3] give the following values by direct expansion.

| $s$ | $N_s$ | $\lim W_n(s)$ |
|---:|:---|:---:|
| 4 | $-12b_2-48b_3$ | $-1/8$ |
| 5 | $54b_3$ | $-7/8$ |
| 6 | $12b_3+128b_4$ | $-1/2$ |
| 7 | $320b_4+600b_5$ | $-1/2$ |
| 8 | $120b_4+1800b_5+2304b_6$ | $-1/2$ |

In particular $|W_n(5)|=7/8+g/n+O(n^{-2})$ with $g=147/32$. Let $b=9/10$, $\alpha=1-1/\lambda$. The sign certificates of [1, §3] give $H(\alpha)=7/8$, $\max_{[0,b]}|H|<7/8$, $H(b)>0$ and $\min_{[b,1]}H'>0$. By the uniform remainder, all $9\le s\le bn$ stay a fixed distance below $7/8$ in magnitude. The same holds for $s=4,6,7,8$. For $s/n\ge b$ the errors are positive and successive scaled errors differ by $H'(t)/n+O(n^{-2})>0$ whenever both spans are in this interval. Consequently, for large $n$ and $t_q=1-q/n$ near $\alpha$ or above it, $q=r-1$, the entire strict ranking holds exactly when $W_n(n-q)>|W_n(5)|$. Indeed, span two dominates all competitors below $b$, and the branch above $b$ is strictly ordered.

<!-- page -->
## 4. From a crossing to a permanent threshold

Define
$$\gamma=\frac{\lambda\,[g-J(\alpha)]}{H'(\alpha)},\qquad
   c=1-\lambda+\gamma,\qquad x_r=\lambda r+c.$$
Rational substitution brackets $\lambda$ between $36.3799337236384$ and $36.3799337236385$. Interval evaluation after substituting $\alpha=1-1/\lambda$ gives
$$-17.023549251<c<-17.023549250.$$
Both enclosures are checked by rational arithmetic in the archive.

Set $z=n-\lambda q$. Then $n(t_q-\alpha)=z/\lambda$. On any fixed window $|z|\le M$, the scaled difference satisfies
$$n\bigl(W_n(n-q)-|W_n(5)|\bigr)
   =\frac{H'(\alpha)}{\lambda}(z-\gamma)+O_M(n^{-1}).$$
Thus for any fixed $\varepsilon>0$ the sign is positive for $z\ge\gamma+\varepsilon$ and negative for $z\le\gamma-\varepsilon$ in that window, for all sufficiently large $r$. The positive conclusion holds for all larger sizes as well. Indeed, for $z\ge0$ we have $t_q\in[\alpha,1]$. With $h=\min_{[\alpha,1]}H'>0$, the left side is at least $hz/\lambda-\max_{[\alpha,1]}|J-g|-O(n^{-1})$. Choose $M$ large enough to make this positive for $z\ge M$ and to cover the lower window used below.

Since $k-x_r=z-\gamma$, every odd $k\ge x_r+\varepsilon$ passes. The largest odd $k\le x_r-\varepsilon$ fails, since it is within two arms of $x_r-\varepsilon$. For all sufficiently large $r$ this proves
$$x_r-\varepsilon<K(r)<x_r+2+\varepsilon.$$
Here the upper bound uses the least odd integer at least $x_r+\varepsilon$. The lower bound uses the odd successor of a failing size. Thus the argument applies to the **least permanent** threshold.

To see sharpness, $\lambda$ is irrational: it lies strictly between 36 and 37 and is a root of a monic integer polynomial. The residues of $x_r$ modulo 2 are dense, and each open interval is visited infinitely often, by irrational rotation. For completeness, pigeonholing fractional parts of multiples of $\lambda/2$ gives a positive-index step whose residue lies within any prescribed distance of 0, on either side. Repeating that step up to one turn gives a net with at most that spacing, starting in any tail of the sequence.

For fixed $0<\eta<1/4$, consider ranks where the distance from $x_r$ to the next odd integer lies in $(\eta,2\eta)$ or $(2-2\eta,2-\eta)$. Each set is infinite. With $\varepsilon<\eta$ the displayed bounds admit just that next odd integer. Letting $\eta\downarrow0$ gives the stated lower and upper limits. Since $-18<c<-17$ and $c+2<-15$, 18 is the smallest integer eventual bound for $|K(r)-\lambda r|$.

<!-- page -->
## 5. An exact threshold at rank 42

**Theorem 2.** $K(42)=1511=36\cdot42-1$. In the all-span rational comparison the first failed offset at 1,509 arms is 41. At 1,511 arms the 42 longest spans occupy the required places.

| Arms | Candidate span $D-41$ | Candidate rank | Span-two rank |
|---:|---:|---:|---:|
| 1,509 | 1,464 | 43 | 42 |
| 1,511 | 1,466 | 42 | 43 |

The exact generating function [4, §7] and the special rows in §3 check all 21 odd sizes from 1,509 through 1,549. All 20 after the failure pass. For the infinite tail use the binomial-row certificate [2, §4] at $q=41$, $m\ge775$. Write $w=4m-s$, $V=s(s-1)(s-2)\binom{2m}s$ and $L=(2m+41)^4(2m)_{44}$. The fixed-offset formula [2, §2] makes $4mL E_{41}$ a polynomial, since $(2m)_{44}=41! V$ at $s=2m-41$. For $4\le s\le 2m-41$ clear $E_{41}\pm E_{n-s}$ by $4mLw^4V(2m-s)_{41}>0$. Multiplication by $um+v$ sends a row with coefficients $c_j$ in the basis $\binom mj$ to $(uj+v)c_j+ujc_{j-1}$.

With multiplier degree $\nu=2q+12=94$, set $a=2j-s$, $h=s-j$. The support has $a\ge0$, $h\ge-\nu$. For $s\ge2398$, $s=a+2h$ puts every term in one of the two quadrants below. Normalize the rows by $2^{2\nu}(h+\nu)!a!(j-1)_{\nu+3}/(2^a j!)$. A shift by $\ell$ supplies $(h+\nu)_{\nu-\ell}(a)_{2\ell}$; the falling factorial in $j-1$ cancels the three residual denominator factors [2, §4; 4, §3]. The normalized degree is at most $3\nu+6=288$. On each quadrant, Newton expansion on the triangular grid gives 41,905 mixed differences per sign. The table counts positive differences; every other difference is zero.

| Quadrant base $(a,h)$ | Plus | Minus |
|:---|---:|---:|
| $(0,600)$ | 30,378 | 30,132 |
| $(1200,-94)$ | 39,894 | 39,852 |

At the first base the first positive horizontal orders are 41 and 42. To obtain a positive contributing row for even $s$, use $a=42$ for either sign. For odd $s$ use $a=41$ for plus, and $a=43$ for minus strictly below the endpoint. Then $h\ge600$ and $j=(s+a)/2\le m$. For $4\le s\le2397$, all 4,788 sign rows are checked at $m\ge\max(775,\lceil(s+41)/2\rceil)$, using translation for 708 rows. Exactly 445 endpoint minus rows have zero constant and every one has positive first difference. All 41 adjacent differences $E_p-E_{p+1}$ at $p<41$ have positive constants and nonnegative remaining coefficients after clearing and translating to $m=775+y$. Thus $E_{41}>0$, shorter spans are strictly below it in magnitude, and the longer spans are strictly ordered. This proves the entire tail starting at 1,551 arms; the finite scan gives minimality.

<!-- page -->
## 6. Shortest chains on 119 arms

The allowed digraph consists of a directed rim, both hub spokes of each leaf, and a fixed subset $S$ of the non-loop, non-rim directed leaf arcs. Each state is a spanning inclusion-minimal strongly connected subgraph. A move changes state and deletes at most two arcs. The initial state contains the rim and both spokes of one prescribed leaf $b$. The target contains all spokes and no rim arcs.

**Theorem 3.** All $2^{13923}$ pools and every designated start have shortest distance 60. With $C=118!/2^{59}$, the number of shortest state sequences is
$$N_b(S)=3C+\sum_{(u,v)\in S}w\bigl((u-b)\bmod119,(v-b)\bmod119\bigr).$$

All 119 rim arcs must leave. The empty-pool construction of [5] attains 60 moves at every start. Of the 120 available deletion slots, at most one can remove an optional arc. Any such arc in a shortest chain is therefore introduced once and removed once. The chains using none give $3C$ [6]; the disjoint classes using one arc add their weights. Rotation gives the rule for $b$.

| Arc family at start zero | Labelled arcs | Timing profiles |
|:---|---:|---:|
| Incident with the starting leaf | 234 | 117 |
| Forward | 6,786 | 116 |
| Interior backward | 6,670 | 115 |
| One boundary contact | 232 | 116 |
| Both boundary contacts | 1 | 1 |
| **Total** | **13,923** | **465** |

For each arc there are $\binom{60}{2}=1770$ pairs $1\le i<j\le60$ of introduction and removal moves. Evaluating the integer formulas of [2, §5; 3, §§5–6] gives **23,570,971 positive** and **1,072,739 zero** labelled bins. For $S=\{b\to b+2\}$ (modulo 119) the count is $3C+C/6903$. For all optional arcs,
$$\frac{N_b(S_{\mathrm{full}})}C=
\frac{1083181000215786920507411963440266112240737406903150637}
     {118481922452200586368271326170421304357144885588400}.$$

**Reproduction.** Run `python scripts/verify.py` from the extracted archive. The exact checks cover both profile coefficients, the algebraic enclosures, the rank-42 comparisons and the integer certificate. The 119-arm timing formula and the decoder of the packed table produce the same SHA-256 for the 4,415,738,299-byte expanded stream. Additional checks cover the 115 distinct interior weights, all 45 five-arm single-arc bins by direct graph enumeration, and the two complete 117-arm tables against [1]. The README includes the command for a prescribed start and user-supplied pool.

<!-- page -->
## References

[1] Okino, K. (2026). Generative Structural Theory v2.91. The Asymptotic Growth of the Least Stabilization Threshold and Shortest-Chain Counts for Every 117-Arm Pool. Zenodo. [DOI 10.5281/zenodo.24715440](https://doi.org/10.5281/zenodo.24715440).

[2] Okino, K. (2026). Generative Structural Theory v2.90. Computing the Least Stabilization Threshold at Any Fixed Rank and Counting Shortest Chains for Every 115-Arm Pool. Zenodo. [DOI 10.5281/zenodo.24707408](https://doi.org/10.5281/zenodo.24707408).

[3] Okino, K. (2026). Generative Structural Theory v2.89. Eventual Ordering of the Longest Spans at Every Fixed Rank and Shortest-Chain Counts for Every 113-Arm Pool. Zenodo. [DOI 10.5281/zenodo.24707392](https://doi.org/10.5281/zenodo.24707392).

[4] Okino, K. (2026). Generative Structural Theory v2.88. The Exact 1,367-Arm Threshold for the Thirty-Eighth-Largest Interior Backward-Chord Error and Shortest-Chain Counts for Every 111-Arm Pool. Zenodo. [DOI 10.5281/zenodo.24707377](https://doi.org/10.5281/zenodo.24707377).

[5] Okino, K. (2026). Generative Structural Theory v2.36. Optimal Reconfiguration on Unit-Arm Stars and Shortest-Chain Counts for Every Five-Arm Pool. Zenodo. [DOI 10.5281/zenodo.24575464](https://doi.org/10.5281/zenodo.24575464).

[6] Okino, K. (2026). Generative Structural Theory v2.37. Counting Shortest Chains on Odd Unit-Arm Stars, with Exact Weights for Seven and Nine Arms. Zenodo. [DOI 10.5281/zenodo.24575476](https://doi.org/10.5281/zenodo.24575476).

© 2026 Koji Okino · Creative Commons Attribution 4.0 International.

# Generative Structural Theory v2.97 — Lengths with Exactly Two Pattern Frequencies for Increments of the Least Stabilization Threshold and Shortest-Chain Counts for Every 129-Arm Pool

Koji Okino · SD Lab LLC · ORCID 0009-0003-9273-9813  
3 December 2026 · DOI 10.5281/zenodo.24717287

**Abstract.** Of the first trillion positive lengths, exactly 90 give two distinct limiting frequencies for patterns of consecutive threshold increments. All other lengths in that range give three. We classify the exceptional lengths by a sequence of mediants and prove that their natural density is zero. For the algebraic slope of this problem, Roth’s theorem gives a subpower bound on their count. We also establish $K(47)=1693$ and count shortest chains for every fixed pool on 129 arms.

## 1. Which lengths give two frequencies?

Label the leaves of a unit-arm star $0,\ldots,2m$ in rim order. An interior backward chord $u\to v$ satisfies $2\le v<u\le 2m-1$. Its span is $d=u-v$, with maximum $D=2m-3$. Rank each distinct span once by decreasing absolute error $|E_{D-d}|$ as defined in §4. Let $K(r)$ be the least odd size from which the $r$ longest spans occupy the top $r$ places in strictly decreasing order of span at every odd size. Missing spans and ties in required comparisons fail the test.

Eventually $K(r+1)-K(r)$ is 36 or 38 [1]. Encode these increments by 0 and 1. For each fixed $h\ge1$, take the limiting proportion of starting ranks for each recurring word of length $h$. Define $A(H)$ to count positive lengths $h\le H$ at which those proportions take exactly two distinct values.

**The slope.** Put $\alpha=(\lambda-36)/2$, where $\lambda$ is the positive root of
$$f(x)=x^6-30x^5-232x^4-2x^3-61x^2-24x-4.$$
There is one sign change. Direct substitution brackets the root strictly between 36.3799337236384 and 36.3799337236385. A rational root of this monic integer polynomial would be integral. Hence $\alpha$ is irrational and is algebraic since $f(36+2\alpha)=0$.

**Theorem 1.** Start with $a/b=0/1$ and $c/d=1/1$. At each step output $h=b+d-1$, then replace the endpoint on the same side of $\alpha$ as the mediant by that mediant. The outputs are precisely the lengths with two frequencies, once each in increasing order. Every other positive length gives three.

**Theorem 2.** There are infinitely many such lengths. For every integer $H\ge1$ and every $\varepsilon>0$,
$$\lfloor\log_2(H+1)\rfloor\le A(H),\qquad \lim_{H\to\infty}\frac{A(H)}H=0,\qquad A(H)=O_\varepsilon(H^\varepsilon).$$

<!-- page -->
## 2. Classification and rarity

**Proof of Theorem 1.** For order $h$, write $a/b<\alpha<c/d$ for the closest bracketing fractions of denominator at most $h$. By [1, §2], the $h+1$ recurring words have frequencies equal to the gaps between the circle points $\{-j\alpha\}$ for $0\le j\le h$. This is the classical three-gap setting [2]. By [1, Theorem 1], with $u=b\alpha-a$ and $v=c-d\alpha$, the multiplicities of $u,v,u+v$ are
$$h+1-b,\qquad h+1-d,\qquad b+d-h-1.$$
The first two are positive and $u\ne v$ by irrationality. Only the third can vanish.

The walk preserves $bc-ad=1$. Every interior fraction $p/q$ satisfies
$$q=d(bp-aq)+b(cq-dp)\ge b+d.$$
The reduced mediant $(a+c)/(b+d)$ attains equality. The current endpoints therefore apply to exactly the orders $\max(b,d)\le h\le b+d-1$. The next interval starts at $b+d$, and the first starts at 1. These successive intervals cover all positive orders. Only the last order of each interval gives two frequencies.

**Elementary bounds.** Let $h_i$ be the output at step $i$, starting at 1. Write $Q$ for the denominator of the endpoint retained at this step. Then
$$h_{i+1}-h_i=Q\le\max(b,d)\le b+d-1=h_i.$$
Thus $h_{i+1}+1\le2(h_i+1)$. Since $h_1=1$, induction gives $h_i+1\le2^i$. Taking $i=\lfloor\log_2(H+1)\rfloor$ yields $h_i\le H$ and hence $A(H)\ge i$.

Neither endpoint can stay fixed forever. Repeated mediants would converge to that rational endpoint while still bracketing the irrational slope. Both denominators therefore tend to infinity. For any integer $M>0$, all sufficiently late output gaps are at least $M$, so $\limsup A(H)/H\le1/M$. This proves density zero for any irrational slope in the same gap problem.

**The algebraic bound.** Group consecutive steps retaining the same endpoint $p/Q$ into a maximal run of length $L$. Let $R$ be the other denominator at its start. After the run the bracket has width $1/[Q(R+LQ)]$, so
$$0<|\alpha-p/Q|<\frac1{Q(R+LQ)}<\frac1{LQ^2}.$$
Roth’s theorem [3, p. 2] gives $|\alpha-p/Q|\ge Q^{-2-\delta}$ for every fixed $\delta>0$ and all sufficiently large reduced denominators. Hence $L<Q^\delta$ eventually.

At the switch, the endpoint with denominator $R+LQ$ becomes fixed. The first update of the new run replaces the previously fixed endpoint $p/Q$. If run $i$ retains denominator $Q_i$ for $L_i$ steps, then
$$Q_{i+2}=Q_i+L_{i+1}Q_{i+1}\ge Q_i+Q_{i+1}.$$
Consequently $Q_{i+2}\ge2Q_i$ since $Q_{i+1}>Q_i$. Only $O(\log(H+1))$ runs can contribute, since a contributing run has $Q\le H$. Including the possibly truncated last run gives $A(H)=O_\delta(1+H^\delta\log(H+1))$. Take $\delta=\varepsilon/2$ to finish Theorem 2.

<!-- page -->
## 3. Counting up to a trillion

**An exact decision at each step.** For a proposed mediant $p/q$, compute the integer
$$T(p,q)=q^6 f(36+2p/q).$$
Its sign is negative below $\alpha$ and positive above. It cannot be zero. Thus no rounded approximation to the slope enters the walk. Stop after recording the first length larger than $H$.

| Upper limit $H$ | $A(H)$ | Last length $\le H$ | First length $>H$ |
|---:|---:|---:|---:|
| 64 | 10 | 57 | 78 |
| 100 | 12 | 99 | 178 |
| 1,000 | 17 | 936 | 1,215 |
| 10,000 | 22 | 6,637 | 10,564 |
| 1,000,000 | 35 | 695,873 | 1,287,034 |
| 1,000,000,000 | 66 | 893,486,886 | 1,314,548,624 |
| 1,000,000,000,000 | 90 | 964,680,435,750 | 1,043,049,873,590 |

**Where the next length comes from.** At order 64 the neighbours are $11/58$ and $4/21$. They remain neighbours through order 78. At that order the 79 words split into 21 of frequency $58\alpha-11$ and 58 of frequency $4-21\alpha$. The mediant $15/79$ lies below $\alpha$, so the upper endpoint stays and the next output is $78+21=99$. The first 17 outputs are
$$1,2,3,4,5,10,15,20,36,57,78,99,178,278,378,657,936.$$

**Counting by runs.** If $p/Q$ stays fixed and the other endpoint starts at $r/R$, the successive trial fractions are $(r+tp)/(R+tQ)$ for $t=1,2,\ldots$. Their corresponding lengths form the arithmetic progression $R+tQ-1$. These fractions move strictly toward $p/Q$, so binary search gives the largest $t$ on the original side of $\alpha$ with $R+tQ\le H+1$. Jumping by that many steps reproduces every count and both boundary lengths in the table.

**Direct partitions.** For each $h$ from 1 to 1,000 we also sort the $h+1$ cuts directly. The rational bounds in §1 put each $j\alpha$ for $1\le j\le1000$ strictly between the same consecutive integers at both ends. Subtracting any two indices shows that the order cannot change. Each gap is stored as an integer pair $(A,B)$ for $A+B\alpha$. Scanning all denominators through $h$ supplies the two neighbours separately. All 1,000 multisets agree with §2. This checks the multiplicities as well as the distinction between two and three frequencies.

<!-- page -->
## 4. The exact threshold at rank 47

**Theorem 3.** $K(47)=1693$, an increase of 36 arms from $K(46)=1657$ [1, Theorem 2].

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

**Boundary witnesses.** The all-span binomial moments [4, §7] give the following exact rankings. The strict prefix counts the longest spans already in their required places. The archive includes the reduced rational differences $|E_{46}|-|E_{D-2}|$.

| Arms | Spans tested | $D-46$ | Candidate rank | Span-two rank | Strict prefix |
|---:|---:|---:|---:|---:|---:|
| 1,691 | 1,687 | 1,641 | 48 | 47 | 46 |
| 1,693 | 1,689 | 1,643 | 47 | 48 | 47 |
| 1,695 | 1,691 | 1,645 | 47 | 48 | 47 |

Failure at 1,691 gives the lower bound. The scan proves success at 1,693. The certificate starts at 1,695, overlapping the last row.

<!-- page -->
## 5. A certificate from 1,695 arms onward

Fix $q=46$ and $m\ge847$. We must prove $E_0>E_1>\cdots>E_q>0$ and $E_q>|E_{2m-s}|$ for every $4\le s<2m-q$. Write $(x)_i$ for the falling factorial, with $(x)_0=1$.

**A fixed offset.** For $0\le p\le q$, set $s=2m-p$ in §4 and substitute $j=m-i$. Only $0\le i\le\lfloor p/2\rfloor$ can contribute. Now $a=p-2i$ and complementing the three binomials gives lower indices $a-2,a-1,a$. The binomial $\binom mj$ becomes $\binom mi$. Each term of $N$ is polynomial in $m$ of degree at most $i+3+a\le p+3$. Since $(2m)_{p+3}=p!B$ at this offset, the formula of [5, §2] gives
$$L_p=(2m+p)^4(2m)_{p+3},\qquad P_p=4mL_p E_p,\qquad \deg P_p\le p+8.$$
Thus $P_q$ is recovered exactly from 55 consecutive integer arguments beginning at 847. All denominators are positive on the ray.

**Adjacent comparisons.** For $0\le p<46$, a common denominator for $E_p-E_{p+1}$ is
$$4m(2m)_{p+4}(2m+p)^4(2m+p+1)^4.$$
Both cleared polynomials have degree at most $p+13$. Interpolate the numerator, cancel common linear factors and write $m=847+y$. In every one of the 46 pairs, numerator and denominator have positive constant terms and all remaining coefficients are nonnegative. This proves strict signed order down to $E_q$.

**Comparing both signs.** Put $L=L_q$, $P=P_q$ and $X=(2m-s)_q$. For $4\le s\le2m-q$, multiplication by $4mLw^4BX>0$ turns $E_q\pm E_{2m-s}$ into
$$V_\pm=X\left[Pw^4 B\ \pm\ L(UB-4mw^4N)\right]=\sum_j c_j^\pm(s)\binom mj.$$
The multipliers of $B$ and $N$ have total degree at most $\nu=2q+12=104$ in $m,s$. To compute a row, multiplication by $Am+C$ replaces its coefficient $c_j$ by
$$(Aj+C)c_j+Ajc_{j-1}.$$
This follows from $m\binom mj=j\binom mj+(j+1)\binom m{j+1}$. The initial rows in §4 and this recurrence specify every integer used below. The extra factor $X$ never vanishes on the comparison domain.

<!-- page -->
## 6. Checking the signs on the infinite domain

**Large spans.** Put $a=2j-s$, $b=s-j$, so $j=a+b$. The row support satisfies $a\ge0$, $b\ge-\nu$. If $s=a+2b\ge2398$, then $b\ge600$ or $a\ge1200$. On the two resulting quadrants normalize as in [4, §3] by setting
$$H^\pm(a,b)=c_j^\pm(s)\frac{2^{2\nu}(b+\nu)!\,a!\,(j-1)_{\nu+3}}{2^a j!}.$$
The factor is positive there. A shift by $\ell$ in §5 contributes $(j)_\ell$ times a polynomial of degree at most $\nu-\ell$. After normalization the shifted binomial contributes, up to a power of two,
$$(b+\nu)_{\nu-\ell}(a)_{2\ell}(j-1)_{\nu+3}.$$
For $B$ the remaining factor has degree three. For $N$, division by the shifted binomial leaves a numerator of degree at most six over $(j-\ell-1)_3$, which cancels against $(j-1)_{\nu+3}$. The falling factorials vanish outside the original support. In either case the total degree is at most $3\nu+6=318$.

At each base take mixed forward differences of orders $(i,k)$ with $i+k\le318$. These $\binom{320}{2}=51{,}040$ entries per sign are all coefficients of the Newton expansion in the products $\binom{a-a_0}i\binom{b-b_0}k$. The products are nonnegative at integer points in the quadrant.

| Base $(a_0,b_0)$ | Sign | Positive | Zero | Negative |
|:---|:---:|---:|---:|---:|
| $(0,600)$ | $+$ | 36,853 | 14,187 | 0 |
| $(0,600)$ | $-$ | 36,582 | 14,458 | 0 |
| $(1200,-104)$ | $+$ | 48,689 | 2,351 | 0 |
| $(1200,-104)$ | $-$ | 48,642 | 2,398 | 0 |

At the first base the first positive horizontal orders are 46 for plus and 47 for minus. For even $s$ take $a=46$ for plus and $a=48$ for minus. For odd $s$ take $a=47$ for both. Use minus only for $s<2m-46$. Parity then gives $j=(s+a)/2\le m$, and $b=(s-a)/2\ge600$. The indicated positive Newton coefficient contributes strictly to the chosen row entry.

**Remaining spans.** For $4\le s\le2397$ put $m_0=\max(847,\lceil(s+46)/2\rceil)$. Of 4,788 signed rows, 3,994 are already nonnegative. For the other 794, Vandermonde translation gives nonnegative coefficients $\sum_j c_j^\pm(s)\binom{m_0}{j-i}$ in the basis $\binom{m-m_0}i$. Only 375 minus rows vanish at the base, all at $s=2m_0-46$ with positive first difference. All other base values are positive.

At equality of spans, plus proves $2E_q>0$. Below the endpoint both signs are strict. Combining §§4–6 proves Theorem 3.

<!-- page -->
## 7. Shortest chains for every 129-arm pool

Number the leaves modulo 129. The allowed arcs comprise the directed rim, both hub spokes at each leaf and a fixed pool $S$ of optional directed arcs between distinct leaves, excluding rim arcs. A state is a spanning inclusion-minimal strongly connected subgraph. A move changes the state, deletes at most two arcs and may add allowed arcs simultaneously. The initial state consists of the rim and the two spokes at a prescribed leaf $b$. The target consists of all spokes. We count sequences of states.

**Theorem 4.** For every starting leaf and every one of the $2^{16383}$ pools the distance is 65 moves. Put $C=128!/2^{64}$. If $w(u,v)$ counts shortest chains using $u\to v$ at start zero, the number of shortest chains is
$$N_b(S)=3C+\sum_{(u,v)\in S}w\big((u-b)\bmod129,(v-b)\bmod129\big).$$

**Proof.** Each of the 129 rim arcs must be deleted, requiring at least 65 moves. The empty-pool construction attains this bound, with exactly $3C$ chains [6, Theorem 1]. A shortest chain has 130 deletion slots. Each optional arc introduced must be removed by the end, so at most one can occur, once introduced and once removed. Inclusion-minimality depends only on the arcs present. The chains using a given optional arc therefore remain exactly the same in every pool containing it. Add the disjoint classes and rotate the labels to start zero [6, Theorem 2].

**Timing counts.** There are $129\cdot127=16{,}383$ optional arcs. For each, the introduction and removal times satisfy $1\le i<j\le65$, giving $\binom{65}{2}=2080$ bins. The timing formulas [4, §5 and the references there] assign one profile to each family and span. The weight is the sum of its profile. Positive and zero counts include labelled arc multiplicities at start zero.

| Family | Arcs | Profiles | Positive bins | Zero bins |
|:---|---:|---:|---:|---:|
| Start-incident | 254 | 127 | 8,192 | 520,128 |
| Forward | 8,001 | 126 | 16,634,079 | 8,001 |
| Interior backward | 7,875 | 125 | 15,876,000 | 504,000 |
| One boundary contact | 252 | 126 | 186,816 | 337,344 |
| Both boundary contacts | 1 | 1 | 64 | 2,016 |
| **Total** | **16,383** | **505** | **32,705,151** | **1,371,489** |

The empty pool gives $3C$. For the singleton $b\to b+2$ the count is $3C+C/8128$. Allowing all optional arcs gives the reduced ratio
$$\frac{N_b(S_{\rm full})}{C}=\frac{18580550868647473118797999866597749349651742752994739027}{1725291484624988576150355194372123584307347892512800}.$$

<!-- page -->
## 8. Reproducing the results

Extract the ZIP and run `python scripts/verify.py` with Python and Node.js. The README explains how to count a selected pool or query a different upper limit.

**Lengths.** The 91 rows in `data/lengths.tsv` contain both neighbours, the mediant and the signed integer $T(p,q)$. The last row rules out further lengths through a trillion. The verifier also checks the seven cutoffs by runs and the first 1,000 orders by direct circle partitions.

**Rank 47.** Direct binomial summation and the moment method agree on all 5,067 signed errors at the three boundary sizes. The verifier reconstructs the endpoint polynomial and checks the 46 adjacent comparisons, 204,160 mixed differences and 4,788 remaining signed rows.

**Timing tables.** The decoder reconstructs the first row and diagonal, then uses the changes in removal time and their slopes in introduction time. All $505\cdot2080=1{,}050{,}400$ integers match the direct formulas. The two expanded streams of 34,076,640 labelled data rows have the same SHA-256 digest and occupy 6,755,704,569 bytes each including the header. The checks also cover all 125 interior weights in §4 and 45 bins from a five-arm state enumeration. Both regenerated 127-arm tables match [1] byte for byte.

## References

[1] Okino, K. (2026). Generative Structural Theory v2.96. Frequencies and Multiplicities of Increment Patterns in the Least Stabilization Threshold and Shortest-Chain Counts for Every 127-Arm Pool. Zenodo. [DOI 10.5281/zenodo.24715604](https://doi.org/10.5281/zenodo.24715604).

[2] van Ravenstein, T. (1988). The Three Gap Theorem (Steinhaus Conjecture). Journal of the Australian Mathematical Society, Series A, 45(3), 360–370. [DOI 10.1017/S1446788700031062](https://doi.org/10.1017/S1446788700031062).

[3] Roth, K. F. (1955). Rational approximations to algebraic numbers. Mathematika, 2(1), 1–20. [DOI 10.1112/S0025579300000644](https://doi.org/10.1112/S0025579300000644).

[4] Okino, K. (2026). Generative Structural Theory v2.88. The Exact 1,367-Arm Threshold for the Thirty-Eighth-Largest Interior Backward-Chord Error and Shortest-Chain Counts for Every 111-Arm Pool. Zenodo. [DOI 10.5281/zenodo.24707377](https://doi.org/10.5281/zenodo.24707377).

[5] Okino, K. (2026). Generative Structural Theory v2.90. Computing the Least Stabilization Threshold at Any Fixed Rank and Counting Shortest Chains for Every 115-Arm Pool. Zenodo. [DOI 10.5281/zenodo.24707408](https://doi.org/10.5281/zenodo.24707408).

[6] Okino, K. (2026). Generative Structural Theory v2.37. Counting Shortest Chains on Odd Unit-Arm Stars, with Exact Weights for Seven and Nine Arms. Zenodo. [DOI 10.5281/zenodo.24575476](https://doi.org/10.5281/zenodo.24575476).

© 2026 Koji Okino · Creative Commons Attribution 4.0 International.

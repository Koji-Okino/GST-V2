# Generative Structural Theory v2.94 — Spacing of 38-Arm Increments in the Least Stabilization Threshold and Shortest-Chain Counts for Every 123-Arm Pool

Koji Okino · SD Lab LLC · ORCID 0009-0003-9273-9813  
3 December 2026 · DOI 10.5281/zenodo.24715528

**Abstract.** After a sufficiently large rank, consecutive 38-arm increases of the least stabilization threshold are separated by five or six ranks. The limiting shares among gaps are 73.5924% and 26.4076%. More generally, for each fixed length $h$, every sufficiently late block contains either $\lfloor h\alpha\rfloor$ or $\lceil h\alpha\rceil$ such increases, with $\alpha=(\lambda-36)/2$. We certify $K(44)=1585$. On 123 arms we determine the shortest-chain count at every starting leaf for every fixed pool and refine the count by the introduction and removal times of each optional arc.

## 1. The threshold and its error window

Label the leaves of an odd unit-arm star $0,\ldots,2m$ in rim order. An interior backward chord $u\to v$ satisfies $2\le v<u\le 2m-1$. Its span is $d=u-v$, its largest possible span is $D=2m-3$, and its offset is $p=D-d$. Rank distinct spans once each by decreasing absolute discrepancy $|E_p|$ for the corrected approximation [2, §1]. Section 3 gives the formula. Let $K(r)$ be the least odd size from which offsets $0,\ldots,r-1$ occupy the first $r$ places in that strict order at every odd size. A missing span or a tie in a required comparison fails the test.

Let $\lambda$ be the unique positive root of
$$x^6-30x^5-232x^4-2x^3-61x^2-24x-4=0.$$
It lies between $36.3799337236384$ and $36.3799337236385$. Set $e_r=K(r)-\lambda r$, $c=\liminf e_r$, and $\Delta_r=K(r+1)-K(r)$. For every $\varepsilon>0$ and all sufficiently large $r$ [1, §1; 2, §4],
$$c-\varepsilon<e_r<c+2+\varepsilon.$$
Eventually $\Delta_r$ is either 36 or 38, and the natural density of ranks with $\Delta_r=38$ is $\alpha=(\lambda-36)/2$ [1, Theorem 1]. We use the same window at the two ends of a block of increments.

<!-- page -->
## 2. Counts in a fixed window and gaps between increases

**Theorem 1.** Fix an integer $h\ge1$. For every sufficiently large $r$, the count $M_{r,h}$ of 38-arm increases among $\Delta_r,\ldots,\Delta_{r+h-1}$ is $\lfloor h\alpha\rfloor$ or $\lceil h\alpha\rceil$. Among starting ranks, the limiting share giving the upper value is $\{h\alpha\}$, the fractional part of $h\alpha$.

**Proof.** On the two-increment tail, summing the block gives
$$36h+2M_{r,h}=K(r+h)-K(r)=\lambda h+e_{r+h}-e_r.$$
The error window implies $|M_{r,h}-h\alpha|<1+\varepsilon$. A rational root of the monic polynomial in §1 would be an integer. As $36<\lambda<37$, both $\lambda$ and $\alpha$ are irrational. Write $h\alpha=k+t$ with $k\in\mathbb Z$ and $0<t<1$. Choose $0<\varepsilon<\min(t,1-t)$. The integers $k-1$ and $k+2$ are at distances $1+t$ and $2-t$ from $h\alpha$, respectively. Only $k$ and $k+1$ can occur. The starting rank beyond which this holds may depend on $h$.

Average $M_{r,h}$ over starting ranks. Each of its $h$ summands is the indicator of a fixed shift of the rank set of density $\alpha$. The limiting average is $h\alpha$. On the two-value tail $M_{r,h}-k$ is the indicator of the upper value, so its limiting mean is $h\alpha-k=t$.

**Theorem 2.** Let $t_1<t_2<\cdots$ be the successive ranks at which $\Delta_{t_n}=38$. Eventually $g_n=t_{n+1}-t_n$ equals 5 or 6. The limiting fractions in the last column use consecutive gaps as the denominator.

| Gap in ranks | Intervening 36-arm increases | Limiting fraction of gaps |
|---:|---:|:---|
| 5 | 4 | $6-1/\alpha\approx73.5924\%$ |
| 6 | 5 | $1/\alpha-5\approx26.4076\%$ |

**Proof.** Since $0<5\alpha<1<6\alpha<2$, a sufficiently late five-increment window contains at most one 38, and a six-increment window contains at least one. A gap of at most four puts both ends in the same five-window. A gap of at least seven leaves the six increments immediately after its first end empty of 38s. Thus only 5 and 6 occur on the common tail.

The rank density gives $n/t_n\to\alpha$. Discard finitely many initial events and index the rest from $t_1$. The mean of the first $N$ gaps is $(t_{N+1}-t_1)/N\to1/\alpha=5.264076\ldots$. This mean equals five plus the fraction of six-gaps. Taking the limit gives the table.

<!-- page -->
## 3. The exact threshold at rank 44

**Theorem 3.** $K(44)=1585$. In particular $K(44)-K(43)=36$, using the rank-43 result of [1, §3].

**Finite witnesses.** Write $n=2m$, $s=d+3$, $t=s/n$ and $p=n-s$. Let $R$ be the interior chord weight normalized by $n!/2^m$. In the notation of [2, §1],
$$F=\frac23-\frac4{(d+2)(d+3)}+\frac{d+4}{4m(d+2)},\qquad Z=n(F-R),$$
$$E_p=\frac{t^2}{(2-t)^2}
-\frac1m\left(\frac{t(48-44t+6t^2-t^3)}{4(2-t)^4}+\frac{\mathbf{1}_{s=4}}2\right)-Z.$$
The all-span generating function and the five special rows $4\le s\le8$ evaluate these discrepancies as reduced fractions. Compare their absolute values for every $1\le d\le D$. The last column gives the length of the strict prefix in the prescribed order.

| Arms | Candidate span $D-43$ | Candidate rank | Span-two rank | Strict prefix |
|---:|---:|---:|---:|---:|
| 1,583 | 1,536 | 45 | 44 | 43 |
| 1,585 | 1,538 | 44 | 45 | 44 |

**Certificate for the infinite tail.** Put $q=43$ and fix $m\ge793$. For $4\le s\le 2m-q$, set
$$w=4m-s,\quad B=s(s-1)(s-2)\binom{2m}{s},\quad L=(2m+q)^4(2m)_{q+3},$$
where $(x)_j$ is the falling factorial. At $s=2m-q$, $(2m)_{q+3}=q!B$. The fixed-offset formula [3, §2] gives the polynomial $P(m)=4mLE_q$. To compare the endpoint with every shorter span, form the two binomial rows
$$4mLw^4B(2m-s)_q\,(E_q\pm E_{2m-s})=\sum_j b_j^\pm(s)\binom mj.$$
The multiplier is positive throughout the domain. In this basis, multiplication by $um+v$ sends coefficient $b_j$ to $(uj+v)b_j+ujb_{j-1}$. Starting from the exact rows for $B$ and for the error numerator gives integer coefficients [3, §4]. The following two parts of the certificate cover all $s$ and give strict positivity except for the minus comparison of the endpoint with itself.

<!-- page -->
## 4. Positivity at every larger odd size

**Large spans.** Put $\nu=2q+12=98$, $a=2j-s$ and $b=s-j$. The binomial-row support has $a\ge0$ and $b\ge-\nu$. For $s=a+2b\ge2398$ it satisfies $b\ge600$ or $a\ge1200$. On each quadrant the row-normalization identity [3, §4] makes
$$b_j^\pm(s)\frac{2^{2\nu}(b+\nu)!\,a!\,(j-1)_{\nu+3}}{2^a j!}$$
a polynomial in $a,b$ of total degree at most $3\nu+6=300$. The multiplier is positive there. Its Newton expansion about each base has $\binom{302}{2}=45{,}451$ mixed differences per sign, indexed by nonnegative orders with sum at most 300.

| Base $(a,b)$ | Positive, plus | Positive, minus | Negative, either sign |
|:---|---:|---:|---:|
| $(0,600)$ | 32,893 | 32,637 | 0 |
| $(1200,-98)$ | 43,307 | 43,263 | 0 |

All other differences vanish. Newton's formula multiplies these differences by products of nonnegative binomial coefficients at all integer points of the quadrant. At the first base the first positive horizontal orders are 43 for plus and 44 for minus. To get a positive contributing row, choose the smallest $a\ge43$ (plus) or $a\ge44$ (minus) with $a\equiv s\pmod2$. For minus take $s<2m-43$. Then $a\le2m-s$, so $j=(s+a)/2\le m$, and $b=(s-a)/2\ge600$. This proves strictness where required.

**Small spans.** For $4\le s\le2397$ expand at $m_0=\max(793,\lceil(s+43)/2\rceil)$. Of 4,788 sign rows, 742 require translation to the basis $\binom{m-m_0}{j}$ to certify nonnegativity. In the other rows the original binomial coefficients already have the required sign. Exactly 428 minus rows have zero value at $m_0$. Each has $s=2m_0-43$ and a positive first difference there. Every other base value is positive. Thus the minus sign is strict at every shorter span. At the endpoint the plus sign gives $2E_{43}>0$.

**Ordering the longest spans.** For $0\le p<43$ clear the fixed-offset rational function $E_p-E_{p+1}$ and translate to $m=793+y$. Every numerator and denominator has positive constant term and nonnegative remaining coefficients. It follows that $E_0>\cdots>E_{43}>0$, and every shorter span has absolute error smaller than $E_{43}$. This covers all odd sizes from 1,587 onward. The success at 1,585 and the failure at 1,583 prove minimality.

<!-- page -->
## 5. Shortest chains for every 123-arm pool

The digraph consists of a directed rim, both hub spokes at each leaf, and a fixed pool $S$ of optional directed leaf arcs. Optional arcs exclude loops and rim arcs. States are spanning inclusion-minimal strongly connected subgraphs. Each move changes the state and deletes at most two arcs. Initially the rim and both spokes of the prescribed leaf $b$ are present. The target consists of all spokes. We count sequences of states.

**Theorem 4.** The shortest distance is 62 for every starting leaf and every one of the $2^{14883}$ pools. Let $C=122!/2^{61}$. With labels taken modulo 123, the number of shortest chains is
$$N_b(S)=3C+\sum_{(u,v)\in S}w\big((u-b)\bmod123,(v-b)\bmod123\big).$$

**Proof.** Every chain must remove 123 rim arcs, so it takes at least 62 moves. The odd-star empty-pool construction attains this bound at every start, with $3C$ shortest chains using no optional arc [2, §6 and references therein]. In 62 moves there are 124 deletion slots. Thus there is room to remove at most one optional arc, and every optional arc introduced must leave. A chain using such an arc introduces it once and removes it once. Its states remain inclusion-minimal in any pool containing this arc, since minimality depends on the arcs of the state. The classes of chains using different optional arcs are disjoint. Rotation of labels then gives the formula.

For start zero, the direct timing formulas [3, §5 and references therein] assign each labelled arc a count for every introduction and removal pair $1\le i<j\le62$. Multiplicities of labelled arcs are included in both count columns.

| Arc family | Arcs | Profiles | Positive bins | Zero bins |
|:---|---:|---:|---:|---:|
| Start-incident | 242 | 121 | 7,442 | 450,180 |
| Forward | 7,260 | 120 | 13,721,400 | 7,260 |
| Interior backward | 7,140 | 119 | 13,066,200 | 435,540 |
| One boundary contact | 240 | 120 | 162,260 | 291,580 |
| Both boundary contacts | 1 | 1 | 61 | 1,830 |
| **Total** | **14,883** | **481** | **26,957,363** | **1,186,390** |

There are $\binom{62}{2}=1891$ time pairs per arc, hence 28,143,753 labelled bins. The empty pool gives $3C$, the singleton $b\to b+2$ gives $3C+C/7381$, and the full pool gives
$$\frac{N_b(S_{\rm full})}{C}=
\frac{1416224723832548932160797595527813987758656092346139641}
{144851147947357564664310277025737153883815809553200}.$$

<!-- page -->
## 6. Reproducing the results

Extract the archive and run **python scripts/verify.py**. The verifier checks the file manifest and then replays the computations with integer or rational arithmetic. Section 2 proves the fixed-window result for every fixed $h$. The numerical check encloses $\lambda$ and verifies the inequalities, percentages and mean gap printed here.

**Rank 44.** The all-span scan reconstructs the boundary table and its two signed rational margins in **data/rank_windows.tsv**. The certificate program reconstructs $P(m)$, the mixed differences on both triangular grids, the finite span rows and the 43 adjacent comparisons. Its summary must equal **data/ray44.json**.

**Timing profiles.** The direct program evaluates the triangular time grid for each family and span. A separate decoder rebuilds all bins from packed first rows, diagonals and changes. It compares their sums with all 14,883 labelled weights and checks each family total. Both programs stream the labelled records in the order tail, head, introduction move, removal move. Including the header, the expanded ASCII TSV has 5,262,975,694 bytes. Its SHA-256 is stored in **data/expanded.json**. The standard run hashes the stream in memory blocks.

All 119 distinct interior weights on 123 arms also agree with the separate discrepancy formula. A direct five-arm state enumeration checks all 45 single-arc timing bins. The 121-arm arc table and packed timing table regenerated by the current formulas agree byte for byte with the corresponding v2.93 tables [1]. The README gives commands for the byte comparison and for evaluation of a user-specified pool and starting leaf.

## References

[1] Okino, K. (2026). Generative Structural Theory v2.93. Increments and Error Distribution of the Least Stabilization Threshold and Shortest-Chain Counts for Every 121-Arm Pool. Zenodo. [DOI 10.5281/zenodo.24715504](https://doi.org/10.5281/zenodo.24715504).

[2] Okino, K. (2026). Generative Structural Theory v2.92. Bounded Error in the Least Stabilization Threshold and Shortest-Chain Counts for Every 119-Arm Pool. Zenodo. [DOI 10.5281/zenodo.24715488](https://doi.org/10.5281/zenodo.24715488).

[3] Okino, K. (2026). Generative Structural Theory v2.90. Computing the Least Stabilization Threshold at Any Fixed Rank and Counting Shortest Chains for Every 115-Arm Pool. Zenodo. [DOI 10.5281/zenodo.24707408](https://doi.org/10.5281/zenodo.24707408).

© 2026 Koji Okino · Creative Commons Attribution 4.0 International.

# Generative Structural Theory v2.93 — Increments and Error Distribution of the Least Stabilization Threshold and Shortest-Chain Counts for Every 121-Arm Pool

Koji Okino · SD Lab LLC · ORCID 0009-0003-9273-9813  
2 December 2026 · [DOI 10.5281/zenodo.24715504](https://doi.org/10.5281/zenodo.24715504)

**Abstract.** At all sufficiently large ranks, the least stabilization threshold increases by 36 or 38 arms. The two increments have limiting frequencies of 81.0033% and 18.9967%, respectively. The threshold error has a uniform limiting distribution on an interval of length two, and the linear prediction exceeds the threshold by 16.02355 arms on average. An exact certificate gives $K(43)=1549$. For every fixed pool and prescribed starting leaf on 121 arms, we give the shortest-chain count and all 26,350,170 labelled introduction–removal counts.

## 1. The threshold and its increments

On a star with $k=2m+1$ unit arms, label leaves in rim order from 0. An interior backward chord $u\to v$ has $2\le v<u\le k-2$. Rank each distinct span $d=u-v$ once by the absolute discrepancy $|E_p|$ in the corrected approximation of [1, §1], with largest span $D=2m-3$ and offset $p=D-d$. Let $T_r(m)$ mean that offsets $0,1,\ldots,r-1$ occupy the first $r$ places in that strict order. A missing span or a tie at a required comparison fails this test. The least odd arm count from which $T_r$ holds at every odd size is $K(r)$.

Let $\lambda$ be the unique positive root of $x^6-30x^5-232x^4-2x^3-61x^2-24x-4$. It lies between $36.3799337236384$ and $36.3799337236385$. Write $c=\liminf_{r\to\infty}(K(r)-\lambda r)$, so $-17.023549251<c<-17.023549250$. Set $x_r=\lambda r+c$ and $e_r=K(r)-\lambda r$. For each $\varepsilon>0$, the crossing estimate [1, §4] gives, at all sufficiently large ranks,
$$x_r-\varepsilon<K(r)<x_r+2+\varepsilon. \tag{1}$$

**Theorem 1.** Eventually $\Delta_r=K(r+1)-K(r)$ takes only the values 36 and 38. Their natural densities are $(38-\lambda)/2$ and $(\lambda-36)/2$, respectively.

**Proof.** From (1), $\lambda-2-2\varepsilon<\Delta_r<\lambda+2+2\varepsilon$. With $\varepsilon=1/10$, both bounds lie strictly between 34 and 40. Each increment is even. Fix a rank $R$ after which these bounds hold and let $M_N$ count the 38-arm increments for $R\le r<R+N$. Telescoping gives
$$K(R+N)-K(R)=36N+2M_N.$$
Equation (1) gives $K(r)=\lambda r+O(1)$. Division by $N$ and passage to the limit give the two densities. Initial ranks have no effect.

<!-- page -->
## 2. The limiting distribution of the error

**Theorem 2.** For every real $a\le b$, the proportion of ranks $1\le r\le N$ with $a\le e_r\le b$ tends to the length of $[a,b]\cap[c,c+2]$ divided by two. In particular, each quarter of the limiting interval has density $1/4$, and
$$\lim_{N\to\infty}\frac1N\sum_{r=1}^N\bigl(\lambda r-K(r)\bigr)=-c-1=16.02354925\ldots.$$

**Proof.** Put $y_r=(x_r-1)/2$ and let $\{y\}=y-\lfloor y\rfloor$. The next odd integer strictly above $x_r$ is $o_r=1+2(\lfloor y_r\rfloor+1)$. Its excess over the crossing is
$$o_r-x_r=2(1-\{y_r\}). \tag{2}$$

Since $\lambda$ is a root of a monic integer polynomial and lies strictly between 36 and 37, it is irrational. For each nonzero integer $h$, set $z=\exp(2\pi i h\lambda/2)$. Then $z\ne1$ and summation of the geometric progression gives
$$\left|\frac1N\sum_{r=1}^N\exp(2\pi i h y_r)\right|
\le\frac{2}{N|1-z|}\longrightarrow0.$$
Weyl's criterion [2] implies that $\{y_r\}$ is uniformly distributed modulo one. Thus $o_r-\lambda r=c+2(1-\{y_r\})$ has the uniform limiting distribution on $[c,c+2]$.

To transfer this law to the permanent thresholds, fix $0<\eta<1$. The set of ranks at which $x_r$ is within $\eta$ of an odd integer has density $\eta$. Indeed its residues modulo 2 fill an arc of length $2\eta$ in a period of length two. For every other sufficiently large rank, (1) with $\varepsilon=\eta/2$ admits precisely one odd integer, namely $o_r$. Hence the upper density of $\{r:K(r)\ne o_r\}$ is at most $\eta$ for every $\eta>0$, and is therefore zero. The two empirical interval counts differ by at most the number of these exceptional ranks. The limiting distribution has no atoms, so any choice of open or closed endpoints gives the same result.

Finally, (1) makes $e_r$ bounded, including the finite initial segment. Averaging the identity function against the limiting distribution gives $c+1$. Equivalently, partition a bounded interval containing every $e_r$ into equal small intervals and squeeze the empirical mean between the lower and upper sums. Changing sign gives the asserted mean overprediction.

<!-- page -->
## 3. The first departure after ranks 38–42

**Theorem 3.** $K(43)=1549=36\cdot43+1$. Thus the increase from $K(42)=1511$ is 38 arms. The values at ranks 38 through 42 were $36r-1$ [1, §5; 3, §4; 4].

Put $q=42$. Direct rational comparison of all $D$ spans gives the following witnesses. The strict prefix counts consecutive longest spans occupying their required places.

| Arms | Candidate span $D-q$ | Candidate rank | Span-two rank | Strict prefix |
|---:|---:|---:|---:|---:|
| 1,547 | 1,501 | 44 | 43 | 42 |
| 1,549 | 1,503 | 43 | 44 | 43 |

**The infinite tail.** For $m\ge775$ apply the binomial-row certificate [3, §4] to $E_{42}$. Put $s=d+3$, $w=4m-s$, $B=s(s-1)(s-2)\binom{2m}{s}$ and $L=(2m+42)^4(2m)_{45}$, with falling factorial $(x)_i$. At the endpoint $s=2m-42$, $(2m)_{45}=42!\,B$. The fixed-offset formula [3, §2] gives the polynomial $4mL E_{42}$. For $4\le s\le 2m-42$, multiply $E_{42}\pm E_{2m-s}$ by $4mLw^4B(2m-s)_{42}>0$. Expand in $\binom mj$. Multiplication by $um+v$ sends coefficient $b_j$ to $(uj+v)b_j+ujb_{j-1}$.

With $\nu=2q+12=96$, the support satisfies $a=2j-s\ge0$, $h=s-j\ge-\nu$. For $s\ge2398$, from $s=a+2h$ one has $h\ge600$ or $a\ge1200$. On each quadrant multiply the coefficients by $2^{2\nu}(h+\nu)!\,a!(j-1)_{\nu+3}/(2^a j!)$. The row-normalization identity of [3, §4] gives a polynomial of total degree at most $3\nu+6=294$. Newton expansion about each base uses 43,660 mixed differences per sign. The table gives the positive counts. All remaining differences are zero.

| Base $(a,h)$ | Plus | Minus |
|:---|---:|---:|
| $(0,600)$ | 31,623 | 31,372 |
| $(1200,-96)$ | 41,583 | 41,540 |

Nonnegativity follows throughout each quadrant from the binomial form of Newton's identity. On the first quadrant the first positive horizontal orders are 42 (plus) and 43 (minus). For plus choose $a=42$ at even $s$ and $a=43$ at odd $s$. For minus strictly below the endpoint choose $a=44$ at even $s$ and $a=43$ at odd $s$. These choices have $h\ge600$ and $j=(s+a)/2\le m$, so a positive coefficient contributes.

For $4\le s\le2397$, all 4,788 sign rows are nonnegative at $m\ge\max(775,\lceil(s+42)/2\rceil)$ after translation where needed (725 rows). Only the 445 endpoint minus rows vanish at their base, each with positive first difference. For $0\le p<42$ the cleared polynomials for $E_p-E_{p+1}$ at $m=775+y$ have positive constants and nonnegative remaining coefficients in numerator and denominator. Thus $E_{42}>0$, every shorter span has absolute error less than $E_{42}$, and all longer spans are strictly ordered. This covers every odd size from 1,551. The witness at 1,549 and failure at 1,547 prove minimality.

<!-- page -->
## 4. Every fixed pool on 121 arms

The allowed arcs are the directed rim, both hub spokes at each leaf, and any fixed subset $S$ of the directed non-loop, non-rim leaf arcs. States are spanning inclusion-minimal strongly connected subgraphs. Each move changes the state and deletes at most two arcs. Start with the full rim and the two spokes of a prescribed leaf $b$. End with precisely all the spokes. Distinct shortest chains are counted as sequences of states.

**Theorem 4.** For every one of the $2^{14399}$ fixed pools and each start $b$, the shortest distance is 61. With $C=120!/2^{60}$ and leaf labels read modulo 121, the shortest-chain count is
$$N_b(S)=3C+\sum_{(u,v)\in S}w\bigl((u-b)\bmod121,(v-b)\bmod121\bigr).$$
The archive supplies every integer weight $w$ and its refinement by introduction and removal moves.

**Proof.** All 121 rim arcs must be deleted, giving the lower bound $\lceil121/2\rceil=61$. The empty-pool construction and odd-star empty count give a 61-move path and exactly $3C$ such paths using no optional arc [1, §6 and references therein]. At distance 61 there are only 122 deletion slots. Every optional arc used must be removed before the final state. Therefore a shortest chain that uses optional arcs contains exactly one such arc, introduced once and removed once. Its contribution is the single-arc weight, irrespective of which other arcs the pool allows. Rotation carries a prescribed start to 0.

| Family at start zero | Labelled arcs | Timing profiles |
|:---|---:|---:|
| Incident with the starting leaf | 238 | 119 |
| Forward | 7,021 | 118 |
| Interior backward | 6,903 | 117 |
| One boundary contact | 236 | 118 |
| Both boundary contacts | 1 | 1 |
| **Total** | **14,399** | **473** |

For each labelled arc the 1,830 pairs $1\le i<j\le61$ specify the introduction and removal moves. Evaluation of the integer timing formulas of [3, §5 and references therein] gives 25,221,559 positive and 1,128,611 zero counts. The empty pool gives $3C$. The singleton $b\to b+2$ gives $3C+C/7140$. The full pool gives
$$\frac{N_b(S_{\rm full})}{C}=
\frac{440250072555993821045070097861285903258936198834611341}
{46552989561342295106177485629364302944640902658000}.$$

<!-- page -->
## 5. Reproducing the calculations

Run **python scripts/verify.py** from the extracted distribution. The arithmetic uses integers and exact rationals. The verifier checks the enclosures for the printed frequencies and the mean. The distributional theorem uses the geometric sum and the density-zero argument in §2.

For rank 43, **rank_windows.tsv** contains the two all-span comparisons and the reduced signed differences between the candidate and span two. The program **ray43.mjs** reconstructs the endpoint polynomial, the mixed differences, the low-span rows and the 42 adjacent comparisons. The resulting summary is **ray43.json**.

For 121 arms the two timing computations start from different representations. The direct formulas generate each profile on its triangular time grid. A second program decodes the packed profiles, checks nonnegativity, sums to every labelled weight and computes the number of positive bins. Both stream all 26,350,170 labelled records in the same order. Their common ASCII TSV, including the header and LF endings, has 4,825,159,285 bytes. Its SHA-256 is given in **expanded.json**. The standard run computes this digest without writing the expanded file.

The verifier also checks all 117 distinct interior weights against a separate weight formula and all 45 five-arm single-arc timing bins by direct graph enumeration. For 119 arms, the default run checks the SHA-256 digests of the regenerated arc-weight and timing-profile tables. With the v2.92 data directory supplied, both tables matched the files from [1] byte for byte. The README gives the invocation for any prescribed pool and start.

## References

[1] Okino, K. (2026). Generative Structural Theory v2.92. Bounded Error in the Least Stabilization Threshold and Shortest-Chain Counts for Every 119-Arm Pool. Zenodo. [DOI 10.5281/zenodo.24715488](https://doi.org/10.5281/zenodo.24715488).

[2] Weyl, H. (1916). Über die Gleichverteilung von Zahlen mod. Eins. *Mathematische Annalen*, **77**, 313–352. [DOI 10.1007/BF01475864](https://doi.org/10.1007/BF01475864).

[3] Okino, K. (2026). Generative Structural Theory v2.90. Computing the Least Stabilization Threshold at Any Fixed Rank and Counting Shortest Chains for Every 115-Arm Pool. Zenodo. [DOI 10.5281/zenodo.24707408](https://doi.org/10.5281/zenodo.24707408).

[4] Okino, K. (2026). Generative Structural Theory v2.91. The Asymptotic Growth of the Least Stabilization Threshold and Shortest-Chain Counts for Every 117-Arm Pool. Zenodo. [DOI 10.5281/zenodo.24715440](https://doi.org/10.5281/zenodo.24715440).

© 2026 Koji Okino · Creative Commons Attribution 4.0 International.

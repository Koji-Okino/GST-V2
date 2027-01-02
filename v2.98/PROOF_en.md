# Generative Structural Theory v2.98 — Return Gaps and Shortest Complete Windows for Increment Patterns of the Least Stabilization Threshold and Shortest-Chain Counts for Every 131-Arm Pool

Koji Okino · SD Lab LLC · ORCID 0009-0003-9273-9813  
3 December 2026 · DOI 10.5281/zenodo.24732952

**Abstract.** Every sufficiently late window of 30 threshold increments contains all 11 recurring patterns of length ten. With 29 increments, exactly one pattern is missing at 23.6819% of starting ranks in the limit. For every fixed length we give the distribution of the number of missing patterns near the shortest guaranteed window. We also prove $K(48)=1731$ and count shortest chains for all fixed pools on 131 arms.

## 1. How many increments suffice?

Label the leaves of a unit-arm star $0,\ldots,2m$ in rim order. An interior backward chord $u\to v$ satisfies $2\le v<u\le 2m-1$. Its span is $d=u-v$, with maximum $D=2m-3$. Rank each distinct span once by decreasing absolute error $|E_{D-d}|$ as defined in §4. Let $K(r)$ be the least odd size from which the $r$ longest spans occupy the top $r$ places in strictly decreasing order of span at every odd size. Missing spans and ties in required comparisons fail the test.

Encode $K(r+1)-K(r)$ by 0 for 36 arms and 1 for 38 arms. These are the only increments sufficiently far out. A window of $W$ increments contains $W-h+1$ possible starts of a length-$h$ word, allowing overlaps. It is **complete** if it contains all $h+1$ recurring words. Let $R(h)$ be the least $W$ for which every sufficiently late window is complete. All proportions below are natural densities of starting ranks. The starting rank required for a guarantee may depend on $h$.

**Rotation model.** Set $\alpha=(\lambda-36)/2$, where $\lambda$ is the unique positive root of
$$f(x)=x^6-30x^5-232x^4-2x^3-61x^2-24x-4.$$
One sign change and substitution give $36.3799337236384<\lambda<36.3799337236385$. A rational root would be integral, so $\alpha$ is irrational. By [2, Theorem 1], for each fixed length $n$ every sufficiently late block has the form
$$w_i(x)=\lfloor x+(i+1)\alpha\rfloor-\lfloor x+i\alpha\rfloor,\qquad 0\le i<n.$$
The cuts $\{-j\alpha\}$ for $0\le j\le n$ label distinct words on left-closed, right-open cells of the unit circle. Each word has limiting frequency equal to its cell length. We apply this statement at the full observation length, so no single phase for the infinite GST sequence is needed.

**Theorem 1.** Let $q=q_k\le h<Q=q_{k+1}$ be consecutive convergent denominators of $\alpha$, starting with $q_0=1$. Write $\varepsilon=\|Q\alpha\|$ for the distance to the nearest integer. Then
$$R(h)=h-1+q+Q,\qquad \Pr(\text{incomplete at }R(h)-1)=(h-q+1)\varepsilon.$$
Every sufficiently late incomplete window of this length lacks exactly one word. The first identity is the Morse–Hedlund recurrence formula [3, 7]. We prove both identities together.

<!-- page -->
## 2. How many words are missing?

**Theorem 2.** Write $A=h-q+1$ and let $1\le t\le q$. At length $R(h)-t$ the limiting proportion of incomplete windows is
$$\Pr(\text{at least one word missing})=(A+t-1)\varepsilon.$$
More precisely, for each $s=0,\ldots,A+t-2$ there is a disjoint phase interval of length $\varepsilon$ on which the number missing is
$$m_s=\min(s+1,A,t,A+t-1-s).$$
All remaining phases give complete windows. Thus the mass for any positive count $j$ is $\varepsilon$ times the number of indices with $m_s=j$.

**The full orbit segment.** Put $N=q+Q$ and $\delta=\|q\alpha\|$. Orient the circle so that the step $\beta=\pm\alpha$ satisfies $q\beta\equiv\delta$ and $Q\beta\equiv-\varepsilon$ modulo one. For the convergents $p/q,P/Q$ and the next complete quotient $z>1$ we have $\alpha=(zP+p)/(zQ+q)$. The continued-fraction recursion gives $|qP-Qp|=1$. Thus the errors have opposite signs, $\delta=z\varepsilon>\varepsilon>0$ and $Q\delta+q\varepsilon=1$.

On the points $i\beta$ for $0\le i<N$, take $i$ to $i+q$ for $i<Q$ and to $i-Q$ otherwise. This adds $q$ modulo $N$, a single cycle since $\gcd(q,Q)=1$. The positive steps sum to one, proving that these are the circle successors. There are $Q$ gaps of length $\delta$ and $q$ of length $\varepsilon$.

**Words and samples.** The word cuts $-j\beta$ for $0\le j\le h$ form a subset of the reflected full segment. The single surviving edges are precisely the $A$ intervals from $-(j+q)\beta$ to $-j\beta$ for $0\le j<A$. Each has length $\delta$. A single $\varepsilon$ edge would need an index at least $Q$, and two $\varepsilon$ edges cannot be consecutive. All other word cells therefore have length at least $\delta+\varepsilon$. The $N$ sample points $x+i\beta$ at length $R(h)$ hit every cell, since their maximum gap is $\delta$.

**Deleting the last samples.** Remove indices $N-t\le i<N$. Each has retained neighbours $i-q$ and $i-Q$. Each deletion opens a gap of length $\delta+\varepsilon$, which can miss only a $\delta$ cell. Cell $j$ lies inside that gap exactly when
$$-(i+j)\beta-\varepsilon < x < -(i+j)\beta\pmod 1$$
away from endpoints, by comparing its two ends with the neighbours. At a cut the word is the same as on one adjacent open interval, with the side reversed under reflection.

The sums $i+j$ run over $A+t-1\le Q-1$ consecutive integers. Their endpoints are separated by at least $\delta$ since they are a translate of consecutive orbit points with indices below $Q$. Distinct sums thus give disjoint intervals. For sum $N-t+s$ the number of pairs is $m_s$, with distinct cells. This proves Theorem 2. Taking $t=1$ gives positive failure density, proving minimality and Theorem 1.

**Return gaps for every least frequent word.** Each of the $A$ cells of length $\delta$ has just two possible first returns, $Q$ and $N$. Among shifts $1,\ldots,N-1$, only $Q$ moves the cell into overlap with itself. Indeed the immediate neighbours of zero are $-\varepsilon$ and $\delta$, and the predecessor of $-\varepsilon$ is $-\varepsilon-\delta$. The overlap at $Q$ has length $\delta-\varepsilon$. Every remaining point returns by $N$, since the next $N$ starts cover all words. The joint masses for one specified word and these gaps are therefore $\delta-\varepsilon$ and $\varepsilon$. Apply [2] at length $R(h)+1$ to transfer the conclusion to GST.

<!-- page -->
## 3. Return gaps and coverage for ten increments

**First returns.** A gap is the difference between successive starting ranks of the same word. For $h=10$ we have $q=5$, $Q=16$, $\varepsilon=16\alpha-3$ and $R=30$. The next 21 starts after any sufficiently late occurrence include every word. Hence a block of 31 increments determines the first return of its initial ten-letter word.

| Frequency per word | Words | First gap | Joint mass | Other gap | Joint mass |
|:---|---:|---:|---:|---:|---:|
| $1-5\alpha$ (5.0166%) | 6 | 16 | $4-21\alpha$ | 21 | $16\alpha-3$ |
| $6\alpha-1$ (13.9801%) | 5 | 5 | $11\alpha-2$ | 11 | $1-5\alpha$ |

Each joint mass is the proportion of all starts with one specified word and that next gap. Divide by the word frequency for a conditional proportion. The two masses in each row sum to the frequency, and their gap-weighted sum is one.

**Finite proof.** Sort the 32 cuts for length 31. At cut $x=\{-i\alpha\}$ the prefix floor at $j$ equals $\lceil i\alpha\rceil+\lfloor(j-i)\alpha\rfloor$. Subtract successive floors to form the word, then take the least shift from 1 to 21 matching its first ten letters. Sum cell lengths by initial word and shift. The bounds in §1 give identical floors at both endpoints for all index differences from $-31$ to 31. This fixes the cut order, and subtraction gives exact masses of the form $a+b\alpha$. The same procedure counts complete windows by recording where the last new word first appears.

| Increments | Complete proportion | Percentage | Increments | Complete proportion | Percentage |
|---:|---:|---:|---:|---:|---:|
| 20 | $6-30\alpha$ | 30.0994% | 26 | $28-144\alpha$ | 64.4772% |
| 21 | $7-35\alpha$ | 35.1160% | 27 | $25-128\alpha$ | 68.4242% |
| 22 | $8-40\alpha$ | 40.1326% | 28 | $22-112\alpha$ | 72.3711% |
| 23 | $9-45\alpha$ | 45.1491% | 29 | $19-96\alpha$ | 76.3181% |
| 24 | $10-50\alpha$ | 50.1657% | 30 | $1$ | 100% |
| 25 | $31-160\alpha$ | 60.5302% | | | |

Fewer than 20 increments give fewer than 11 starts. At 29 increments each of the six rarer words is the unique missing word on a set of mass $\varepsilon$. At 28 increments two words are missing on five intervals and one on two intervals, each of length $\varepsilon$.

**Other lengths.** The initial convergent denominators are $1,5,16,21,79,100,279$. The resulting guarantees are as follows.

| $h$ | 1–4 | 5–15 | 16–20 | 21–78 | 79–99 | 100 |
|:---|---:|---:|---:|---:|---:|---:|
| $R(h)$ | $h+5$ | $h+20$ | $h+36$ | $h+99$ | $h+178$ | 478 |

<!-- page -->
## 4. The exact threshold at rank 48

**Theorem 3.** $K(48)=1731$, an increase of 38 arms from $K(47)=1693$ [1, Theorem 3].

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

**Boundary witnesses.** The all-span binomial moments [4, §7] give the following exact rankings. The strict prefix counts the longest spans already in their required places. The archive includes the reduced rational differences $|E_{47}|-|E_{D-2}|$.

| Arms | Spans tested | $D-47$ | Candidate rank | Span-two rank | Strict prefix |
|---:|---:|---:|---:|---:|---:|
| 1,727 | 1,723 | 1,676 | 49 | 48 | 47 |
| 1,729 | 1,725 | 1,678 | 49 | 48 | 47 |
| 1,731 | 1,727 | 1,680 | 48 | 49 | 48 |
| 1,733 | 1,729 | 1,682 | 48 | 49 | 48 |

Failure at 1,729 gives the lower bound. The scan proves success at 1,731. The certificate starts at 1,733, overlapping the last row.

<!-- page -->
## 5. A certificate from 1,733 arms onward

Fix $q=47$ and $m\ge866$. We must prove $E_0>E_1>\cdots>E_q>0$ and $E_q>|E_{2m-s}|$ for every $4\le s<2m-q$. Write $(x)_i$ for the falling factorial, with $(x)_0=1$.

**A fixed offset.** For $0\le p\le q$, set $s=2m-p$ in §4 and substitute $j=m-i$. Only $0\le i\le\lfloor p/2\rfloor$ can contribute. Now $a=p-2i$ and complementing the three binomials gives lower indices $a-2,a-1,a$. The binomial $\binom mj$ becomes $\binom mi$. Each term of $N$ is polynomial in $m$ of degree at most $i+3+a\le p+3$. Since $(2m)_{p+3}=p!B$ at this offset, the formula of [5, §2] gives
$$L_p=(2m+p)^4(2m)_{p+3},\qquad P_p=4mL_p E_p,\qquad \deg P_p\le p+8.$$
Thus $P_q$ is recovered exactly from 56 consecutive integer arguments beginning at 866. All denominators are positive on the ray.

**Adjacent comparisons.** For $0\le p<47$, a common denominator for $E_p-E_{p+1}$ is
$$4m(2m)_{p+4}(2m+p)^4(2m+p+1)^4.$$
Both cleared polynomials have degree at most $p+13$. Interpolate the numerator, cancel common linear factors and write $m=866+y$. In every one of the 47 pairs, numerator and denominator have positive constant terms and all remaining coefficients are nonnegative. This proves strict signed order down to $E_q$.

**Comparing both signs.** Put $L=L_q$, $P=P_q$ and $X=(2m-s)_q$. For $4\le s\le2m-q$, multiplication by $4mLw^4BX>0$ turns $E_q\pm E_{2m-s}$ into
$$V_\pm=X\left[Pw^4 B\ \pm\ L(UB-4mw^4N)\right]=\sum_j c_j^\pm(s)\binom mj.$$
The multipliers of $B$ and $N$ have total degree at most $\nu=2q+12=106$ in $m,s$. To compute a row, multiplication by $Am+C$ replaces its coefficient $c_j$ by
$$(Aj+C)c_j+Ajc_{j-1}.$$
This follows from $m\binom mj=j\binom mj+(j+1)\binom m{j+1}$. The initial rows in §4 and this recurrence specify every integer used below. The extra factor $X$ never vanishes on the comparison domain.

**Why the finite checks suffice.** Each multiplication raises the largest possible row index by at most one. Thus a row at fixed $s$ ends by $j=s+\nu$. For unbounded $s$ we instead control the coefficients as functions of two indices. The next section gives the degree bound that makes this second check finite.

<!-- page -->
## 6. Checking the signs on the infinite domain

**Large spans.** Put $a=2j-s$, $b=s-j$, so $j=a+b$. The row support satisfies $a\ge0$, $b\ge-\nu$. If $s=a+2b\ge2398$, then $b\ge600$ or $a\ge1200$. On the two resulting quadrants normalize as in [4, §3] by setting
$$H^\pm(a,b)=c_j^\pm(s)\frac{2^{2\nu}(b+\nu)!\,a!\,(j-1)_{\nu+3}}{2^a j!}.$$
The factor is positive there. A shift by $\ell$ in §5 contributes $(j)_\ell$ times a polynomial of degree at most $\nu-\ell$. After normalization the shifted binomial contributes, up to a power of two,
$$(b+\nu)_{\nu-\ell}(a)_{2\ell}(j-1)_{\nu+3}.$$
For $B$ the remaining factor has degree three. For $N$, division by the shifted binomial leaves a numerator of degree at most six over $(j-\ell-1)_3$, which cancels against $(j-1)_{\nu+3}$. The falling factorials vanish outside the original support. In either case the total degree is at most $3\nu+6=324$.

At each base take mixed forward differences of orders $(i,k)$ with $i+k\le324$. These $\binom{326}{2}=52{,}975$ entries per sign are all coefficients of the Newton expansion in the products $\binom{a-a_0}i\binom{b-b_0}k$. The products are nonnegative at integer points in the quadrant.

| Base $(a_0,b_0)$ | Sign | Positive | Zero | Negative |
|:---|:---:|---:|---:|---:|
| $(0,600)$ | $+$ | 38,223 | 14,752 | 0 |
| $(0,600)$ | $-$ | 37,947 | 15,028 | 0 |
| $(1200,-106)$ | $+$ | 50,553 | 2,422 | 0 |
| $(1200,-106)$ | $-$ | 50,505 | 2,470 | 0 |

At the first base the first positive horizontal orders are 47 for plus and 48 for minus. For odd $s$ take $a=47$ for plus and $a=49$ for minus. For even $s$ take $a=48$ for both. Use minus only for $s<2m-47$. Parity then gives $j=(s+a)/2\le m$, and $b=(s-a)/2\ge600$. The indicated positive Newton coefficient contributes strictly to the chosen row entry.

**Remaining spans.** For $4\le s\le2397$ put $m_0=\max(866,\lceil(s+47)/2\rceil)$. Of 4,788 signed rows, 3,977 are already nonnegative. For the other 811, Vandermonde translation gives nonnegative coefficients $\sum_j c_j^\pm(s)\binom{m_0}{j-i}$ in the basis $\binom{m-m_0}i$. Only 357 minus rows vanish at the base, all at $s=2m_0-47$ with positive first difference. All other base values are positive.

At equality of spans, plus proves $2E_q>0$. Below the endpoint both signs are strict. Combining §§4–6 proves Theorem 3.

<!-- page -->
## 7. Shortest chains for every 131-arm pool

Number the leaves modulo 131. The allowed arcs comprise the directed rim, both hub spokes at each leaf and a fixed pool $S$ of optional directed arcs between distinct leaves, excluding rim arcs. A state is a spanning inclusion-minimal strongly connected subgraph. A move changes the state, deletes at most two arcs and may add allowed arcs simultaneously. The initial state consists of the rim and the two spokes at a prescribed leaf $b$. The target consists of all spokes. We count sequences of states.

**Theorem 4.** For every starting leaf and every one of the $2^{16899}$ pools the distance is 66 moves. Put $C=130!/2^{65}$. If $w(u,v)$ counts shortest chains using $u\to v$ at start zero, the number of shortest chains is
$$N_b(S)=3C+\sum_{(u,v)\in S}w\big((u-b)\bmod131,(v-b)\bmod131\big).$$

**Proof.** Each of the 131 rim arcs must be deleted, requiring at least 66 moves. The empty-pool construction attains this bound, with exactly $3C$ chains [6, Theorem 1]. A shortest chain has 132 deletion slots. Each optional arc introduced must be removed by the end, so at most one can occur, once introduced and once removed. Inclusion-minimality depends only on the arcs present. The chains using a given optional arc therefore remain exactly the same in every pool containing it. Add the disjoint classes and rotate the labels to start zero [6, Theorem 2].

**Timing counts.** There are $131\cdot129=16{,}899$ optional arcs. For each, the introduction and removal times satisfy $1\le i<j\le66$, giving $\binom{66}{2}=2145$ bins. The timing formulas [4, §5 and the references there] assign one profile to each family and span. The weight is the sum of its profile. Positive and zero counts include labelled arc multiplicities at start zero. First separate arcs incident with zero. Among the rest, forward arcs have $u<v$. A backward arc makes one contact for each true condition $u=130$ and $v=1$. Zero contacts give the interior family.

| Family | Arcs | Profiles | Positive bins | Zero bins |
|:---|---:|---:|---:|---:|
| Start-incident | 258 | 129 | 8,450 | 544,960 |
| Forward | 8,256 | 128 | 17,700,864 | 8,256 |
| Interior backward | 8,128 | 127 | 16,906,240 | 528,320 |
| One boundary contact | 256 | 128 | 195,520 | 353,600 |
| Both boundary contacts | 1 | 1 | 65 | 2,080 |
| **Total** | **16,899** | **513** | **34,811,139** | **1,437,216** |

The empty pool gives $3C$. For the singleton $b\to b+2$ the count is $3C+C/8385$. Allowing all optional arcs gives the reduced ratio
$$\frac{N_b(S_{\rm full})}{C}=\frac{2411067187108710481883685533273114684985556391661364941495959}{216998536478707938165310924572153843816256681180797420000}.$$

<!-- page -->
## 8. Reproducing the results

Extract the ZIP and run `python scripts/verify.py` with Python and Node.js. The README gives the file formats and the command for counting a selected pool.

**Windows.** For each $1\le h\le100$, the verifier examines all $R(h)+1$ phase cells at length $R(h)$. It forms words by floor differences, records the first complete prefix, and counts distinct length-$h$ words in each tested prefix. Rational bounds certify every floor, convergent and rounded percentage. The distribution in Theorem 2 and the complete case agree with all 3,216 direct checks. The archive gives 32,252 masses by missing count and 5,328 coverage rows from $2h$ to $R(h)$. The verifier checks first returns for every least frequent word at length $R(h)+1$ and uses a separate length-31 partition for all 11 words at $h=10$.

**Rank 48.** Direct binomial summation and the moment method agree on all 6,904 signed errors at the four boundary sizes. The verifier reconstructs the endpoint polynomial and checks the 47 adjacent comparisons, 211,900 mixed differences and 4,788 remaining signed rows.

**Timing tables.** The decoder recovers all $513\cdot2145=1{,}100{,}385$ integers from the first row, diagonal, changes in removal time and their slopes in introduction time. They agree individually with the direct formulas. Each expanded stream contains 36,248,355 data rows and occupies 7,328,483,532 bytes including the header. The two SHA-256 digests match. The checks cover all 127 interior weights in §4 and 45 bins from a five-arm state enumeration. Both regenerated 129-arm tables match [1] byte for byte.

## References

[1] Okino, K. (2026). Generative Structural Theory v2.97. Lengths with Exactly Two Pattern Frequencies for Increments of the Least Stabilization Threshold and Shortest-Chain Counts for Every 129-Arm Pool. Zenodo. [DOI 10.5281/zenodo.24717287](https://doi.org/10.5281/zenodo.24717287).

[2] Okino, K. (2026). Generative Structural Theory v2.95. Finite Patterns and Frequencies of 36- and 38-Arm Increments in the Least Stabilization Threshold and Shortest-Chain Counts for Every 125-Arm Pool. Zenodo. [DOI 10.5281/zenodo.24715546](https://doi.org/10.5281/zenodo.24715546).

[3] Morse, M. and Hedlund, G. A. (1940). Symbolic Dynamics II. Sturmian Trajectories. American Journal of Mathematics, 62(1), 1–42. [DOI 10.2307/2371431](https://doi.org/10.2307/2371431).

[4] Okino, K. (2026). Generative Structural Theory v2.88. The Exact 1,367-Arm Threshold for the Thirty-Eighth-Largest Interior Backward-Chord Error and Shortest-Chain Counts for Every 111-Arm Pool. Zenodo. [DOI 10.5281/zenodo.24707377](https://doi.org/10.5281/zenodo.24707377).

[5] Okino, K. (2026). Generative Structural Theory v2.90. Computing the Least Stabilization Threshold at Any Fixed Rank and Counting Shortest Chains for Every 115-Arm Pool. Zenodo. [DOI 10.5281/zenodo.24707408](https://doi.org/10.5281/zenodo.24707408).

[6] Okino, K. (2026). Generative Structural Theory v2.37. Counting Shortest Chains on Odd Unit-Arm Stars, with Exact Weights for Seven and Nine Arms. Zenodo. [DOI 10.5281/zenodo.24575476](https://doi.org/10.5281/zenodo.24575476).

[7] Berthé, V., Cesaratto, E., Rotondo, P., Vallée, B. and Viola, A. (2015). Recurrence Function on Sturmian Words: A Probabilistic Study. MFCS 2015, LNCS 9234, 116–128, Proposition 2. [DOI 10.1007/978-3-662-48057-1_9](https://doi.org/10.1007/978-3-662-48057-1_9).

© 2026 Koji Okino · Creative Commons Attribution 4.0 International.

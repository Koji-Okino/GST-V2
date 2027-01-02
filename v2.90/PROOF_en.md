# Generative Structural Theory v2.90 — Computing the Least Stabilization Threshold at Any Fixed Rank and Counting Shortest Chains for Every 115-Arm Pool

Koji Okino · SD Lab LLC · ORCID 0009-0003-9273-9813  
2 December 2026 · [DOI 10.5281/zenodo.24707408](https://doi.org/10.5281/zenodo.24707408) · Final

**Abstract.** We give a terminating exact algorithm for the first odd size from which the longest interior backward-chord spans permanently occupy the first $r$ places. Polynomial signs certify the infinite tail. A finite search then determines the least threshold. A common tail certificate and an all-span scan recover the first 38 thresholds and give 1,403 and 1,439 arms for ranks 39 and 40. For 115 arms we give the weights of all 12,995 optional arcs and all 21,480,735 introduction–removal counts. They determine the shortest-chain count for every fixed pool and prescribed start.

**Keywords.** Generative Structural Theory, digraph reconfiguration, interior backward chords, least stabilization thresholds, fixed-rank ordering, finite differences, integer certificates, shortest-chain enumeration.

## 1. The least threshold

On $k=2m+1$ unit arms, number the leaves cyclically from the chosen starting leaf. The interior backward chords satisfy $2\le v<u\le k-2$. Rank each distinct span $d=u-v$ once. Write $D=2m-3$, $p=D-d$, $s=d+3$ and $w=4m-s$. Use the signed discrepancy $E_p=A-Z$ of GST v2.89, §1 [1]. Here $Z=2m(F-R)$, where $F$ is the corrected approximation and $R$ the normalized single-chord weight. Section 2 supplies the exact expression used for the comparisons.

Let $T_r(m)$ mean that the first $r$ offsets exist and occupy the first $r$ places in the strict order $0,1,\ldots,r-1$ by decreasing $|E_p|$. Equality with any competing span fails the corresponding strict comparison. Define $K(r)$ to be the **least** odd arm count from which $T_r$ holds at every odd size. This specifies the least member of the set of thresholds admitted by [1].

**Theorem 1.** The map $r\mapsto K(r)$ is computable on the positive integers. Its construction uses a finite list of rational polynomials and integer comparisons.
<!-- page -->
## 2. A polynomial for each fixed offset

Put $q=r-1$, $P=36q+1$. On the ray $m\ge\max(128,P+5)$ every offset $0\le p<P$ lies in the range $s\ge9$. Set $z=2m$, $B=s(s-1)(s-2)\binom{2m}{p}$ and
$$U=4ms^2w^2-s(48z^3-44sz^2+6s^2z-s^3).$$
For $0\le i\le\lfloor p/2\rfloor$, set $j=m-i$, $a=p-2i$ and $h=s-j-2$. With a negative lower binomial index interpreted as zero, set
$$T_i=(a+5h)\binom{j-4}{a-2}+8h\binom{j-4}{a-1}+(4h-3)\binom{j-4}{a}.$$
The binomial rows of [1, §3] give
$$N=(s-2)\sum_i\binom mi 2^a j T_i,\qquad E_p=\frac{UB-4mw^4N}{4mw^4B}.$$
Indeed, in the original row take $j=m-i$, use $2j-s=p-2i$, and complement each binomial coefficient as in [2, §2]. This substitution applies at every fixed $p$. A binomial with fixed nonnegative lower index $b$ is a falling factorial divided by $b!$. Thus each term of $N$ has degree at most $i+2+1+a\le p+3$ in $m$. Here $U$ has degree at most five. Both numerator and denominator of the displayed $E_p$ have degree at most $p+8$. The denominator is positive throughout the ray.

By [1, §2], $E_p=9/(8m^2)+(9-72p)/(16m^3)+O_p(m^{-4})$. Hence the adjacent signed differences for $0\le p<P-1$ and $E_{P-1}$ are eventually positive. The last test is
$$H=\frac P{8m^2(m+5)}-(E_0-E_q)>0.$$
Here $m^3H\to1/8$. Once all tests hold, the finite list is positive and strictly ordered. For each remaining admissible $p\ge P$, [1, Theorem 2] gives $E_0-|E_p|\ge P/[8m^2(m+5)]>E_0-E_q$. This proves the required strict priority. For $r=1$ there are no adjacent comparisons.
<!-- page -->
## 3. Stopping and minimality

Clear each adjacent difference by the two positive denominators in §2. Its degree is at most $2p+17$. The last positivity test has degree at most $P-1+8$ after clearing. Clear $H$ by the denominators at $0,q$ and $8m^2(m+5)$ to get degree at most $q+19$. All cleared polynomials have positive leading coefficient, since they are eventually positive.

For a test polynomial $f$ of degree at most $n$, evaluate $f(b),\ldots,f(b+n)$ exactly. Accept the integer base $b$ when $f(b)>0$ and $\Delta^i f(b)\ge0$ for $1\le i\le n$. At integer $y\ge0$, Newton's identity gives
$$f(b+y)=\sum_{i=0}^n\Delta^i f(b)\binom yi>0.$$
If the test fails, double $b$ and retry. Each difference up to the actual degree has positive leading coefficient, and all higher differences vanish. Consequently doubling terminates. Start at the base of §2, passing each accepted base to the next test. The final $M$ yields the computable upper arm count $B(r)=2M+1$. The proof gives finite termination for each input and makes no uniform running-time or hardware bound.

For $2\le m<M$ compute every $E_p$ using the all-span generating function of [2, §7], including the special low-span rows from [1, §3]. In particular for $s=4$ subtract $2w^4$ from $U$. At each offset take the maximum absolute error among later offsets. A prefix ends at the first offset failing to exceed that maximum. Too few spans also fail. With the sentinel $m=1$ for the empty span range, let $L$ be the last failure. Then $K(r)=2L+3$. All larger sizes below $B(r)$ pass by the finite scan, and all sizes from $B(r)$ pass by the ray proof. Size $2L+1$ itself fails, proving minimality. This step includes admissible sizes below 257 arms.

The reference implementation is `scripts/mkprop290.py`. Generic runs at ranks 1 and 2 give upper bounds 257 and 1,025 arms, respectively, and return 19 and 57. Section 4 gives a faster common upper bound for the forty-rank benchmark.
<!-- page -->
## 4. One upper bound for forty ranks

We certify $T_{40}(m)$ for every $m\ge750$. Use $q=39$, $J=E_{39}=P_*/(4mL_*)$, with
$$L_*=(2m+39)^4(2m)_{42},$$
where $(x)_a$ denotes a falling factorial. Since $(2m)_{42}=39!B$ at this offset, §2 proves that interpolation gives the exact numerator. For $4\le s\le2m-39$ clear $J\pm E$ by the positive factor $4mL_*w^4 B(2m-s)_{39}$. This gives the binomial-row certificate of [2, §§2–3] with multiplier degree at most $n=90$. For high spans apply the normalization in [2, §3] with this $n$. The row after normalization has degree at most $3n+6=276$ in $(a,h)=(2j-s,s-j)$ by the same falling-factorial cancellation. A shift by $l$ contributes factors $(h+n)_{n-l}(a)_{2l}$ and the factor $(j-1)_{n+3}$ cancels the three residual linear denominator factors. The residual numerator has degree at most six.

For $s\ge2398$ the support $a\ge0,h\ge-90$ lies in the quadrants based at $(0,600)$ and $(1200,-90)$. Exact triangular interpolation gives nonnegative mixed differences in both signs on both quadrants. At $(0,600)$ the first positive horizontal coefficient is at order 39 for plus and 40 for minus. For even $s$ use $a=40$ for both signs. For odd $s$ use $a=39$ for plus and $a=41$ for minus when strictly below the endpoint. These indices have $h\ge600$ and $j\le m$. Thus $J>0$ at the endpoint and $J>|E|$ for every shorter span. For $4\le s\le2397$ the verifier checks the two sign rows on $m\ge\max(750,\lceil(s+39)/2\rceil)$, translating by Vandermonde's identity when necessary. Only endpoint minus rows vanish at their base and each then has positive first difference. For $p<39$ positivity of all adjacent differences follows by translating their cleared polynomials to $m=750+y$. The script checks every coefficient. All 38,503 mixed coefficients in each of the four rows are nonnegative. Of the 4,788 small-span sign rows, 673 require translation. This certifies a common upper bound of 1,501 arms independently of the earlier exact thresholds.

The scan below 1,501 arms gives the following last failures and successors. The archive tabulates all forty. At 1,401 and 1,437 arms the corresponding prefix first fails at offsets 38 and 39, respectively.

| Rank | Last failure (arms) | Least threshold (arms) |
|---:|---:|---:|
| 1 | 17 | 19 |
| 37 | 1,329 | 1,331 |
| 38 | 1,365 | 1,367 |
| 39 | 1,401 | 1,403 |
| 40 | 1,437 | 1,439 |
<!-- page -->
## 5. Counting shortest chains on 115 arms

The allowed digraph consists of directed rim arcs, inward and outward hub spokes, and a fixed pool $S$ of optional leaf arcs. A state is a spanning inclusion-minimal strongly connected digraph. Each move deletes at most two arcs. Initially the rim and the two spokes of the prescribed leaf $b$ are present. The target contains both spokes of every leaf.

All 115 rim arcs must be deleted. The empty-pool construction of [3] attains the resulting lower bound of 58 moves for every $b$, and remains available in every pool. Of the 116 deletion slots only one is available for an optional arc, which must eventually be removed. Thus a shortest chain uses at most one optional arc, introduced once and removed once. By the odd-star enumeration [4] chains using none contribute $3C$, with $C=114!/2^{57}$. Rotation to leaf zero gives
$$N_b(S)=3C+\sum_{(u,v)\in S}w((u-b)\bmod115,(v-b)\bmod115).$$
The timing formulas replayed in [1, §§5–6] give each weight as the sum over $\binom{58}2=1,653$ time pairs. There are $2^{12,995}$ fixed pools. The following weights share a timing profile at a given family and span.

| Family | Labelled arcs | Profiles |
|---|---:|---:|
| Incident with the start | 226 | 113 |
| Forward | 6,328 | 112 |
| Interior backward | 6,216 | 111 |
| One boundary contact | 224 | 112 |
| Both boundary contacts | 1 | 1 |
| Total | 12,995 | 449 |

Of the 21,480,735 labelled bins, 20,514,147 are positive and 966,588 are zero. For the singleton $b\to b+2$ (modulo 115) the count is $3C+C/6441$. The full-pool ratio is
$$N_b(S_{\rm full})/C=
\frac{202036313617786195755088423136730948167614318053957923}
{23689399557650009648813099643742600072351179335184}.$$
<!-- page -->
## 6. Reproducibility

Extract the distribution and run `python scripts/verify.py`. The replay uses Python and Node.js standard libraries. The common-ray certificate uses integer arithmetic throughout. The finite scan uses exact fractions and a strict suffix-maximum test. The fixed-offset sum is also compared with the generating-function row. The two implementations share the published binomial identities.

The arc table records the family, span and weight for every optional labelled arc. Each timing profile stores a first row, diagonal and removal-time increments, together with their slopes as the introduction time changes. The encoder checks each reconstructed bin. The decoder sums the profiles and verifies every labelled weight. Further controls check the 111 interior spans via the error formula, five-arm chains by state enumeration, and the hashes of both 113-arm tables from v2.89. The canonical ASCII timing TSV has 21,480,735 data rows and occupies 3,681,706,132 bytes including its header and final line feed. The verifier streams it into SHA-256. The digest and byte count are in `data/expanded.json`.

## References

[1] Okino, K. (2026). Generative Structural Theory v2.89. Eventual Ordering of the Longest Spans at Every Fixed Rank and Shortest-Chain Counts for Every 113-Arm Pool. Zenodo. [DOI 10.5281/zenodo.24707392](https://doi.org/10.5281/zenodo.24707392).

[2] Okino, K. (2026). Generative Structural Theory v2.88. The Exact 1,367-Arm Threshold for the Thirty-Eighth-Largest Interior Backward-Chord Error and Shortest-Chain Counts for Every 111-Arm Pool. Zenodo. [DOI 10.5281/zenodo.24707377](https://doi.org/10.5281/zenodo.24707377).

[3] Okino, K. (2026). Generative Structural Theory v2.36. Optimal Reconfiguration on Unit-Arm Stars and Shortest-Chain Counts for Every Five-Arm Pool. Zenodo. [DOI 10.5281/zenodo.24575464](https://doi.org/10.5281/zenodo.24575464).

[4] Okino, K. (2026). Generative Structural Theory v2.37. Counting Shortest Chains on Odd Unit-Arm Stars, with Exact Weights for Seven and Nine Arms. Zenodo. [DOI 10.5281/zenodo.24575476](https://doi.org/10.5281/zenodo.24575476).

© 2026 Koji Okino · Creative Commons Attribution 4.0 International.

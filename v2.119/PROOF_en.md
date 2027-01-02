# Generative Structural Theory v2.119

## All Optimal Fixed Interval Designs, Minimum Query Repertoires for Error-Tolerant Adaptation, and Shortest-Chain Counts for Every 173-Arm Pool

Koji Okino — SD Lab LLC — ORCID 0009-0003-9273-9813  
6 December 2026. DOI 10.5281/zenodo.24860215.

### Abstract

We classify every minimum-length fixed interval design in the GST identification experiment with 70 continued-fraction histories and 42 observational classes. At required Hamming distance k, the known minimum length is 17k. Up to equality of the induced partitions and permutation of readings, its minimizers are parametrized by four integers a,b,c,d in [0,k] with b+c+d at least k. Consequently their number is (k+1)²(5k²+10k+6)/6. Every minimizer is a sum of k members of a set of 14 distance-one designs. A polynomial counts them by the number of distinct query types, which ranges from 17 to 21. All 14 minimum repertoires support the inherited uniform adaptive bound 3e+9+u for e substitutions and u marked erasures. Thus the smallest separating repertoire preserves the asymptotically optimal error coefficient three. The least stabilization threshold at rank 69 is K(69)=2495, an increment of 38. Every fixed pool on 173 arms has shortest length 87; compressed timing profiles and two complete streamed evaluations certify its exact count.

### 1. Experiment and counting convention

Use the experiment and certified finite reduction of [1, §1] and [2, §1]. The trusted indexed eventual increment tail has (B,a,j)=(354,1,0) and denominator r=1,003,944. Its acquisition cost is excluded. It leaves 70 continued-fraction histories beginning with 5, in 42 classes. Class labels 0,...,41 are the order in `data/design115.json`. No allowed observations distinguish members of one class.

Each trial appends c,1 to the same prefix. The interval I_c contains the next partial quotients permitting two runs each of strict upper and lower records of A(H)/H² in one denominator block; A(H) sums the counts of first-arrival vectors of positive limiting frequency. The two endpoints are one response symbol. Repeated readings are permitted. Each substituted reply costs one error, including each faulty repeat. A marked erasure has no ordinary symbol. The initial tail is trusted.

The inherited reduction gives 41 different nonconstant interval partitions. Two indices inducing the same partition are equivalent for the present distance and identification problems, although their actual answer symbols can differ. A **design** here is a vector of nonnegative integer multiplicities on these 41 partitions. Reading order and alternative physical indices within a partition type are not counted separately. Without this convention, the number of index-labelled designs would not be the finite number below. `mix116.py` gives each partition its first representative index and its runs of equivalent indices.

For classes i,j let E_ij be their separating partition types. A multiplicity vector x has minimum distance at least k precisely when

\[
\sum_{q\in E_{ij}}x_q\ge k\quad (0\le i<j<42).
\]

Correction of every pattern of at most e substitutions and u erasures is equivalent to minimum distance at least k=2e+u+1. The necessity and sufficiency of the usual distance criterion apply to arbitrary response alphabets: two codewords can produce the same received word within both budgets exactly when their distance is at most 2e+u. All results below concern the fixed experiment, not arbitrary continued-fraction denominators.

### 2. Classification of every minimizer

**Theorem 1.** For every integer k≥1 the minimum length is 17k. Every design of this length and minimum distance at least k has the following form, and every design in this form has minimum distance exactly k.

Thirteen mandatory indices each have multiplicity k:

\[
1060,2123,2477,2831,3185,3893,4601,6725,7433,8849,13451,23009,63011.
\]

The remaining nonzero multiplicities may occur only at the following eight indices:

| Pair of representative indices | Multiplicities |
|---|---|
| 705, 3539 | a, k−a |
| 5177, 5309 | k−b, b |
| 5413, 5663 | k−c, c |
| 5860, 6017 | k−d, d |

Here 0≤a,b,c,d≤k and b+c+d≥k. All other 20 interval partition types have multiplicity zero.

**Proof of necessity.** For a compact certificate use the zero-based labelled query numbers in `mix116.py`. Interval query numbers are 81,...,121. Reconstruct the 861 sets E_ij and discard sets strictly containing another one. The resulting antichain has 22 members, with an actual witness pair for each in `data/optimal119.json`:

| Minimal separating sets |
|---|
| {86}, {89}, {90}, {91}, {92}, {94}, {97}, {108}, {110} |
| {85,93}, {87,117}, {99,100}, {101,102}, {103,104} |
| {105,106}, {106,107}, {111,113}, {118,120} |
| {112,113,114}, {81,119,120,121}, {115,116,117,118} |
| {84,98,100,102,104} |

Take the nine singletons, the four pairs {85,93}, {99,100}, {101,102}, {103,104}, and the four sets

\[
\{105,106\},\quad\{111,113\},\quad\{81,119,120,121\},\quad\{87,117\}.
\]

These 17 sets are pairwise disjoint. Each costs at least k, so length is at least 17k. At equality each costs exactly k and every variable outside their union vanishes. Now {106,107} forces x_106=k and x_105=0. The set {112,113,114} forces x_113=k and x_111=0. The set {118,120} forces x_120=k and x_81=x_119=x_121=0. Finally {115,116,117,118} forces x_117=k and x_87=0. Together with the nine singletons these are the 13 mandatory types. The last separating set reduces to x_100+x_102+x_104≥k. The other four equalities are exactly the four pair sums in the table. This proves necessity without replacing a partition by a refinement, which could discard equality cases.

**Proof of sufficiency.** Substitute this form into the 22 displayed constraints. Each becomes either k≥k or b+c+d≥k. Every original E_ij contains a minimal constraint, so all 861 inequalities follow. Singleton witnesses show that the minimum distance is exactly k. The length is 13k+4k. ∎

### 3. Enumeration, support sizes and constructive decomposition

**Theorem 2.** The number of optimal designs is

\[
N(k)=(k+1)\left((k+1)^3-\binom{k+2}{3}\right)
=\frac{(k+1)^2(5k^2+10k+6)}6.
\]

The number with exactly 17+j distinct partition types is the coefficient of t^j in

\[
P_k(t)=\bigl(2+(k-1)t\bigr)
\left[\bigl(2+(k-1)t\bigr)^3-
\sum_{r=0}^{3}\binom3r\binom{k-1}{r}t^r\right],
\]

where a binomial coefficient is zero when r>k−1. In particular exactly 14 optimal designs use 17 types, for every k. For k≥2 every support size 17,...,21 occurs.

**Proof.** The parameter a has k+1 choices. There are (k+1)³ triples b,c,d in the cube. The excluded triples have b+c+d≤k−1; their number is binom(k+2,3) by introducing a nonnegative slack. For support counting each paired coordinate contributes one type at either endpoint 0,k, and two types at an interior value. Its polynomial is 2+(k−1)t. In an excluded triple no coordinate can equal k. If r coordinates are positive, select them in binom(3,r) ways, then choose positive values with sum at most k−1 in binom(k−1,r) ways. Subtracting these weights proves the formula. The constant coefficient is 2(8−1)=14. For k≥2 choose any j coordinates equal to k−1 and the rest equal to k. Even the smallest possible triple sum is 3(k−1)≥k. ∎

| k | Minimum length | All optimal designs | By support size 17,18,19,20,21 |
|---:|---:|---:|---|
| 1 | 17 | 14 | 14, 0, 0, 0, 0 |
| 2 | 34 | 69 | 14, 25, 21, 8, 1 |
| 3 | 51 | 216 | 14, 50, 78, 58, 16 |
| 4 | 68 | 525 | 14, 75, 171, 187, 78 |
| 5 | 85 | 1086 | 14, 100, 300, 432, 240 |

**Theorem 3.** Every optimal distance-k design is a sum of k of the 14 optimal distance-one designs. Conversely every such sum is optimal at distance k. The decomposition need not be unique.

**Proof and algorithm.** Number k rows cyclically. Place b ones in the first b rows of column B, c ones in the next c cyclic rows of column C, and d ones in the next d cyclic rows of column D. Each column uses at most k consecutive positions, so no row receives two entries in the same column. Since b+c+d≥k, every row receives at least one entry among B,C,D. Put a ones in any a rows of column A. Thus each row is one of the 2(2³−1)=14 admissible binary parameter vectors; their column sums are a,b,c,d. Apply Theorem 1 to each row and add. The converse follows either from pairwise distances adding or by summing the parameter inequalities. ∎

This is a constructive statement for this four-dimensional design polytope. It does not claim a general decomposition theorem for all observation systems. `optimal119.py --schedule k a b c d` prints a design, and its `decompose` function implements the construction.

### 4. Minimum repertoires preserve the uniform adaptive bound

A repertoire is a set of partition types available on every branch of a strategy. It counts the installed choices, not the number of different choices used on one particular execution.

**Theorem 4.** A separating interval repertoire has at least 17 types. Exactly 14 repertoires attain this minimum. Every one of them has no-error adaptive optimum five and admits, for every e,u≥0, an adaptive strategy using at most 3e+9+u readings. For e≥2 its optimum T_P satisfies

\[
3e+6+u\le T_P(e,u)\le3e+9+u.
\]

In particular the best possible leading error coefficient three is retained by each smallest repertoire. This theorem does **not** claim that those repertoires attain 3e+6 at every finite budget, nor that they reproduce all graphs of v2.118.

**Proof.** If two classes agree on every installed query, no adaptive sequence of those queries can distinguish them even without faults. Thus the repertoire must separate, and Theorem 1 at k=1 gives both the minimum 17 and all 14 equality cases. Conversely each of those 14 supports a fixed separating plan.

For each repertoire the finite recurrence

\[
d(S)=0\ (|S|\le1),\qquad
d(S)=1+\min_{q\in P,\,q\text{ splits }S}\max_{B\in q}d(S\cap B)
\]

evaluated on all states it reaches gives d({0,...,41})=5. This is an exact minimax computation without numerical optimization; `uniform119.py` recomputes it for each repertoire. The inherited unrestricted lower bound is also five.

For arbitrary error budgets, the weighted comparison strategy of [1, Appendix B] needs only the following finite properties:

1. Every response block of each used question belongs to one of G_0=[0,12], G_1=[13,35], G_2=[36,41].
2. Every one of the 12+22+5=39 internal boundaries can be realized by a question with no block crossing that boundary.
3. I_2477 and I_3893 are available with their stated central splits.

All three properties hold separately for each of the 14 repertoires. The 14×39=546 boundary witnesses, the lists of 17 questions, and the response blocks reconstructed from the inherited data give an explicit finite certificate. No other question type is used, including the fallback for constant comparisons. The implementation installs only these cut maps in the unchanged `uniform117.Local` algorithm.

For clarity the numerical part of the inherited proof uses x=151/200, b=x³ and R=1/(1+x+x²). The required identities and inequalities are

\[
1-R(1-b)=x,\quad b+R(1-b)\le x,\quad
R<1/2,\quad 1+R(1-b)^2/b\le1/x.
\]

The last follows from x²+x³=8003151/8000000>1. Balanced comparisons and completed pivot episodes reduce total weight by a factor at most x per call. Inside an unfinished episode each nonpivot weight is bounded by R M x^{t−1}, where M bounds normalized starting mass. The local uniqueness test is Mx^C<2 and MRx^{C−1}<1. For the outer ranges M=13,6 and C=8 work. For the middle range the two initial questions give

\[
M\le\max\{(11+12b)/x,(4+19b)/x^2,(8+4b+11b^2)/x^2\}
=32328853/1510000,
\]

and C=9 works. The full episode argument specialized to each minimum repertoire is reproduced in `UNIFORM_PROOF.tex`.

Focus on the range named by the previous ordinary reply, initially G_1, and advance a local strategy only when that reply stays in its focused range. If a feasible candidate's range is missed z times in 3e+9 ordinary replies, its local strategy advances at least 3e+9−2z−1_{g≠1}≥3(e−z)+C_g times. At most e−z local replies disagree. Thus at most one candidate survives in that range. A feasible range must be named at least 2e+9 times, more than half of 3e+9, so there is at most one such range. This proves the upper bound. Repeat a query after a marked erasure, adding at most u calls. Unregistered symbols are mapped to a registered symbol; this cannot turn a true response into an error.

The mixed-query lower bound 3e+6 from [1, Appendix A] and [3] applies to a restriction of the available queries. Its inherited finite adversarial certificate is supplied and replayed. Erasure additivity for any fixed repertoire follows because the adversary may erase the first u replies, while repetition supplies the matching upper bound. ∎

### 5. Rank 69 and every 173-arm fixed pool

On an odd unit-arm star, K(r) is the least odd arm count from which the r longest interior backward spans permanently occupy the first r positions in decreasing absolute error, longest first, in strict order. Use the signed error E_p and rational normalizations of [1, §6].

**Theorem 5.** K(69)=2495; hence K(69)−K(68)=38.

Direct summation and the binomial-moment evaluator agree on all 17,423 spans at 2487,2489,...,2499 arms. At 2493 arms the 69th-longest candidate has rank 70, while span two has rank 69; at 2495,2497,2499 they have ranks 69 and 70. Thus 2493 fails and the boundary succeeds.

For the infinite ray use q=68 and m≥1247 (arm count 2m+1). The same positive-denominator certificate as [1, §6] gives E_0>...>E_68>0 and E_68>|E_p| for p>68. Its fixed-offset multiplier degree is ν=2q+12=148; the normalized coefficient polynomials have total degree at most 450. At the quadrant bases (0,600) and (1200,−148), each sign has binom(452,2)=101,926 mixed forward differences. The four positive counts are 72,768; 72,387; 97,782; 97,713; their zero counts are 29,158; 29,539; 4,144; 4,213. There are no negative differences. Together the quadrants cover s≥2398, as in [1]. At the first base the first positive horizontal indices are 68 and 69. For even s choose horizontal index 68 for plus and 70 for minus. For odd s choose 69 for both. With horizontal index a, (s−a)/2≥600 and j=(s+a)/2≤m by parity: plus requires 2m−s≥68, minus requires 2m−s≥69. Thus each required comparison has a strictly positive term. The plus comparison at 2m−s=68 proves E_68>0. For s≤2397 all 4,788 signed rows pass; 1,174 require translation to m_0=max(1247,ceil((s+68)/2)). All constants in this finite range are positive. The 68 adjacent-pair polynomial comparisons have positive constants and nonnegative coefficients. These certificates establish the full ray, not merely a finite scan. `ray69.mjs` regenerates them from exact integers.

**Theorem 6.** For every one of the 2^29583 optional directed-arc pools S on 173 arms and every specified starting leaf b, the shortest length is 87. Set C=172!/2^86. Its number of shortest chains is

\[
N_b(S)=3C+\sum_{(u,v)\in S}w((u-b)\bmod173,(v-b)\bmod173).
\]

The allowed base arcs are the directed rim and both directions between the centre and each leaf. Optional arcs exclude loops and rim arcs. Each state is an inclusion-minimal strongly connected spanning subgraph. At each step at most two arcs are deleted, with allowed additions. Initial and terminal states are those of [1, §7]. Deleting the 173 rim arcs requires 87 steps; the empty pool achieves this. The 174 deletion slots leave room for at most one optional arc in any shortest chain. Disjoint single-arc contributions therefore add, proving the formula by the timing rules of [1, §7.1] and [4].

The specialization has h=87, S_0=172, L_t=174−2t and division by 2^86. In the interior backward formula the fixed falling factorial is **P=f(169,d)**. Both rotation residues are modulo **173**. `weights173.py` independently evaluates every one of the 681×3741=2,547,621 timing integers and all 29,583 arc weights. In particular the arc from b to b+2 (modulo 173) has rotated weight w(0,2)=C/14706. Full formulas appear in `TIMING173.md`.

| Family | Arcs | Profiles | Positive bins | Zero bins |
|---|---:|---:|---:|---:|
| Start-incident | 342 | 171 | 14,792 | 1,264,630 |
| Forward | 14,535 | 170 | 54,360,900 | 14,535 |
| Interior backward | 14,365 | 169 | 52,504,075 | 1,235,390 |
| One boundary contact | 340 | 170 | 445,910 | 826,030 |
| Both boundary contacts | 1 | 1 | 86 | 3,655 |
| Total | 29,583 | 681 | 107,325,763 | 3,344,240 |

The complete labelled stream has 110,670,003 data rows and 31,754,487,553 bytes including its header. It is hashed as a stream, never materialized as a file. The direct Node.js formulas and Python profile decoder agree on the whole SHA-256 and all 20 part digests. The last part covers two leaf labels; the other parts cover nine each. Whole digest:

`7911723d9ac740b057a90fb9c72610c21b86444ba98438915518072c6c6baf8f`

### 6. Corrections to displayed formulas in v2.118

The confirmed English PDF of v2.118, page 8, contains two transcription errors. In equation (5), `(u−b) mod 169` must be `(u−b) mod 171`. In the interior backward paragraph, `P=f(165,d)` must be `P=f(167,d)`. Its supplied `weights171.py` and generic `timing.mjs` already use the corrected values; the tabulated weights and reported computations use those codes. This paper states the corrected specialization for 173 arms and includes executable negative controls for the two errors. The previously delivered v2.118 files are not changed by this paper.

### 7. Scope, verification and open questions

The new claims are the full equality classification at every k, its enumeration by support, its decomposition into 14 elementary designs, and preservation of the uniform adaptive bound by each minimum repertoire. The value 17k, the general slope three and the unrestricted finite optima through eight errors are inherited. The present checks are author-side checks, not independent validation or peer review. Simulation is kept separate from proof and finite exhaustive certificates.

The minimum over the 861 pair distances is one for each elementary design. Between 29 and 31 pairs per design have distance one, and other pairs have distances up to 17. The program checks all 861 class pairs for every elementary design, all 22 minimal constraints, the equality reduction, 12,824 parameter vectors for k=1,...,8, their decompositions and support counts, 546 cut witnesses, and exact no-error depths for all 14 repertoires. It also runs 10,584 seeded simulations at e=0,1,2,3,8,20 with up to two erasures. The theorems for all k and e follow from the proofs, not extrapolation of these checks.

The exact optimum for every error budget e≥9 remains open even with the full interval vocabulary. The exact error-tolerant optimum of each of the 14 restricted repertoires is not asserted. An attempted finite-prefix improvement to 3e+8 did not produce a certificate and is not a result of this version. Different denominators, faulty initial tails and physical noise models remain outside the present experiment.

### References

1. Okino, K. (2026). Generative Structural Theory v2.118 — Optimal Adaptive Identification Using Only Admissible Intervals, Exact Costs through Eight Errors, and Shortest-Chain Counts for Every 171-Arm Pool. Zenodo. DOI 10.5281/zenodo.24860206
2. Okino, K. (2026). Generative Structural Theory v2.116 — Mixed Observations with Errors and Erasures, a Parity Law for Optimal Fixed Query Counts at Every Distance, and Shortest-Chain Counts for Every 167-Arm Pool. Zenodo. DOI 10.5281/zenodo.24850351
3. Okino, K. (2026). Generative Structural Theory v2.117 — Repeated Readings with Multiple Errors, Adaptive Query Counts with Slope Three and Uniform Bounds, and Shortest-Chain Counts for Every 169-Arm Pool. Zenodo. DOI 10.5281/zenodo.24850361
4. Okino, K. (2026). Generative Structural Theory v2.37. Counting Shortest Chains on Odd Unit-Arm Stars, with Exact Weights for Seven and Nine Arms. Zenodo. DOI 10.5281/zenodo.24575476

Copyright 2026 Koji Okino. Creative Commons Attribution 4.0 International.

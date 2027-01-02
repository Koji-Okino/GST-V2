# Generative Structural Theory v2.125

## Shortest Fixed Interval Designs in All 302,818,560 Separating Repertoires, Decomposition into Minimum Repertoires, and Shortest-Chain Counts for Every 185-Arm Pool

Koji Okino · SD Lab LLC · ORCID 0009-0003-9273-9813  
7 December 2026 · DOI 10.5281/zenodo.24891397

### Abstract

The adaptive optimum is the same for every separating repertoire in the fixed interval experiment of v2.124. The fixed-design optimum is not. We prove that it is exactly m(P)(2e+u+1), where four absence conditions determine m(P) in {17,18,19,20,21}. We count the repertoires in all five classes. Every shortest multiplicity vector is a sum of 2e+u+1 incidence vectors of minimum separating subsets of the available repertoire. A stronger statement holds for arbitrary strictly positive per-type prices: minimum cost scales by the same factor, and every optimum decomposes into minimum-price separating subsets. The proof uses the forest structure of the 22 minimal pair-separation constraints and standard total unimodularity. Explicit factors count all shortest unweighted designs for every repertoire and every error budget. Exactly 59 counting polynomials occur; their degrees range from zero to ten. We also obtain K(75)=2,713 and an additive formula for every fixed optional-arc pool on 185 arms.

## 1. Fixed designs and five possible lengths

Use precisely the experiment of [1,2]. A trusted indexed increment tail (354,1,0) fixes denominator 1,003,944. The tail's acquisition is outside the cost. The 70 compatible continued-fraction histories beginning with 5 form 42 observational classes in the order of data/design115.json. Each trial appends c,1 to the same prefix and reads the two endpoints of its admissible next-digit interval as one symbol. Admissibility is defined by two runs each of strict upper and lower records of A(H)/H² within one convergent-denominator block; A(H) sums the numbers of positive-frequency first-arrival vectors through pattern length H. There are 41 interval types, numbered 81 through 121. Equivalent indices represent one type.

A repertoire P is any separating subset of these types. Its 302,818,560 possible values were classified in [2]. A fixed design specifies all calls before observing replies. Repeated calls are allowed. We count a design by its nonnegative integer multiplicities x_q, ignoring the order of calls and choices among equivalent indices. Faults are charged separately to each call. Let e and u be nonnegative integer bounds on substitutions and marked erasures, and put k=2e+u+1.

**Theorem 1 (length).** Define
\[
\begin{split}
\delta_B(P)&=\mathbf1_{P\cap\{100,102,104\}=\varnothing},\\
\delta_C(P)&=\mathbf1_{106\notin P},\qquad
\delta_D(P)=\mathbf1_{113\notin P},\\
\delta_E(P)&=\mathbf1_{\{117,120\}\not\subseteq P},\qquad
m(P)=17+\delta_B+\delta_C+\delta_D+\delta_E.
\end{split}
\]
Then m(P) is the minimum cardinality of a separating subset of P, and the minimum fixed-design length is m(P)k. The exact repertoire counts are:

| m(P) | Minimum length | Repertoires |
|---:|---|---:|
| 17 | 17k | 81,788,928 |
| 18 | 18k | 142,934,016 |
| 19 | 19k | 67,633,152 |
| 20 | 20k | 10,220,544 |
| 21 | 21k | 241,920 |

The class m=17 recovers the family containing a globally minimum 17-type repertoire from [3]. The other classes cannot attain 17k, even by mixing repetitions across different separating subsets.

The adaptive optimum from [1] remains 5+u at e=0, 8+u at e=1, and 3e+6+u at e≥2 for every row. For example, at (e,u)=(1,0), fixed lengths range from 51 to 63 while the adaptive optimum is eight. This comparison is between interval-only designs on the same repertoire; it does not use the mixed-query fixed optimum from earlier versions.

## 2. The 22 constraints form a forest incidence matrix

For two classes a,b let C_ab be the types giving different truthful replies. A multiplicity vector has Hamming distance at least k between all class words exactly when
\[
 \sum_{q\in C}x_q\ge k
\]
for every inclusion-minimal set C among the C_ab. There are 318 distinct pair sets and 22 minimal ones [2]. Their complete specification is below; braces in separate cells mean separate rows.

| Component | Available types in that component | Required row sets |
|---|---|---|
| Mandatory | 86, 89, 90, 91, 92, 94, 97, 108, 110 | One singleton row for each type |
| A | 85, 93 | {85, 93} |
| B | 84, 98, 99, 100, 101, 102, 103, 104 | {99, 100}; {101, 102}; {103, 104}; {84, 98, 100, 102, 104} |
| C | 105, 106, 107 | {105, 106}; {106, 107} |
| D | 111, 112, 113, 114 | {111, 113}; {112, 113, 114} |
| E | 81, 87, 115, 116, 117, 118, 119, 120, 121 | {87, 117}; {115, 116, 117, 118}; {118, 120}; {81, 119, 120, 121} |
| Free | 82, 83, 88, 95, 96, 109 | No minimal row |

Intersect every row with P when solving a restricted problem. Separation means no row becomes empty.

The distance condition is equivalent to correcting e substitutions and u marked erasures. If two codewords were consistent with one received word, they could differ at no more than 2e un-erased positions and u erased positions. Conversely, if their distance is at most 2e+u, erase up to u of their differing positions and divide the remaining disagreements into two sets of size at most e. A common received word is then consistent with both. This proves both directions, including budgets with no substitutions or no erasures.

Let A_P be the zero-one incidence matrix of these rows and the types of P. Each column has zero, one or two ones. The two-one columns form a star on the four B rows (types 100,102,104), an edge on C (106), an edge on D (113), and a path on E (117,118,120, in that order). The other nonzero columns have a single one. This graph is a forest, hence bipartite.

**Lemma 2 (integrality).** A_P is totally unimodular. Consequently a polytope described by integer lower and upper bounds on A_P y and on y has integral vertices.

*Proof.* Consider any square submatrix. If a column has at most one nonzero entry, expand its determinant and induct. Otherwise every column has two ones. Give rows the signs of a bipartition of the forest. Every column has signed sum zero, so the submatrix is singular. Thus every square determinant is zero or ±1. Appending unit rows or copies of rows with opposite sign preserves this property. A vertex of a bounded feasible polytope is determined by a nonsingular square subsystem of tight constraints. Its determinant is ±1, so an integer right-hand side gives an integer vertex. This is the standard total-unimodularity argument associated with [4], included here to make the particular application explicit. The general integrality principle is not claimed as a new result.

## 3. Exact cost scaling and decomposition of every optimum

Assign each available type a strictly positive price w_q per call. Let C(P,w) be the minimum sum of prices over separating subsets of P. A minimum-price subset is inclusion-minimal, so one can compute C(P,w) by testing the 1,080 inclusion-minimal separating sets from [2] and retaining those contained in P.

**Theorem 3 (positive prices).** The minimum fixed cost at distance k is k C(P,w). Every optimal multiplicity vector is a sum of k incidence vectors of minimum-price separating subsets of P. Conversely every such sum is optimal. For w_q=1 this gives all shortest designs as sums of k minimum-cardinality separating subsets of P.

*Proof.* The continuous covering problem is A_P x≥k, x≥0. Scaling x by k identifies its feasible set with k times the feasible set for right-hand side one. At right-hand side one, truncating any coordinate above one preserves feasibility and reduces its positive cost. Thus the unit problem can be minimized on the bounded polytope 0≤x≤1, A_P x≥1. Lemma 2 gives an integral minimizing vertex, hence a separating subset. The continuous optimum at distance k is k C(P,w), and repeating a minimum-price subset k times attains that value integrally.

For the decomposition, let x be optimal at k≥2. Positivity implies 0≤x_q≤k: a larger coordinate could be reduced to k without violating a covering row. Consider the bounded polytope
\[
 0\le y\le\min(1,x),\qquad
 \mathbf1\le A_Py\le A_Px-(k-1)\mathbf1.
\]
It contains x/k. Indeed, for each row with total t≥k, t/k≤t-k+1. Minimize w·y on this polytope. Its minimum is at most w·x/k=C(P,w), and at least C(P,w) because A_P y≥1 and the continuous unit optimum is C(P,w). Lemma 2 gives an integral minimizer y, necessarily zero-one. It is the incidence vector of a minimum-price separating subset, and x-y is a feasible (k-1)-cover with cost (k-1)C(P,w). Induct. The k=1 case is immediate. The converse follows by summing the covering constraints and prices.

The decomposition need not be unique. Counting ordered lists of the k subsets would overcount designs; Section 5 counts distinct multiplicity vectors directly. The supplied decompose function finds a valid unit subset, subtracts it, and repeats. It uses exact integer or rational prices and no linear-programming library. Its output has k subsets, so its output size necessarily grows with k.

**Proof of Theorem 1.** The mandatory rows cost 9k and component A costs k. In B the three pair rows cost at least 3k. If at least one of 100,102,104 is available, choose it and one available type in each of the other pairs to attain 3k. If none is available, the three odd-numbered types are forced and an extra k calls from {84,98} are necessary and sufficient. Component C costs k if 106 is present and 2k otherwise. Component D costs k if 113 is present and 2k otherwise. In E the pair {117,120} covers all four rows in 2k calls. If 117 is absent, the first, second and fourth rows are disjoint and force 3k. If 120 is absent, the first, third and fourth rows are disjoint and force 3k. In either case separation supplies a three-type cover: if 120 is absent, use 118, one type from {87,117}, and one from {81,119,121}; otherwise use 87, 120, and one from {115,116,118}. Thus the formula holds.

## 4. Counting the repertoire classes

The components use disjoint types. They have, respectively, 3,107,5,11,268 separating choices on A through E. The nine mandatory types are fixed and the six free types are arbitrary. In B the deficit is zero for 104 choices and one for three choices. In C the split is 4 and 1; in D it is 8 and 3; in E it is 128 and 140. Therefore the generating polynomial for the four deficits is
\[
 \sum_P z^{m(P)-17}
 =192(104+3z)(4+z)(8+3z)(128+140z),
\]
where 192=3·2^6. Expanding gives Theorem 1. This is a distribution of the smallest separating subset contained in P, not a distribution of the cardinality of P or of inclusion-minimal sets.

## 5. All shortest-design counts

Let N_P(k) count distinct shortest multiplicity vectors. The following formulas apply for every integer k≥0, with N_P(0)=1 as a convenient polynomial extension. Actual error budgets have k≥1. Every mandatory type occurs k times and every free type occurs zero times in a shortest design. The other components contribute independent factors:
\[
 N_P(k)=F_A(P,k)F_B(P,k)F_D(P,k)F_E(P,k).
\]
Component C has a unique optimal multiplicity vector in either case and contributes one.

**A.** Put a=|P∩{85,93}|. Then
\[
 F_A=\binom{k+a-1}{a-1}.
\]

**B.** If P∩{100,102,104} is empty, put h=|P∩{84,98}|≥1. Then
\[
 F_B=\binom{k+h-1}{h-1}.
\]
Otherwise consider the three pairs (99,100), (101,102), (103,104). Let r be the number of pairs with both types present, and f the number with only the even-numbered type present. Then
\[
 F_B=\begin{cases}
 (k+1)^r,&f\ge1,\\
 (k+1)^r-\binom{k+r-1}{r},&f=0.
 \end{cases}
\]
In the second case r≥1. For k=0 the binomial term is zero. To see the formula, each pair contributes exactly k calls. If one pair forces all k calls onto an even type, the fourth row is automatically covered. Otherwise the r even-type multiplicities range from zero to k and must have sum at least k. The excluded vectors have sum at most k-1 and number binom(k+r-1,r). The remaining types 84 and 98 occur zero times in this case.

**D.** If 113 is present, F_D=1. Otherwise put b=|P∩{112,114}|≥1. Then
\[
 F_D=\binom{k+b-1}{b-1}.
\]
Type 111 occurs k times and the last two types share k calls.

**E.** Put s=|P∩{115,116}| and t=|P∩{81,119,121}|. Then
\[
F_E=\begin{cases}
1,&117,120\in P,\\
(k+1)^{\mathbf1_{\{87,117\}\subseteq P}}\binom{k+t-1}{t-1},&120\notin P,\\
\binom{k+s+t}{s+t},&117\notin P,\ 120,118\in P,\\
\binom{k+s-1}{s-1},&117,118\notin P,\ 120\in P.
\end{cases}
\]
The second case has 118 present and t≥1; the last has 87 present and s≥1. All conditions follow from separation.

For the third case, type 87 occurs k times. Let a be the combined multiplicity of 115 and 116, and d that of 81,119,121. Tightness of the second and fourth rows gives x_118=k-a and x_120=k-d. The third row says a+d≤k. Thus the s+t individual loop-type multiplicities are arbitrary nonnegative integers with total at most k, giving the displayed binomial coefficient. If 118 is absent, the second row instead splits k calls among the s types and 120 occurs k times. If 120 is absent, 118 occurs k times, {87,117} shares k calls, and the t last-row types share k calls. If both 117 and 120 are present, they must each occur k times at the 2k optimum, proving the first case.

These descriptions specify every optimal vector, not just their counts. They prove the factor formulas without interpolation.

## 6. Fifty-nine polynomials and the degree-ten boundary

**Theorem 4.** Exactly 59 distinct polynomials N_P occur over the 302,818,560 repertoires. There are 194 distinct pairs (m(P),N_P). All degrees from zero through ten occur, with the following distribution.

| Degree | Repertoires |
|---:|---:|
| 0 | 45,427,200 |
| 1 | 80,446,720 |
| 2 | 79,811,200 |
| 3 | 52,754,880 |
| 4 | 26,434,880 |
| 5 | 11,820,160 |
| 6 | 4,512,000 |
| 7 | 1,318,080 |
| 8 | 262,720 |
| 9 | 29,440 |
| 10 | 1,280 |

*Proof and finite enumeration.* The respective factor degrees are at most 1,3,1,5, so the degree is at most ten. Enumerate the 394 separating choices across the five small components, attach their exact factor polynomials and local lengths, and multiply their frequency tables, including the factor 64 for the free types. This produces the finite list in data/fixed125.json. Every polynomial is stored as integer coefficients of binom(k,j). Degree at most ten makes the representation unique from eleven values; a twelfth value is also checked. The degree bound comes from the formulas, not from this check. A separate capped-coverage dynamic program checks the component optima and counts at k=0,...,4. The convolution uses independently obtained unit minima, but takes the count values at k=5,...,11 from the displayed formulas. It therefore checks the catalogue assembly, not all of those values by DP. The confirmation supplement additionally checks the six local choices of degree four or five by DP at k=5,6. The data also give one repertoire witnessing each of the 194 pairs.

Degree ten requires all of the following: both 85 and 93; all six types 99 through 104; types 111,112,114 with 113 absent; and every type in component E except 117. Types 84 and 98 are arbitrary, component C has any of its five separating choices, and the six free types are arbitrary. Hence there are 4·5·64=1,280 such repertoires: 1,024 have m=19 and 256 have m=20.

For all 41 types, [3] is recovered exactly:
\[
 N_{\rm all}(k)=(k+1)\left((k+1)^3-\binom{k+2}{3}\right)
 =\frac{(k+1)^2(5k^2+10k+6)}6.
\]
For P containing every type except 113 and 117, m(P)=19 and
\[
 N_P(k)=(k+1)^2\left((k+1)^3-\binom{k+2}{3}\right)\binom{k+5}{5}.
\]
At one substitution and no erasure, these give 216 designs of length 51 in the full repertoire, and 48,384 designs of length 57 in the restricted repertoire. The larger count is a count at a larger optimum length; it does not mean that removing types makes identification cheaper. The adaptive optimum remains eight in both. Finally, 45,427,200 repertoires have exactly one shortest design for every k, equivalently exactly one minimum-cardinality separating subset, by Theorem 3.

## 7. Rank 75

**Theorem 5.** K(75)=2,713=K(74)+36. Use the signed error, interior backward-span ordering and normalization of [1, Section 7]. For the seven odd arm counts 2,705 through 2,717, direct sums and moments agree on 18,949 spans. At 2,711 arms, span 2,633 has rank 76 and span 2 rank 75. At 2,713 arms, span 2,635 has rank 75 and span 2 rank 76.

For m≥1356 put q=74, s=d+3 for span d, p=2m-s, and w=4m-s. With signed error E_p, set
\[
 L_p=(2m+p)^4(2m)_{\underline{p+3}},\qquad P_p=4mL_pE_p.
\]
The 74 adjacent comparisons have reduced numerator and denominator coefficients nonnegative in m-1356 with positive constants. Write E_(2m-s)=U_s/(4mw^4)-N/B as in [1]. The bivariate binomial-coefficient certificate is for
\[
 (2m-s)_{\underline{74}}
 [P_{74}w^4B\pm L_{74}(U_sB-4mw^4N)].
\]
For a=2j-s, b=s-j and nu=160, multiply coefficient j by
\[
 2^{2\nu}(b+\nu)!a!(j-1)_{\underline{\nu+3}}/(2^a j!).
\]
The bivariate degree bound is 3nu+6=486. Each of four triangular Newton tables has 118,828 entries. All 475,312 mixed forward differences are nonnegative. In base and sign order (0,600) plus, (0,600) minus, (1200,-160) plus, (1200,-160) minus, the positive counts are 84,663, 84,252, 114,111 and 114,036; the respective zero counts are 34,165, 34,576, 4,717 and 4,792. The two bases cover the support for s≥2398. At b=600 the first positive horizontal orders are 74 and 75, with positivity checked through 76. For plus take a=74 for even s and 75 for odd s; for minus take a=76 for even s and 75 for odd s. Then j=(s+a)/2≤m and b≥600 in the respective ranges p≥74 and p>74, providing a strictly positive term. For 4≤s≤2397, all 4,788 signed rows have nonnegative coefficients and positive base values; 1,277 rows use translation to max(1356,ceil((s+74)/2)). The equality case of plus gives E_74>0, and both signs give E_74>|E_p| for p>74. The adjacent comparisons and last failure prove leastness. Exact table statistics are stored in data/ray75.json.

## 8. Every fixed pool on 185 arms

**Theorem 6.** For every starting leaf b and each of the 2^33855 fixed optional-arc pools S, the shortest length is 93. With C=184!/2^92, the number of shortest chains is
\[
 N_b(S)=3C+\sum_{(u,v)\in S}w((u-b)\bmod185,(v-b)\bmod185).
\]
The base graph has a directed rim and both centre arcs at every leaf. The 185·183=33,855 optional arcs are the other directed distinct-leaf arcs. States are inclusion-minimal strongly connected spanning subgraphs. Each step deletes at most two arcs and allows simultaneous additions. The initial state is the rim with both centre arcs at b and the target is the bidirectional star.

Deleting the 185 rim arcs needs at least 93 steps, attained with the empty pool [5]. Only one deletion slot remains, so any used optional arc is unique and introduced once. The empty-pool contribution is 3C; classify all other chains by that unique optional arc and rotate both endpoints. The exact timing formulas inherited from [1,5] are stated at this arm count in TIMING185.md. In particular the interior term is f(181,d) and w(0,2)=C/16836.

There are 729 profiles and 4,278 time pairs, hence 3,118,662 timing integers. Direct expansion and separate decoding cover all 144,831,690 labelled bins, with 140,733,687 positive and 4,098,003 zero. Each complete stream is processed incrementally rather than materialized. The 21 part hashes and the complete hash must agree; the last part covers tails 180 through 184. CHECKS.txt records the actual execution results and cumulative byte count.

## 9. Verification scope

This distribution contains author-side checks; independent validation has not been performed. The supplied programs use the Python standard library and Node.js. The numerical launcher applies a 27,500,000,000-byte ceiling and runs its stages sequentially. No stream file exceeding 400 MB is created. The fixed-design checks reconstruct the 861 physical class pairs and all minimal constraints, check all square minors of the small incidence blocks, compare formulas with exact dynamic programs, compare distinct sums of unit covers, test positive integer prices, and exercise the whole-repertoire decomposition API. The mathematical arguments cover every budget; the finite tests have the explicit finite ranges in their logs.

The paper does not claim a new general total-unimodularity theorem. Its new conclusions are the exact fixed-design length law, weighted specialization and decomposition for this experiment, the complete counting formulas and catalogue over all separating repertoires, and the next rank and arm-pool calculations. See REVIEW125.md for the supplied review reports and REFERENCES.txt for bibliographic details.

Two implementation issues were corrected before packaging. The first decomposition replay accessed an unavailable type; intersecting each constraint row with P fixed it. The first quick launcher compared an in-memory catalogue containing tuples and integer dictionary keys with its JSON representation containing lists and string keys. Comparing both after the same JSON conversion fixed that check. The saved mathematical data did not change. Both initial failure logs are retained in checks/ with absolute paths replaced by redacted relative labels. The exception types, line numbers, failing statements and results are preserved. Historical successful logs also receive the documented display-only correction from a malformed timing count to 3,118,662. These edited historical logs are not byte-original records; fresh confirmation replay logs are separate. See REVISION125.txt and CHECKS.txt for the exact scope.

## References

1. Okino, K. (2026). Generative Structural Theory v2.124 — Optimal First Queries at Every Error Budget in All 302,818,560 Separating Interval Repertoires, a Three-Block Reduction, and Shortest-Chain Counts for Every 183-Arm Pool. Zenodo. DOI 10.5281/zenodo.24891378

2. Okino, K. (2026). Generative Structural Theory v2.123 — All 302,818,560 Separating Interval Repertoires, Optimal First Queries in 289,259,520 Repertoires at Every Error Budget, and Shortest-Chain Counts for Every 181-Arm Pool. Zenodo. DOI 10.5281/zenodo.24863839

3. Okino, K. (2026). Generative Structural Theory v2.119 — All Optimal Fixed Interval Designs, Minimum Query Repertoires for Error-Tolerant Adaptation, and Shortest-Chain Counts for Every 173-Arm Pool. Zenodo. DOI 10.5281/zenodo.24860215

4. Hoffman, A. J., and Kruskal, J. B. (2010). Integral Boundary Points of Convex Polyhedra. In M. Jünger et al. (eds.), 50 Years of Integer Programming 1958–2008, pp. 49–76. Springer, Berlin, Heidelberg. https://doi.org/10.1007/978-3-540-68279-0_3

5. Okino, K. (2026). Generative Structural Theory v2.37. Counting Shortest Chains on Odd Unit-Arm Stars, with Exact Weights for Seven and Nine Arms. Zenodo. DOI 10.5281/zenodo.24575476

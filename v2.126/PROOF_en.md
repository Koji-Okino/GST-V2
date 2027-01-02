# Generative Structural Theory v2.126

## All Positive-Cost Optimal Fixed Interval Designs, a Sharp Three-Price Realization Theorem, and Shortest-Chain Counts for Every 187-Arm Pool

Koji Okino · SD Lab LLC  
ORCID: 0009-0003-9273-9813  
December 7, 2026 · DOI 10.5281/zenodo.24891431  
Author-side checked release; not independent verification. CC BY 4.0.

### Abstract

For the fixed continued-fraction experiment of GST v2.125, we classify all optimal fixed interval designs under arbitrary positive costs per reading and every substitution/erasure budget. Across all separating repertoires, exactly 498,015 different families of minimum-cost unit separating sets occur. Every family is realizable on the full 41-type repertoire using only prices 1, 2 and 3; three is the smallest possible universal upper bound for positive integer prices. These families give 245 distinct counting polynomials for optimal multiplicity vectors, with degrees zero through fourteen. We give the sharp maximum count at each distance and show that the maximizing family changes between distances twelve and thirteen. Exact enumeration of ternary prices, a separate enumeration by common tight constraints, and capped-coverage dynamic programming agree. We also obtain K(76)=2,749 and exact shortest-chain counts for every fixed optional-arc pool on 187 arms.

## 1. Experiment, costs, and the object being classified

We use the same experiment and type labels as [1,2]. A trusted indexed increment tail (354,1,0) fixes the denominator at 1,003,944. Its 70 compatible continued-fraction histories form 42 observational classes. Each admissible-interval reading returns both endpoints as one symbol. Equivalent indices are identified, leaving types 81 through 121. Repeated readings are allowed. A fixed design is a multiplicity vector, with reading order ignored. With at most e substitutions and u marked erasures, put k=2e+u+1. Correct identification requires every pair of classes to be separated by at least k calls.

A separating repertoire P is any subset of the 41 types that separates the classes. There are 302,818,560 such repertoires [2]. Assign each available type q a fixed positive real price w_q per call. The cost of a design x is w·x. A cheapest design need not use the fewest calls. This distinction is essential in comparing this paper with the unit-price results of [1].

Let F(P,w) be the family of all minimum-cost separating subsets at k=1. We identify two instances exactly when their families F are identical as sets of subsets of the labelled 41-type universe; absent coordinates are zero. We do not count price vectors, chambers of price space, repertoires, or pairs (P,w). Numerical minimum costs are not part of this equivalence. Section 2 shows that F determines every optimal multiplicity vector at every k.

The 861 class pairs give 318 distinct separating sets, with the following 22 inclusion-minimal rows. Nine singleton rows force types 86,89,90,91,92,94,97,108,110. The remaining rows split into five disjoint components:

| Component | Rows |
|:--|:--|
| A | {85,93} |
| B | {99,100}; {101,102}; {103,104}; {84,98,100,102,104} |
| C | {105,106}; {106,107} |
| D | {111,113}; {112,113,114} |
| E | {87,117}; {115,116,117,118}; {118,120}; {81,119,120,121} |

Types 82,83,88,95,96,109 occur in no minimal row and are unused at any positive-cost optimum. Every mandatory type occurs exactly k times. All remaining choices and counts factor over A through E. The supplied verifier reconstructs the 22 rows from the labelled answers, rather than accepting this table alone.

## 2. Integrality and decomposition at every budget

Write A for the 0/1 matrix of the 22 rows, restricted to available columns. Each column has at most two ones. A two-one column joins its two rows; the resulting graph is a forest. In B it is a three-edge star, in E a three-edge path, and in C and D a single edge. Multiplying rows in one part of a forest bipartition by minus one makes two-one columns directed incidence columns; one-one columns are unit columns. Thus A is totally unimodular. Restricting columns and adjoining signed identity rows preserve this property.

**Lemma 1 (the weighted decomposition of [1]).** Let C(P,w) be the minimum unit cost. For every integer k≥1, the minimum cost is kC(P,w). Every optimal vector is a sum of k members of F(P,w), and every such sum is optimal.

*Proof.* The covering polyhedron Ax≥1, x≥0 is integral. Its positive-cost optimum is attained in a bounded face. Any optimal integral coordinate is at most one, since reducing a coordinate greater than one to one preserves all row inequalities and lowers cost. Scaling the polyhedron by k proves that the continuous optimum is kC; a sum of k unit optima attains it integrally.

For decomposition, take an integral optimum x at k>1. Positivity similarly gives x_q≤k. Consider
\[
0\le y\le\min(1,x),\qquad
\mathbf1\le Ay\le Ax-(k-1)\mathbf1.
\]
This polytope is integral by total unimodularity and integer bounds. It contains x/k: for a row total t≥k, the upper inequality t/k≤t-k+1 is equivalent to (k-1)(t-k)≥0. Choose an integral y. It is a unit separating subset; x-y meets distance k-1. Their costs are at least C and (k-1)C, and their sum is kC, so both bounds are equalities. Induction proves the statement. The converse follows by adding the row inequalities and costs. This also shows why different decompositions of the same vector must not be counted separately.

## 3. A complete criterion and a sharp three-price theorem

Consider one component, and let V be its family of inclusion-minimal unit covers. For a nonempty subfamily F⊆V put
\[
 U=\bigcup_{s\in F}s,\qquad
 T=\{r:\ |r\cap s|=1\text{ for every }s\in F\}.
\]
Here T is a set of rows. Define
\[
 \operatorname{cl}(F)=\{s\in V:s\subseteq U,\ |s\cap r|=1\text{ for all }r\in T\}.
\]

**Lemma 2.** A nonempty F is exactly the family of minimum-cost unit covers for some strictly positive prices on the full component if and only if

1. each type in U belongs to at least one row of T;
2. F=cl(F).

*Proof of necessity.* Average the incidence vectors in F to obtain b. A row is tight at b exactly when it lies in T; a coordinate is positive at b exactly when it lies in U. If a used coordinate belongs to no tight row, decreasing it a sufficiently small amount remains feasible and lowers cost. This contradicts the equality of continuous and integral optima from Lemma 1. Thus condition 1 holds.

Every vector v in cl(F) is feasible. Moreover b+ε(b-v) is feasible for sufficiently small ε>0: common tight equalities and zero coordinates are preserved, and all other inequalities have positive slack at b. If w·v>w·b this opposite point improves the optimum, while w·v<w·b already contradicts optimality. Hence w·v=w·b, and v∈F. The reverse inclusion in cl(F) follows from its definition.

*Proof of sufficiency.* Set
\[
 w_q=|\{r\in T:q\in r\}|+\mathbf1_{q\notin U}.
\]
Condition 1 and the column degree bound give 1≤w_q≤3. For every feasible unit vector x,
\[
 w\cdot x=\sum_{r\in T}(Ax)_r+\sum_{q\notin U}x_q\ge |T|.
\]
Each member of F attains equality. Equality forces all coordinates outside U to vanish and all T rows to be tight. A positive-cost optimal integral unit cover is inclusion-minimal, so condition 2 says that its family is precisely F.

**Theorem 1 (three-price realization).** For every separating P and every positive real price vector w on P, there is a price vector on all 41 types with entries in {1,2,3} that has exactly the same optimal multiplicity vectors at every k≥1. The bound three is sharp among price alphabets {1,...,M}.

*Proof.* First extend the prices from P to all types, giving each absent type a price M>C(P,w). No unit cover containing an absent type can be optimal. Apply Lemma 2 independently to its five local optimum families, give each mandatory type price one, and each unused free type price one. The resulting full-repertoire instance has the same unit family. Lemma 1 gives equality of the vector sets for every k. It does not assert preservation of the numerical cost.

For sharpness, component C has only the minimal covers {106} and {105,107}. Prices (1,3,1) in type order 105,106,107 make the latter uniquely optimal. With all three types available and prices in {1,2}, w_105+w_107≥2≥w_106; the latter can never be uniquely optimal. Other components can be priced arbitrarily, so this is a global obstruction as well.

## 4. Exactly 498,015 optimal families

**Theorem 2 (finite classification).** The numbers of distinct local optimal families in A,B,C,D,E are respectively 3,51,3,7,155. Consequently exactly 498,015 global families occur. Their affine-dimension enumerators are
\[
\begin{aligned}
 D_A(z)=D_C(z)&=2+z,\\
 D_B(z)&=9+19z+16z^2+6z^3+z^4,\\
 D_D(z)&=3+3z+z^2,\\
 D_E(z)&=10+30z+45z^2+40z^3+22z^4+7z^5+z^6.
\end{aligned}
\]

*Exhaustive finite certificate.* The numbers of minimal unit covers in the five components are 2,9,2,3,10. Generate them by enumerating the binary type vectors, retaining the covers for which deleting any selected type destroys coverage. For each nonempty subfamily apply the two conditions of Lemma 2, and compute the affine rank of its incidence vectors over the rationals. Only 1,547 nonempty subfamilies are tested in total. The complete accepted lists, their prices and dimensions are in data/weighted126.json.

The separate generator instead enumerates all 26,361 local vectors with coordinates in {1,2,3}, taking all minimum-price covers for each vector. Theorem 1 makes this price enumeration exhaustive for arbitrary positive real prices. The two family lists agree exactly. Choices in distinct components are independent, and their projections recover each local family; hence multiplication counts global families without identifying distinct ones. The product 3·51·3·7·155 is 498,015. This is a computer-assisted finite classification with the entire small search space specified, not a sample of real prices.

## 5. Exactly 245 counting polynomials

For a local optimal family F let Q_F be its convex hull, and let d be its affine dimension. The continuous optimum face is Q_F, by integrality and positivity. Its integer points at dilation k are exactly the optimal integral designs at distance k. By Ehrhart's theorem [3, Theorem 3.8], their count is a polynomial of degree d. Equivalently Lemma 1 counts distinct k-fold sums of F. The degree bound precedes any interpolation.

We store polynomials in the integer Newton basis N(k)=Σ_j c_j binom(k,j). Values at k=0,...,d determine them, including N(0)=1. The generator forms sets of k-fold sums, so repeated decompositions collapse. The separate verifier uses a capped-coverage dynamic program: process one type at a time, choose its multiplicity in {0,...,k}, cap each row coverage at k, and retain the least cost and its number of vectors in every state. No optimum needs multiplicity above k. Both methods agree through k=d+2 for every family; the last two values are extra checks.

**Theorem 3.** The 498,015 families give exactly 245 distinct polynomials. Their degrees and family frequencies are as follows.

| Degree | Families | Degree | Families | Degree | Families |
|---:|---:|---:|---:|---:|---:|
| 0 | 1,080 | 5 | 103,634 | 10 | 4,744 |
| 1 | 7,680 | 6 | 92,364 | 11 | 1,134 |
| 2 | 26,370 | 7 | 64,162 | 12 | 190 |
| 3 | 57,670 | 8 | 34,848 | 13 | 20 |
| 4 | 89,411 | 9 | 14,707 | 14 | 1 |

*Certificate and consequence.* There are respectively 2,7,2,3,11 local polynomial types. Multiply their exact Newton polynomials and combine equal coefficient vectors; the resulting catalogue has 245 entries, with frequencies summing to 498,015. This multiplication is independently repeated from the DP values. The degree frequencies also equal the coefficients of D_A D_B D_C D_D D_E above. The maximum degree is 1+4+1+2+6=14, with one family attaining all local maxima. It is realized by price two on {100,102,104,106,113,117} and price one elsewhere. Its unit cost is 21 and its count is
\[
 (k+1)^2\binom{k+2}{2}\binom{k+4}{4}\binom{k+6}{6}.
\]
At k=3 it has 470,400 vectors of minimum cost 63. This is not a statement that each vector has 63 calls. With all prices one, the unweighted count of [1,4] (k+1)((k+1)^3-binom(k+2,3)) is recovered.

## 6. Sharp maximum count and the change at distance thirteen

Set
\[
 H(k)=(k+1)^2\binom{k+2}{2}\binom{k+6}{6},\quad
 B_0(k)=(k+1)^3-\binom{k+2}{3},\quad B_1(k)=\binom{k+4}{4}.
\]

**Theorem 4.** For every integer k≥1, the largest number of optimal multiplicity vectors among all separating repertoires and all positive prices is
\[
 M(k)=H(k)\begin{cases}B_0(k),&1\le k\le12,\\B_1(k),&k\ge13.\end{cases}
\]

*Proof.* Inclusion of unit families implies inclusion of all k-fold-sum sets. Thus it suffices to compare inclusion-maximal local optimal families. A,C,D each have just one, consisting of all their 2,2,3 minimal covers. Their counts are k+1,k+1,binom(k+2,2), since those incidence vectors are affinely independent.

B has exactly two maximal families. One comprises its seven size-three covers, choosing one of each pair {99,100},{101,102},{103,104} and using at least one even type. At distance k put a=x_100, b=x_102, c=x_104. All pair totals equal k, and the last row requires a+b+c≥k. The number of triples in {0,...,k}^3 is (k+1)^3; the excluded triples have sum at most k-1 and number binom(k+2,3). This gives B_0. The other maximal family consists of
\[
 \{100,101,103\},\ \{99,102,103\},\ \{99,101,104\},
 \ \{98,99,101,103\},\ \{84,99,101,103\}.
\]
Its five incidence vectors are affinely independent, giving B_1. Prices two on {100,102,104} and one on the other B types realize it.

E also has two maximal families. The seven covers in the first are
\[
\begin{gathered}
 \{117,120\},\{87,118,121\},\{87,118,120\},\{87,118,119\},\\
 \{87,116,120\},\{87,115,120\},\{81,87,118\}.
\end{gathered}
\]
They are affinely independent and give binom(k+6,6); price two on 117 and one on the other E types realizes them. The second maximal family is listed in the catalogue, has dimension four, and has polynomial
\[
 E_1(k)=\frac{(k+1)(k+2)(k+3)(3k+4)}{24}.
\]
This follows either from its distinct-sum enumeration at five values and dimension four, or the separate DP at seven values. The exact polynomial identity
\[
 \binom{k+6}{6}-E_1(k)
 =\sum_j a_j\binom{k-2}{j},\qquad
 (a_0,\ldots,a_6)=(3,16,35,40,25,8,1)
\]
shows strict positivity for every integer k≥2. At k=1 both E families have seven members. Thus the first E family attains the E maximum for every k≥1.

Finally
\[
 B_1(k)-B_0(k)=\frac{k(k+1)(k^2-11k-14)}{24}.
\]
The quadratic is negative at integers 1 through 12 and positive from 13 onward. This proves the switch and the bound. For 1≤k≤12 set price two on {106,113,117} and one on all other types. For k≥13 also give price two to 100,102,104. These instances attain the bound, with unit costs respectively 20 and 21. In particular M(1)=588 and M(3)=725,760; the latter occurs at minimum cost 60. For u=0 the first switched error budget is e=6, giving k=13. A largest-degree polynomial need not be largest at a small positive integer.

## 7. Rank 76 and 187-arm pools

**Theorem 5.** K(76)=2,749=K(75)+36. Use the signed error, interior backward-span ordering and normalization of [1, Section 7]. For the seven odd arm counts 2,741 through 2,753, direct sums and moments agree on 19,201 spans. At 2,747 arms, span 2,668 has rank 77 and span 2 rank 76. At 2,749 arms, span 2,670 has rank 76 and span 2 rank 77.

For m≥1374 put q=75, s=d+3 for span d, p=2m-s, and w=4m-s. With signed error E_p, set
\[
 L_p=(2m+p)^4(2m)_{\underline{p+3}},\qquad P_p=4mL_pE_p.
\]
The 75 adjacent comparisons have reduced numerator and denominator coefficients nonnegative in m-1374 with positive constants. Write E_(2m-s)=U_s/(4mw^4)-N/B as in [1]. The bivariate binomial-coefficient certificate is for
\[
 (2m-s)_{\underline{75}}
 [P_{75}w^4B\pm L_{75}(U_sB-4mw^4N)].
\]
For a=2j-s, b=s-j and nu=162, multiply coefficient j by
\[
 2^{2\nu}(b+\nu)!a!(j-1)_{\underline{\nu+3}}/(2^a j!).
\]
The bivariate degree bound is 3nu+6=492. Each of four triangular Newton tables has 121,771 entries. All 487,084 mixed forward differences are nonnegative. In base and sign order (0,600) plus, (0,600) minus, (1200,-162) plus, (1200,-162) minus, the positive counts are 86,733, 86,317, 116,955 and 116,879; the zero counts are 35,038, 35,454, 4,816 and 4,892. The two bases cover the support for s≥2398. At b=600 the first positive horizontal orders are 75 and 76, with positivity checked through 77. For plus take a=76 for even s and 75 for odd s; for minus take a=76 for even s and 77 for odd s. Then j=(s+a)/2≤m and b≥600 in the respective ranges p≥75 and p>75, providing a strictly positive term. For 4≤s≤2397 all 4,788 signed rows have nonnegative coefficients and positive base values; 1,294 rows use translation to max(1374,ceil((s+75)/2)). The equality case of plus gives E_75>0, and both signs give E_75>|E_p| for p>75. The adjacent comparisons and last failure prove leastness. Exact statistics are in data/ray76.json.

**Theorem 6.** For every starting leaf b and each of the \(2^{34595}\) fixed optional-arc pools S on 187 arms, the shortest length is 94. With \(C=186!/2^{93}\), the number of shortest chains is
\[
 N_b(S)=3C+\sum_{(u,v)\in S}w((u-b)\bmod187,(v-b)\bmod187).
\]
Here w denotes arc weights, separately from the query prices of Sections 1-6. The base graph has a directed rim and both centre arcs at every leaf. The 187·185=34,595 optional arcs are the other directed distinct-leaf arcs. States are inclusion-minimal strongly connected spanning subgraphs. Each step deletes at most two arcs and permits simultaneous additions. The initial state is the rim with both centre arcs at b; the target is the bidirectional star.

Deleting the 187 rim arcs needs at least 94 steps, attained with the empty pool [5]. Only one deletion slot remains, so a shortest chain uses at most one optional arc, introduced once and removed once. The empty-pool contribution is 3C. Classifying all other chains by that unique optional arc and rotating both endpoints gives the formula. The inherited exact timing formulas [1,5] are specialized in TIMING187.md. The interior term is f(183,d), and w(0,2)=C/17205.

There are 737 profiles and 4,371 time pairs, hence 3,221,427 timing integers. Direct expansion and separate decoding cover 151,214,745 labelled bins: 146,981,043 positive and 4,233,702 zero. All 21 part hashes and the complete hash agree. The last part covers tails 180 through 186. The cumulative 47,863,064,561-byte stream is processed incrementally, not written as a file. The original proposal numerical stages took 522.741 seconds in the execution environment, with largest child peak RSS 1,689,161,728 bytes; these are measurements of this run, not a performance guarantee for another PC.

## 8. Verification scope

All 219 local families were checked by the separate DP at k=0,...,d+2, totaling 1,106 cases. Each of the 394 separating local repertoires was also assigned a deterministic nonuniform rational price vector and checked at k=1,2,3, totaling 1,182 cases. Both sets of checks passed. The classification rests on the structural proof plus exhaustive finite lists. Finite DP checks alone are not a proof for arbitrary k or real prices. The query program accepts exact rational prices and a separating repertoire, returning the minimum cost, count polynomial, and an equivalent full-repertoire price vector in {1,2,3}. The equivalence concerns optimal vectors, not the cost value. Supplied examples use k=3.

All tests are author-side checks; independent verification remains pending. A follow-up review identified a Linux launcher limit of 27,600,000,000 bytes instead of the specified 27,500,000,000; this release corrects it. The correction and recheck scope are recorded in CONFIRMATION126.txt. The work does not assert results for a different experiment, arbitrary covering matrices, zero or negative prices, adaptive costs, or time-dependent prices. Source changes, execution logs, reference checks and file hashes accompany this release. The numerical-process memory limit is 27,500,000,000 bytes. Expanded timing streams are hashed incrementally and are not distributed as giant files.

## References

1. Okino, K. (2026). Generative Structural Theory v2.125 — Shortest Fixed Interval Designs in All 302,818,560 Separating Repertoires, Decomposition into Minimum Repertoires, and Shortest-Chain Counts for Every 185-Arm Pool. Zenodo. DOI 10.5281/zenodo.24891397
2. Okino, K. (2026). Generative Structural Theory v2.123 — All 302,818,560 Separating Interval Repertoires, Optimal First Queries in 289,259,520 Repertoires at Every Error Budget, and Shortest-Chain Counts for Every 181-Arm Pool. Zenodo. DOI 10.5281/zenodo.24863839
3. Beck, M., and Robins, S. (2015). Computing the Continuous Discretely: Integer-Point Enumeration in Polyhedra. 2nd ed. Springer, New York. https://doi.org/10.1007/978-1-4939-2969-6
4. Okino, K. (2026). Generative Structural Theory v2.119 — All Optimal Fixed Interval Designs, Minimum Query Repertoires for Error-Tolerant Adaptation, and Shortest-Chain Counts for Every 173-Arm Pool. Zenodo. DOI 10.5281/zenodo.24860215
5. Okino, K. (2026). Generative Structural Theory v2.37. Counting Shortest Chains on Odd Unit-Arm Stars, with Exact Weights for Seven and Nine Arms. Zenodo. DOI 10.5281/zenodo.24575476

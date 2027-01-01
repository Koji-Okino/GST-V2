# Generative Structural Theory v2.127

## All Irredundant Fixed Interval Designs, Exact Counts by Length, a Sharp Cover by Four Binary Price Vectors, and Shortest-Chain Counts for Every 189-Arm Pool

Koji Okino · SD Lab LLC  
ORCID: 0009-0003-9273-9813  
December 8, 2026 · DOI 10.5281/zenodo.24891458  
Author-side checked release. This is not independent verification. CC BY 4.0.

### Abstract

For the fixed continued-fraction experiment with 70 compatible histories in 42 observational classes, we classify every irredundant fixed interval design at every substitution and marked-erasure budget. Irredundant means that removing any one reading destroys the required separation guarantee; it does not mean shortest. With distance requirement \(k=2e+u+1\), exactly four price vectors with entries one and two suffice to make every irredundant design optimal for at least one vector. Four is necessary even if arbitrary positive real prices are allowed, and two is the smallest integer price bound on the full repertoire. We give the exact number of designs at every length from \(17k\) through \(21k\), a degree-fourteen polynomial for the total, and the counts covered by one, two or four of the price vectors. At \(k=3\) there are 1,630,560 irredundant designs. The largest single optimal family contains an asymptotic fraction \(1-20/k+O(k^{-2})\) of all such designs. Separate bounded-vector enumeration checks 2,699,703 local candidates. We also establish \(K(77)=2,785\) and exact shortest-chain counts for every fixed optional-arc pool on 189 arms.

## 1. Experiment and irredundancy

The experiment and labels are those of [1–3]. A trusted indexed increment tail \((354,1,0)\) fixes the denominator at 1,003,944. Its 70 compatible histories form 42 observational classes. Each interval reading returns both endpoints as one symbol. Equivalent indices are identified, leaving types 81 through 121. Repeated readings are allowed; a fixed design is its labelled multiplicity vector \(x\), with reading order ignored. Prices are fixed positive costs per call.

With at most \(e\) substitutions and \(u\) marked erasures, the required pairwise distance is \(k=2e+u+1\). We work on the full 41-type repertoire. The results also enumerate designs using any of its separating subrepertoires, with absent coordinates set to zero; the same vector is counted only once. A feasible integral vector is **irredundant** if subtracting one from any positive coordinate makes it infeasible. Because feasibility is upward closed, this is equivalent to having no strictly smaller feasible nonnegative integral vector.

The 861 class pairs give 318 distinct separating rows and these 22 inclusion-minimal rows. Nine singleton rows force types 86,89,90,91,92,94,97,108,110. The remaining rows split into disjoint components:

| Component | Rows |
|:--|:--|
| A | {85,93} |
| B | {99,100}; {101,102}; {103,104}; {84,98,100,102,104} |
| C | {105,106}; {106,107} |
| D | {111,113}; {112,113,114} |
| E | {87,117}; {115,116,117,118}; {118,120}; {81,119,120,121} |

Writing \(A\) for this row matrix, feasibility is \(Ax\ge k\mathbf1\), \(x\ge0\). Types 82,83,88,95,96,109 occur in no minimal row.

**Lemma 1.** An integral feasible vector is irredundant exactly when every positive coordinate occurs in a row of total exactly \(k\). Every irredundant coordinate is at most \(k\). Mandatory coordinates equal \(k\), and unused types have coordinate zero.

*Proof.* If all rows containing a positive coordinate have integer total greater than \(k\), that coordinate can be decreased by one. A tight row prevents that decrease. If a coordinate exceeded \(k\), every row containing it would have total greater than \(k\). The remaining assertions follow from the singleton and unused columns.

We also use the integrality established in [1,2]. Every column of \(A\) has at most two ones. The graphs joining the two rows of a two-one column are forests. Signing one part of each bipartition turns these columns into directed incidence columns, with one-one columns being unit columns. Thus \(A\) is totally unimodular. For integral \(k\), the covering polyhedron is integral. Positive prices have a bounded optimum face, so their integral and continuous minima agree. In particular every positive-cost optimum is irredundant. The tight-row characterization extends to coordinatewise minimal real points, using sufficiently small decreases.

## 2. Direct classification into four products of faces

For A, irredundancy gives \(x_{85}+x_{93}=k\). For C, both row totals equal \(k\), so
\[
 (x_{105},x_{106},x_{107})=(h,k-h,h),\qquad 0\le h\le k.
\]
For D, both row totals also equal \(k\): put \(x_{113}=k-h\), \(x_{111}=h\), and split \(h=x_{112}+x_{114}\). These statements follow from Lemma 1: if a row were slack, its private coordinates would vanish, leaving the shared coordinate greater than \(k\) and unprotected.

In B all three pair rows are tight by the same argument. Write
\[
 a=x_{100},\quad b=x_{102},\quad c=x_{104},\quad h=x_{84}+x_{98}.
\]
The odd partner coordinates are \(k-a,k-b,k-c\). The last row requires \(a+b+c+h\ge k\). If \(h>0\), this row must be tight. Consequently the minimal set is the union of
\[
 B_0:\ h=0,\ 0\le a,b,c\le k,\ a+b+c\ge k;
 \qquad
 B_1:\ a+b+c+x_{84}+x_{98}=k.
\]
All five variables in the second display are nonnegative. Conversely these conditions protect every positive coordinate. The intersection has \(h=0\), \(a+b+c=k\).

For E abbreviate
\[
 (a,b,c,d,t,v,p,q,r)
 =(x_{87},x_{117},x_{115},x_{116},x_{118},x_{120},x_{81},x_{119},x_{121}).
\]
Its rows are \(a+b\ge k\), \(c+d+b+t\ge k\), \(t+v\ge k\), \(p+q+r+v\ge k\). The first and fourth rows are always tight at a minimal point. For example, slack in the first forces \(a=0,b>k\), making both rows containing \(b\) slack; slack in the fourth similarly makes \(v\) unprotected. If the second row is slack, \(c=d=0\), and the third must be tight: otherwise \(t=0,v>k\), contradicting the fourth equality. Thus the minimal set is the union of:

- \(E_0\): the first, second and fourth rows are tight;
- \(E_1\): the first, third and fourth rows are tight, and \(c=d=0\).

Both descriptions imply minimality. In \(E_0\), let \(j=t-p-q-r\). Feasibility of the third row is \(j\ge0\), and the whole face is parametrized bijectively by
\[
 b+c+d+p+q+r+j=k,\qquad b,c,d,p,q,r,j\ge0.
\]
Recover \(t=p+q+r+j\), \(v=k-p-q-r\), \(a=k-b\). In \(E_1\), choose \(0\le t\le k\), \(0\le a\le t\), split \(p+q+r=t\), and set \(b=k-a,v=k-t,c=d=0\). The intersection additionally requires \(a=t\).

**Theorem 1.** Every irredundant design, and only such a design, belongs to one of the four products \(A\times B_i\times C\times D\times E_j\), for \(i,j\in\{0,1\}\), with the mandatory and unused coordinates fixed as above. The descriptions hold for every integer \(k\ge1\).

*Proof.* The preceding row arguments exhaust each component, and the components have disjoint coordinates. No enumeration of prices is needed for this classification.

## 3. Four binary price vectors suffice, and both bounds are sharp

Give price two to the types in a row of the following table, and price one to every other type in the full repertoire.

| B face | E face | Types of price two | Minimum cost |
|:--|:--|:--|--:|
| \(B_0\) | \(E_0\) | 106,113,117 | \(20k\) |
| \(B_0\) | \(E_1\) | 106,113,120 | \(20k\) |
| \(B_1\) | \(E_0\) | 100,102,104,106,113,117 | \(21k\) |
| \(B_1\) | \(E_1\) | 100,102,104,106,113,120 | \(21k\) |

**Theorem 2.** These four price vectors cover all irredundant designs by their optimum sets, simultaneously for every \(k\ge1\). For each fixed \(k\ge1\), no three positive real price vectors can do so. The smallest universal positive integer price bound on the full repertoire is two.

*Upper bound.* In B, the all-one cost is the sum of the three pair totals plus \(h\), so its minimum is \(3k\), with equality exactly on \(B_0\). Giving price two to 100,102,104 makes cost the sum of all four row totals; equality at \(4k\) is exactly \(B_1\). In E, the cost with price two on 117 is the sum of rows one, two and four, exposing \(E_0\) at cost \(3k\). Price two on 120 makes cost the sum of rows one, three and four plus \(c+d\), exposing \(E_1\) at cost \(3k\). Components A,C,D cost \(k,2k,2k\); mandatory types cost \(9k\). Equality forces unused types to vanish. This proves the stated optimum sets and costs. Theorem 1 proves coverage.

*Four are necessary.* Form four unit designs from all mandatory types, {85,106,113}, one of
\[
 \{100,102,104\},\quad\{84,99,101,103\},
\]
and one of
\[
 \{87,115,120\},\quad\{117,118,121\}.
\]
They are irredundant. Scale each by \(k\). Two using different B choices cannot both be optimal for one positive price vector: their average uses coordinate 84, but its only row has total \(2k>k\), allowing a small cost-reducing decrease. If their B choices agree but their E choices differ, their average uses coordinate 115, whose only row has total \(3k/2>k\). Integrality ensures that simultaneous integral optimality would also be continuous optimality, contradicting either decrease. Thus one price vector covers at most one of these four witnesses.

*Two prices are necessary.* If the integer price bound were one, the full repertoire would have only the all-one price vector, whose optima have length \(17k\). The displayed irredundant witnesses have length \(18k\) or \(19k\). The upper bound uses only one and two.

This is a statement about the union of optimum sets. It does not reproduce each individual optimum family of [1], for which the sharp universal integer price bound is three. Nor does it preserve an originally assigned numerical cost.

## 4. Exact counts at every reading length

Let \(P_k(z)=\sum_x z^{|x|}\), summing over all irredundant labelled designs. Put
\[
 b_0(k)=(k+1)^3-\binom{k+2}{3},
\]
and define
\[
 \begin{aligned}
 B_k(z)&=b_0(k)+\sum_{h=1}^{k}(h+1)\binom{k-h+2}{2}z^h,\\
 C_k(z)&=\sum_{h=0}^{k}z^h,\qquad D_k(z)=\sum_{h=0}^{k}(h+1)z^h,\\
 E_k(z)&=\sum_{h=0}^{k}\left[\binom{h+5}{5}+h\binom{h+2}{2}\right]z^h.
 \end{aligned}
\]

**Theorem 3.** For every \(k\ge1\),
\[
 P_k(z)=(k+1)z^{17k}B_k(z)C_k(z)D_k(z)E_k(z).
\]
Every length from \(17k\) through \(21k\) occurs, and no other length occurs. The numbers at the two endpoints are respectively
\[
 (k+1)b_0(k),\qquad
 (k+1)^3\left[\binom{k+5}{5}+k\binom{k+2}{2}\right].
\]

*Proof.* A has \(k+1\) choices of length \(k\). C has one choice of length \(k+h\); D has \(h+1\). In \(B_0\), length is \(3k\). The excluded triples from the cube have sum at most \(k-1\), giving \(b_0\). In \(B_1\), length is \(3k+h\), with \(h+1\) splits of the two private variables and \(\binom{k-h+2}{2}\) choices for \(a,b,c\). Its \(h=0\) portion is already in \(B_0\).

In the seven-variable simplex for \(E_0\), let \(h=k-b\). The length is \(2k+h\), and the other six variables sum to \(h\), giving \(\binom{h+5}{5}\) choices. In \(E_1\), length is \(2k+t\); at \(t=h\) there are \((h+1)\binom{h+2}{2}\) choices. The intersection has \(a=t\) and \(\binom{h+2}{2}\) choices. Subtracting it gives the displayed E factor. Multiply over disjoint components and include \(9k\) mandatory readings. All coefficients of the four factors are positive, proving the length range and endpoint formulas.

For \(k=1\) the distribution is:

| Length | 17 | 18 | 19 | 20 | 21 |
|---:|---:|---:|---:|---:|---:|
| Designs | 14 | 172 | 454 | 368 | 72 |

The shortest-length count recovers [2,4]. At \(k=3\), lengths are 51 through 63; the shortest and longest counts are 216 and 5,504. The complete thirteen counts are supplied in data/minimal127.json.

**Corollary 3.1.** The total number of irredundant designs is
\[
 R(k)=(k+1)^2\binom{k+2}{2}
 \left[b_0(k)+\binom{k+4}{4}-\binom{k+2}{2}\right]
 \left[\binom{k+6}{6}+3\binom{k+3}{4}\right].
\]
It is a polynomial of degree fourteen with leading coefficient \(1/34560\). In particular \(R(1)=1,080\), \(R(2)=74,304\), and \(R(3)=1,630,560\).

*Proof.* Set \(z=1\), sum the binomial coefficients, and use \(h\binom{h+2}{2}=3\binom{h+2}{3}\). The degree and leading coefficient follow directly from the formula; they are not inferred from finite interpolation. We also store the exact integer Newton coefficients and values through \(k=40\). At \(k=0\) the same formulas count the sole zero vector.

## 5. Overlap and concentration in one optimal family

Write
\[
 \begin{gathered}
 G=(k+1)^2\binom{k+2}{2},\quad b_1=\binom{k+4}{4},\quad i_B=\binom{k+2}{2},\\
 e_0=\binom{k+6}{6},\quad
 e_1=\frac{(k+1)(k+2)(k+3)(3k+4)}{24},\quad i_E=\binom{k+3}{3}.
 \end{gathered}
\]
Here \(b_0,b_1,e_0,e_1\) count the four local faces; \(i_B,i_E\) count their intersections. Set \(s_B=b_0+b_1-2i_B\), \(s_E=e_0+e_1-2i_E\).

**Theorem 4.** The numbers of designs optimal under exactly one, two or four of the displayed price vectors are
\[
 Gs_Bs_E,\qquad G(i_Bs_E+s_Bi_E),\qquad Gi_Bi_E,
\]
respectively. None is optimal under exactly three. At \(k=3\) these counts are 1,203,360, 395,200 and 32,000.

*Proof.* A design belongs to one or two B faces and independently to one or two E faces. Its number of price vectors is the product of those two membership counts. Counting the disjoint cases proves the formulas, whose sum is \(R(k)\).

For completeness, every positive-price optimum family is contained in one of the four product faces. Average its finitely many optimal integral vectors. By integrality this is a continuously optimal, coordinatewise minimal point. It belongs to a product face by Section 2. That face is defined by tight inequalities and zero coordinates, so every averaged vector satisfies its equalities as well. Consequently the largest optimum family under a single positive price vector has size
\[
 M(k)=G\max(b_0,b_1)\,e_0.
\]
This agrees with [1]. Indeed
\[
 e_0-e_1=\frac{k(k-1)(k+1)(k+2)(k+3)(k+16)}{720}\ge0,
\]
and \(b_1-b_0=k(k+1)(k^2-11k-14)/24\), so the maximizing B choice changes between \(k=12\) and 13.

**Corollary 4.1.** For every integer \(k\ge13\),
\[
 \frac{R(k)}{M(k)}=
 \left(1+\frac{4k(5k+7)}{(k+2)(k+3)(k+4)}\right)
 \left(1+\frac{90k}{(k+4)(k+5)(k+6)}\right).
\]
Thus \(M(k)/R(k)=1-20/k+O(k^{-2})\). A single fixed binary price vector, the \(B_1,E_0\) row of the table, contains an asymptotic fraction one of all irredundant designs, although four price vectors remain necessary for exact coverage at every finite positive \(k\).

*Proof.* Divide the total formula by \(Gb_1e_0\), cancel factorial products, and expand in \(1/k\). The exact four-witness lower bound remains valid at every \(k\).

## 6. Rank 77 and 189-arm pools

**Theorem 5.** \(K(77)=2,785=K(76)+36\). Use the signed error, interior backward-span order and normalization of [1, Section 7]. Direct sums and moments agree on 19,453 spans at the seven odd arm counts 2,777 through 2,789. At 2,783 arms, span 2,703 has rank 78 and span 2 has rank 77. At 2,785 arms, span 2,705 has rank 77 and span 2 has rank 78.

Here is the infinite certificate, specialized from [1]. For \(m\ge1392\), put \(q=76\), \(s=d+3\) for span \(d\), \(p=2m-s\), and \(w=4m-s\). With signed error \(E_p\), set
\[
 L_p=(2m+p)^4(2m)_{\underline{p+3}},\qquad P_p=4mL_pE_p.
\]
The 76 adjacent comparisons have reduced numerator and denominator coefficients nonnegative in \(m-1392\), with positive constants. Write \(E_{2m-s}=U_s/(4mw^4)-N/B\) as in [1]. The bivariate certificate concerns
\[
 (2m-s)_{\underline{76}}
 [P_{76}w^4B\pm L_{76}(U_sB-4mw^4N)].
\]
For \(a=2j-s\), \(b=s-j\) and \(\nu=164\), multiply coefficient \(j\) by
\[
 2^{2\nu}(b+\nu)!a!(j-1)_{\underline{\nu+3}}/(2^a j!).
\]
The bivariate degree bound is \(3\nu+6=498\). Each of four triangular Newton tables has 124,750 entries, for 499,000 in total; all are nonnegative. In base and sign order (0,600) plus, (0,600) minus, (1200,−164) plus, (1200,−164) minus, positive counts are 88,828, 88,407, 119,834, 119,757; zero counts are 35,922, 36,343, 4,916, 4,993. The two bases cover support for \(s\ge2398\).

At \(b=600\), the first positive horizontal orders are 76 and 77, checked through 78. For plus choose \(a=76\) for even \(s\), 77 for odd \(s\); for minus choose 78 for even \(s\), 77 for odd \(s\). Then \(j=(s+a)/2\le m\) in the respective ranges \(p\ge76\) and \(p>76\), supplying a positive term. For \(4\le s\le2397\), all 4,788 signed rows have nonnegative coefficients and positive base values; 1,312 rows require translation to \(\max(1392,\lceil(s+76)/2\rceil)\). The equality case of plus gives \(E_{76}>0\), and both signs give \(E_{76}>|E_p|\) for \(p>76\). Together with the adjacent comparisons and last failure, this proves leastness. Exact certificates and statistics are in data/ray77.json and the supplied source.

**Theorem 6.** For every starting leaf \(b\) and every one of the \(2^{35343}\) fixed optional-arc pools \(S\) on 189 arms, the shortest length is 95. Put \(C=188!/2^{94}\). The number of shortest chains is
\[
 N_b(S)=3C+\sum_{(u,v)\in S}w((u-b)\bmod189,(v-b)\bmod189).
\]
The base graph has a directed rim and both centre arcs at every leaf. The \(189\cdot187=35,343\) optional arcs are the remaining directed distinct-leaf arcs. States are inclusion-minimal strongly connected spanning subgraphs. Each step deletes at most two arcs and permits simultaneous additions. The initial state is the rim with both centre arcs at \(b\); the target is the bidirectional star. Here \(w\) is an arc weight, not an observation price.

*Proof and certificate.* Deleting 189 rim arcs needs at least 95 steps, and the empty pool attains this bound [5]. Only one deletion slot remains. A shortest chain therefore uses at most one optional arc, introduced and removed once. The empty contribution is \(3C\); classify all other chains by that arc and rotate both endpoints. The inherited exact timing formulas [1,5] are specialized in TIMING189.md. The interior term uses \(f(185,d)\), and \(w(0,2)=C/17578\).

The computation has 745 timing profiles, 4,465 time pairs and 3,326,425 timing integers. Direct expansion and a separate decoder cover 157,806,495 labelled bins: 153,434,131 positive and 4,372,364 zero. All 21 partition hashes and the complete digest agree; the last partition covers tails 180 through 188. The expanded stream is hashed incrementally and is not distributed as a large file. Execution measurements are recorded in CHECKS.txt.

## 7. Verification scope

The separate verifier reconstructs the 22 minimal rows from the 861 labelled class pairs. It enumerates every local vector in \(\{0,\ldots,k\}^n\) for \(k=0,\ldots,4\), checks feasibility and the tight-row criterion, and compares length counts with the formulas. There are 25 component-distance cases and 2,699,703 candidate vectors. It also enumerates all 1,080 global designs at \(k=1\) and all 74,304 at \(k=2\), checking lengths and price-vector memberships. Six average-point certificates verify pairwise incompatibility of the four witnesses. Exact total-polynomial evaluations are checked at 80 distances, and the concentration identity at 68 distances. These finite computations supplement the all-budget proofs; they do not establish them by extrapolation.

The original 70-history enumeration remains inherited; the pairwise constraints are rebuilt from the supplied class answers. This work does not address adaptive costs, zero or negative prices, changing prices, or arbitrary other experiments. All checks are author-side; independent verification remains pending. The numerical launcher enforces 27,500,000,000 bytes as the Windows job limit or Linux address-space limit, preserving a stricter existing Linux limit. No user's PC drive was accessed and no Zenodo upload was performed. Only an English PDF is supplied; the Japanese proof is PROOF_ja.md.

## References

1. Okino, K. (2026). Generative Structural Theory v2.126 — All Positive-Cost Optimal Fixed Interval Designs, a Sharp Three-Price Realization Theorem, and Shortest-Chain Counts for Every 187-Arm Pool. Zenodo. DOI 10.5281/zenodo.24891431
2. Okino, K. (2026). Generative Structural Theory v2.125 — Shortest Fixed Interval Designs in All 302,818,560 Separating Repertoires, Decomposition into Minimum Repertoires, and Shortest-Chain Counts for Every 185-Arm Pool. Zenodo. DOI 10.5281/zenodo.24891397
3. Okino, K. (2026). Generative Structural Theory v2.123 — All 302,818,560 Separating Interval Repertoires, Optimal First Queries in 289,259,520 Repertoires at Every Error Budget, and Shortest-Chain Counts for Every 181-Arm Pool. Zenodo. DOI 10.5281/zenodo.24863839
4. Okino, K. (2026). Generative Structural Theory v2.119 — All Optimal Fixed Interval Designs, Minimum Query Repertoires for Error-Tolerant Adaptation, and Shortest-Chain Counts for Every 173-Arm Pool. Zenodo. DOI 10.5281/zenodo.24860215
5. Okino, K. (2026). Generative Structural Theory v2.37. Counting Shortest Chains on Odd Unit-Arm Stars, with Exact Weights for Seven and Nine Arms. Zenodo. DOI 10.5281/zenodo.24575476

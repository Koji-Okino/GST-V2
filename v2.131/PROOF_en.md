# Generative Structural Theory v2.131

## Optimal Success Probabilities at Every Coverage Target, Minimum Nested Lotteries, and Shortest-Chain Counts for Every 197-Arm Pool

Koji Okino · SD Lab LLC  
ORCID: 0009-0003-9273-9813  
December 8, 2026 · DOI 10.5281/zenodo.24938380  
Preprint. Confirmation draft; author-side checks. Independent verification pending. CC BY 4.0.

### Abstract

For a fixed interval-identification experiment, we determine the largest probability of covering a prescribed fraction of the maximum number of designs obtainable with the same number of price settings. The target is specified before a lottery is drawn, and the unknown separation distance is independent of the outcome. With one setting the optimum is one up to target 35/54 and one half above it. With two settings it is one up to 7/8, one half up to 35/36, and one third above 35/36. With three settings it is one up to 2464793/2512451 and one half above it. Four settings always suffice with probability one. Finite distance witnesses give sharp upper bounds, while explicit count formulas give lower bounds for every positive integer distance. Nested lotteries attain every stage's optimum simultaneously; their minimum numbers of addition orders on the five target intervals are 1, 2, 2, 4 and 4. In each of the last two intervals the law on full maximal-family orders is unique. A separate continuation gives K(81) = 2,931 and exact shortest-chain counts for every fixed optional-arc pool on 197 arms.

## 1. A target fixed before the lottery

The experiment of [1–5] has 70 continued-fraction histories in 42 observational classes and 41 labelled interval-query types, numbered 81 through 121. A trusted indexed increment tail (354,1,0) determines denominator 1,003,944. A reading returns both endpoints of an admissible interval as one symbol. Fixed designs are vectors of nonnegative integer query multiplicities; repetitions are allowed and reading order is ignored. At most e substitutions and u marked erasures require pairwise separation distance \(k=2e+u+1\). Every positive integer k occurs, by taking e=0 and u=k−1.

For a positive real price vector w let \(F_k(w)\) be its entire minimum-cost feasible-design family, including ties. The distance-aware maximum using r settings is
\[
 U_r(k)=\max_{w^1,\ldots,w^r>0}\left|\bigcup_{j=1}^rF_k(w^j)\right|.
\]
For a target \(0<\rho\le1\), define
\[
 P_r(\rho)=\sup_\mu\inf_{k\in\mathbb Z_{\ge1}}
 \Pr_\mu\!\left\{\frac{|\bigcup_{w\in\mathcal W}F_k(w)|}{U_r(k)}\ge\rho\right\}.
\]
Here \(\mathcal W\) consists of exactly r distinct price settings. The law may depend on r and \(\rho\), but not on k. The distance is fixed independently of the realized draw. The denominator uses the same r and may choose prices after knowing k. The present objective is the probability of reaching a target, whereas [1] optimized the expected fraction covered. The success event includes equality. No guarantee is claimed against a distance chosen after seeing the realized settings.

## 2. The four maximal families and their counts

We recall the reduction of [1–5]. The 861 pairs of classes give 318 distinct separation rows and 22 inclusion-minimal rows. Nine singleton rows force types 86, 89, 90, 91, 92, 94, 97, 108 and 110 to have multiplicity \(k\) at a positive-cost optimum. Types 82, 83, 88, 95, 96 and 109 have zero multiplicity. The other components are:

| Component | Rows whose sums must be at least \(k\) |
|:--|:--|
| A | {85,93} |
| B | {99,100}, {101,102}, {103,104}, {84,98,100,102,104} |
| C | {105,106}, {106,107} |
| D | {111,113}, {112,113,114} |
| E | {87,117}, {115,116,117,118}, {118,120}, {81,119,120,121} |

The covering matrix is totally unimodular: every column with two nonzero entries joins opposite parts of a bipartite row graph; signing one part yields a directed incidence column. The other columns are signed unit columns or zero. Thus its vertices are integral. At an irredundant point every positive coordinate lies in a tight row, so all coordinates are at most \(k\). Bounded positive-price optimum faces scale from distance one by the factor \(k\).

In B write \((a,b,c,h)=(x_{100},x_{102},x_{104},x_{84}+x_{98})\). The three pair rows are tight and the maximal alternatives are
\[
 B_0:\ h=0,\ a+b+c\ge k;\qquad B_1:\ a+b+c+h=k.
\]
The split of \(h\) between its two coordinates is counted. In E use coordinates
\[
 (a,b,c,d,t,v,p_1,p_2,p_3)
 =(x_{87},x_{117},x_{115},x_{116},x_{118},x_{120},x_{81},x_{119},x_{121}).
\]
The four rows have sums \(a+b,c+d+b+t,t+v,\sum p_i+v\). In \(E_0\), rows one, two and four are tight. In \(E_1\), rows one, three and four are tight and \(c=d=0\). Feasibility is imposed throughout. All rows in A, C and D are tight. Let W be their product with the fixed coordinates. Put
\[
\begin{aligned}
 G=|W|&=(k+1)^2\binom{k+2}{2},\\
 b_0=|B_0|&=(k+1)^3-\binom{k+2}{3},&
 b_1=|B_1|&=\binom{k+4}{4},&I=|B_0\cap B_1|&=\binom{k+2}{2},\\
 e_0=|E_0|&=\binom{k+6}{6},&
 e_1=|E_1|&=\frac{(k+1)(k+2)(k+3)(3k+4)}{24},&J=|E_0\cap E_1|&=\binom{k+3}{3}.
\end{aligned}
\]
Write \(B=b_0+b_1-I\), \(E=e_0+e_1-J\), and \(F_{ij}=W\times B_i\times E_j\). The letters B and E without subscripts denote counts here.

**Lemma 1 (inherited reduction).** Every positive-price optimum family is contained in one of the four \(F_{ij}\), with a containing index independent of distance. Every \(F_{ij}\) is exposed by prices one and two as follows; unlisted prices are one.

| Index | Types priced at two |
|:--|:--|
| 00 | 106, 113, 117 |
| 01 | 106, 113, 120 |
| 10 | 100, 102, 104, 106, 113, 117 |
| 11 | 100, 102, 104, 106, 113, 120 |

For completeness, average the vertices of an optimum face. Every positive coordinate of that average must lie in a tight row. The alternatives above contain the average, and their defining zero coordinates and tight-row equalities must then hold at every averaged vertex. The containing index is unchanged by scaling. The displayed prices sum the corresponding row functionals with positive penalties on zero coordinates, exposing the entire product. The full reduction and counts are proved in [1–5].

For an index set T write \(C_T(k)=|\bigcup_{ij\in T}F_{ij}|\). Inclusion-exclusion gives every such count from the six local counts above. In particular [3],
\[
\begin{aligned}
 U_1/G&=\max(b_0,b_1)e_0,\\
 U_2/G&=\begin{cases}b_0e_0+b_1e_1-IJ&k=1,\\ b_0E&k=2,3,\\ Be_0&k\ge4,\end{cases}\\
 U_3/G&=BE-(\min(b_0,b_1)-I)(e_1-J),\qquad U_4=GBE.
\end{aligned}
\]
Here \(b_0>b_1\) through distance twelve and \(b_1>b_0\) thereafter; \(e_0\ge e_1\).

## 3. Sharp success probabilities at every target

Put \(g_1=35/54\), \(g_2=7/8\), \(h=35/36\) and \(g_3=2464793/2512451\). They satisfy \(0<g_1<g_2<h<g_3<1\).

**Theorem 1.** The optimal success probabilities are:

| Settings | Target range | \(P_r(\rho)\) |
|--:|:--|:--|
| 1 | \(0<\rho\le g_1\); \(g_1<\rho\le1\) | \(1;\ 1/2\) |
| 2 | \(0<\rho\le g_2\); \(g_2<\rho\le h\); \(h<\rho\le1\) | \(1;\ 1/2;\ 1/3\) |
| 3 | \(0<\rho\le g_3\); \(g_3<\rho\le1\) | \(1;\ 1/2\) |
| 4 | \(0<\rho\le1\) | 1 |

### 3.1 Upper bounds from finite distances

For each row of the following table, every r-element maximal-family collection has coverage ratio strictly above t at at most one distance in D.

| r | t | D | Upper bound when \(\rho>t\) |
|--:|:--|:--|:--|
| 1 | \(35/54\) | 3, 24 | \(1/2\) |
| 2 | \(7/8\) | 1, 6 | \(1/2\) |
| 2 | \(35/36\) | 1, 2, 6 | \(1/3\) |
| 3 | \(2464793/2512451\) | 2, 26 | \(1/2\) |

Indeed, the relevant ratios are as follows; each row is obtained by integer substitution in Section 2.

| One setting | k=3 | k=24 |
|:--|:--|:--|
| 00 | 1 | 521/819 |
| 01 | 65/84 | 9899/166257 |
| 10 | 35/54 | 1 |
| 11 | 325/648 | 19/203 |

| Two settings | k=1 | k=2 | k=6 |
|:--|:--|:--|:--|
| 00,01 | 35/36 | 1 | 1271/1474 |
| 00,10 | 7/8 | 896/989 | 1 |
| 00,11 | 1 | 959/989 | 612/737 |
| 01,10 | 1 | 935/989 | 1103/1474 |
| 01,11 | 7/8 | 800/989 | 1/2 |
| 10,11 | 25/36 | 15/23 | 465/737 |

| Three settings | k=2 | k=26 |
|:--|:--|:--|
| 00,01,10 | 1 | 2464793/2512451 |
| 00,01,11 | 1214/1241 | 1098428/2512451 |
| 00,10,11 | 1121/1241 | 1 |
| 01,10,11 | 1070/1241 | 1702096/2512451 |

For a target strictly above t, summing the success indicators over D gives at most one for each draw. Taking expectations gives \(\sum_{k\in D}\Pr(\mathrm{success\ at\ }k)\le1\). Thus one witness distance has success probability at most \(1/|D|\). The witnesses are finite and do not depend on the draw.

For arbitrary positive-price lotteries, apply Lemma 1 to each setting. Its containing maximal index is independent of k; choose the first available index in a fixed order when several contain it. If indices repeat, add unused maximal indices until there are r distinct ones. This can only increase coverage at every distance. The enlarged lottery is still independent of k, so the same upper bound applies to the original lottery. This argument uses the inherited reduction, and does not assert that an optimal original setting must expose a full maximal family at a partial target.

### 3.2 Lower bounds for every distance

The deterministic collections \(\{10\}\), \(\{00,10\}\) and \(\{00,01,10\}\) have uniform ratios \(g_1,g_2,g_3\), respectively. For the singleton, at k≤12 the ratio is \(b_1/b_0\), whose minimum on these twelve integers is 35/54 at three; at k≥13 it is one. For the pair, the ratios at one, two and three are at least 7/8, with equality at one, and the ratio is one thereafter.

For the triple put
\[
 A=BE-(b_1-I)(e_1-J),\qquad D=BE-(b_0-I)(e_1-J).
\]
The triple \(\{00,01,10\}\) has count GA. It is optimal through k=12; for k≥13 its ratio is A/D. Let \(Q(k)=2512451A-2464793D\). This polynomial has degree at most ten. Direct integer substitution gives Q(k)>0 for 13≤k≤25. Its Newton coefficients at base 26, in increasing order, are
\[
\begin{split}
(&0,\ 8778829923003,\ 17109262305627,\ 11827751019510,\\
 &5100600345762,\ 1547705616069,\ 339777869679,\\
 &53168802456,\ 5619409446,\ 356291208,\ 10008180).
\end{split}
\]
Hence \(Q(k)=\sum_{j=0}^{10}q_j\binom{k-26}{j}\ge0\) at every integer k≥26, with equality only at 26. Eleven forward differences determine the polynomial identity because of the degree bound. This regenerates the deterministic triple guarantee from [2]; no finite scan is used as a substitute for its infinite tail.

For one setting above \(g_1\), mix 00 and 10 equally. At every distance at least one is optimal. For three settings above \(g_3\), mix \(\{00,01,10\}\) and \(\{00,10,11\}\) equally. The first is optimal through twelve and the second from thirteen onward.

For two settings and \(\rho\le h\), mix \(\{00,01\}\) and \(\{00,10\}\) equally. The former has ratio 35/36 at one and ratio one at two and three; the latter has ratio one from four onward. For any target up to one, mix \(\{00,01\}\), \(\{00,10\}\) and \(\{01,10\}\) with probability one third each. They attain the maximum at k=2,3, at k≥4, and at k=1, respectively. At k=1 the other diagonal \(\{00,11\}\) also attains \(U_2(1)\); this tie is used in the nested construction below. All four maximal families together cover every irredundant design. These lower bounds and the finite upper bounds prove Theorem 1.

## 4. Minimum nested lotteries

Draw one permutation of the four fixed binary representatives in Lemma 1. At stage r use its first r settings, without replacement. The law may change with the target, but is independent of k.

**Theorem 2.** Every target admits a nested lottery simultaneously attaining all four values in Theorem 1. The least number of positive-probability orders is 1, 2, 2, 4 and 4 on the five intervals below. In each of intervals IV and V the law on full maximal-family orders is unique.

| Interval | Target | Addition order | Probability |
|:--|:--|:--|:--|
| I | \((0,g_1]\) | 10,00,01,11 | 1 |
| II | \((g_1,g_2]\) | 00,10,01,11 | 1/2 |
| II | | 10,00,01,11 | 1/2 |
| III | \((g_2,h]\) | 00,01,10,11 | 1/2 |
| III | | 10,00,01,11 | 1/2 |
| IV | \((h,g_3]\) | 00,01,10,11 | 1/3 |
| IV | | 10,01,00,11 | 1/3 |
| IV | | 00,10,01,11 | 1/6 |
| IV | | 10,00,01,11 | 1/6 |
| V | \((g_3,1]\) | 00,01,10,11 | 1/3 |
| V | | 00,11,10,01 | 1/6 |
| V | | 10,01,00,11 | 1/6 |
| V | | 10,00,11,01 | 1/3 |

*Attainment.* In I the single order uses the three deterministic winning collections. In II the singleton has equal masses on 00 and 10, the pair is always \(\{00,10\}\), and the triple is always \(\{00,01,10\}\). In III the pair is equally split between \(\{00,01\}\) and \(\{00,10\}\), with the same singleton and triple properties. In IV each of the pairs \(\{00,01\}\), \(\{00,10\}\), \(\{01,10\}\) has mass one third; the singleton still has equal masses and the triple is always \(\{00,01,10\}\). Section 3.2 proves all these claims uniformly in k.

In V the singleton masses are one half each. The pair masses are one third on \(\{00,01\}\), one third on \(\{00,10\}\), and one sixth each on \(\{00,11\}\) and \(\{01,10\}\). The last two pairs both maximize coverage at k=1; the first maximizes at two and three and the second from four onward. The triples \(\{00,01,10\}\) and \(\{00,10,11\}\) have mass one half each and together supply a maximizing triple at every distance. Thus the law works even at target one.

Success probability is nonincreasing as the target increases. Each \(P_r\) is constant within each of the five intervals. Therefore a lower bound verified at an interval's included right endpoint also holds throughout that interval. The calculations test these right endpoints; the uniform proof above supplies all positive integer distances. The left endpoints are excluded precisely where the optimum changes.

*Minimality and uniqueness.* A one-order law has worst success probability either zero or one at each stage. Intervals II and III require the singleton optimum one half, so at least two orders are necessary. Interval I clearly needs one.

For IV and V, the singleton witnesses k=3,24 and \(\rho>h\) force masses one half on 00 and 10 and zero on 01 and 11. At the pair witnesses k=1,2,6, the success sets for \(\rho>h\) are exactly, respectively,
\[
 \{\{00,11\},\{01,10\}\},\quad
 \{\{00,01\}\},\quad \{\{00,10\}\}.
\]
All successes in these sets have ratio one. They partition the allowed pair support and must each have total mass one third.

In IV, success probability one at the triple stage excludes every triple except \(\{00,01,10\}\): each other triple fails at distance two or 26 for every target above h, as the table shows. Thus the diagonal pair \(\{00,11\}\) is impossible. Exactly four orders remain. The \(\{00,01\}\) pair must start with 00 and has mass one third; the \(\{01,10\}\) pair must start with 10 and has mass one third. The remaining pair \(\{00,10\}\) must split its starting index into masses one sixth each, to give the singleton halves. The four masses are positive and unique.

In V, the triple witnesses k=2,26 instead force masses one half on \(\{00,01,10\}\) and \(\{00,10,11\}\). Exactly seven permutations satisfy the singleton, pair and triple support restrictions. For such a permutation o define
\[
 \begin{split}
 \Delta(o)={}&\mathbf1_{o_1=00}
 +\mathbf1_{\{o_1,o_2,o_3\}=\{00,01,10\}}\\
 &-2\mathbf1_{\{o_1,o_2\}=\{00,01\}}
 -\mathbf1_{\{o_1,o_2\}\in\{\{00,11\},\{01,10\}\}}.
 \end{split}
\]

| Allowed order | \(\Delta\) |
|:--|--:|
| 00,01,10,11 | 0 |
| 00,10,01,11 | 2 |
| 00,10,11,01 | 1 |
| 00,11,10,01 | 0 |
| 10,00,01,11 | 1 |
| 10,00,11,01 | 0 |
| 10,01,00,11 | 0 |

Every value is nonnegative and the forced marginals give
\(\mathbb E\Delta=1/2+1/2-2/3-1/3=0\). The three positive-\(\Delta\) orders must have zero probability. The remaining equations uniquely give the four positive masses in V. This proves both minimality and uniqueness there.

This uniqueness is a statement about distributions on permutations of the four full maximal families. It is not uniqueness of numerical price vectors, nor a classification of optimal lotteries using proper subfamilies at a partial target. We do not claim uniqueness in intervals I–III.

## 5. Rank 81 and fixed pools on 197 arms

**Theorem 3.** \(K(81)=2{,}931=K(80)+36\). We use the interior backward-span error convention of [1, Section 6]. Among the \(2m-3\) spans, the last r in reverse order must have strict ranks one through r by decreasing absolute error. K(r) is the least odd arm count from which this holds at all larger odd counts. Direct sums and moment formulas agree on all 20,475 spans at odd counts 2,923 through 2,935. At 2,929 arms, span 2,845 has rank 82 and span two rank 81. At 2,931 arms, span 2,847 has rank 81 and span two rank 82.

*Certificate.* Specialize the construction of [1] to \(m\ge1465,q=80,s=d+3,p=2m-s,w=4m-s\), where d is the span. Write the signed error as \(E_p=U_s/(4mw^4)-N/B'\), with \(B'=s(s-1)(s-2)\binom{2m}{s}\); the explicit numerators are implemented by error and rows in ray81.mjs. Write \(\operatorname{fall}(x,n)=x(x-1)\cdots(x-n+1)\). Put
\[
 L_p=(2m+p)^4\operatorname{fall}(2m,p+3),\qquad P_p=4mL_pE_p.
\]
For each \(0\le p<80\), the reduced numerator and denominator of \(E_p-E_{p+1}\) have nonnegative coefficients in \(m-1465\), with positive constants. For the remaining comparisons, take coefficient j in the \(\binom mj\) basis of
\[
 \operatorname{fall}(2m-s,80)[P_{80}w^4B'\pm L_{80}(U_sB'-4mw^4N)].
\]
Set \(a=2j-s,b=s-j,\nu=172\). For the large-domain tables multiply by
\[
 2^{2\nu}(b+\nu)!a!\operatorname{fall}(j-1,\nu+3)/(2^a j!).
\]
The polynomial degree bound is \(3\nu+6=522\). The bases (0,600) and (1200,−172) cover the support for s≥2398: support has b≥−172, and if b<600 and a<1200 then s=a+2b≤2397. Each triangular Newton table has 137,026 entries; all four together have 548,104 nonnegative entries. In base order, plus before minus, the positive counts are 97,458, 97,017, 131,700 and 131,619; the zero counts are 39,568, 40,009, 5,326 and 5,407. These exact sign counts are recorded in data/ray81.json.

At b=600 the first positive horizontal orders are 80 and 81 for plus and minus, respectively, and positivity is checked through order 82. For plus use a=80 at even s and a=81 at odd s. For minus use a=82 at even s and a=81 at odd s. Then j=(s+a)/2≤m for p≥80 and p>80, respectively. Thus a positive coefficient contributes. For 4≤s≤2397, all 4,788 signed rows have nonnegative coefficients after any required translation to \(\max(1465,\lceil(s+80)/2\rceil)\), and positive base values. Exactly 1,381 of these rows require translation. The plus sign at equality proves \(E_{80}>0\); both signs give \(E_{80}>|E_p|\) for p>80. Together with the adjacent comparisons and the failure at 2,929, this establishes the least persistent threshold.

**Theorem 4.** For each starting leaf b and each of the \(2^{38415}\) fixed optional-arc pools on 197 arms, the shortest length is 99. Put \(C=196!/2^{98}\). The number of shortest chains is
\[
 N_b(S)=3C+\sum_{(u,v)\in S}w((u-b)\bmod197,(v-b)\bmod197).
\]
The graph has a directed rim and both centre arcs at every leaf. The 38,415 optional arcs are the remaining directed arcs between distinct leaves. A state is an inclusion-minimal strongly connected spanning subgraph. A step deletes at most two arcs, with simultaneous additions allowed. The initial state is the rim with both centre arcs at b, and the final state is the bidirectional star.

*Proof and calculation.* Deleting 197 rim arcs requires at least 99 steps. This length is attained without optional arcs by [6]. There is only one unused deletion slot, so a shortest chain uses at most one optional arc, present for one consecutive time interval. The empty-pool contribution is 3C. Sorting the remaining chains by that single arc gives the sum, and cyclic relabelling gives both endpoint residues. TIMING197.md supplies the exact timing formulas. In particular, \(w(0,2)=2\cdot194!/2^{98}=C/19110\).

There are 777 timing profiles, each with \(\binom{99}{2}=4851\) time pairs, giving 3,769,227 profile integers. Direct expansion and a separate decoder agree on 186,351,165 labelled bins: 181,393,883 positive and 4,957,282 zero. Their 22 partition hashes and complete stream hash agree; the last partition contains tails 189 through 196. The five optional-arc family sizes are 390 incident, 18,915 forward, 18,721 interior backward, 388 with one boundary contact, and one with both contacts. All weights are given explicitly in data/arcs.tsv, with starting leaf zero. Repeated entries in an input pool count once.

## 6. Reproduction and scope

success131.py constructs the exact upper witnesses, all fifteen nonempty maximal-family union counts at 1,000 distances, all twenty stage/target success probabilities per distance, the deterministic degree-ten certificate and the nested support proofs. The minimum order counts in its output are derived from the impossibility witness and exact support equations. It is not a list of untested annotations.

check_success131.py does not import that program. It reconstructs separation rows from the inherited class answers, enumerates 2,699,698 local candidate vectors at distances one through four and reads the binary prices from the current English proof table. It counts unions through exclusive/intersection membership cells, checks all 15,000 counts and 20,000 success probabilities, reconstructs the twenty upper-witness rows and eleven Newton coefficients, and enumerates the 24 permutations. For intervals IV and V it checks a nonzero determinant and all marginal equations independently of the producer's elimination routine. Fourteen selected single-field corruptions are detected. These are separate author-side checks, not independent verification, and the corruption trials do not cover every possible defect.

The all-distance conclusions use Lemma 1, the explicit U_r cases and the written polynomial arguments. Numerical success on 1,000 distances alone does not prove an infinite claim. The inherited four-family reduction, rank polynomial construction and graph-chain timing derivation remain mathematical dependencies. Both large rank tables and complete logical timing streams have been recomputed for this version. The streams are hashed incrementally; no enumeration of all \(2^{38415}\) optional pools is needed because the weight sum covers every fixed pool.

Run from a clean extraction with assertions enabled:

```text
python -B -X utf8 verify131.py --manifest-only
python -B -X utf8 verify131.py --quick
python -B -X utf8 verify131.py
python -B -X utf8 document131.py
```

Full verification is the default. Quick mode does not regenerate the large rank tables, boundary direct sums or complete streams; it checks the other certificates and compares stored stream reports. Source provenance and exact specialization differences are included. The PC calculation limit is 27,500,000,000 bytes; use the sequential driver. A generated file above 400 MB must remain on the PC and must not be copied or uploaded to Google Drive. The only standalone paper is the English PDF. PROOF_ja.md is the Japanese proof source; no Japanese PDF is supplied. Review of this confirmation draft, device-side placement and publication remain pending.

## References

1. Okino, K. (2026). Generative Structural Theory v2.130 — Budget-Oblivious Randomized Price Settings: Optimal Expected Coverage, Nested Lotteries, and Shortest-Chain Counts for Every 195-Arm Pool. Zenodo. DOI 10.5281/zenodo.24891524
2. Okino, K. (2026). Generative Structural Theory v2.129 — Budget-Oblivious Price Settings: Sharp Uniform Coverage Guarantees, Unique Optimal Families, and Shortest-Chain Counts for Every 193-Arm Pool. Zenodo. DOI 10.5281/zenodo.24891520
3. Okino, K. (2026). Generative Structural Theory v2.128 — Maximum Coverage of Irredundant Interval Designs by One to Four Price Vectors, Uniqueness from Distance Two, and Shortest-Chain Counts for Every 191-Arm Pool. Zenodo. DOI 10.5281/zenodo.24891476
4. Okino, K. (2026). Generative Structural Theory v2.127 — All Irredundant Fixed Interval Designs, Exact Counts by Length, a Sharp Cover by Four Binary Price Vectors, and Shortest-Chain Counts for Every 189-Arm Pool. Zenodo. DOI 10.5281/zenodo.24891458
5. Okino, K. (2026). Generative Structural Theory v2.126 — All Positive-Cost Optimal Fixed Interval Designs, a Sharp Three-Price Realization Theorem, and Shortest-Chain Counts for Every 187-Arm Pool. Zenodo. DOI 10.5281/zenodo.24891431
6. Okino, K. (2026). Generative Structural Theory v2.37. Counting Shortest Chains on Odd Unit-Arm Stars, with Exact Weights for Seven and Nine Arms. Zenodo. DOI 10.5281/zenodo.24575476

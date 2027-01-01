# Generative Structural Theory v2.132

## Target-Oblivious Coverage Lotteries, Sharp Guarantees with Five Nested Orders, and Shortest-Chain Counts for Every 199-Arm Pool

Koji Okino · SD Lab LLC  
ORCID 0009-0003-9273-9813 · December 9, 2026  
DOI 10.5281/zenodo.24938398 · Preprint · CC BY 4.0

### Abstract

A lottery over price settings must be fixed before either the target coverage fraction or the separation distance is known. We compare its success probability with the best worst-case probability available to a lottery that knows the target alone. The sharp factors for one through four settings are \(2/3,6/11,2/3,1\). For example, with two settings a single law guarantees probabilities of at least \(6/11,3/11,2/11\) when the benchmark is \(1,1/2,1/3\), respectively. Drawing one order and taking successive prefixes attains all four factors. The optimal laws on orders of the four full maximal families form a triangle. Precisely its three vertices use the minimum of five orders. A separate continuation establishes \(K(82)=2{,}967\) and counts shortest chains for every fixed optional-arc pool on 199 arms.

## 1. What is known when the lottery is chosen?

In the experiment of [1–6], a trusted indexed increment tail \((354,1,0)\) fixes the denominator at 1,003,944. The 70 compatible continued-fraction histories form 42 observational classes. Each of 41 query types (81–121) reports both endpoints of an admissible interval as one symbol. A fixed design specifies nonnegative integer multiplicities. Repetition is allowed and order is ignored. With \(e\) substitutions and \(u\) marked erasures the required pairwise distance is \(k=2e+u+1\). Every integer \(k\ge1\) occurs.

For positive prices \(w\), let \(F_k(w)\) contain all minimum-cost feasible designs, including ties. For a collection \(T\) of \(r\) distinct settings, define
\[
 C_T(k)=\left|\bigcup_{w\in T}F_k(w)\right|,\qquad U_r(k)=\max_{|T|=r} C_T(k),\qquad R_T(k)=C_T(k)/U_r(k).
\]
Count each design once. Only the maximizing collection in \(U_r(k)\) may depend on distance. With \(S_\mu(k,\rho)=\Pr_{T\sim\mu}\{R_T(k)\ge\rho\}\), the two optimizations are
\[
 P_r(\rho)=\sup_{\lambda}\inf_{k\ge1}S_\lambda(k,\rho),\qquad
 \eta_r=\sup_\mu\inf_{0<\rho\le1,\ k\ge1}\frac{S_\mu(k,\rho)}{P_r(\rho)}.
\]
The benchmark law \(\lambda\) may depend on \(\rho\). Our law \(\mu\) may depend only on \(r\). Neither test parameter may respond to the realized draw. Success includes equality. The factor compares probabilities, so it differs from the expected coverage fraction in [2].

For example, at target 0.95 with two settings, the benchmark is one half. The sharp factor of 6/11 guarantees at least 3/11 success at every distance. At target one the same lottery guarantees 2/11. The law is fixed across both tests.

## 2. Reduction to four maximal families

The 861 pairs of classes give 318 distinct separation rows and 22 inclusion-minimal rows. Nine singleton rows force types 86, 89, 90, 91, 92, 94, 97, 108 and 110 to have multiplicity \(k\) at a positive-cost optimum. Types 82, 83, 88, 95, 96 and 109 have zero multiplicity. The remaining rows split into five components.

| Component | Rows whose sums must be at least \(k\) |
|:--|:--|
| A | {85,93} |
| B | {99,100}, {101,102}, {103,104}, {84,98,100,102,104} |
| C | {105,106}, {106,107} |
| D | {111,113}, {112,113,114} |
| E | {87,117}, {115,116,117,118}, {118,120}, {81,119,120,121} |

The covering matrix is totally unimodular. Every column with two nonzero entries joins opposite parts of a bipartite row graph. Signing one part yields a directed incidence column. The other columns are signed unit columns or zero. Thus the feasible polyhedron has integral vertices. At an irredundant point every positive coordinate lies in a tight row, so all coordinates are at most \(k\). Bounded positive-price optimum faces scale from distance one by the factor \(k\).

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

**Lemma 1 (inherited reduction).** Every positive-price optimum family is contained in one of the four \(F_{ij}\), with a containing index independent of distance. Every \(F_{ij}\) is exposed by prices one and two as shown below. All unlisted prices are one.

| Index | Types priced at two |
|:--|:--|
| 00 | 106, 113, 117 |
| 01 | 106, 113, 120 |
| 10 | 100, 102, 104, 106, 113, 117 |
| 11 | 100, 102, 104, 106, 113, 120 |

For completeness, average the vertices of an optimum face. Every positive coordinate of that average must lie in a tight row. The alternatives above contain the average, and their defining zero coordinates and tight-row equalities must then hold at every averaged vertex. The containing index is unchanged by scaling. The displayed prices sum the corresponding row functionals with positive penalties on zero coordinates, exposing the entire product. The full reduction and counts are proved in [1–6].

## 3. The benchmark and the finite witnesses

For a set of family labels we keep the notation \(C_T\). Inclusion–exclusion uses \(G\) times one B count and one E count per intersection. Use the shared bit's count when that bit is constant and the intersection count otherwise. The distance-aware maxima from [1,4] are
\[
\begin{aligned}
 U_1/G&=\max(b_0,b_1)e_0,\\
 U_2/G&=\begin{cases}b_0e_0+b_1e_1-IJ&k=1,\\ b_0E&k=2,3,\\ Be_0&k\ge4,\end{cases}\\
 U_3/G&=BE-(\min(b_0,b_1)-I)(e_1-J),\qquad U_4/G=BE.
\end{aligned}
\]
Here \(b_0>b_1\) through 12 and \(b_1>b_0\) from 13. In fact the pairs are \((1833,1820)\) and \((2289,2380)\) at 12 and 13. A direct certificate for the maxima is given in Section 4.

### Included right endpoints

Put \(g_1=35/54,\ g_2=7/8,\ h=35/36,\ g_3=2464793/2512451\). Read each row from left to right, starting at zero. Each interval excludes its left endpoint and includes its right endpoint. The benchmark is Theorem 1 of [1].

| Settings | Right endpoints | Benchmark \(P_r\) | Guaranteed probabilities \(\eta_r P_r\) |
|:--|:--|:--|:--|
| 1 | \(g_1,1\) | 1, 1/2 | 2/3, 1/3 |
| 2 | \(g_2,h,1\) | 1, 1/2, 1/3 | 6/11, 3/11, 2/11 |
| 3 | \(g_3,1\) | 1, 1/2 | 2/3, 1/3 |
| 4 | 1 | 1 | 1 |

Within each interval \(S_\mu\) is nonincreasing in the target and \(P_r\) is constant. It suffices to test the eight included right endpoints, still at every distance. The next tables give the exact ratios \(R_T(k)\) used in the proof. Commas separate family labels.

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

## 4. Sharp factors for one to four settings

**Theorem 1.** The following factors hold for all positive prices. The last column gives all optimal laws on sets of distinct full maximal families. We abbreviate a collection such as \(\{00,10\}\) by \(00+10\).

| \(r\) | \(\eta_r\) | Probability assigned to each collection |
|:--|:--|:--|
| 1 | 2/3 | \(1/3\) on 00 and \(2/3\) on 10 |
| 2 | 6/11 | \(3/11\) on 00+01 and \(6/11\) on 00+10. Split \(2/11\) freely between 00+11 and 01+10. |
| 3 | 2/3 | \(2/3\) on 00+01+10 and \(1/3\) on 00+10+11 |
| 4 | 1 | All four families with probability one |

### Upper bounds and equality

Apply Lemma 1 to each price, resolving ties in a fixed order. Keep distinct containing indices and fill unused places with unused indices in that order. This operation depends on neither test parameter and does not decrease coverage or success in any test. Thus an upper bound for the enlarged law applies to every original law. Conversely, the binary prices realize the full families. The inherited reduction enters both bounds. The classification does not cover every lottery on proper subfamilies or numerical prices.

The Section 3 tables give the following success sets. Within each row the tests are listed in matching order, with disjoint success sets. The two diagonal pairs share the last test in row two.

| \(r\) | Tests \((k,\rho)\) | Successful collections in test order |
|:--|:--|:--|
| 1 | \((24,g_1),(3,1)\) | 10 then 00 |
| 2 | \((6,g_2),(2,h),(1,1)\) | 00+10 then 00+01 then either diagonal |
| 3 | \((2,g_3),(26,1)\) | 00+01+10 then 00+10+11 |

A factor \(c\) requires masses at least \(c,c/2\) in rows one and three, and \(c,c/2,c/3\) in row two. Summing gives \(3c/2\le1\) or \(11c/6\le1\), respectively. At equality every required mass is exact and no mass remains elsewhere. Four settings have benchmark one. Equivalently, weight each success indicator divided by its benchmark by the benchmark divided by the row sum of benchmarks. Each action then scores either zero or the sharp factor.

### A polynomial check of the distance-aware maxima

For \(k=1,\ldots,12\), substitution checks all 15 nonempty collections. For \(k\ge13\) take the candidate maximizers \(10,\ 00+10,\ 00+10+11\) and the full set. For each collection \(T\), subtract its count from the corresponding candidate count and divide by \(G\). The result \(H_T\) is a polynomial of degree at most ten, since the local degrees are at most four and six. The 165 integers \(\Delta^j H_T(13)\), \(0\le j\le10\), in the accompanying certificate are nonnegative. Exactly four rows vanish, and all other constant coefficients are positive. The identity \(H_T(k)=\sum_j\Delta^j H_T(13)\binom{k-13}{j}\) proves these maxima on the entire tail.

## 5. Attainment at every distance

### Singletons and triples

The singleton 10 has ratio \(b_1/b_0\) through distance 12. Its minimum on these integers is \(35/54\) at three. From 13 onward it maximizes coverage. Thus its mass \(2/3\) suffices at \(g_1\), and at least one of 00 and 10 maximizes at every distance. This supplies probability at least \(1/3\) at target one.

For the two supported triples, define
\[
 A=BE-(b_1-I)(e_1-J),\qquad D=BE-(b_0-I)(e_1-J).
\]
The counts of 00+01+10 and 00+10+11 are \(GA\) and \(GD\), respectively. Through distance 12 the former attains \(U_3\), so its ratio is one. This is why the following test starts at 13. Thereafter its ratio is \(A/D\). Define
\[
 Q(k)=2512451A-2464793D.
\]
Direct substitution gives \(Q(k)>0\) for \(13\le k\le25\). The degree is at most ten. Its forward differences of orders zero through ten at 26 are
\[
\begin{aligned}
 (&0,\ 8778829923003,\ 17109262305627,\ 11827751019510,\\
 &5100600345762,\ 1547705616069,\ 339777869679,\\
 &53168802456,\ 5619409446,\ 356291208,\ 10008180).
\end{aligned}
\]
Consequently \(Q(k)=\sum_{j=0}^{10}\Delta^jQ(26)\binom{k-26}{j}\ge0\) for every integer \(k\ge26\), with equality only at 26. The first triple guarantees \(g_3\) and carries mass \(2/3\). One of the two triples always maximizes, giving at least \(1/3\) at target one.

### Two settings

The pair 00+10 has ratios \(7/8,896/989,1106/1161\) at distances 1, 2 and 3. It maximizes thereafter. Its mass \(6/11\) therefore suffices at \(g_2\). For the other two endpoints the following collections alone suffice.

| Distance | At target \(h=35/36\) | At target one |
|:--|:--|:--|
| 1 | 00+01 with ratio exactly \(h\) | Both diagonals together |
| 2 or 3 | 00+01 | 00+01 |
| At least 4 | 00+10 | 00+10 |

The masses in the middle column are at least \(3/11\). Those in the last are at least \(2/11\) regardless of the diagonal split. At distance one both \(7/8\) and \(35/36\) count as successes at their respective thresholds. For instance, at target \(7/8\) the two-setting law succeeds with probability one at \(k=1\) and exactly \(6/11\) at \(k=6\). The four-family collection covers all irredundant designs. Monotonicity now proves Theorem 1 at every target.

### Checking the benchmark

The same tables recover [1, Theorem 1]. Above \(g_1\) or \(g_3\), each singleton or triple succeeds at most once at its two witness distances. Above \(g_2\) a pair succeeds at most once at 1 and 6, and above \(h\) at most once at 1, 2 and 6. Averaging bounds the respective minima by \(1/2,1/2,1/2,1/3\). The deterministic collections above give the low-target values. Equal mixtures of the two supported singletons or triples attain one half. For pairs mix 00+01 and 00+10 equally in the middle range, adding one diagonal and using equal thirds above \(h\).

## 6. One lottery for all four stages

**Theorem 2.** Draw one permutation of the four binary representatives and use its first \(r\) entries at stage \(r\). All simultaneously optimal laws on full maximal-family orders are given below. The final three columns show probability numerators over 33 at the vertices \(V_0=(0,0), V_t=(2/33,0), V_u=(0,2/33)\).

| Row | Addition order | Probability | \(V_0\) | \(V_t\) | \(V_u\) |
|:--|:--|:--|--:|--:|--:|
| 1 | 00 → 01 → 10 → 11 | \(3/11\) | 9 | 9 | 9 |
| 2 | 00 → 10 → 01 → 11 | \(t\) | 0 | 2 | 0 |
| 3 | 00 → 10 → 11 → 01 | \(u\) | 0 | 0 | 2 |
| 4 | 00 → 11 → 10 → 01 | \(2/33-t-u\) | 2 | 0 | 0 |
| 5 | 10 → 00 → 01 → 11 | \(3/11-2t-u\) | 9 | 5 | 7 |
| 6 | 10 → 00 → 11 → 01 | \(3/11+t\) | 9 | 11 | 9 |
| 7 | 10 → 01 → 00 → 11 | \(4/33+t+u\) | 4 | 6 | 6 |

The parameters satisfy exactly \(t\ge0,\ u\ge0,\ t+u\le2/33\). Here \(u\) is a probability parameter unrelated to erasures. The minimum support is five and exactly three laws attain it.

### Derivation of the triangle

Theorem 1 permits only starts 00 or 10, four pairs and two triples. Filtering the 24 permutations leaves exactly the seven rows above. Let \(x_i\) be their masses. Normalization and the required probabilities of start 00, pair 00+01, pair 00+10 and triple 00+01+10 give
\[
\begin{aligned}
 \sum_i x_i&=1,& x_1+x_2+x_3+x_4&=1/3,& x_1&=3/11,\\
 x_2+x_3+x_5+x_6&=6/11,& x_1+x_2+x_5+x_7&=2/3.
\end{aligned}
\]
Set \(x_2=t, x_3=u\). The equations determine \(x_1,x_4,x_7,x_5,x_6\) successively, using the combined diagonal mass \(x_4+x_7=2/11\). Thus the rank is five. Rows 2–4 impose the triangle. On it rows 5–7 are bounded below by \(5/33,3/11,4/33\), respectively. Row 1 is constant. Every point therefore defines a law with the required marginals.

### Why five orders are necessary

Rows 1, 5, 6 and 7 are always positive. The other three masses sum to \(2/33\). Exactly one of those three is positive at each vertex, two on an open edge and three in the interior. This gives support sizes five, six and seven. In particular the first vertex can be sampled with 33 equally likely tickets assigned to rows 1, 4, 5, 6 and 7 in blocks of 9, 2, 9, 9 and 4.

At stage two alone either diagonal may take the entire \(2/11\). Nesting restricts 00+11 to \([0,2/33]\) and 01+10 to \([4/33,2/11]\). These restrictions concern orders of the four full families. We make no minimum-support claim for general price sequences with proper subfamilies.

## 7. Persistent rank 82

**Theorem 3.** \(K(82)=2{,}967=K(81)+36\). In this separate problem, index the interior backward spans \(d=1,\ldots,2m-3\) on \(2m+1\) arms. The last \(r\) spans, in reverse order, must have strict ranks 1 through \(r\) by decreasing absolute error. The least odd count from which this persists at every larger odd count is \(K(r)\).

Direct binomial sums and a moment calculation agree on all 20,727 spans at the seven odd counts from 2,959 to 2,971. At 2,965 arms the candidate span 2,880 ranks 83rd and span two ranks 82nd. At 2,967 arms span 2,882 ranks 82nd and span two ranks 83rd.

### Certificate for all larger odd counts

Use the construction of [1, Section 5] and [2, Section 6] with \(q=81,\ m\ge1483,\ s=d+3,\ p=2m-s,\ w=4m-s\). Write \((x)_n\) for the falling factorial. The signed error and cleared numerator are
\[
 E_p=\frac{U_s}{4mw^4}-\frac{N_s}{B_s},\quad B_s=s(s-1)(s-2)\binom{2m}{s},\quad
 L_p=(2m+p)^4(2m)_{p+3},\quad P_p=4mL_pE_p .
\]
RANK82.md specifies the numerators and the binomial-basis recurrence. For \(0\le p<81\), each difference \(E_p-E_{p+1}\) has numerator and denominator with nonnegative coefficients in \(m-1483\) and positive constants after cancellation.

For \(p\ge81\), take coefficient \(j\) in the \(\binom mj\) basis of
\[
 (2m-s)_{81}\left[P_{81}w^4 B_s\ \pm\ L_{81}(U_s B_s-4mw^4N_s)\right].
\]
Put \(a=2j-s,\ b=s-j,\ \nu=174\). On the large domain the positive multiplier is \(2^{2\nu}(b+\nu)!\,a!\,(j-1)_{\nu+3}/(2^a j!)\). The inherited degree bound is \(3\nu+6=528\). Support has \(a\ge0,\ b\ge-174\). If \(a<1200\) and \(b<600\), then \(s=a+2b\le2397\). Thus the two translated quadrants cover \(s\ge2398\).

| Base and sign | Positive | Zero | Negative |
|:--|--:|--:|--:|
| (0, 600) plus | 99,678 | 40,507 | 0 |
| (0, 600) minus | 99,232 | 40,953 | 0 |
| (1200, −174) plus | 134,754 | 5,431 | 0 |
| (1200, −174) minus | 134,672 | 5,513 | 0 |

Each triangular Newton table has 140,185 entries. All 560,740 entries are nonnegative. On the edge \(b=600\), the first positive horizontal orders are 81 and 82 for plus and minus, with positivity through 83. For even and odd \(s\), respectively, take \(a=82,81\) for plus and \(a=82,83\) for minus. Then \(b=(s-a)/2\ge600\) and \(j=(s+a)/2\le m\) for \(p\ge81\) and \(p>81\), respectively. A positive term therefore contributes.

For \(4\le s\le2397\), all 4,788 signed rows are nonnegative after the 1,398 required translations to \(m_0=\max(1483,\lceil(s+81)/2\rceil)\), with positive base values. Here \(m_0=1483\) throughout, since \(\lceil(2397+81)/2\rceil=1239<1483\). Plus at equality gives \(E_{81}>0\). Both signs imply \(E_{81}>|E_p|\) for \(p>81\). The adjacent differences and the failure at 2,965 complete the proof.

## 8. Every fixed pool on 199 arms

**Theorem 4.** For every starting leaf \(b\) and each of the \(2^{39203}\) fixed pools \(S\), the shortest length is 100. With \(C=198!/2^{99}\), the number of shortest chains is
\[
 N_b(S)=3C+\sum_{(u,v)\in S} w\big((u-b)\bmod199,(v-b)\bmod199\big).
\]
Here \(w\) denotes a chain count. Label the leaves from 0 to 198 around a directed rim, and include both directed arcs between each leaf and the centre. Optional arcs are the other ordered pairs of distinct leaves. A state is an inclusion-minimal strongly connected spanning subgraph. A step deletes at most two arcs and may add arcs simultaneously. Start with the rim and both centre arcs at \(b\), and end with the bidirectional star.

### Counting by the unique optional arc

Deleting 199 rim arcs requires at least 100 steps. The empty pool already attains that length with \(3C\) chains [7]. At length 100 just one deletion slot remains after charging the original rim arcs. Each optional arc used must be removed, so there can be at most one, used over a single interval. Minimality of a state depends only on the arcs in it. Thus each such chain contributes to every pool containing its arc, exactly once. Relabelling both endpoints proves the formula.

For start zero, \(w(0,2)=2\cdot196!/2^{99}=C/19503\). In particular adding just this arc gives \((3+1/19503)C\). The table in data/arcs.tsv lists every weight. Each profile gives counts for introduction at step \(i\) and removal at step \(j\), with \(1\le i<j\le100\). Summing its 4,950 entries gives the arc weight. TIMING199.md gives all five formulas.

| Family | Arcs | Profiles | Positive bins | Zero bins |
|:--|--:|--:|--:|--:|
| Start-incident | 394 | 197 | 19,602 | 1,930,698 |
| Forward | 19,306 | 196 | 95,545,394 | 19,306 |
| Interior backward | 19,110 | 195 | 92,702,610 | 1,891,890 |
| One boundary contact | 392 | 196 | 675,906 | 1,264,494 |
| Both contacts | 1 | 1 | 99 | 4,851 |
| Total | 39,203 | 785 | 188,943,611 | 5,111,239 |

### Two reconstructions

The profile formulas and compressed representation agree on 3,885,750 integers. Direct expansion and a separate decoder agree on all 194,054,850 labelled bins, including zeros, by comparison of byte counts and SHA-256 digests. The logical stream is 66,324,047,255 bytes including its header. It was hashed incrementally. The 23 partitions use nine successive tails each except the last, which contains tail 198 alone.

The relabelling check covers both endpoint residues for all 7,801,397 start–arc pairs. Duplicate input arcs count once. This calculation evaluates every fixed pool by a weight sum and requires no enumeration of the power set.

## 9. Reproduction and scope

### Exact checks

The producer uses inclusion–exclusion for all 15 nonempty unions. A separate implementation rebuilds the separation constraints from class answers and reads the binary prices from the English source. At distances one through four it enumerates 2,699,698 local candidate vectors. It then uses disjoint membership cells to check all 15,000 union counts at distances 1 through 1,000 and reconstructs the finite witnesses and both Newton certificates.

The checker examines all 24 permutations and all 21 choices of five columns in the marginal system. Thirteen of these submatrices are nonsingular. Solving by determinants and retaining nonnegative solutions gives exactly the three vertices in Section 6. The three vertex laws and their barycentre pass \(1000\times4\times8=32{,}000\) exact endpoint comparisons. The checker rejects 16 selected single-integer changes. This limited test does not establish detection of every possible error.

### What the computation establishes

The uniform guarantee uses the reduction and benchmark from [1–6], disjoint finite witnesses, the polynomial identities and target monotonicity. The finite scan supplements this proof. The rank construction and timing identities are inherited. Their specialized tables and streams were recomputed for this version. These are author-side checks. Independent verification remains pending.

Run `python -B -X utf8 verify132.py` from a clean extraction. Full mode reproduces the numerical work. The option `--quick` omits the boundary direct sums, full rank tables, direct pool regeneration and expanded streams. Use `--manifest-only` for file integrity. See README.md for software requirements and the document check.

### References

1. Okino, K. (2026). Generative Structural Theory v2.131 — Optimal Success Probabilities at Every Coverage Target, Minimum Nested Lotteries, and Shortest-Chain Counts for Every 197-Arm Pool. Zenodo. DOI 10.5281/zenodo.24938380
2. Okino, K. (2026). Generative Structural Theory v2.130 — Budget-Oblivious Randomized Price Settings: Optimal Expected Coverage, Nested Lotteries, and Shortest-Chain Counts for Every 195-Arm Pool. Zenodo. DOI 10.5281/zenodo.24891524
3. Okino, K. (2026). Generative Structural Theory v2.129 — Budget-Oblivious Price Settings: Sharp Uniform Coverage Guarantees, Unique Optimal Families, and Shortest-Chain Counts for Every 193-Arm Pool. Zenodo. DOI 10.5281/zenodo.24891520
4. Okino, K. (2026). Generative Structural Theory v2.128 — Maximum Coverage of Irredundant Interval Designs by One to Four Price Vectors, Uniqueness from Distance Two, and Shortest-Chain Counts for Every 191-Arm Pool. Zenodo. DOI 10.5281/zenodo.24891476
5. Okino, K. (2026). Generative Structural Theory v2.127 — All Irredundant Fixed Interval Designs, Exact Counts by Length, a Sharp Cover by Four Binary Price Vectors, and Shortest-Chain Counts for Every 189-Arm Pool. Zenodo. DOI 10.5281/zenodo.24891458
6. Okino, K. (2026). Generative Structural Theory v2.126 — All Positive-Cost Optimal Fixed Interval Designs, a Sharp Three-Price Realization Theorem, and Shortest-Chain Counts for Every 187-Arm Pool. Zenodo. DOI 10.5281/zenodo.24891431
7. Okino, K. (2026). Generative Structural Theory v2.37. Counting Shortest Chains on Odd Unit-Arm Stars, with Exact Weights for Seven and Nine Arms. Zenodo. DOI 10.5281/zenodo.24575476

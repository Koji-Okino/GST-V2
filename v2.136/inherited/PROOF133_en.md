# Generative Structural Theory v2.133

## Equal-Ticket Coverage Lotteries, a Unique Set of Five Orders for Every Ticket Count, and Shortest-Chain Counts for Every 201-Arm Pool

Koji Okino · SD Lab LLC  
ORCID 0009-0003-9273-9813 · December 9, 2026  
DOI 10.5281/zenodo.24938456 · Preprint · CC BY 4.0

### Abstract

A lottery has \(N\) equally likely tickets. Each specifies the order in which to add four price settings. We determine the sharp fraction of a target-aware benchmark that one lottery can guarantee at every stage before the coverage target and separation distance are known. All four unrestricted factors are retained exactly when \(33\mid N\). Among permutations of the four maximal families, exactly one set of five orders attains both the best guarantees and the smallest possible support for every \(N\), with allocations allowed to vary. Eight and 33 tickets force this set. Five orders are necessary from 25 tickets onward. Counts of optimal laws, in total and by support size, have least quasiperiod 33 and sharp starting points 14 and 47. We also establish \(K(83)=3{,}003\) and count shortest chains for every fixed optional-arc pool on 201 arms.

## 1. One draw, four successive choices

With 33 tickets one can reproduce the unrestricted guarantees of [1]. With 32 tickets the best factors at stages one and two fall from \(2/3\) and \(6/11\) to \(21/32\) and \(17/32\). We ask whether a single collection of orders works for every ticket count, even if each lottery must use as few distinct orders as possible.

In the experiment of [1–5], a trusted indexed increment tail \((354,1,0)\) fixes the denominator at 1,003,944. The 70 compatible continued-fraction histories fall into 42 observational classes. Each of 41 query types returns both endpoints of an admissible interval as one symbol. A fixed design gives integer multiplicities for the types. With \(e\) substitutions and \(u\) marked erasures it must distinguish each pair of classes in at least \(k=2e+u+1\) readings. Every positive integer distance occurs.

For a positive price vector \(w\), let \(F_k(w)\) be the set of all minimum-cost designs, including ties. A set \(T\) of \(r\) distinct settings covers their union. Write
\[
 C_T(k)=\left|\bigcup_{w\in T} F_k(w)\right|,\qquad
 U_r(k)=\max_{|T|=r}C_T(k),\qquad R_T(k)=C_T(k)/U_r(k).
\]
A draw succeeds when \(R_T(k)\ge\rho\), including equality. For a law \(\lambda\) on sets of size \(r\), put \(S_\lambda(k,\rho)=\Pr_{T\sim\lambda}(R_T(k)\ge\rho)\). The benchmark knows the target alone. For a ticket law \(\mu\) let \(\mu_r\) be the law of the unordered first \(r\) settings. Define
\[
 P_r(\rho)=\sup_\lambda\inf_{k\ge1}S_\lambda(k,\rho),\qquad
 f_r(\mu)=\inf_{0<\rho\le1,\ k\ge1}\frac{S_{\mu_r}(k,\rho)}{P_r(\rho)}.
\]
Only \(\mu\) has the ticket constraint. Neither test parameter may depend on the realized draw. The same ticket supplies all four prefixes. We can redistribute tickets freely when \(N\) changes.

## 2. Seven counts determine every guarantee

By [1, Lemma 1], each optimum family is contained in a full maximal family with a label independent of \(k\). We use the following representatives. All unlisted types have price one.

| Label | Family | Types with price two |
|:--|:--|:--|
| A | 00 | 106, 113, 117 |
| B | 01 | 106, 113, 120 |
| C | 10 | 100, 102, 104, 106, 113, 117 |
| D | 11 | 100, 102, 104, 106, 113, 120 |

Fix the choice of containing label for every price vector. Read a price sequence from left to right. Append its chosen label when unused, otherwise append the first unused label in alphabetical order. Every prefix covers at least the original union, since each requested label has appeared by the time it is requested. This deterministic map preserves the number of tickets and cannot increase the number of distinct orders. Conversely the displayed prices realize each permutation. Thus the optimal factors and minimum support carry over to general positive prices. We count laws and assert uniqueness only for permutations of the four full families.

### The endpoint tests

The benchmark [1, 2] is constant between successive right endpoints in each stage, starting at zero. Each interval excludes its lower endpoint and includes its upper endpoint. The last column names the number of tickets with a successful prefix at the indicated witness. Prefix sets ignore order.

| Stage | Right endpoint | Benchmark | Distance | Successful sets | Count |
|:--|:--|:--|:--|:--|:--|
| 1 | 35/54 | 1 | 24 | C | \(C_1\) |
| 1 | 1 | 1/2 | 3 | A | \(A_1\) |
| 2 | 7/8 | 1 | 6 | AC | \(Z\) |
| 2 | 35/36 | 1/2 | 2 | AB | \(Y\) |
| 2 | 1 | 1/3 | 1 | AD or BC | \(D_2\) |
| 3 | 2464793/2512451 | 1 | 2 | ABC | \(R\) |
| 3 | 1 | 1/2 | 26 | ACD | \(T\) |
| 4 | 1 | 1 | All | ABCD | \(N\) |

**Lemma 1.** Every ticket law on the 24 permutations satisfies
\[
 N(f_1,f_2,f_3,f_4)=
 \big(\min(C_1,2A_1),\ \min(Z,2Y,3D_2),\ \min(R,2T),\ N\big).
\]

**Proof.** Within each target interval success is nonincreasing, so the right endpoint suffices. The witnesses give the upper bounds. At every distance C and ABC reach the first listed right endpoints for their stages, and a maximizer always lies among A and C, or ABC and ACD, respectively. For pairs, AC always reaches \(7/8\). At \(35/36\), AB succeeds through distance three and AC thereafter. At target one, both diagonals succeed at one, AB at two and three, and AC thereafter. Each of these probabilities divided by its benchmark is at least the corresponding minimum divided by \(N\). Section 9 describes the all-distance certificates.

## 3. Sharp factors for any number of tickets

**Theorem 1.** For every positive integer \(N\), put
\[
 a=\lfloor 2N/3\rfloor,\qquad
 b=\max\{j\in\mathbb Z_{\ge0}:j+\lceil j/2\rceil+\lceil j/3\rceil\le N\}.
\]
The four separate maxima of \(f_r\) are \(a/N,b/N,a/N,1\). One lottery attains all four. It retains all unrestricted factors exactly when \(33\mid N\).

### Integer upper bounds

At a fixed stage the counts in Lemma 1 refer to disjoint events. To score at least \(j\) in units of \(1/N\), stages one and three require at least \(j+\lceil j/2\rceil\) tickets. This is \(\lceil3j/2\rceil\), giving the bound \(a\). Stage two requires a further \(\lceil j/3\rceil\). Raising \(j\) by six raises this requirement by eleven. For \(N=11h+i\) we obtain the following complete residue table.

| \(i\) | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
|:--|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| \(b-6h\) | 0 | 0 | 0 | 1 | 2 | 2 | 3 | 3 | 4 | 4 | 5 |

### An allocation on five orders

Use the ordered list \(\mathcal U=(ABCD,ACBD,CABD,CADB,CBAD)\). Set \(q=\lceil a/2\rceil\), except that \(q=3\) at \(N=7\). Put \(d=\lceil b/3\rceil\) and \(y=\min(q,N-b-d)\). In list order allocate
\[
 \boxed{(y,\ q-y,\ N-d-2q,\ q,\ d)}.
\]
At \(N=4\) use \((1,0,0,2,1)\) instead. Omit orders with zero tickets.

| Order | Price labels in order | 8 tickets | 32 tickets | 33 tickets |
|:--|:--|--:|--:|--:|
| ABCD | 00 → 01 → 10 → 11 | 2 | 9 | 9 |
| ACBD | 00 → 10 → 01 → 11 | 1 | 2 | 2 |
| CABD | 10 → 00 → 01 → 11 | 0 | 4 | 5 |
| CADB | 10 → 00 → 11 → 01 | 3 | 11 | 11 |
| CBAD | 10 → 01 → 00 → 11 | 2 | 6 | 6 |

For the displayed formula, \(A_1=T=q\), \(C_1=R=N-q\) and \((Z,Y,D_2)=(N-d-y,y,d)\). Direct substitution for \(1\le N\le57\) checks nonnegativity and all three scores, including the exception. Throughout \(25\le N\le57\) all five entries are positive and \(N-b-d<q\).

Adding 33 tickets increases \((a,b,q,d)\) by \((22,18,11,6)\) from this range onward. The strict inequality persists since the left side increases by nine. Each allocation therefore gains \((9,2,5,11,6)\), which itself meets all 33-ticket bounds. These 33 consecutive base cases prove attainment for every larger \(N\).

The unrestricted factors [1] are \(2/3,6/11,2/3,1\). Integer scores force divisibility by both three and eleven to attain them. Repeating the 33-ticket allocation proves sufficiency.

## 4. A bijection for all optimal laws

We count each nonnegative integer vector on the 24 permutations once. Its entries sum to \(N\). The support size is the number of positive entries. Define the lower bounds in the order of Lemma 1 by
\[
 M=(a,\lceil a/2\rceil,b,\lceil b/2\rceil,\lceil b/3\rceil,a,\lceil a/2\rceil).
\]
The unused capacities of the three stages are \((v,w,v)\), where
\[
 v=N-a-\lceil a/2\rceil\in\{0,1\},\qquad
 w=N-b-\lceil b/2\rceil-\lceil b/3\rceil\in\{0,1,2\}.
\]
By Theorem 1 a law is simultaneously optimal exactly when its seven counts dominate \(M\).

### Orders that contribute at every stage

The table lists all permutations that contribute to one counted event at each of the first three stages. The last column gives the multiplicities derived below.

| Row | Order | First | Pair | Triple | Multiplicity |
|:--|:--|:--|:--|:--|:--|
| 1 | ABCD | A | AB | ABC | \(y\) |
| 2 | ACBD | A | AC | ABC | \(p\) |
| 3 | ACDB | A | AC | ACD | \(\ell\) |
| 4 | ADCB | A | AD | ACD | \(u\) |
| 5 | CABD | C | AC | ABC | \(L+2u+\ell\) |
| 6 | CADB | C | AC | ACD | \(J+p\) |
| 7 | CBAD | C | BC | ABC | \(R_0+p+\ell\) |

Every other order consumes at least one unit of unused capacity. Let \(H\) be the multiset of tickets using those 17 orders. Then \(|H|\le2v+w\le4\). Let \(h(H)\) be its vector of seven counts and \(\delta_i\) the number missing all counted events at stage \(i\). Discard \(H\) if any loss exceeds the corresponding capacity. Split the remaining capacities \((v,w,v)-\delta\) into respectively two, three and two nonnegative integer parts. Concatenate the splits into a vector \(e\).

### Solving the remaining equations

Set \((c,s,z,y,d,r,t)=M+e-h(H)\). The three stage sums all equal \(N-|H|\). With these local variables put
\[
 S=s-y,\qquad L=z-t-S,\qquad J=t-S,\qquad R_0=d-S.
\]
AB forces row 1. First letter A then gives \(p+\ell+u=S\). Triple ACD forces row 6, the diagonal count forces row 7, and AC gives row 5. The stage sums settle all remaining equations. Take every nonnegative integer triple with this sum and keep it exactly when all seven multiplicities are nonnegative.

Every resulting law has counts \(M+e\). Conversely its outside tickets recover \(H\), its excess counts recover \(e\), and rows 2–4 recover the triple. This proves both completeness and absence of duplication, including at zero scores.

## 5. Counting laws and locating the two thresholds

**Theorem 2.** The total count is a quadratic quasipolynomial from \(N=14\). The vector of counts by support size is a quasipolynomial of degree at most two from \(N=47\). Both starting points are sharp, and both least quasiperiods are 33.

### The 33 residue classes

Before the final nonnegativity test, the numbers of pairs \((H,e)\) for \(w=0,1,2\) are \((1,4,10)\) when \(v=0\) and \((28,127,341)\) when \(v=1\). To reproduce them, list nondecreasing sequences of at most \(2v+w\) outside orders. For each allowed sequence with unused capacities \((i,j,k)\) after losses, count \((i+1)\binom{j+2}{2}(k+1)\) splits.

Write \(N=33m+r\), \(1\le r\le33\). The same pairs apply at \(N+33\). Substitution in Section 4 gives
\[
 (y,S,L,J,R_0)\longmapsto(y,S,L,J,R_0)+(9,2,5,9,4).
\]
The 1,081 cases over all residues are listed in \(\texttt{templates133.csv}\). Taking the first representative in each specified range gives the following coordinatewise bounds, preserved thereafter.

| Range checked | \(y\) | \(S\) | \(L\) | \(J\) | \(R_0\) |
|:--|--:|--:|--:|--:|--:|
| 14–46 | \(\ge 0\) | \(\ge -1\) | \(\ge 0\) | \(\ge 0\) | \(\ge 0\) |
| 25–57 | \(>0\) | \(\ge 0\) | \(>0\) | \(>0\) | \(>0\) |
| 47–79 | \(>0\) | \(>0\) | \(>0\) | \(>0\) | \(>0\) |

From 14 onward each pair contributes \((S+1)(S+2)/2\), also correct at \(S=-1\). At 13 the polynomial gives 936. Of those triples, two make only row 5 negative and twelve make only row 7 negative. The minimum \(S\) is \(-2\), where the polynomial contributes zero. The true count is 922. The only total exceptions are 1, 2, 4, 5, 7 and 13. For example, the eventual formulas at residues 13 and 14 are \(682m^2+1523m+936\) and \(2m^2+5m+3\), respectively.

### Counts by support

Let \(h\) count distinct orders in \(H\). Only CDAB can miss the middle stage alone, so \(h\le1+2v\le3\). From 47 onward rows 1, 5, 6 and 7 are positive. According as one, two or three parts of \(S\) are positive, the counts at support sizes \(5+h,6+h,7+h\) are
\[
 3,\qquad 3(S-1),\qquad (S-1)(S-2)/2.
\]
Each contribution is polynomial in \(m\). At 46 the formula gives 72 laws on five orders, while 73 occur. Section 6 identifies the extra law. A polynomial agreeing on an infinite arithmetic progression is unique, so neither starting point can be lowered, even by changing period and comparing on a common multiple.

Each pair contributes two to the coefficient of \(m^2\) in the total. Its maximum 682 occurs only at \(r=13\), the sole residue with \((v,w)=(1,2)\). The leading coefficient in \(N\) therefore singles out the same residue. Every eventual period must preserve it and be divisible by 33. Summing support counts gives the total, proving minimality for the vector as well.

## 6. Why the five orders are unique

**Theorem 3.** The minimum number of distinct orders in a simultaneously optimal law is given below. Among the 24 permutations, \(\mathcal U\) in Section 3 is the unique five-element set that permits this minimum at every positive ticket count.

| Minimum support | Ticket counts |
|:--|:--|
| 1 | 1 |
| 2 | 2 |
| 3 | 3, 4, 5, 7 |
| 4 | 6, 8, 9, 10, 12, 13, 16, 18, 24 |
| 5 | Every other positive integer |

### The transition at 25 tickets

For \(1\le N\le24\) apply the bijection of Section 4 and minimize the number of positive entries plus \(h\). The last four-order solution is unique. At 24 the allocation on \(\mathcal U\) is \((8,0,4,8,4)\). At 25 the allocation becomes \((7,1,4,8,5)\).

From 25 onward rows 1, 5, 6 and 7 are positive. If \(S>0\), at least one of rows 2–4 is positive. If \(S=0\), the second range in Section 5 and the translation by 33 leave exactly
\[
 N\in\{25,28,31,34,40,46\},\qquad
 H\in\{\{ADBC\},\{ADBC,BCAD\},\{ADBC,DACB\}\}.
\]
At each of these six counts there is one case for each displayed multiset. Every case uses an outside order, so the minimum is at least five. The construction meets the table throughout.

To see why the support formula starts later, mark support size by the exponent of \(x\). For \(S=0\) the single triple contributes \(x^{4+h}\). Subtracting the polynomial prediction of Section 5 gives \(x^{4+h}(1-x)^3\). Summing the three corrections yields
\[
 x^5(1+2x)(1-x)^3.
\]
It vanishes at one but adds one to the five-order count. At 46 the extra law uses 14 ABCD, 9 CABD, 15 CADB, 7 CBAD and one ADBC.

### Two ticket counts force the set

At eight tickets there is no slack. We have \((y,S,L,J,R_0)=(2,1,0,2,1)\). Row 5 vanishes only for \(p=1\), so the only optimal four-order law uses ABCD, ACBD, CADB and CBAD with counts \((2,1,3,2)\).

At \(N=33t\), \(t\ge1\), there is again no slack. The five parameters are \((9,2,5,9,4)t\). The total is \(\binom{2t+2}{2}=(2t+1)(t+1)\). A minimum law puts all \(2t\) units into exactly one of \(p,\ell,u\). These are the three vertices of [1]. Only the choice \(p=2t\) includes ACBD, as required at eight. Taking \(t=1\) forces precisely \(\mathcal U\). Individual allocations need not be unique. For example, at 33 tickets there are three five-order laws and three six-order laws.

## 7. Persistent rank 83

**Theorem 4.** In the separate rank problem of [1, 2], \(K(83)=3{,}003=K(82)+36\). On \(2m+1\) arms index the interior backward spans by \(1\le d\le2m-3\). Rank them by decreasing absolute error. Let \(K(r)\) be the least odd arm count from which, at every odd count, the last \(r\) spans in reverse order have strict ranks 1 through \(r\).

Direct binomial sums and a moment calculation agree on all 20,993 spans at the seven odd counts from 2,997 through 3,009. At 3,001 arms span 2,915 ranks 84th and span two ranks 83rd. At 3,003 arms span 2,917 ranks 83rd and span two ranks 84th.

### Proof of persistence

Take \(m\ge1501,\ q=82,\ s=d+3,\ p=2m-s,\ w=4m-s\). With falling factorials \((x)_i\), write
\[
 E_p=\frac{U_s}{4mw^4}-\frac{N_s}{B_s},\quad B_s=s(s-1)(s-2)\binom{2m}{s},\quad
 L_p=(2m+p)^4(2m)_{p+3},\quad P_p=4mL_pE_p .
\]
The supplement RANK83.md specifies the signed error numerators, the recurrence and the degree bounds. For \(0\le p<82\), each adjacent difference \(E_p-E_{p+1}\) has numerator and denominator with nonnegative coefficients in \(m-1501\) and positive constant terms after cancellation.

For \(p\ge82\) consider coefficient \(j\) in the \(\binom mj\) basis of
\[
 (2m-s)_{82}\left[P_{82}w^4B_s\ \pm\ L_{82}(U_sB_s-4mw^4N_s)\right].
\]
The displayed expression has the sign of \(E_{82}\pm E_p\) when evaluated at \(m\), since the clearing factors are positive. Put \(a=2j-s,\ b=s-j,\ \nu=176\). Support requires \(a\ge0,\ b\ge-176\). On the two quadrants multiply each coefficient by the positive factor
\[
 2^{2\nu}(b+\nu)!\,a!\,(j-1)_{\nu+3}/(2^a j!).
\]
This gives total degree at most \(3\nu+6=534\). If \(a<1200\) and \(b<600\), then \(s=a+2b\le2397\), so the following translated quadrants cover every supported index for \(s\ge2398\).

| Base and sign | Positive | Zero | Negative |
|:--|--:|--:|--:|
| (0, 600) plus | 101,923 | 41,457 | 0 |
| (0, 600) minus | 101,472 | 41,908 | 0 |
| (1200, −176) plus | 137,843 | 5,537 | 0 |
| (1200, −176) minus | 137,760 | 5,620 | 0 |

Each triangular Newton table has 143,380 entries. All 573,520 are nonnegative. On the edge \(b=600\) the first positive horizontal orders are 82 for plus and 83 for minus, with positivity through 84. For even and odd \(s\), respectively, take \(a=82,83\) for plus and \(a=84,83\) for minus. Then \(b=(s-a)/2\ge600\) and \(j=(s+a)/2\le m\) for \(p\ge82\) and \(p>82\), respectively. Thus a positive term contributes.

For \(4\le s\le2397\), the 4,788 signed rows have nonnegative coefficients and positive base values after 1,415 necessary translations to \(m_0=\max(1501,\lceil(s+82)/2\rceil)=1501\), since the ceiling is at most 1240. Plus at equality gives \(E_{82}>0\). Both signs give \(E_{82}>|E_p|\) for \(p>82\). Together with the adjacent differences and the failure at 3,001 this proves the theorem.

## 8. Shortest chains for every pool on 201 arms

**Theorem 5.** Label the leaves 0 through 200 around a directed rim. Include both directed arcs between each leaf and the centre. The other ordered pairs of distinct leaves, excluding rim arcs, give 39,999 optional arcs. For every starting leaf \(b\) and every one of the \(2^{39999}\) fixed pools \(S\), the shortest length is 101. With \(C=200!/2^{100}\), the number of shortest chains is
\[
 N_b(S)=3C+\sum_{(u,v)\in S} w\big((u-b)\bmod201,(v-b)\bmod201\big).
\]

A state is an inclusion-minimal strongly connected spanning subgraph. One step deletes at most two arcs and may add arcs simultaneously. Start with the rim and both centre arcs at \(b\). End with the bidirectional star. The weight \(w(u,v)\) counts shortest chains starting at zero that use the indicated arc.

### Why the count is additive

The 201 original rim arcs require at least 101 steps. The empty pool already attains this bound with \(3C\) chains [6]. At length 101, only one deletion slot remains after charging every original rim arc once. Every optional arc used must eventually be removed. Hence at most one such arc can appear, during one uninterrupted interval. Minimality depends only on the arcs in the state. A chain using one optional arc therefore contributes once to every pool containing it. Rotating both endpoints gives the formula for any start.

For example, \(w(0,2)=2\cdot198!/2^{100}=C/19900\). With start zero, the singleton pool containing this arc has \((3+1/19900)C\) shortest chains. Each weight sums 5,050 timing entries, one per introduction and removal pair \(1\le i<j\le101\). TIMING201.md gives the inherited formulas specialized to this size. The table counts labelled bins, including zeros.

| Family | Arcs | Profiles | Positive bins | Zero bins |
|:--|--:|--:|--:|--:|
| Start-incident | 398 | 199 | 20,000 | 1,989,900 |
| Forward | 19,701 | 198 | 99,470,349 | 19,701 |
| Interior backward | 19,503 | 197 | 96,539,850 | 1,950,300 |
| One boundary contact | 396 | 198 | 696,300 | 1,303,500 |
| Both contacts | 1 | 1 | 100 | 4,950 |
| Total | 39,999 | 793 | 196,726,599 | 5,268,351 |

### Reconstructing the labelled stream

The timing formulas and the compressed representation agree entry by entry on 4,004,650 profile integers. Direct expansion and a separate decoder produced matching byte counts and SHA-256 digests for all 201,994,950 labelled bins. The logical stream occupies 69,920,465,439 bytes including the header. Both implementations hash it incrementally. The 23 parts cover nine successive tails each, except the last, which covers 198 through 200. All part digests agree.

The relabelling check covers both endpoints for all 8,039,799 start–arc pairs. The supplied table gives all weights for start zero. A repeated input arc counts once. Each fixed pool is evaluated by summing its weights without enumerating the power set.

## 9. Certificates and scope

### Coverage at every positive integer distance

For clarity, here is the calculation behind Section 2. The four families are products indexed by two bits [1, 3–5]. After cancelling the common factor, the two component sizes and their intersection sizes are
\[
\begin{aligned}
 b_0&=(k+1)^3-\binom{k+2}{3},&b_1&=\binom{k+4}{4},&I&=\binom{k+2}{2},\\
 e_0&=\binom{k+6}{6},&e_1&=\frac{(k+1)(k+2)(k+3)(3k+4)}{24},&J&=\binom{k+3}{3}.
\end{aligned}
\]
For each nonempty intersection use the size of the shared bit, or the intersection size if the bit varies, then multiply the two components. Inclusion–exclusion gives the reduced union counts \(c_T\) of degree at most ten. At 1 through 12 evaluate all collections. From 13 use the proposed maxima C, AC, ACD and ABCD. All 165 forward differences of orders zero through ten at 13 for the 15 gaps from these maxima are nonnegative. The Newton expansion proves the comparisons for every larger integer.

The only further tail comparison is \(Q=2512451c_{ABC}-2464793c_{ACD}\). It is positive at 13 through 25. At 26 its constant term vanishes and the next ten forward differences are positive. Thus ABC reaches the required fraction, with equality only at 26. The benchmark upper bounds follow by averaging over the witness distances in Section 2. Above the first endpoint, a fixed singleton succeeds at most once at 3 and 24, a triple at 2 and 26, and a pair at 1 and 6. Above \(35/36\) a pair succeeds at most once at 1, 2 and 6. Equal mixtures of the corresponding collections attain these bounds, using one diagonal at the highest pair target.

### Reproduction

A second calculation using disjoint membership cells agrees on 15,000 ratios at distances 1 through 1,000 and checks 8,000 endpoint inclusions. The integer enumeration and a separate dynamic program over all 24 multiplicities agree by support for all 72,363 laws across \(1\le N\le132\). They share the problem data. The extension to unbounded \(N\) uses the translation in Section 5.

Run `python -B -X utf8 verify133.py` from a clean extraction. The full run includes the rank tables and both streams. These are author-side checks. The maximal-family reduction, error convention and timing identities are inherited. Independent verification remains pending.

### References

1. Okino, K. (2026). Generative Structural Theory v2.132 — Target-Oblivious Coverage Lotteries, Sharp Guarantees with Five Nested Orders, and Shortest-Chain Counts for Every 199-Arm Pool. Zenodo. DOI 10.5281/zenodo.24938398
2. Okino, K. (2026). Generative Structural Theory v2.131 — Optimal Success Probabilities at Every Coverage Target, Minimum Nested Lotteries, and Shortest-Chain Counts for Every 197-Arm Pool. Zenodo. DOI 10.5281/zenodo.24938380
3. Okino, K. (2026). Generative Structural Theory v2.128 — Maximum Coverage of Irredundant Interval Designs by One to Four Price Vectors, Uniqueness from Distance Two, and Shortest-Chain Counts for Every 191-Arm Pool. Zenodo. DOI 10.5281/zenodo.24891476
4. Okino, K. (2026). Generative Structural Theory v2.127 — All Irredundant Fixed Interval Designs, Exact Counts by Length, a Sharp Cover by Four Binary Price Vectors, and Shortest-Chain Counts for Every 189-Arm Pool. Zenodo. DOI 10.5281/zenodo.24891458
5. Okino, K. (2026). Generative Structural Theory v2.126 — All Positive-Cost Optimal Fixed Interval Designs, a Sharp Three-Price Realization Theorem, and Shortest-Chain Counts for Every 187-Arm Pool. Zenodo. DOI 10.5281/zenodo.24891431
6. Okino, K. (2026). Generative Structural Theory v2.37. Counting Shortest Chains on Odd Unit-Arm Stars, with Exact Weights for Seven and Nine Arms. Zenodo. DOI 10.5281/zenodo.24575476

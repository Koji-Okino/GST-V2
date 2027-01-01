# Generative Structural Theory v2.130

## Budget-Oblivious Randomized Price Settings: Optimal Expected Coverage, Nested Lotteries, and Shortest-Chain Counts for Every 195-Arm Pool

Koji Okino · SD Lab LLC  
ORCID: 0009-0003-9273-9813  
December 8, 2026 · DOI 10.5281/zenodo.24891524  
Preprint. Author-side checks only. Independent verification remains pending. CC BY 4.0.

### Abstract

Randomizing price settings before an error budget is known improves the sharp uniform coverage guarantees in a fixed interval-identification experiment. For one, two and three settings, the optimal expected fractions of the distance-aware maximum coverage are respectively 54/73, 855372/943577 and 59153123/60106283; four settings cover every irredundant design. Each optimal lottery mixes two specified collections of maximal optimum families, and these distributions are unique after prices inducing the same families are identified. Exact two-distance upper certificates and integer Newton expansions prove the guarantees for every positive integer distance. All four optima can be attained by one nested lottery that adds settings without replacement. Its laws form a closed one-parameter interval, and four addition orders are necessary and sufficient. A separate continuation gives K(80) = 2,895 and exact shortest-chain counts for every fixed optional-arc pool on 195 arms.

## 1. An unknown budget and a lottery over price settings

The experiment of [1–4] has 70 continued-fraction histories, 42 observational classes and 41 labelled interval-query types, numbered 81 through 121. A trusted indexed increment tail (354,1,0) fixes the denominator at 1,003,944. Each reading returns both endpoints of an admissible interval as one symbol. Fixed designs have nonnegative integer multiplicities; reading order is ignored and repetitions are allowed. With at most \(e\) substitutions and \(u\) marked erasures, the required pairwise separation distance is \(k=2e+u+1\). All positive integers occur by taking \(e=0,u=k-1\).

For a positive real price vector \(w\), let \(F_k(w)\) be the entire minimum-cost feasible-design family, including all ties. Set
\[
 U_r(k)=\max_{w^1,\ldots,w^r>0}\left|\bigcup_{j=1}^r F_k(w^j)\right|.
\]
The maximizing prices in this denominator may depend on \(k\). A lottery \(\mu\) chooses a collection \(\mathcal W\) of exactly \(r\) distinct price vectors, with its law fixed before learning \(k\). Define
\[
 \gamma(\mu)=\inf_{k\in\mathbb Z_{\ge1}}
 \frac{\mathbb E_\mu|\bigcup_{w\in\mathcal W}F_k(w)|}{U_r(k)},
 \qquad \Gamma_r^{\rm rand}=\sup_\mu\gamma(\mu).
\]
The distance is fixed independently of the realized lottery. The infimum is outside the expectation. Thus this is an expected coverage guarantee against a distance that does not react to the draw. It is neither a guarantee for every draw nor a guarantee when the distance is selected after observing the draw. The numerator counts distinct covered designs once and uses the same number of settings as the denominator. Designs under a selected setting may still depend on the distance.

## 2. The four maximal families and their counts

We recall the reduction of [1–3]. The 861 pairs of classes give 318 distinct separation rows and 22 inclusion-minimal rows. Nine singleton rows force types 86, 89, 90, 91, 92, 94, 97, 108 and 110 to have multiplicity \(k\) at a positive-cost optimum. Types 82, 83, 88, 95, 96 and 109 have zero multiplicity. The other components are:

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

For completeness, average the vertices of an optimum face. Every positive coordinate of that average must lie in a tight row. The alternatives above contain the average, and their defining zero coordinates and tight-row equalities must then hold at every averaged vertex. The containing index is unchanged by scaling. The displayed prices sum the corresponding row functionals with positive penalties on zero coordinates, exposing the entire product. The full reduction and counts are proved in [1–3].

For an index set T write \(C_T(k)=|\bigcup_{ij\in T}F_{ij}|\). Inclusion-exclusion gives every such count from the six local counts above. In particular [2],
\[
\begin{aligned}
 U_1/G&=\max(b_0,b_1)e_0,\\
 U_2/G&=\begin{cases}b_0e_0+b_1e_1-IJ&k=1,\\ b_0E&k=2,3,\\ Be_0&k\ge4,\end{cases}\\
 U_3/G&=BE-(\min(b_0,b_1)-I)(e_1-J),\qquad U_4=GBE.
\end{aligned}
\]
Here \(b_0>b_1\) through distance twelve and \(b_1>b_0\) thereafter; \(e_0\ge e_1\). For any nonempty T, \(C_T/U_{|T|}\) tends to one if T contains 10, and to zero otherwise. This follows from the degrees 13, 11, 14 and 12 of the four product counts, with \(F_{10}\) alone providing the leading degree-fourteen term in every \(U_r\).

## 3. The optimal expected guarantees

**Theorem 1.** The sharp values and optimal maximal-family lotteries are:

| Settings r | \(\Gamma_r^{\rm rand}\) | First collection | Probability of first | Second collection |
|--:|:--|:--|:--|:--|
| 1 | \(54/73\) | {00} | \(19/73\) | {10} |
| 2 | \(855372/943577\) | {00,10} | \(705640/943577\) | {01,10} |
| 3 | \(59153123/60106283\) | {00,01,10} | \(50249020/60106283\) | {00,10,11} |
| 4 | 1 | {00,01,10,11} | 1 | none |

The second collection has the complementary probability. The values are approximately 73.9726%, 90.6521%, 98.4142% and 100%, compared with the fixed-collection guarantees 35/54, 7/8, 2464793/2512451 and one from [1]. For r=1, equality holds at k=3 and the ratio also tends to the optimum at infinity. For r=2, the only equality distances are 1 and 15. For r=3, they are 2 and 26. The four-setting ratio equals one at every distance.

### 3.1 Lower bounds for all distances

**One setting.** Write \(\alpha=19/73\). For \(1\le k\le12\), the expected ratio is \(\alpha+(1-\alpha)b_1/b_0\). The minimum of \(b_1/b_0\) on these twelve distances is 35/54, uniquely at three, as the exact list in [1] or direct substitution shows. For \(k\ge13\), the expected ratio is \(1-\alpha+\alpha b_0/b_1>54/73\), and it tends to 54/73. This proves the first row.

**Two settings.** Put \(\beta=705640/943577\). For \(k\ge4\), \(C_{\{00,10\}}=U_2=GBe_0\), whereas
\[
 C_{\{01,10\}}/G=b_0e_1+b_1e_0-IJ.
\]
The latter ratio to \(U_2\) has its unique minimum 149732/237937 at k=15. To certify this on all integers k≥4, put
\[
 P(k)=237937(b_0e_1+b_1e_0-IJ)-149732Be_0.
\]
This polynomial has degree ten. Its values at 4 through 14 are strictly positive and are stored as exact integers in the accompanying data. Its Newton expansion at 15 is
\[
 P(k)=\sum_{j=0}^{10}p_j\binom{k-15}{j}.
\]
The coefficients appear below. The constant is zero and all others are positive, proving equality only at 15 on the infinite range. Consequently the expected ratio is at least \(\beta+(1-\beta)149732/237937=855372/943577\) there. At distance one it is \(\beta(7/8)+(1-\beta)=855372/943577\). Direct substitution at two and three gives strict inequalities, recorded in the data.

**Three settings.** Define
\[
 A=BE-(b_1-I)(e_1-J),\quad D=BE-(b_0-I)(e_1-J),\quad
 \gamma=50249020/60106283.
\]
These are the counts divided by G for the first and second three-setting collections. For k≤12, the expected ratio is \(\gamma+(1-\gamma)D/A\). The twelve exact values of D/A are
\[
 \frac{13}{14},\frac{1121}{1241},\frac{2737}{3022},\frac{78}{85},
 \frac{3776}{4051},\frac{1744}{1843},\frac{120571}{125716},\frac{37073}{38213},
 \frac{15535}{15859},\frac{3927}{3977},\frac{416189}{418730},\frac{20732}{20747}.
\]
Their unique minimum is 1121/1241 at two. For k≥13, the expected ratio is \(\gamma A/D+1-\gamma\). As proved in [1], A/D has unique minimum 2464793/2512451 at 26. We regenerate that certificate here: \(Q(k)=2512451A-2464793D\) is positive at 13 through 25, and its degree-ten Newton coefficients \(q_j\) at 26 are also below. Both ranges give the stated value 59153123/60106283, with equality only at two and 26.

| j | \(p_j\), base 15 | \(q_j\), base 26 |
|--:|--:|--:|
| 0 | 0 | 0 |
| 1 | 68551812945 | 8778829923003 |
| 2 | 324919720062 | 17109262305627 |
| 3 | 417970064246 | 11827751019510 |
| 4 | 320673703714 | 5100600345762 |
| 5 | 169595394360 | 1547705616069 |
| 6 | 64222080564 | 339777869679 |
| 7 | 17295038565 | 53168802456 |
| 8 | 3168664716 | 5619409446 |
| 9 | 355733490 | 356291208 |
| 10 | 18523050 | 10008180 |

For each degree-ten polynomial, these eleven successive forward differences determine the identity. Nonnegative integer binomial coefficients and the strictly positive linear coefficient give strict positivity past the base. Four settings cover all irredundant designs, completing the lower bounds.

### 3.2 Upper bounds with two distance witnesses

A weighted average of two distance ratios is an upper bound on their infimum. A limiting ratio may be used as one of the two witnesses; infinity is not an admissible distance or a claim of attainment there. Use the following witness pairs and weights \(\lambda\) on the first witness:

| r | First witness | Second witness | \(\lambda\) |
|--:|--:|:--|:--|
| 1 | 3 | limit as k tends to infinity | \(54/73\) |
| 2 | 1 | 15 | \(705640/943577\) |
| 3 | 2 | 26 | \(9857263/60106283\) |

For each of the two collections in Theorem 1 the weighted score equals \(\Gamma_r^{\rm rand}\). Every other collection of r maximal products has the following strictly positive slack below that value:

| r | Other collection | Slack |
|--:|:--|:--|
| 1 | {01} | \(171/1022\) |
| 1 | {11} | \(323/876\) |
| 2 | {00,01} | \(328825/8492193\) |
| 2 | {00,11} | \(24955/1887154\) |
| 2 | {01,11} | \(388213/1887154\) |
| 2 | {10,11} | \(3863965/16984386\) |
| 3 | {00,01,11} | \(27541761/60106283\) |
| 3 | {01,10,11} | \(16612193/60106283\) |

These are direct exact substitutions in Section 2. Thus every lottery on maximal collections has weighted expected score at most the claimed value. For arbitrary positive prices, apply Lemma 1 to each setting; when containing indices repeat, add unused indices to make r different products. This enlargement is independent of distance and cannot decrease coverage. Its lottery is on a finite set. The same upper bound therefore holds for arbitrary price lotteries, including those with infinitely many possible price vectors. For the limiting witness, the finite enlarged lottery has the stated limit; no exchange of an uncontrolled infimum and expectation is used. The upper bound for r=4 is one by definition. This proves Theorem 1.

## 4. Uniqueness of the induced family lotteries

**Theorem 2.** For r=1,2,3, every optimal lottery induces, with probability one, one of exactly the two full-product collections in Theorem 1, with exactly its stated probabilities. For r=4 it induces all four full products with probability one. This identifies prices by their complete sequences of optimum families, not by their numerical coordinates; arbitrary variation among prices exposing the same full product is permitted.

*Proof.* Strict slack in the table forces an optimal enlarged lottery to use only the two displayed collections. Both witness weights are positive. A guarantee at least the optimum, combined with equality of the weighted upper score, forces equality at both witnesses, so the two-by-two equations uniquely fix the mixture probability.

It remains to exclude proper subfamilies. Use the finite witness \(k_*=3,15,2\) for r=1,2,3, respectively; for r=4 use \(k_*=2\). Equality of the expected enlarged coverage and the original coverage at \(k_*\) makes their nonnegative difference zero almost surely. At distance one, each maximal product has a private 0/1 vertex u, belonging to none of the other three products: each B and E exclusive part is nonempty. Every distance-one product vertex v is integral. For \(k_*>1\), the two points \(k_*u\) and \((k_*-1)u+v\) remain private to that same product. Indeed, for any other product there is a defining nonnegative slack, a zero coordinate or a tight-row slack, positive at u; it remains positive in the second point. The union can therefore lose neither point. They can be supplied only by a setting assigned to that product, so no product can lack its own assigned setting. Since the number of settings is r, there is exactly one per selected product. Equal costs of the two private points force \(w\cdot u=w\cdot v\) for every vertex v. Thus the setting exposes the entire product, rather than a proper face. The argument holds simultaneously for all finitely many vertices. Scaling gives the full sequence of families. The probabilities are then the already determined ones. Conversely those full-family lotteries attain the bounds by Theorem 1. For r=4, equality of expected coverage to the complete union at \(k_*=2\) starts the same private-point argument. \(\square\)

## 5. All simultaneously optimal nested lotteries

A nested lottery draws an order of four settings once, then uses its first r settings at stage r, without replacing a setting already selected. Its order and probabilities are independent of k. Fix one of the binary representatives in Lemma 1 for each full product. Let \(\alpha,\beta,\gamma\) be the three first-collection probabilities in Theorem 1.

**Theorem 3.** All nested laws that attain every stage's optimum, after identifying settings by their induced full families, are precisely:

| Addition order | Probability |
|:--|:--|
| 00, 10, 01, 11 | \(t\) |
| 00, 10, 11, 01 | \(\alpha-t\) |
| 10, 00, 01, 11 | \(\beta+\gamma-1-t\) |
| 10, 00, 11, 01 | \(1-\gamma-\alpha+t\) |
| 10, 01, 00, 11 | \(1-\beta\) |

The parameter interval is
\[
 \alpha+\gamma-1=\frac{422439178}{4387758659}
 \ \le t\le\ \alpha=\frac{19}{73}.
\]
Every interior point has five positive orders. At either endpoint exactly four orders have positive probability, and fewer than four orders cannot attain all four optima.

*Proof.* Theorem 2 fixes the support and probabilities of each stage. Starting with 00 forces the second index to be 10. Starting with 10 allows second index 00 or 01. The allowed triples then leave exactly the five orders in the table; all other 19 permutations violate a required marginal. Write t for the probability of the first order. The first-stage marginal gives the second mass \(\alpha-t\); the second-stage marginal gives the last mass \(1-\beta\); the third-stage marginal fixes the remaining two as displayed. The five masses sum to one and give the prescribed three marginals. Nonnegativity requires
\[
 \max(0,\alpha+\gamma-1)\le t\le\min(\alpha,\beta+\gamma-1).
\]
The exact inequalities \(0<\alpha+\gamma-1<\alpha<\beta+\gamma-1\) reduce this to the stated interval. Throughout it, the first, third and fifth masses are strictly positive; the second and fourth cannot both vanish, since that would give \(\gamma=1\). Hence at least four are needed. At the two endpoints respectively the fourth and second vanish, proving attainability and minimality. This classifies the laws of family orders; it does not count the different numerical price vectors inducing them. \(\square\)

## 6. Rank 80 and fixed pools on 195 arms

**Theorem 4.** \(K(80)=2{,}895=K(79)+38\). We use the interior backward-span error convention of [1, Section 6]. Among the \(2m-3\) spans, the last r in reverse order must have strict ranks one through r by decreasing absolute error. K(r) is the least odd arm count from which this holds at all larger odd counts. Direct sums and moment formulas agree on all 20,223 spans at odd counts 2,887 through 2,899. At 2,893 arms, span 2,810 has rank 81 and span two rank 80. At 2,895 arms, span 2,812 has rank 80 and span two rank 81.

*Certificate.* Specialize the construction of [1] to \(m\ge1447,q=79,s=d+3,p=2m-s,w=4m-s\), where d is the span. Write the signed error as \(E_p=U_s/(4mw^4)-N/B'\), with \(B'=s(s-1)(s-2)\binom{2m}{s}\); the explicit numerators are implemented by error and rows in ray80.mjs. Put
\[
 L_p=(2m+p)^4(2m)_{\underline{p+3}},\qquad P_p=4mL_pE_p.
\]
For each \(0\le p<79\), the reduced numerator and denominator of \(E_p-E_{p+1}\) have nonnegative coefficients in \(m-1447\), with positive constants. For the remaining comparisons, take coefficient j in the \(\binom mj\) basis of
\[
 (2m-s)_{\underline{79}}[P_{79}w^4B'\pm L_{79}(U_sB'-4mw^4N)].
\]
Set \(a=2j-s,b=s-j,\nu=170\). For the large-domain tables multiply by
\[
 2^{2\nu}(b+\nu)!a!(j-1)_{\underline{\nu+3}}/(2^a j!).
\]
The polynomial degree bound is \(3\nu+6=516\). The bases (0,600) and (1200,−170) cover the support for s≥2398: support has b≥−170, and if b<600 and a<1200 then s=a+2b≤2397. Each triangular Newton table has 133,903 entries; all four together have 535,612 nonnegative entries. In base order, plus before minus, the positive counts are 95,263, 94,827, 128,681 and 128,601; the zero counts are 38,640, 39,076, 5,222 and 5,302. These exact sign counts are recorded in data/ray80.json.

At b=600 the first positive horizontal orders are 79 and 80 for plus and minus, respectively, and positivity is checked through order 81. For plus use a=80 at even s and a=79 at odd s. For minus use a=80 at even s and a=81 at odd s. Then j=(s+a)/2≤m for p≥79 and p>79, respectively. Thus a positive coefficient contributes. For 4≤s≤2397, all 4,788 signed rows have nonnegative coefficients after any required translation to \(\max(1447,\lceil(s+79)/2\rceil)\), and positive base values. Exactly 1,364 of these rows require translation. The plus sign at equality proves \(E_{79}>0\); both signs give \(E_{79}>|E_p|\) for p>79. Together with the adjacent comparisons and the failure at 2,893, this establishes the least persistent threshold.

**Theorem 5.** For each starting leaf b and each of the \(2^{37635}\) fixed optional-arc pools on 195 arms, the shortest length is 98. Put \(C=194!/2^{97}\). The number of shortest chains is
\[
 N_b(S)=3C+\sum_{(u,v)\in S}w((u-b)\bmod195,(v-b)\bmod195).
\]
The graph has a directed rim and both centre arcs at every leaf. The 37,635 optional arcs are the remaining directed arcs between distinct leaves. A state is an inclusion-minimal strongly connected spanning subgraph. A step deletes at most two arcs, with simultaneous additions allowed. The initial state is the rim with both centre arcs at b, and the final state is the bidirectional star.

*Proof and calculation.* Deleting 195 rim arcs requires at least 98 steps. This length is attained without optional arcs by [5]. There is only one unused deletion slot, so a shortest chain uses at most one optional arc, present for one consecutive time interval. The empty-pool contribution is 3C. Sorting the remaining chains by that single arc gives the sum, and cyclic relabelling gives both endpoint residues. TIMING195.md supplies the exact timing formulas. In particular, \(w(0,2)=2\cdot192!/2^{97}=C/18721\).

There are 769 timing profiles, each with \(\binom{98}{2}=4753\) time pairs, giving 3,655,057 profile integers. Direct expansion and a separate decoder agree on 178,879,155 labelled bins: 174,072,707 positive and 4,806,448 zero. Their 22 partition hashes and complete stream hash agree; the last partition contains tails 189 through 194. The five optional-arc family sizes are 386 incident, 18,528 forward, 18,336 interior backward, 384 with one boundary contact, and one with both contacts. All weights are given explicitly in data/arcs.tsv, with starting leaf zero. Repeated entries in an input pool count once.

## 7. Reproduction, dependencies and scope

random130.py constructs the three exact mixtures, upper witnesses for all fourteen one-, two- and three-setting maximal collections, both Newton certificates, every nonempty maximal-family union at 200 distances, and the nested laws. check_random130.py does not import it. It reconstructs the separation rows from inherited class answers, enumerates 2,699,698 local candidate vectors at distances one through four, and obtains the 3,000 union counts from membership cells. It reconstructs mixture and witness probabilities, checks all 22 Newton coefficients and the finite gaps, and examines all 24 permutations. This separate program is an author-side check, not independent verification. Twelve single-field corruptions are detected by its repeated data checks; this is limited fault coverage, not a proof that every possible defect is detected.

The all-integer-distance conclusions use the written reductions and polynomial degree bounds, not merely the finite scan. The extension to arbitrary positive-price lotteries and the uniqueness and private-point arguments are mathematical proofs to be reviewed. The four-family reduction and U_r formulas remain inherited dependencies. The rank and timing constructions are also inherited and specialized, with provenance and source differences included. The large Newton tables and both full logical timing streams are recomputed for this version; the streams are hashed incrementally rather than written as enormous files. No exhaustive enumeration of the \(2^{37635}\) optional pools is needed, since the weight formula handles each fixed pool.

Run from a clean extraction, with assertions enabled:

```text
python -B -X utf8 verify130.py --manifest-only
python -B -X utf8 verify130.py --quick
python -B -X utf8 verify130.py
python -B -X utf8 document130.py
```

The default verification is full. Quick mode omits regeneration of the large Newton tables, boundary direct sums and complete timing streams; it compares the stored stream reports and checks the other listed certificates. Full mode recomputes these omitted calculations. The PC calculation limit is 27,500,000,000 bytes. The sequential driver enforces this limit; large logical streams are never saved in full. Any generated file over 400 MB must remain on the PC and must not be copied or uploaded to Google Drive. Only the English PDF is supplied as a standalone paper; PROOF_ja.md is the Japanese proof source and no Japanese PDF is included. External review, device-side placement and Zenodo publication remain pending.

## References

1. Okino, K. (2026). Generative Structural Theory v2.129 — Budget-Oblivious Price Settings: Sharp Uniform Coverage Guarantees, Unique Optimal Families, and Shortest-Chain Counts for Every 193-Arm Pool. Zenodo. DOI 10.5281/zenodo.24891520
2. Okino, K. (2026). Generative Structural Theory v2.128 — Maximum Coverage of Irredundant Interval Designs by One to Four Price Vectors, Uniqueness from Distance Two, and Shortest-Chain Counts for Every 191-Arm Pool. Zenodo. DOI 10.5281/zenodo.24891476
3. Okino, K. (2026). Generative Structural Theory v2.127 — All Irredundant Fixed Interval Designs, Exact Counts by Length, a Sharp Cover by Four Binary Price Vectors, and Shortest-Chain Counts for Every 189-Arm Pool. Zenodo. DOI 10.5281/zenodo.24891458
4. Okino, K. (2026). Generative Structural Theory v2.126 — All Positive-Cost Optimal Fixed Interval Designs, a Sharp Three-Price Realization Theorem, and Shortest-Chain Counts for Every 187-Arm Pool. Zenodo. DOI 10.5281/zenodo.24891431
5. Okino, K. (2026). Generative Structural Theory v2.37. Counting Shortest Chains on Odd Unit-Arm Stars, with Exact Weights for Seven and Nine Arms. Zenodo. DOI 10.5281/zenodo.24575476

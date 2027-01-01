# Generative Structural Theory v2.129

## Budget-Oblivious Price Settings: Sharp Uniform Coverage Guarantees, Unique Optimal Families, and Shortest-Chain Counts for Every 193-Arm Pool

Koji Okino · SD Lab LLC  
ORCID: 0009-0003-9273-9813  
December 8, 2026 · DOI 10.5281/zenodo.24891520  
Preprint. Author-side checks only. Independent verification remains pending. CC BY 4.0.

### Abstract

Three price settings fixed before the error budget is known guarantee at least \(2464793/2512451\) of the coverage achievable by three settings chosen after learning the budget. This fraction, approximately 98.1031%, is sharp, and equality occurs only at distance 26. In a fixed interval-identification experiment with 42 observational classes and 41 query types, we determine the corresponding uniform guarantees for one through four settings: 35/54, 7/8, 2,464,793/2,512,451 and one. The optimal collections of price-induced optimum families are unique, are nested, and admit prices one and two. We count their realizations by positive integer price vectors at every price bound. A separate continuation gives K(79) = 2,857 and exact shortest-chain counts for every fixed optional-arc pool on 193 arms.

## 1. The budget is unknown when prices are fixed

The experiment of [1–3] starts from a trusted indexed increment tail (354,1,0) at denominator 1,003,944. Its 70 compatible continued-fraction histories form 42 observational classes. A reading returns both endpoints of an admissible interval as one symbol. Equivalent indices give 41 labelled query types, numbered 81 through 121. A fixed design specifies a nonnegative integer multiplicity for each type. Reading order is ignored and repetitions are allowed.

With at most \(e\) substitutions and \(u\) marked erasures, put \(k=2e+u+1\). Every pair of classes must be separated by at least \(k\) readings. A feasible design is irredundant when deleting any reading destroys feasibility. For a strictly positive real price vector \(w\), let \(F_k(w)\) be the entire family of minimum-cost feasible designs, including ties. Let
\[
 U_r(k)=\max_{w^1,\ldots,w^r>0}\left|\bigcup_{j=1}^rF_k(w^j)\right|.
\]
Here the maximizing prices may depend on \(k\); these quantities were determined in [1]. We instead fix the prices first and define
\[
 \gamma(\mathcal W)=\inf_{k\ge1}
 \frac{|\bigcup_{w\in\mathcal W}F_k(w)|}{U_r(k)},\qquad
 \Gamma_r=\sup_{|\mathcal W|=r}\gamma(\mathcal W),\quad 1\le r\le4.
\]
The infimum is over positive integers. The set \(\mathcal W\) has \(r\) distinct price vectors, independent of \(k\). The design selected under each price setting may depend on \(k\). We count designs in a union once; this is a coverage guarantee, not an approximation ratio for design cost or an adaptive-query guarantee. The denominator uses the same number \(r\) of settings as the numerator. Every positive integer distance is permitted, for example by taking \(e=0,u=k-1\).

## 2. Four maximal optimum families

We recall the reduction from [1,2]. The 861 class pairs yield 318 distinct separation rows, with 22 inclusion-minimal rows. Nine singleton rows force types 86, 89, 90, 91, 92, 94, 97, 108 and 110 to have multiplicity \(k\) at an optimum. Six unused types, 82, 83, 88, 95, 96 and 109, have multiplicity zero. The remaining rows are:

| Component | Rows, each with sum at least \(k\) |
|:--|:--|
| A | {85,93} |
| B | {99,100}, {101,102}, {103,104}, {84,98,100,102,104} |
| C | {105,106}, {106,107} |
| D | {111,113}, {112,113,114} |
| E | {87,117}, {115,116,117,118}, {118,120}, {81,119,120,121} |

The row matrix is totally unimodular: its columns with two entries join rows in a bipartite graph, and signing one part gives directed incidence columns. The remaining columns are signed unit columns or zero. Its covering polyhedron therefore has integral vertices. A coordinatewise minimal point has every positive coordinate in a tight row, and all its coordinates lie between zero and \(k\). Positive-cost optimum faces are bounded and scale by \(k\) from distance one.

All rows of A, C and D are tight at a minimal point. Let \(W\) be their product with the fixed coordinates above; its affine dimension is four and
\[
 G=|W|=(k+1)^2\binom{k+2}{2}.
\]
In B put \((a,b,c,h)=(x_{100},x_{102},x_{104},x_{84}+x_{98})\). The three pair rows are tight. The two maximal alternatives are
\[
 B_0:\ h=0,\ a+b+c\ge k;\qquad
 B_1:\ a+b+c+h=k.
\]
Each of \(a,b,c\) lies in \([0,k]\), and the split of \(h\) between its two coordinates is retained. In E use
\[
 (a,b,c,d,t,v,p_1,p_2,p_3)
 =(x_{87},x_{117},x_{115},x_{116},x_{118},x_{120},x_{81},x_{119},x_{121}).
\]
The rows are \(a+b,c+d+b+t,t+v,\sum p_i+v\). For \(E_0\), rows one, two and four are tight. For \(E_1\), rows one, three and four are tight and \(c=d=0\). Feasibility is understood throughout. The local counts are
\[
\begin{aligned}
 b_0&=(k+1)^3-\binom{k+2}{3},&b_1&=\binom{k+4}{4},&I&=\binom{k+2}{2},\\
 e_0&=\binom{k+6}{6},&e_1&=\frac{(k+1)(k+2)(k+3)(3k+4)}{24},&J&=\binom{k+3}{3}.
\end{aligned}
\]
Here \(I=|B_0\cap B_1|\), \(J=|E_0\cap E_1|\). Put \(B=b_0+b_1-I\), \(E=e_0+e_1-J\), \(R=GBE\), and \(F_{ij}=W\times B_i\times E_j\).

**Lemma 1 (inherited reduction).** Every positive-price optimum family is contained in one of the four \(F_{ij}\), with the containing index independent of distance. Each product is exposed by the following binary price vector. All unlisted prices are one.

| Index | Types priced at two |
|:--|:--|
| 00 | 106, 113, 117 |
| 01 | 106, 113, 120 |
| 10 | 100, 102, 104, 106, 113, 117 |
| 11 | 100, 102, 104, 106, 113, 120 |

*Justification.* Average the vertices of an optimum face. A positive coordinate must lie in a tight row. The B and E alternatives above then contain the average; all defining equalities and zeros hold for each averaged vertex. Scaling preserves the face and its containing index. The listed prices are sums of the relevant row functionals, with positive penalties on the coordinates fixed to zero. Thus equality exposes exactly the displayed products. See [1,2] for the full reduction and enumeration.

We use the following distance-aware maxima from [1]:
\[
\begin{aligned}
 U_1/G&=\max(b_0,b_1)e_0,\\
 U_2/G&=\begin{cases}b_0e_0+b_1e_1-IJ&k=1,\\b_0E&k=2,3,\\Be_0&k\ge4,\end{cases}\\
 U_3/G&=BE-(\min(b_0,b_1)-I)(e_1-J),\qquad U_4=R.
\end{aligned}
\]
In particular \(b_0>b_1\) for \(1\le k\le12\), \(b_1>b_0\) for \(k\ge13\), and \(e_0\ge e_1\), with equality only at one. Inclusion-exclusion over the four products gives all 15 nonempty unions.

## 3. Sharp guarantees and worst distances

**Theorem 1.** The uniform optima are attained as follows. Each worst distance in the first three rows is unique.

| Number \(r\) | \(\Gamma_r\) | Optimal maximal-family indices | Worst distance |
|--:|:--|:--|:--|
| 1 | \(35/54\) | 10 | 3 |
| 2 | \(7/8\) | 00, 10 | 1 |
| 3 | \(2464793/2512451\) | 00, 01, 10 | 26 |
| 4 | 1 | 00, 01, 10, 11 | every distance |

*Lower bounds.* For one setting the ratio is \(b_1/\max(b_0,b_1)\). It equals one from distance 13. For distances one through twelve it is, in order,
\[
 \frac57,\frac{15}{23},\frac{35}{54},\frac23,
 \frac{126}{181},\frac{30}{41},\frac{165}{214},\frac{165}{203},
 \frac{143}{167},\frac{91}{101},\frac{195}{206},\frac{140}{141}.
\]
Its unique minimum is \(35/54\). For two settings the ratios at distances one, two and three are \(7/8,896/989,6636/6966\); at every larger distance the ratio is one.

For three settings put
\[
 A(k)=BE-(b_1-I)(e_1-J),\qquad
 D(k)=BE-(b_0-I)(e_1-J).
\]
The ratio is one through distance twelve, and \(A(k)/D(k)\) thereafter. The positive denominator counts a union after dividing by \(G\). Define
\[
 Q(k)=2512451A(k)-2464793D(k).
\]
This is a polynomial of degree ten. Direct integer substitution gives \(Q(k)>0\) for \(13\le k\le25\), with all thirteen values stored in the certificate. For all integers \(k\ge26\),
\[
 Q(k)=\sum_{j=0}^{10}c_j\binom{k-26}{j}.
\]
The exact forward differences are:

| \(j\) | \(c_j\) | \(j\) | \(c_j\) |
|--:|--:|--:|--:|
| 0 | 0 | 6 | 339777869679 |
| 1 | 8778829923003 | 7 | 53168802456 |
| 2 | 17109262305627 | 8 | 5619409446 |
| 3 | 11827751019510 | 9 | 356291208 |
| 4 | 5100600345762 | 10 | 10008180 |
| 5 | 1547705616069 | | |

The coefficients follow by successive subtraction from the displayed degree-ten polynomial at 26 through 36. Every coefficient except \(c_0\) is positive. Therefore \(Q(26)=0\) and \(Q(k)>0\) for every integer \(k>26\), since \(c_1\binom{k-26}{1}>0\). This proves both the exact ratio and the unique worst distance. Four settings cover all irredundant designs.

*Upper bounds among maximal families.* A collection omitting 10 has limiting ratio zero: the dimensions of 00, 01, 10 and 11 are respectively 13, 11, 14 and 12, and every \(U_r\) has order \(k^{14}\). The remaining competitors have the following witnesses, with the same-size denominator \(U_r\).

| Competitor | Distance | Coverage ratio | Strictly below |
|:--|--:|:--|:--|
| 01, 10 | 4 | \(55/64\) | \(7/8\) |
| 10, 11 | 1 | \(25/36\) | \(7/8\) |
| 00, 10, 11 | 3 | \(2737/3022\) | \(2464793/2512451\) |
| 01, 10, 11 | 1 | \(13/14\) | \(2464793/2512451\) |

By Lemma 1, enlarge arbitrary optimum families to maximal products. If fewer than \(r\) distinct products occur, add unused products to obtain \(r\). These operations cannot decrease coverage. The finite list above therefore gives the upper bounds for arbitrary positive prices as well.

## 4. Uniqueness, including proper subfamilies

A price setting here is identified by its entire sequence of optimum families over all distances. Different price vectors may define the same sequence. The next theorem asserts uniqueness of the collection of these sequences, not uniqueness of actual prices.

**Theorem 2.** For every \(1\le r\le4\), a price collection attains \(\Gamma_r\) if and only if its induced families are precisely the full products in Theorem 1, at every positive distance. These four winning collections are nested.

*Proof.* First, any finite price collection with positive uniform guarantee must contain a setting exposing full \(F_{10}\). Otherwise every family is either in a different maximal product or is a proper face of \(F_{10}\). Its affine dimension is at most 13. An affine subspace of dimension \(d\) is injectively projected onto some \(d\) coordinates, and each coordinate lies in \([0,k]\). Such a family has at most \((k+1)^d\) lattice points. A finite union is \(O(k^{13})\), whereas \(U_r(k)=\Theta(k^{14})\). Its uniform guarantee would be zero. A proper face cannot have the full dimension of its containing face. This proves the assertion without an asymptotic lattice-counting theorem.

The competitor witnesses force every maximal enlargement of an optimal collection to the winning selection in Theorem 1. For one, three and four settings, use the corresponding worst distance \(k_*=3,26,2\). At that distance the winning union has exactly \(\Gamma_r U_r(k_*)\) points, so no point can be lost by restricting a constituent family or omitting a constituent product.

To see why every constituent is full, choose a private unit vertex \(u\) of that product, meaning a distance-one design lying in none of the other three products. Such vertices exist because both local exclusive sets are nonempty; unit irredundant designs are vertices. For every unit vertex \(v\) of the same product, both \(k_*u\) and \((k_*-1)u+v\) are private at distance \(k_*\). Each defining zero or tight-row equality that excludes another product has nonnegative slack on the whole feasible region and positive slack at \(u\). Because \(k_*>1\), positivity persists in the combination. Both designs must therefore belong to the same original family. Their equal costs force \(w\cdot v=w\cdot u\). All vertices tie, exposing the full product. The argument also rules out repeated containing indices among the \(r\) original families.

For two settings, full \(F_{10}\) is already necessary by the dimension argument. The second family must be contained in \(F_{00}\), since the other possibilities fail the displayed witnesses. At distance one the maximal union has \(GBe_0=63G\), exactly \((7/8)U_2(1)\). Thus the second family must contain every point in
\[
 W\times(B_0\setminus B_1)\times E_0.
\]
Factorization over independent components forces its W and E factors to be full. The four exclusive unit B choices consist of choosing all three even partners, or replacing exactly one of them by its odd partner. Tying these four costs forces equality of the two prices within each pair. Positive prices on 84 and 98 then expose all of \(B_0\). Hence the second family is full \(F_{00}\). Distance-independent scaling finishes the proof.

## 5. How many integer price collections realize the guarantee?

**Theorem 3.** Fix an integer \(H\ge1\). Count unordered sets of \(r\) distinct price vectors in \(\{1,\ldots,H\}^{41}\) attaining the unrestricted value \(\Gamma_r\), with labelled query types and no identification by rescaling. Define
\[
 T=\binom H2,\qquad Z=H^{16}T^2,\qquad
 A_0=H^5,\quad A_1=T^2,\quad D_0=HT,\quad D_1=H^3T.
\]
The four counts are
\[
\begin{aligned}
 M_1(H)&=ZA_1D_0,\\
 M_2(H)&=Z^2A_0A_1D_0^2,\\
 M_3(H)&=Z^3A_0^2A_1D_0^2D_1,\\
 M_4(H)&=Z^4A_0^2A_1^2D_0^2D_1^2.
\end{aligned}
\]
In particular,
\[
 (M_1(2),M_2(2),M_3(2),M_4(2))=(2^{17},2^{39},2^{63},2^{82}).
\]
All four counts vanish at \(H=1\).

*Proof.* By Theorem 2 only full-product price conditions are needed; there are no extra unit-distance exceptions. The nine forced and six unused prices are arbitrary. The A pair must tie, giving another factor \(H\). The shared C price is the sum of the two private prices, giving \(T\). In D the prices of 112 and 114 coincide, and their common price plus the price of 111 equals that of 113, giving another \(T\). This gives \(Z\).

For \(B_0\), the three pair prices tie independently and the two h prices are arbitrary, giving \(H^5\). For \(B_1\), both h prices equal \(y>0\), and each even-minus-odd price difference equals \(y\); the count is \(\sum_{y=1}^{H-1}(H-y)^3=T^2\).

In the E coordinate order of Section 2, the full \(E_0\) conditions on **prices** are \(c=d=t\), \(b=a+t\), and \(p_i=v\). These give \(HT\). The full \(E_1\) conditions are \(a=b\), \(p_i=p\), \(v=t+p\), with c and d arbitrary positive prices, giving \(H^3T\). Consequently full \(F_{ij}\) has \(ZA_iD_j\) realizations. Multiply over the unique winning indices. Their price sets are disjoint, since a vector has only one optimum family, so no factorial division is required for the unordered collection.

## 6. Rank 79 and fixed pools on 193 arms

**Theorem 4.** \(K(79)=2{,}857=K(78)+36\). We use the interior backward-span error convention of [1, Section 6]. Of the \(2m-3\) spans, the last r in reverse order must have strict ranks one through r by decreasing absolute error. The threshold is the least odd arm count from which this holds at all larger odd counts. Direct sums and moments agree on 19,957 spans at odd counts 2,849 through 2,861. At 2,855 arms, span 2,773 has rank 80 and span 2 rank 79. At 2,857 arms, span 2,775 has rank 79 and span 2 rank 80.

*Certificate.* Specialize the polynomial construction of [1] to \(m\ge1428,q=78,s=d+3,p=2m-s,w=4m-s\), for span d. Write the signed error as \(E_p=U_s/(4mw^4)-N/B'\), where \(B'=s(s-1)(s-2)\binom{2m}{s}\). The exact numerator rules are the functions error and rows in ray79.mjs. Put
\[
 L_p=(2m+p)^4(2m)_{\underline{p+3}},\qquad P_p=4mL_pE_p.
\]
For \(0\le p<78\), the reduced numerator and denominator of \(E_p-E_{p+1}\) have nonnegative coefficients in \(m-1428\) and positive constant terms. For the other comparisons, take coefficient j in the \(\binom mj\) basis of
\[
 (2m-s)_{\underline{78}}[P_{78}w^4B'\pm L_{78}(U_sB'-4mw^4N)].
\]
Set \(a=2j-s,b=s-j,\nu=168\). For the large-domain tables multiply by
\[
 2^{2\nu}(b+\nu)!a!(j-1)_{\underline{\nu+3}}/(2^a j!).
\]
The degree bound is \(3\nu+6=510\). The bases \((0,600),(1200,-168)\) cover the support for \(s\ge2398\). Each of the four triangular Newton tables contains 130,816 entries, or 523,264 altogether. In base order, plus before minus, positive counts are 93,093, 92,662, 125,697 and 125,618; zero counts are 37,723, 38,154, 5,119 and 5,198. No coefficient is negative.

At b=600, the first positive horizontal orders are 78 and 79, with positivity checked through order 80. For plus choose a=78 when s is even and 79 when s is odd. For minus choose a=80 when s is even and 79 when s is odd. These choices yield \(j=(s+a)/2\le m\) for \(p\ge78\) and \(p>78\), respectively, so a positive coefficient contributes. For \(4\le s\le2397\), all 4,788 signed rows have nonnegative coefficients in the checked basis and positive base values. Of these, 1,347 require translation to \(\max(1428,\lceil(s+78)/2\rceil)\). The plus sign at equality proves \(E_{78}>0\), and both signs prove \(E_{78}>|E_p|\) for \(p>78\). The adjacent comparisons and the preceding failure establish the least threshold.

**Theorem 5.** For each starting leaf b and each of the \(2^{36863}\) fixed optional-arc pools on 193 arms, the shortest length is 97. Put \(C=192!/2^{96}\). The shortest-chain count is
\[
 N_b(S)=3C+\sum_{(u,v)\in S}
 w((u-b)\bmod193,(v-b)\bmod193).
\]
The graph has a directed rim and both centre arcs at every leaf. Optional arcs are the remaining directed distinct-leaf arcs, numbering \(193\cdot191=36{,}863\). A state is an inclusion-minimal strongly connected spanning subgraph. A step deletes at most two arcs, with simultaneous additions allowed. Start at the rim with both centre arcs at b and end at the bidirectional star.

*Proof and calculation.* Deleting the rim requires at least 97 steps, attained with no optional arcs by [4]. The sole remaining deletion slot allows at most one optional arc in a shortest chain, present in one consecutive time interval. The empty-pool contribution is 3C. Classifying all other chains by that arc gives the sum, and cyclic relabelling gives the two residues for any starting leaf. Each weight is the sum of its exact timing contributions in TIMING193.md. In particular \(w(0,2)=2\cdot190!/2^{96}=C/18336\).

There are 761 profiles, each with \(\binom{97}{2}=4656\) time pairs, giving 3,543,216 integers. Direct expansion and a separate decoder agree on 171,634,128 labelled bins: 166,975,423 positive and 4,658,705 zero. The 22 partition hashes and the complete stream hash agree. The last partition has tails 189 through 192. The optional-arc counts by family are 382 incident, 18,145 forward, 17,955 interior backward, 380 with one boundary contact and one with both contacts.


## 7. Reproduction and scope

The new formula program robust129.py constructs the exact guarantees, the thirteen finite gaps, the Newton certificate, all 15 nonempty maximal-family unions at 200 distances, and integer-price counts through H=20. Its separate checker does not import the formula program: it reconstructs the 22 rows from inherited class answers, examines 2,699,698 local candidate vectors at distances one through four, and scans 355,178 local price vectors over bounds one through four. Membership-cell counts check all 3,000 stored unions. The checker also tests the unit B0 private-point implication used in the two-setting uniqueness proof. An unchanged control passes, and six single-entry mutations in the new certificate are detected; these controls do not establish complete fault coverage.

The rank and timing calculations specialize inherited constructions to new parameters. Direct/moment agreement, the large Newton tables, all timing integers and both complete stream digests are recomputed. The logical timing stream is processed incrementally and is never saved as a single file. The configured calculation limit is 27,500,000,000 bytes. The distribution includes executable checks, exact data, source lineage, command records, both proof texts and the English PDF. There is no Japanese PDF.

These are author-side computations, including the separate checker; they are not independent verification. The original 70-history input, the reduction to four maximal products, the distance-aware maxima and the general rank and timing constructions are inherited. The finite calculations supplement the stated all-distance arguments. The new result concerns fixed positive prices on the full 41-type repertoire. It makes no claim for changing prices after the budget is known, adaptive observations, smaller repertoires or other denominators. External review remains pending.

## References

1. Okino, K. (2026). Generative Structural Theory v2.128 — Maximum Coverage of Irredundant Interval Designs by One to Four Price Vectors, Uniqueness from Distance Two, and Shortest-Chain Counts for Every 191-Arm Pool. Zenodo. DOI 10.5281/zenodo.24891476
2. Okino, K. (2026). Generative Structural Theory v2.127 — All Irredundant Fixed Interval Designs, Exact Counts by Length, a Sharp Cover by Four Binary Price Vectors, and Shortest-Chain Counts for Every 189-Arm Pool. Zenodo. DOI 10.5281/zenodo.24891458
3. Okino, K. (2026). Generative Structural Theory v2.126 — All Positive-Cost Optimal Fixed Interval Designs, a Sharp Three-Price Realization Theorem, and Shortest-Chain Counts for Every 187-Arm Pool. Zenodo. DOI 10.5281/zenodo.24891431
4. Okino, K. (2026). Generative Structural Theory v2.37. Counting Shortest Chains on Odd Unit-Arm Stars, with Exact Weights for Seven and Nine Arms. Zenodo. DOI 10.5281/zenodo.24575476

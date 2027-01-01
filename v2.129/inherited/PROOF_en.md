# Generative Structural Theory v2.128

## Maximum Coverage of Irredundant Interval Designs by One to Four Price Vectors, Uniqueness from Distance Two, and Shortest-Chain Counts for Every 191-Arm Pool

Koji Okino · SD Lab LLC  
ORCID: 0009-0003-9273-9813  
December 8, 2026 · DOI 10.5281/zenodo.24891476  
Preprint. Author-side checks only. This is not independent verification. CC BY 4.0.

### Abstract

At distance three, a single price vector can make 725,760 of the 1,630,560 irredundant fixed interval designs optimal. Two can cover 1,114,560 and three can cover 1,450,560. We determine the sharp maximum for one through four positive price vectors at every distance. For each collection size the maximizing unordered collection of optimum families is unique from distance two onward. At distance one, 46,656 four-family covers exist, of which 81 admit prices one and two. We also count the actual maximizing price collections for every positive integer price bound. Exactly \(2^{82}\) unordered sets of four binary price vectors work at every distance. The optimal uncovered fractions for one, two and three vectors are asymptotic to \(20/k,90/k^2,1800/k^3\). A separate computation gives \(K(78)=2{,}821\) and shortest-chain counts for every fixed pool on 191 arms.

## 1. What is being maximized?

The fixed experiment of [1–4] starts with a trusted indexed increment tail \((354,1,0)\) at denominator 1,003,944. The 70 compatible continued-fraction histories fall into 42 observational classes. Reading both endpoints of one admissible interval returns a single symbol. Equivalent indices give 41 labelled types, numbered 81 through 121. A fixed design is a nonnegative integral multiplicity vector. Repetitions are allowed and reading order is ignored.

For at most \(e\) substitutions and \(u\) marked erasures put \(k=2e+u+1\). Each pair of classes must be distinguished at least \(k\) times. A feasible design is **irredundant** if deleting any one reading violates this condition. For a positive price vector \(w\) on the full repertoire let \(F_k(w)\) be the set of feasible designs of minimum total cost. Define
\[
 U_r(k)=\max_{w^1,\ldots,w^r>0}\left|\bigcup_{j=1}^r F_k(w^j)\right|,\qquad 1\le r\le4.
\]
A design counts once, irrespective of ties. We distinguish the union, the unordered collection of its constituent optimum families, and the unordered collection of actual price vectors. Different prices can give the same family. We optimize over positive real prices first. In Section 5 we count integer prices attaining that same maximum.

The 861 class pairs give 318 distinct separation rows and 22 inclusion-minimal rows. A row requires the sum of its listed coordinates to be at least \(k\). Nine singleton rows force types 86, 89, 90, 91, 92, 94, 97, 108 and 110. The remaining rows are as follows.

| Component | Rows |
|:--|:--|
| A | {85,93} |
| B | {99,100}, {101,102}, {103,104}, {84,98,100,102,104} |
| C | {105,106}, {106,107} |
| D | {111,113}, {112,113,114} |
| E | {87,117}, {115,116,117,118}, {118,120}, {81,119,120,121} |

The six types 82, 83, 88, 95, 96 and 109 are absent from these rows. At any optimum they have multiplicity zero and each mandatory type has multiplicity \(k\).

## 2. Four maximal families

We recall the reduction in [1] and give the details needed for equality cases. A feasible point is coordinatewise minimal exactly when each positive coordinate occurs in a tight row. Indeed, otherwise one can decrease it, by one for integer points. Each such coordinate is at most \(k\). The row matrix is totally unimodular: columns with two entries join rows in a bipartite graph, so signing one part turns these into directed incidence columns. The others are signed unit columns or zero. Hence the covering polyhedron has integral vertices for integral \(k\). Its positive-cost optimum faces are bounded and scale from distance one by the factor \(k\). Their vertices are scaled unit designs. Here a unit design means an irredundant design at distance one, possibly using several readings.

In A, C and D all rows are tight at a minimal point. In C or D, slack would force the private coordinates of that row to vanish and the shared coordinate to exceed \(k\). The three component counts multiply to
\[
 G=(k+1)^2\binom{k+2}{2}.
\]
Write \(W\) for this common product of choices, including the fixed coordinates. In B set \(a=x_{100}, b=x_{102}, c=x_{104}, h=x_{84}+x_{98}\). Each pair is tight by the same private-coordinate argument. Thus the remaining possibilities are
\[
 B_0:\ h=0,\ a+b+c\ge k,\qquad B_1:\ a+b+c+h=k.
\]
Here each of \(a,b,c\) is between zero and \(k\), and the split of \(h\) is retained. In E label the coordinates
\[
 (a,b,c,d,t,v,p_1,p_2,p_3)=(x_{87},x_{117},x_{115},x_{116},x_{118},x_{120},x_{81},x_{119},x_{121}).
\]
The rows in order are \(a+b, c+d+b+t, t+v, \sum p_i+v\). The first and fourth must be tight. Slack in the second forces \(c=d=0\) and tightness in the third, since otherwise \(t=0,v>k\). Thus \(E_0\) has rows one, two and four tight, while \(E_1\) has rows one, three and four tight with \(c=d=0\). Feasibility is always understood. Both alternatives protect every used coordinate.

Write \(b_i=|B_i|, e_j=|E_j|, I=|B_0\cap B_1|, J=|E_0\cap E_1|\) for integer counts. Then
\[
\begin{aligned}
 b_0&=(k+1)^3-\binom{k+2}{3},& b_1&=\binom{k+4}{4},& I&=\binom{k+2}{2},\\
 e_0&=\binom{k+6}{6},& e_1&=\frac{(k+1)(k+2)(k+3)(3k+4)}{24},& J&=\binom{k+3}{3}.
\end{aligned}
\]
For B, remove triples of sum below \(k\) from the cube or split \(k\) into five parts. For \(E_0\), the seven variables \(b,c,d,p_1,p_2,p_3,t-\sum p_i\) are nonnegative and sum to \(k\). For \(E_1\), choose \(0\le a\le t\le k\) and split \(t=\sum p_i\). The intersection requires \(a=t\). These give the displayed counts. Put \(B=b_0+b_1-I\), \(E=e_0+e_1-J\) and \(R=GBE\).

**Lemma 1.** Every optimum family lies in some \(F_{ij}=W\times B_i\times E_j\). Each of the four products is itself an optimum family. The following table lists all coordinates of price two for one realization. All other prices are one.

| Index | Types priced at two | Minimum cost |
|:--|:--|--:|
| 00 | 106, 113, 117 | \(20k\) |
| 01 | 106, 113, 120 | \(20k\) |
| 10 | 100, 102, 104, 106, 113, 117 | \(21k\) |
| 11 | 100, 102, 104, 106, 113, 120 | \(21k\) |

*Proof.* Average the optimal integer designs. Integrality makes this a continuous optimum. The tight-row argument places the average in one of the four products. Every tight row and every zero there holds for all the averaged designs. Conversely, the B costs in the table sum the three pair rows plus \(h\), or all four rows. In E the costs sum rows one, two and four, or rows one, three and four plus \(c+d\). In A, C and D the costs sum all rows. Equality gives precisely the products claimed.

## 3. Maximum coverage for every budget

**Theorem 1.** The maximum sizes are
\[
\begin{aligned}
 U_1&=G\max(b_0,b_1)e_0,\\
 U_2/G&=\begin{cases}b_0e_0+b_1e_1-IJ&k=1,\\ b_0E&k=2,3,\\ Be_0&k\ge4,\end{cases}\\
 U_3&=R-G(\min(b_0,b_1)-I)(e_1-J),\qquad U_4=R.
\end{aligned}
\]
Among the four maximal families the complete list of winning selections is below. A comma joins selected indices. At \(k=1\) either choice of \(j\) is allowed independently in each column.

| Distance | One | Two | Three | Four |
|:--|:--|:--|:--|:--|
| 1 | \(0j\) | 00,11 or 01,10 | \(00,01,1j\) | all |
| 2–3 | 00 | 00,01 | 00,01,10 | all |
| 4–12 | 00 | 00,10 | 00,01,10 | all |
| 13 and up | 10 | 00,10 | 00,10,11 | all |

*Proof.* Enlarge each chosen family by Lemma 1. Every product has private points, meaning points in no other product, since both local differences on either axis are nonempty. Adding an unchosen product strictly increases coverage. Thus all selected products must be distinct at a maximum. For a triple the missing designs are exactly the omitted product's private points. For the single and triple comparisons use
\[
 b_1-b_0=k(k+1)(k^2-11k-14)/24,\qquad
 e_0-e_1=k(k-1)(k+1)(k+2)(k+3)(k+16)/720.
\]
For pairs, divide out \(G\). The six possible sizes are given in column order below.

|k|\(b_0E\)|\(b_1E\)|\(Be_0\)|\(Be_1\)|\(D_+\)|\(D_-\)|
|--:|--:|--:|--:|--:|--:|--:|
| 1 | 70 | 50 | 63 | 63 | 72 | 72 |
| 2 | 989 | 645 | 896 | 800 | 959 | 935 |
| 3 | 6966 | 4515 | 6636 | 5135 | 6611 | 6250 |

Here \(D_+=b_0e_0+b_1e_1-IJ\) and \(D_-=b_0e_1+b_1e_0-IJ\). For \(k\ge4\) compare \(Be_0\) with the five alternatives. Each difference is a polynomial of degree at most ten. In competitor order \(b_0E,b_1E,Be_1,D_+,D_-\), its forward differences of orders zero through ten at four are the following rows. The rows are split after order five for readability.
\[
\begin{array}{rrrrrr}
525&9975&39207&86793&125601&124920\\
11550&35910&76566&115794&125880&98025\\
11200&44856&115766&204386&254268&225160\\
2275&13895&43435&87059&120349&117890\\
4725&22225&59899&104895&125123&102920
\end{array}
\quad
\begin{array}{rrrrr}
86510&41209&12950&2436&210\\
53485&19453&4242&420&0\\
141016&60921&17220&2856&210\\
82000&39704&12740&2436&210\\
57570&20923&4452&420&0
\end{array}
\]
Each entry follows by successive subtraction from the displayed polynomials at 4 through 14. The Newton basis \(\binom{k-4}{j}\) is nonnegative and every constant is positive. This proves the strict comparison for all larger integers as well.

**Corollary 1.** The best one-, two-, three- and four-family selections can be nested at every fixed distance. As \(k\to\infty\) the fractions missed by one, two and three optimal prices are respectively asymptotic to \(20/k,90/k^2,1800/k^3\).

*Proof.* Read the nesting from the table, starting at distance one with 00, then adding 11, 01 and 10. For \(k\ge13\) put \(x=(b_0-I)/B\) and \(y=(e_1-J)/E\). The missed fractions are \(x+y-xy,y,xy\). Leading terms give \(x\sim20/k\) and \(y\sim90/k^2\).

| \(k\) | \(U_1\) | \(U_2\) | \(U_3\) | \(U_4\) |
|--:|--:|--:|--:|--:|
| 1 | 588 | 864 | 1,008 | 1,080 |
| 2 | 34,776 | 53,406 | 67,014 | 74,304 |
| 3 | 725,760 | 1,114,560 | 1,450,560 | 1,630,560 |
| 4 | 8,268,750 | 12,600,000 | 16,734,375 | 18,900,000 |

## 4. When is the maximizing collection unique?

**Theorem 2.** For every \(k\ge2\) and each \(r=1,2,3,4\), the maximizing unordered collection of optimum families is unique and consists of the full products in Theorem 1. At \(k=1\), the numbers of maximizing collections for successive \(r\) are
\[
 2,\quad 2,\quad 432,\quad 46,656.
\]
With prices restricted to one and two, the corresponding numbers of distinct family collections are \(2,2,18,81\).

*Proof for distances at least two.* Enlarge any maximizing collection as in Lemma 1. Its union cannot grow, and every chosen product must supply all its private points through its own original family. Fix such a product and a private unit design \(u\) in it. For every unit vertex \(v\) of the same product, both
\[
 ku\quad\text{and}\quad (k-1)u+v
\]
are private at distance \(k\). Indeed, for each other product some defining equality fails at \(u\) with positive slack, and the slack at \(v\) is nonnegative. The coefficient of \(u\) is positive. Equal costs of the two designs force \(w\cdot v=w\cdot u\). All vertices therefore tie. Integrality and scaling show that the original family is the entire product. The unique selections now follow from Theorem 1.

*Unit distance.* Every original family factors over the components. To contain the private points of its product it must contain all of \(W\), and in each local factor it must contain all unit choices exclusive to that factor. We now list the possible restrictions on the shared choices. Here a letter denoting a local coordinate also labels the corresponding type. Braces indicate sets of types.

In \(B_0\), the four exclusive triples are the all-even choice from the three pairs and the three choices with exactly one odd partner. Tying them forces equal prices within each pair, hence all of \(B_0\). In \(B_1\), the exclusive choices use all three odd partners with either 84 or 98. Their prices on 84 and 98 must coincide, say at \(y\). Each even-minus-odd price difference must be at least \(y\). Equality includes that pair's shared choice. Any subset of the three shared choices is possible, giving eight options. For binary prices all three differences must equal one, so only the full factor is possible.

In E the shared unit choices are \(Q=\{b,v\}\) and \(P_i=\{a,t,p_i\}\) for \(i=1,2,3\). The exclusive choices of \(E_0\) are \(\{a,c,v\},\{a,d,v\},\{a,t,v\}\). Those of \(E_1\) are \(\{b,t,p_i\}\). In the following conditions the letters stand for **prices** on these types, independently for each family.

- For \(E_0\), one needs \(c=d=t, b\ge a+t, p_i\ge v\). Equality in the last two comparisons includes \(Q\) and the respective \(P_i\).
- For \(E_1\), one needs \(p_i=p, a\ge b, v\ge t+p\). Equality in \(a\ge b\) includes all three \(P_i\) together. Equality in \(v\ge t+p\) includes \(Q\).

Comparing the ten unit costs gives these conditions. The opposite exclusive choices are strictly more expensive by positivity. For example in \(E_0\) the difference for \(\{b,t,p_i\}\) is \(b-a+p_i-v>0\). Every indicated subset is attainable. In \(E_0\) take \(a=c=d=t=v=1\), then \(b=2\) or 3 and \(p_i=1\) or 2. In \(E_1\) take \(b=c=d=t=p=1\), then \(a=1\) or 2 and \(v=2\) or 3. Similarly in \(B_1\) use \(y=1\), odd prices one and even prices two or three.

For a fixed B index with both E indices selected, the two E factors must together include all four shared choices, as seen on the exclusive B choices. There are three ways to include \(Q\) on at least one side. There are nine ways to cover the triple: eight subsets on the first side if the second includes it, and one if it does not. This gives 27 pairs. Binary prices force \(Q\) on both sides and allow all nine triple choices.

For a single family, or for the winning diagonal pairs, no restriction is possible. In a diagonal pair, fixing an exclusive choice on one axis forces coverage of the entire other factor. For a triple, the two \(B_0\) products cover the full \(B_0\) row. The remaining product must include its full E factor but may choose any of eight \(B_1\) restrictions. The total is \(2\cdot27\cdot8=432\). For all four, each row chooses its E pair independently, and each of the two \(B_1\) products chooses its B restriction independently. The shared B choices are already covered by the full \(B_0\) row. Thus the total is \(27^2\cdot8^2=46{,}656\). With binary prices these two answers become \(2\cdot9=18\) and \(9^2=81\). Private choices determine each member's index, so there is no ordering factor.

## 5. Counting actual price vectors

**Theorem 3.** Let \(H\ge1\) be an integer. Count unordered sets of \(r\) distinct price vectors in \(\{1,\ldots,H\}^{41}\) attaining \(U_r(k)\). No identification by scaling is made. Define
\[
\begin{aligned}
 T&=\binom H2,\quad S=\binom{H+1}{2}^{\!2},\quad Z=H^{16}T^2,\\
 A_0&=H^5,\quad A_1=T^2,\quad A_* =\sum_{s=1}^{H-1}\binom{s+1}{2}^{\!3},\\
 D_0&=HT,\quad D_1=H^3T,\\
 L&=\left[\binom{H+1}{3}^{\!2}-\binom H3^{\!2}\right]H^2(HS+HT).
\end{aligned}
\]
For \(k\ge2\), multiply \(ZA_iD_j\) over the winning indices \(ij\) in Theorem 1. At \(k=1\) the four answers in order are
\[
 ZA_0(D_0+D_1),\quad 2Z^2A_0A_1D_0D_1,\quad
 Z^3A_0^2A_*L(D_0+D_1),\quad Z^4A_0^2A_*^2L^2.
\]

*Proof.* The nine mandatory and six unused prices are arbitrary. The A pair must tie. For C the shared price equals the sum of the other two. For D the prices on 112 and 114 agree and their common price plus the price on 111 gives the price on 113. Hence the common contribution is \(Z\).

For full \(B_0\) each pair ties and 84 and 98 are free. For full \(B_1\) all differences equal \(y\), giving \(\sum_y(H-y)^3=T^2\). When any restriction is allowed, each pair has \(\binom{H-y+1}{2}\) choices, giving \(A_*\). The full E equalities above give \(D_0\) and \(D_1\). These unit price tests suffice at all distances for a full factor because its vertices scale by \(k\).

For an E pair covering the shared choices, the two comparisons for \(Q\) use disjoint triples of prices in different vectors. Each has \(\binom{H+1}{3}\) weak solutions and \(\binom H3\) strict ones. Subtract the case of two strict inequalities. The free prices \(c,d\) on the second side give \(H^2\). When the second side includes all \(P_i\), its equal prices \(a=b\) have \(H\) choices and the first side has \(\sum_{v=1}^H(H-v+1)^3=S\) choices. Otherwise \(a>b\) has \(T\) choices and all first-side \(p_i=v\), giving \(H\) choices. This proves \(L\). Multiplication according to the cases of Theorem 2 finishes the count.

**Corollary 2.** With \(H=2\) the number of four-vector covers is \(25\cdot2^{82}\) at distance one and \(2^{82}\) at each distance at least two. Exactly the latter sets work simultaneously for every positive distance.

*Proof.* Substitute \((Z,A_0,A_1,A_*,D_0,D_1,L)=(2^{16},32,1,1,2,8,80)\). A cover at distance two must expose the four full products. Their price equalities are independent of distance, including distance one.

\newpage

## 6. Rank 78 and fixed pools on 191 arms

**Theorem 4.** \(K(78)=2{,}821=K(77)+36\). We use the interior backward-span error convention of [1, Section 6] and [2, Section 7]. Of the \(2m-3\) spans, the last \(r\) in reverse order must have strict ranks one through \(r\) by decreasing absolute error. The threshold is the least odd arm count from which this continues at every larger odd count. Direct sums and moments agree on 19,705 spans at odd counts 2,813 through 2,825. At 2,819 arms, span 2,738 has rank 79 and span 2 rank 78. At 2,821 arms, span 2,740 has rank 78 and span 2 rank 79.

*Certificate.* Apply the polynomial construction of [1,2] with \(m\ge1410, q=77, s=d+3, p=2m-s, w=4m-s\) for span \(d\). Write the signed error as \(E_p=U_s/(4mw^4)-N/B'\), where \(B'=s(s-1)(s-2)\binom{2m}{s}\). The exact numerator rules are in the functions error and rows of ray78.mjs. Put
\[
 L_p=(2m+p)^4(2m)_{\underline{p+3}},\qquad P_p=4mL_pE_p .
\]
For \(0\le p<77\) the reduced numerator and denominator of \(E_p-E_{p+1}\) have nonnegative coefficients in \(m-1410\) and positive constant terms. For the remaining comparisons take coefficient \(j\) in the \(\binom mj\) basis of
\[
 (2m-s)_{\underline{77}}[P_{77} w^4 B'\pm L_{77}(U_s B'-4mw^4 N)].
\]
Set \(a=2j-s, b=s-j, \nu=166\). In the large-domain tables multiply this coefficient by
\[
 2^{2\nu}(b+\nu)!a!(j-1)_{\underline{\nu+3}}/(2^a j!).
\]
The degree bound is \(3\nu+6=504\). The two bases \((0,600),(1200,-166)\) cover the support for \(s\ge2398\). The four triangular Newton tables have 127,765 entries each, or 511,060 in total. In base order, plus before minus, positive counts are 90,948, 90,522, 122,748, 122,670. Zero counts are 36,817, 37,243, 5,017, 5,095. No coefficient is negative.

At \(b=600\) the first positive horizontal orders are 77 and 78, with positivity checked through 79. For the plus sign choose \(a=77\) for odd \(s\) and 78 for even \(s\). For minus choose 79 for odd \(s\) and 78 for even \(s\). These yield \(j=(s+a)/2\le m\) respectively for \(p\ge77\) and \(p>77\), giving a positive term. For \(4\le s\le2397\), all 4,788 signed rows have nonnegative coefficients in the checked basis and positive base values. Of these, 1,330 require translation to \(\max(1410,\lceil(s+77)/2\rceil)\). The plus sign at equality gives \(E_{77}>0\). Both signs imply \(E_{77}>|E_p|\) for \(p>77\). The adjacent comparisons and the preceding failure prove leastness.

**Theorem 5.** For any starting leaf \(b\) and each of the \(2^{36099}\) fixed optional-arc pools on 191 arms, the shortest length is 96. Put \(C=190!/2^{95}\). The shortest-chain count is
\[
N_b(S)=3C+\sum_{(u,v)\in S}w((u-b)\bmod191,(v-b)\bmod191).
\]
The graph has a directed rim and both centre arcs at each leaf. Optional arcs are the remaining directed distinct-leaf arcs, numbering \(191\cdot189=36{,}099\). A state is an inclusion-minimal strongly connected spanning subgraph. A step deletes at most two arcs with simultaneous additions allowed. Start at the rim with both centre arcs at \(b\) and end at the bidirectional star.

*Proof.* Removing the rim requires at least 96 steps, attained by the empty pool [5]. The one remaining deletion slot permits at most one optional arc, used in one consecutive interval. The empty contribution is \(3C\). Classify all other shortest chains by that arc and rotate both endpoints. The weight \(w\) is the sum of the timing contributions in TIMING191.md. In particular \(w(0,2)=2\cdot188!/2^{95}=C/17955\). There are 753 profiles of 4,560 time pairs each, comprising 3,433,680 integers. Direct expansion and separate decoding agree on 164,611,440 labelled bins, with 160,097,419 positive and 4,514,021 zero. All 22 partition digests and the complete digest agree. The last partition contains tails 189 and 190.

\newpage

## 7. Verification scope

The separate checker reconstructs the 22 rows from the supplied class answers. It enumerates 2,699,698 local candidate vectors at distances one through four. It identifies local optimum families by common tight rows and zeros, and separately scans 355,178 local price vectors over bounds one through four. It tests 273,440 candidate family collections after the private-point reduction. All 1,705,944 global designs across distances one through three are enumerated. A separate count from membership cells checks 1,200 union values at distances one through eighty.

For the local check, take a nonempty subset of unit vertices, fix their common zero coordinates and impose their common tight rows. Retain the subset if it contains every unit vertex satisfying these equalities and every nonzero column is protected by a common tight row. Indeed, summing the common rows and charging the fixed zeros separately exposes this bounded face with strictly positive prices. Conversely the average of an optimum family has exactly its common active constraints. The minimal face containing the average is therefore the optimum face. This gives 3, 51, 3, 7 and 155 local families in A through E. Enumeration with prices one through three gives the same families.

The catalogue gives all fifteen nonempty unions of maximal families at each stored distance. The price count is for vectors on labelled types. In particular, changing a price on a type absent from all minimal rows still changes the price vector. The count of family collections ignores that change.

The original 70-history input and the general rank and timing constructions are inherited. Finite enumeration supplements the proofs. The results concern fixed designs on this full repertoire. Adaptive observations and varying prices are outside their scope. All checks are author-side. Independent verification remains pending.

## References

1. Okino, K. (2026). Generative Structural Theory v2.127 — All Irredundant Fixed Interval Designs, Exact Counts by Length, a Sharp Cover by Four Binary Price Vectors, and Shortest-Chain Counts for Every 189-Arm Pool. Zenodo. DOI 10.5281/zenodo.24891458
2. Okino, K. (2026). Generative Structural Theory v2.126 — All Positive-Cost Optimal Fixed Interval Designs, a Sharp Three-Price Realization Theorem, and Shortest-Chain Counts for Every 187-Arm Pool. Zenodo. DOI 10.5281/zenodo.24891431
3. Okino, K. (2026). Generative Structural Theory v2.125 — Shortest Fixed Interval Designs in All 302,818,560 Separating Repertoires, Decomposition into Minimum Repertoires, and Shortest-Chain Counts for Every 185-Arm Pool. Zenodo. DOI 10.5281/zenodo.24891397
4. Okino, K. (2026). Generative Structural Theory v2.123 — All 302,818,560 Separating Interval Repertoires, Optimal First Queries in 289,259,520 Repertoires at Every Error Budget, and Shortest-Chain Counts for Every 181-Arm Pool. Zenodo. DOI 10.5281/zenodo.24863839
5. Okino, K. (2026). Generative Structural Theory v2.37. Counting Shortest Chains on Odd Unit-Arm Stars, with Exact Weights for Seven and Nine Arms. Zenodo. DOI 10.5281/zenodo.24575476

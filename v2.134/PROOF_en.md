# Generative Structural Theory v2.134

## Growing Coverage Lotteries One Ticket at a Time: 768 Append-Only Blocks, Nine Rewrites, a Unique Set of Six Orders, and Shortest-Chain Counts for Every 203-Arm Pool

Koji Okino · SD Lab LLC  
ORCID 0009-0003-9273-9813 · December 9, 2026  
DOI 10.5281/zenodo.24981736 · Preprint · CC BY 4.0

### Abstract

An equally likely ticket specifies the order in which to add four price settings. We require the best simultaneous coverage guarantees at every ticket count while adding tickets one at a time. With no changes to old tickets, every infinite optimal sequence is a free concatenation of exactly 768 blocks of length 33. At 33m tickets, exactly (m+1)(3m+2)/2 optimal allocations are reachable without changes, and the minimum number of rewrites for any other terminal allocation is explicit. If the support must also be smallest at every count, nine rewrites suffice for the entire infinite sequence. A unique set of six orders permits this optimum. We determine the complete tradeoff between rewrites and support excess, its sharp starting count 26, the optimum at every stopping count, and exact path counts. These results concern permutations of four full maximal families in a fixed interval-identification experiment. We also establish K(84)=3,039 and count shortest chains for every fixed optional-arc pool on 203 arms.

## 1. A growing lottery

The experiment of [1-3] has 70 compatible continued-fraction histories, 42 observational classes and 41 interval query types. A trusted indexed increment tail fixes the denominator at 1,003,944. Each query returns both interval endpoints as one symbol. A fixed design assigns integer multiplicities to query types. At distance \(k=2e+u+1\), every pair of classes must differ in at least k readings to tolerate e substitutions and u marked erasures.

For a positive price vector w, let \(F_k(w)\) contain all minimum-cost designs, including ties. For a set T of r price settings, let \(C_T(k)\) be the cardinality of their union, and let \(U_r(k)\) be its maximum over all such sets. Success means \(C_T(k)/U_r(k)\ge\rho\), including equality. Write
\[
 P_r(\rho)=\sup_\lambda\inf_{k\ge1}\Pr_{T\sim\lambda}\{C_T(k)/U_r(k)\ge\rho\}.
\]
This benchmark knows the target but not the distance, and has no ticket constraint. A ticket law \(\mu\) is a uniform lottery on n tickets, each carrying a permutation of the four maximal families. Its first r entries give an unordered set with law \(\mu_r\). Its stage-r factor is
\[
 f_r(\mu)=\inf_{0<\rho\le1,\ k\ge1}
 \frac{\Pr_{T\sim\mu_r}\{C_T(k)/U_r(k)\ge\rho\}}{P_r(\rho)}.
\]
Both test parameters are fixed independently of the realized draw. One ticket determines all four prefixes. The four stages within a draw are distinct from the successive ticket counts n.

In [1], allocations could be chosen separately at each n. Here we start empty and add one ticket per step. Every allocation must attain all four optimal factors of [1]. Writing the new ticket is free. Changing one old ticket costs one; changing it again at a later step costs another one. A fixed catalogue may be available throughout, while its support at a given step is a subset.

For allocations x and y with \(|y|=|x|+1\), the minimum transition cost is
\[
 c(x,y)=\sum_o(x_o-y_o)_+
       =\frac{\|x-y\|_1-1}{2}.
\]
Keep every ticket that can remain, rewrite each surplus old ticket into a deficit type, and fill the final deficit with the new ticket. This proves attainment of the formula. A path counts allocation vectors, not physical ticket labels or matchings of rewrites.

Let s(n) be the smallest support at n. Up to a horizon H, let E be cumulative rewrites, D the number of steps with support greater than s(n), and B the sum of support excesses. Thus \(D\le B\). All three count only growth steps, and all four factors remain optimal throughout.

## 2. Seven counts and a finite reduction

Write A=00, B=01, C=10, D=11 for the four maximal families of [1]. The following table fixes the numbering used in the supplementary words and schedules.

| No. | Order | First letter | First pair | First triple |
|:--|:--|:--|:--|:--|
| 1 | ABCD | A | AB | ABC |
| 2 | ACBD | A | AC | ABC |
| 3 | ACDB | A | AC | ACD |
| 4 | ADCB | A | AD | ACD |
| 5 | CABD | C | AC | ABC |
| 6 | CADB | C | AC | ACD |
| 7 | CBAD | C | BC | ABC |

For n tickets set
\[
 a=\lfloor2n/3\rfloor,\qquad
 b=\max\{j\in\mathbb Z_{\ge0}:j+\lceil j/2\rceil+\lceil j/3\rceil\le n\}.
\]
By [1, Lemma 1 and Theorem 1], the four optimum factors are \((a/n,b/n,a/n,1)\). Count, in order, tickets whose prefixes are C, A, AC, AB, AD or BC, ABC, and ACD. Simultaneous optimality is equivalent to coordinatewise domination of
\[
 M(n)=(a,\lceil a/2\rceil,b,\lceil b/2\rceil,\lceil b/3\rceil,a,\lceil a/2\rceil).
\]
Use M(0)=0. Then
\[
 M(n+33)=M(n)+(22,11,18,9,6,22,11).
\]
The unused capacities at the three stages are \((v,w,v)\), where
\[
 v=n-a-\lceil a/2\rceil\in\{0,1\},\quad
 w=n-b-\lceil b/2\rceil-\lceil b/3\rceil\in\{0,1,2\}.
\]

Exactly the seven displayed orders contribute to one counted event at every stage. Each other order is dominated in its seven contributions by a displayed order. Fix one such map, and fix every displayed order. Applying it to every allocation preserves optimality and cannot increase support. It also cannot increase transition cost: aggregation of coordinates cannot increase the sum of their positive differences. Consequently every cost or Pareto lower bound can be proved using only seven coordinates. The 17 explicit images are in `data/growth134.json`. Counts of paths and uniqueness of catalogues always refer to the original 24 orders.

The minimum support, inherited from [1], is as follows.

| s(n) | Ticket counts n |
|:--|:--|
| 1 | 1 |
| 2 | 2 |
| 3 | 3, 4, 5, 7 |
| 4 | 6, 8, 9, 10, 12, 13, 16, 18, 24 |
| 5 | All other positive integers |

The unique five-order catalogue permitting this support at every count is \(U=\{1,2,5,6,7\}\), when allocations may be reselected. For reproducible enumeration, an outside multiset has at most \(2v+w\le4\) tickets. Choose that multiset, distribute the remaining slack among the two, three and two stage categories, and solve the seven equations. If their residual right sides are \((c,s,z,y,d,r,t)\), put
\[
 S=s-y,\quad L=z-t-S,\quad J=t-S,\quad R_0=d-S.
\]
The seven multiplicities are
\[
 (y,p,\ell,u,L+2u+\ell,J+p,R_0+p+\ell),\qquad p+\ell+u=S.
\]
Keep exactly the nonnegative vectors. The outside multiset, slack and p, l, u are recovered from the law, so this is a bijection [1, Section 4]. It gives 3,002 laws in total at counts 1 through 33. A separate search over 24 columns gives the same layers.

## 3. All append-only sequences

**Theorem 1.** With support unrestricted, the infinite optimal append-only sequences are exactly the free concatenations of the 768 length-33 words described below. There are \(768^m\) valid sequences through 33m tickets, and every one extends infinitely.

At a multiple of 33, each stage's lower bounds sum to the ticket count. All seven counts therefore equal M, and no outside order occurs. Without rewrites, an outside ticket would survive to the next multiple of 33, so it cannot appear at an intermediate step either. The additive identity for M separates successive blocks.

Within one block all three capacities vanish at
\[
 0,3,6,8,11,14,15,17,21,26,30,32,33.
\]
Between consecutive such positions a and b, choose a word of length b-a on the seven orders. Each prefix of length i must contribute at least \(M(a+i)-M(a)\); the endpoint has equality. This makes the intervals independent. Their complete lists are:

| Positions | Allowed words |
|:--|:--|
| 1-3 | 167, 617 |
| 4-6 | 615 |
| 7-8 | 37, 45, 54, 73 |
| 9-11 | 516 |
| 12-14 | 716, 761 |
| 15 | 5 |
| 16-17 | 16, 61 |
| 18-21 | 7615 |
| 22-26 | 26716, 35716, 37516, 53716, 54516, 61545, 61573, 61726, 61735, 61753, 61762, 62716 |
| 27-30 | 5167 |
| 31-32 | 16, 61 |
| 33 | 5 |

Each list is checked by at most \(7^5\) words and the explicit inequalities. Their product is \(2\cdot4\cdot2\cdot2\cdot12\cdot2=768\). Concatenation proves the theorem, including completeness for infinite sequences.

For example, repeat `167615375167165167615357165167165`. The five-order alphabet is \(\{1,3,5,6,7\}\). Catalogue U omits both 3 and 4, making its first append-only failure occur at eight tickets. Rewrites remove that obstruction. The theorem does not assert extendibility at every other horizon: 9,216 valid prefixes exist at length 31, but only 768 continue through length 32.

## 4. Reaching a prescribed terminal allocation

At 33m tickets every optimal law has the form
\[
 (9m,p,\ell,u,5m+2u+\ell,9m+p,4m+p+\ell),
 \qquad p+\ell+u=2m,
\]
with nonnegative integer parameters. There are \((2m+1)(m+1)\) such laws. No minimum-support condition is imposed in this section.

**Theorem 2.** The minimum cumulative rewrite cost for this terminal law is
\[
 \boxed{\max(0,p-m)}.
\]
The number of append-only paths to it is
\[
 [X^pY^\ell Z^u]\bigl\{64(Y+Z)(2X+3Y+Z)\bigr\}^m.
\]
Consequently exactly \((m+1)(3m+2)/2\) terminal laws are append-only reachable, and their proportion among all optimal laws tends to 3/4.

**Counting.** Mark letters 2, 3 and 4 by X, Y and Z. The two nonconstant interval factors in Section 3 are \(2(Y+Z)\) and \(4X+6Y+2Z\); the remaining factors multiply to 16. This proves the coefficient formula. Its positive coefficients occur exactly at p at most m: the m first factors require at least m letters of types Y or Z, and this is sufficient. Summing \(2m-p+1\) over \(0\le p\le m\) gives the count.

| Tickets | All optimal terminal laws | Append-only reachable |
|:--|--:|--:|
| 33 | 6 | 5 |
| 66 | 15 | 12 |
| 99 | 28 | 22 |
| 132 | 45 | 35 |

**Lower bound.** The domination map fixes the terminal law, so seven coordinates suffice. Put \(F=\ell+u\). At positions 6 and 8 of block t, numbered from t=0, the fifth multiplicity is respectively
\[
 5t+1+\ell+2u,\qquad 5t+\ell+2u.
\]
If the two intervening steps cost e, its decrease is at most e, giving \(\Delta\ell+2\Delta u\ge1-e\). If \(\Delta u\le0\), then \(\Delta F\ge1-e\). Otherwise integrality gives \(\Delta u\ge1\), while \(\Delta\ell\ge-e\), with the same conclusion. At every remaining step F decreases by at most that step's rewrite cost. Summing gives \(F\ge m-E\). At the endpoint F=2m-p, hence \(E\ge p-m\).

**Attainment.** For p greater than m, use p-m blocks with terminal parameters (2,0,0). Each is produced with a single rewrite at position eight, as the explicit `fixed_success` path shows. In each of the remaining 2m-p blocks use one X and one Y or Z. These are append-only blocks and can realize the remaining l and u. The additive identity for M permits concatenation; one may rewrite only tickets of the current block. For p at most m, use the positive coefficient construction. Each step needs at most one rewrite.

Only two five-order alphabets permit append-only infinite growth: \(\{1,3,5,6,7\}\) and \(\{1,4,5,6,7\}\). At a 33m endpoint four coordinates are strictly positive, and support five requires all of p, l, u in a single coordinate. The p vertex is unreachable. The other two alphabets permit 192 and 64 words per block, respectively. This statement allows support larger than s(n) at small counts.

## 5. The full support-rewrite tradeoff

**Theorem 3.** For every H at least 26, and also for infinite growth, the Pareto-minimal pairs (E,D) are exactly
\[
 (0,9),\ (1,7),\ (2,5),\ (3,3),\ (4,2),\ (6,1),\ (9,0).
\]
The same assertion holds for (E,B). Every pair is attained within the same catalogue
\[
 \boxed{W=\{1,2,3,5,6,7\}}.
\]
At every step the witnesses use at most one rewrite and at most one unit of support excess. Both are zero from step 27 onward. The starting horizon 26 is sharp. At each such horizon, W is the unique six-order catalogue permitting the pair (9,0), and the smallest common catalogue for all seven pairs.

### A finite exact lower-bound certificate

Let \(\mathcal A_n\) be the set of seven-coordinate optimal laws at n. Set \(F_0(0)=\{(0,0)\}\). For each y in the next layer use
\[
 F_n(y)=\operatorname{Min}\bigcup_{x\in\mathcal A_{n-1}}
 \{(e+c(x,y),d+\mathbf1_{\lvert\operatorname{supp}y\rvert>s(n)}):(e,d)\in F_{n-1}(x)\}.
\]
Here Min removes a pair only if another pair is no larger in both coordinates and smaller in at least one. Induction proves exactness, since future costs depend only on the current allocation. The explicit enumeration in Section 2 specifies each finite layer without an optimization oracle. Taking Min over all endpoints gives the following decisive last layers.

| H | Pareto pairs (E,D) |
|:--|:--|
| 24 | (0,9), (1,7), (2,5), (3,3), (4,2), (5,1), (7,0) |
| 25 | (0,9), (1,7), (2,5), (3,3), (4,2), (6,1), (8,0) |
| 26 | (0,9), (1,7), (2,5), (3,3), (4,2), (6,1), (9,0) |

The recurrence and the layer enumerator form a finite computational certificate. The 33 frontiers are supplied, and a second calculation directly on all 24 columns reproduces them. Every longer path has a prefix of length 26, so no later horizon improves the lower bounds. At 25 the pair (8,0) is possible, proving sharpness of 26.

### Infinite attainment and uniqueness

Repeat the recurrence within W, retaining only transitions of cost at most one and allocations of excess at most one. At the single terminal law
\[
 V=(9,0,2,0,7,9,6)
\]
all seven pairs occur at 33. The seven full paths are in `data/schedules134.csv`. Their optimality already at 26 forces no extra cost or excess from 27 through 33. Append any V-type block of Section 3 thereafter. Its alphabet has five orders, all already present in V; support remains five, which equals s(n) for all n at least 25. This proves attainment for every H and for infinite growth. Since D is at most B, and the witnesses have B=D, the same frontier holds for total excess B.

The unique minimum-support laws at six and eight have supports \(\{1,5,6,7\}\) and \(\{1,2,6,7\}\); their union forces U. There are 19 possible sixth orders. Bijection-based and raw 24-column calculations agree on all 627 costs through 33. At every horizon from 26 through 33, ACDB costs nine and each other addition costs eleven; `data/catalogues134.csv` lists all 152 values. The lower bound eleven at 26 excludes every other catalogue at all later horizons, while W keeps nine forever. This proves uniqueness separately for every H at least 26 and for infinite growth. Since U cannot attain (9,0), six is also the smallest common catalogue size.

## 6. Every stopping count and exact path counts

**Theorem 4.** If minimum support is required at every step and all 24 orders are allowed, the least cumulative rewrite cost at any positive horizon H is
\[
 E_*(H)=\#\{n\le H:n\in\{7,10,12,16,18,19,24,25,26\}\}.
\]
One infinite path attains this value simultaneously at every H. Its first 33 steps are labelled `free_minimum` in the schedules; append V-type blocks thereafter.

To prove this, restrict the recurrence in Section 5 to minimum support. The minimum costs through 33 increase precisely at the nine stated counts. Retain transitions whose cost is the increment of this minimum. A path to V survives all 33 layers. Section 5 supplies the continuation and the all-horizon lower bound.

The displayed rewrite times refer to `free_minimum`. The separately supplied Pareto witness labelled `9,0` also costs nine but rewrites at step nine instead of step ten, among other differences. It need not minimize cost at every intermediate stopping count. Total-horizon optimality and simultaneous prefix optimality are different assertions.

If the catalogue is fixed to U, requiring minimum support gives
\[
 E_U(H)=\#\{n\le H:n\in\{7,10,12,14,16,18,19,20,24,25,26\}\}
       +\#\{t\ge1:33t+8\le H\}.
\]
If only the four factors are required within U, the minimum is
\[
 E_U^{\rm factor}(H)=\left\lfloor\frac{H+25}{33}\right\rfloor.
\]
The initial lower bounds follow from the finite recurrence. At every later block's positions six and eight, order 5 must fall by one because orders 3 and 4 are absent. Each such interval therefore costs at least one. The `fixed_minimum` initial block followed by `fixed_success` blocks attains the first formula. Repeating `fixed_success` from the start attains the second.

### How many minimum-cost paths?

The following counts use all 24 orders, require minimum support at every step, and minimize cost separately for each terminal law at 33. The last column additionally requires the globally smallest cost at every prefix.

| Terminal support | Cost | Paths | At most one rewrite per step | Every prefix optimal |
|:--|--:|--:|--:|--:|
| 14567 | 10 | 36 | 0 | 0 |
| 13567 | 9 | 36 | 12 | 4 |
| 12567 | 9 | 36 | 12 | 4 |

For each endpoint, sum the counts of all predecessors attaining its best cost. For the fourth column retain edges of cost at most one; for the fifth require the predecessor also to attain that layer's global minimum. The separate 24-column calculation reproduces all entries.

For m at least two, a path through 33m with total cost nine has spent all its rewrites by 33. Minimum support is then five forever. It cannot introduce a sixth order without deleting a previous one. Support 12567 cannot pass the next block's position eight without a rewrite. Support 13567 has 192 append-only blocks and always ends at the corresponding multiple of V. Hence the three counts through 33m are, respectively,
\[
 \boxed{36\cdot192^{m-1},\qquad12\cdot192^{m-1},\qquad4\cdot192^{m-1}}.
\]
At 66 tickets these counts are 6,912, 2,304 and 768, respectively. These count allocation sequences. Individual ticket identities are not distinguished.

## 7. Persistent rank 84

**Theorem 5.** In the separate error-ranking problem of [1], \(K(84)=3{,}039=K(83)+36\). On \(2m+1\) arms, rank the interior backward spans \(1\le d\le2m-3\) by decreasing absolute error. K(r) is the least odd arm count from which the last r spans in reverse order have strict ranks 1 through r at every odd count.

Direct binomial sums and a moment calculation agree at all 21,245 spans across the seven odd sizes 3,033 through 3,045. At 3,037 arms, span 2,950 ranks 85th and span two ranks 84th. At 3,039 arms, span 2,952 ranks 84th and span two ranks 85th. Thus the smaller size fails; persistence requires an all-larger-count argument.

### A polynomial certificate for every larger count

Take \(m\ge1519\), \(q=83\), \(s=d+3\), \(p=2m-s\), \(w=4m-s\). With falling factorials \((x)_t\), set
\[
 E_p=\frac{U_s}{4mw^4}-\frac{N_s}{B_s},\qquad
 B_s=s(s-1)(s-2)\binom{2m}{s},
\]
\[
 L_p=(2m+p)^4(2m)_{p+3},\qquad P_p=4mL_pE_p.
\]
RANK84.md defines the signed numerator N, U and the recurrence in full. For every \(0\le p<83\), the adjacent difference \(E_p-E_{p+1}\), after cancellation, has numerator and denominator with nonnegative coefficients in \(m-1519\) and strictly positive constants.

For the remaining spans, form both signs of
\[
 (2m-s)_{83}\left[P_{83}w^4B_s
       \ \pm\ L_{83}(U_sB_s-4mw^4N_s)\right].
\]
All clearing factors are positive for p at least 83. In the binomial basis \(\binom mj\), put \(a=2j-s\), \(b=s-j\) and \(\nu=178\). Supported coefficients have a at least zero and b at least minus 178. Multiply each coefficient by
\[
 \frac{2^{2\nu}(b+\nu)!a!(j-1)_{\nu+3}}{2^a j!}.
\]
On the two quadrants with bases (0,600) and (1200,-178), this is a positive scaling and yields a polynomial in a,b of total degree at most \(3\nu+6=540\). The supplement derives the degree bound from the binomial multiplication recurrence; it is not inferred from sample agreement.

If a is less than 1200 and b less than 600, then \(s=a+2b\le2397\). The two quadrants therefore cover every supported index for s at least 2398. Each triangular Newton table has 146,611 coefficients. All 586,444 coefficients in the four tables are nonnegative. Exact sign counts are in `data/ray84.json`.

On the edge b=600, the first positive horizontal orders are 83 for plus and 84 for minus; the consecutive orders through 85 are positive. For even and odd s, take respectively a=84,83 for plus, and a=84,85 for minus. They give b at least 600 and j at most m whenever p is at least 83 for plus, or strictly greater than 83 for minus. Thus a positive coefficient contributes in the required cases.

For \(4\le s\le2397\), all 4,788 signed rows have nonnegative coefficients after translation where needed. Exactly 1,433 rows require translation to
\[
 m_0=\max(1519,\lceil(s+83)/2\rceil)=1519,
\]
and every row has positive value at the base. Plus at equality proves \(E_{83}>0\); both signs prove \(E_{83}>|E_p|\) for p greater than 83. The adjacent inequalities and the failure at 3,037 complete the proof.

## 8. Shortest chains for every pool on 203 arms

**Theorem 6.** Label the leaves 0 through 202 on a directed rim, with both arcs between each leaf and the centre. Apart from rim arcs, there are 40,803 ordered pairs of distinct leaves available as optional arcs. For any starting leaf b and any of the \(2^{40803}\) fixed pools S, the shortest length is 102. Put \(C=202!/2^{101}\). The number of shortest chains is
\[
 N_b(S)=3C+\sum_{(u,v)\in S}
       w\big((u-b)\bmod203,(v-b)\bmod203\big).
\]
The table `data/arcs.tsv` supplies all weights w for start zero.

A state is an inclusion-minimal strongly connected spanning subgraph. A step deletes at most two arcs and may add arcs simultaneously. Start with the rim and the two centre arcs at b; end with the bidirectional star. Every original rim arc must be deleted, so 203 such arcs require at least 102 steps. The empty pool attains this length with 3C chains [4]. At length 102 there is only one deletion slot left after charging the original rim arcs. Any optional arc used must eventually be removed. At most one optional arc can therefore appear, for a single uninterrupted interval. State minimality depends on arcs present, not on unused members of the pool. This proves additivity. Rotating both endpoints proves the formula for every start.

The weight of an arc is the sum of 5,151 timing bins, one for each \(1\le i<j\le102\), where i introduces it and j removes it. TIMING203.md specializes the inherited exact timing formulas to this size. For example,
\[
 w(0,2)=2\cdot200!/2^{101}=C/20301.
\]
A singleton pool containing this arc, with start zero, has \((3+1/20301)C\) shortest chains.

| Family | Arcs | Profiles | Positive bins | Zero bins |
|:--|--:|--:|--:|--:|
| Start-incident | 402 | 201 | 20,402 | 2,050,300 |
| Forward | 20,100 | 200 | 103,515,000 | 20,100 |
| Interior backward | 19,900 | 199 | 100,495,000 | 2,009,900 |
| One boundary contact | 400 | 200 | 717,100 | 1,343,300 |
| Both contacts | 1 | 1 | 101 | 5,050 |
| Total | 40,803 | 801 | 204,747,603 | 5,428,650 |

The timing formulas and the compressed-table decoder agree entry by entry on 4,125,951 profile integers. Expansion from the formulas and expansion from a separate decoder produce identical byte counts, whole-stream SHA-256 and all 23 part SHA-256 values for the 210,176,253 labelled bins, including zeros. The logical text stream has 73,695,442,102 bytes including its header; it is hashed incrementally and is not retained as one file. Each part covers nine successive tails, except the final part, which covers 198 through 202. Each part is below the calculation limit.

The rotation check covers both endpoints for all 8,283,009 start-arc pairs. Pool evaluation treats repeated input arcs as a single member and rejects invalid arcs. It sums the weight table, without enumerating the power set.

## 9. Reproduction and scope

The finite ticket generator uses the bijection of [1]. The second implementation independently searches the 24 multiplicity columns, using the same mathematical seven-count constraints. It reproduces all 3,002 optimal laws at counts 1 through 33, the 33 Pareto frontiers, all 19 sixth-order candidates and the endpoint path counts. A direct append tree on all 24 orders agrees with the interval product on all 768 complete blocks. An additional calculation treats B directly, checks terminal recourse at all 21 endpoints for m=1,2, and checks the 66-ticket continuation counts. Endpoint convolution agrees through 132 tickets.

The extension to arbitrary n rests on the additive 33-ticket requirement vector, the zero-slack cuts, the explicit terminal-cost lower bound and the repeated witness blocks. The rank extension rests on the degree bounds and exact Newton coefficient signs. Finite sampling alone is not used to infer an infinite claim.

Run `python -B -X utf8 verify134.py` from a clean extraction. The default run includes the full rank certificate and both stream expansions. The `--quick` option omits those large reruns. The driver runs sequentially under a 27,500,000,000-byte limit. All rational comparisons and counting operations use exact arithmetic. A manifest, source lineage, source differences and execution records accompany the manuscript.

The maximal-family reduction, sharp factors, minimum-support formula, error convention and timing identities are inherited from the cited work. Uniqueness statements refer to catalogues of permutations of the four full maximal families. Path counts distinguish allocation sequences, not labelled physical tickets. These are author-side calculations sharing the problem specification; independent verification remains pending.

### References

1. Okino, K. (2026). Generative Structural Theory v2.133 - Equal-Ticket Coverage Lotteries, a Unique Set of Five Orders for Every Ticket Count, and Shortest-Chain Counts for Every 201-Arm Pool. Zenodo. DOI 10.5281/zenodo.24938456
2. Okino, K. (2026). Generative Structural Theory v2.132 - Target-Oblivious Coverage Lotteries, Sharp Guarantees with Five Nested Orders, and Shortest-Chain Counts for Every 199-Arm Pool. Zenodo. DOI 10.5281/zenodo.24938398
3. Okino, K. (2026). Generative Structural Theory v2.131 - Optimal Success Probabilities at Every Coverage Target, Minimum Nested Lotteries, and Shortest-Chain Counts for Every 197-Arm Pool. Zenodo. DOI 10.5281/zenodo.24938380
4. Okino, K. (2026). Generative Structural Theory v2.37 - Counting Shortest Chains on Odd Unit-Arm Stars, with Exact Weights for Seven and Nine Arms. Zenodo. DOI 10.5281/zenodo.24575476

# Generative Structural Theory v2.136

## Reconfiguring Optimal Coverage Lotteries at Every Ticket Count: Sharp One- and Two-Ticket Rewrite Bounds, a 33-Residue Classification of Serial Buffers, and Shortest-Chain Counts for Every 207-Arm Pool

Koji Okino · SD Lab LLC  
ORCID 0009-0003-9273-9813 · December 9, 2026  
DOI 10.5281/zenodo.24938496 · Preprint · CC BY 4.0

### Abstract

We determine how optimal equal-ticket coverage lotteries can be reconfigured at every positive ticket count, allowing all 24 orders of four fixed maximal price families. The least batch rewrite capacity is zero at the singleton counts three and six, one when the count is congruent to one modulo three, and two otherwise. If tickets may only be added or removed individually, every intermediate lottery must remain optimal at its current count, and the count must never fall below its initial value, the least extra capacity is classified by 33 residues. Apart from the singleton exceptions, the finite minima are two, three, five and six; twenty residues admit no finite connecting capacity. Nineteen have a state with no first addition, while residue 23 has a two-layer trap. At every count congruent to 14 modulo 33, an explicit pair at direct rewrite distance two needs six spare tickets and exactly twelve serial operations, even without an upper count bound. A sharp three-translate cover from 83 tickets lifts finite spanning certificates to all counts. Complete affine-type graphs and periodic potentials prove the serial lower bounds. We also prove \(K(86)=3{,}113\) and provide shortest-chain counts for every optional-arc pool on 207 arms. All computational checks are author-side.

## 1. Setting and two operation models

The preceding reconfiguration theorem [1] treats ticket counts divisible by 33. We now allow every positive integer count. The experiment, benchmark and price families are unchanged [1-3]. In the fixed experiment, 70 continued-fraction histories form 42 observational classes, with 41 interval query types and a trusted indexed increment tail fixing denominator 1,003,944. A fixed design assigns nonnegative integer multiplicities to the query types. Substitution and marked-erasure budgets e,u require separation distance k=2e+u+1. A positive price vector covers every minimum-cost design, including ties. Coverage with a fixed number of settings is normalized by its maximum at that distance.

The benchmark knows the coverage target when choosing its lottery but does not know the distance. The tested lottery knows neither. Target and distance are fixed independently of the draw. A ticket specifies a permutation of the four maximal families A=00, B=01, C=10 and D=11; its first r labels give the settings at stage r. We use their fixed representatives from [3]. Allocations count indistinguishable tickets of each order. All 24 permutations are allowed, including at intermediate states. The result does not classify reconfiguration on arbitrary price vectors.

For an order o, let h(o) be its seven zero-one prefix indicators, in the order
\[
 C,\quad A,\quad AC,\quad AB,\quad AD\text{ or }BC,\quad ABC,\quad ACD.
\]
The first two are first-label tests. Longer prefixes are tested as unordered sets. For an allocation x, put \(H(x)=\sum_o x_o h(o)\). Define
\[
 \alpha_N=\lfloor2N/3\rfloor,\qquad
 \beta_N=\max\{j\ge0:j+\lceil j/2\rceil+\lceil j/3\rceil\le N\},
\]
\[
 M(N)=(\alpha_N,\lceil\alpha_N/2\rceil,\beta_N,
 \lceil\beta_N/2\rceil,\lceil\beta_N/3\rceil,
 \alpha_N,\lceil\alpha_N/2\rceil).
\]
The inherited simultaneous optimality criterion is
\[
 \mathcal O_N=\{x\in\mathbb Z_{\ge0}^{24}:\textstyle\sum_o x_o=N,\ H(x)\ge M(N)\}.
\]
Indeed the four stage factors are
\[
 N^{-1}\bigl(\min(H_1,2H_2),\min(H_3,2H_4,3H_5),
                   \min(H_6,2H_7),N\bigr),
\]
and their separate sharp maxima, attained simultaneously [3], are
\[
 (\alpha_N/N,\beta_N/N,\alpha_N/N,1).
\]
Thus every occurrence of optimal below means optimal at the current ticket count.

For \(x,y\) in the same layer, define the direct rewrite cost
\[
 c(x,y)=\tfrac12\|x-y\|_1=\sum_o(x_o-y_o)_+.
\]
A batch edge of capacity B connects distinct members of O_N whose cost is at most B. Let \(B(N)\) be the least capacity making this graph connected, with \(B(N)=0\) for a singleton layer. Capacity is the maximum cost of one batch; it is not cumulative path cost.

A serial edge adds or removes one ticket. Fix a base count \(N\). For an integer R at least zero, the allowed layers are \(\mathcal O_N\) through \(\mathcal O_{N+R}\). Let \(R(N)\) be the least R for which all vertices of \(\mathcal O_N\) lie in one connected component of this layered graph. Intermediate layers need not be entirely connected. Set \(R(N)=\infty\) if no finite R works. The lower barrier N is part of this definition: removing a ticket from the initial layer is forbidden. R measures the simultaneous excess, not the total number of additions.

## 2. Sharp classifications

**Theorem 1 (batch rewrite capacity).** For every positive integer N,
\[
 \boxed{B(N)=\begin{cases}
 0,&N=3,6,\\
 1,&N\equiv1\pmod3,\\
 2,&\text{otherwise}.
 \end{cases}}
\]

**Theorem 2 (serial buffer).** At \(N=3,6\), \(R(N)=0\). At every other positive count, the following table gives the exact value. Residues use the convention 0 through 32.

| R(N) | Residues of N modulo 33 |
|:--|:--|
| 2 | 0, 3, 12, 21 |
| 3 | 11, 17, 26, 32 |
| 5 | 6, 8, 15, 30 |
| 6 | 14 |
| Infinity | 1, 2, 4, 5, 7, 9, 10, 13, 16, 18, 19, 20, 22, 23, 24, 25, 27, 28, 29, 31 |

Infinity asserts the existence of a disconnected pair for every finite buffer, not disconnection of every pair. There is no count with minimum buffer one or four. Six is a sharp uniform upper bound on the finite values. The singleton exceptions take precedence over the residue table.

**Theorem 3 (two rewrites versus twelve serial operations).** Order the seven core coordinates as
\[
 (ABCD,ACBD,ACDB,ADCB,CABD,CADB,CBAD).
\]
For \(N=33m+14\), \(m\ge0\), let
\[
 \begin{aligned}
 x_m&=(9m+4,0,2m+1,0,7m+2,9m+4,6m+3),\\
 y_m&=(9m+4,1,2m,0,7m+1,9m+5,6m+3),
 \end{aligned}
\]
with all other coordinates zero. Both allocations are optimal. Their direct rewrite cost is two, but any serial path satisfying the lower barrier requires at least six spare tickets and twelve operations. A path with six additions followed by six removals attains both bounds. The twelve-operation minimum remains valid without a prescribed upper count.

Consequently the exact serial cost 2c(x,y) proved for counts divisible by 33 in [1] does not extend to every count. The distinction is between endpoint rewrite cost and a path constrained to optimal intermediate layers.

## 3. Complete affine types and the induction cover

Define the side and middle slacks by
\[
 v_N=N-\alpha_N-\lceil\alpha_N/2\rceil,\qquad
 \sigma_N=N-\beta_N-\lceil\beta_N/2\rceil-\lceil\beta_N/3\rceil.
\]
Here \(v_N\in\{0,1\}\), \(\sigma_N\in\{0,1,2\}\), and \(v_N=1\) exactly when N is congruent to one modulo three. We reserve w for an allocation coordinate; sigma always denotes middle slack.

The seven orders in Theorem 3 contribute once in each of the three nontrivial stages. Every other order loses at least one contribution. Let eta be the multiset of these other orders. Its size is at most \(2v_N+\sigma_N\). This yields the following finite and exhaustive type construction.

First enumerate all multisets eta from the other 17 orders up to this size. If its stage losses are \(l_1,l_2,l_3\), require
\[
 l_1\le v_N,\qquad l_2\le\sigma_N,\qquad l_3\le v_N.
\]
Distribute the remaining stage slacks as weak compositions into two, three and two parts, respectively. If the resulting seven-vector of excesses is \(e\), subtract the seven contributions of eta from \(M(N)+e\). Denote the result by \((c,s,z,y,d,r,t)\). The general seven-core solution is
\[
 (y,p,\ell,w,L+2w+\ell,M+p,Q+p+\ell),\qquad p+\ell+w=S,
\]
where
\[
 S=s-y,\qquad L=z-t-S,\qquad M=t-S,\qquad Q=d-S.
\]
Retain exactly the nonnegative integer allocations. A type consists of eta and the three slack compositions. An allocation uniquely determines its external multiset and its count excesses, hence its type; the coordinates \(p,\ell,w\) then determine its core. This is the full-law representation of [3], also reconstructed by `check_reconfigure136.py` without importing the inherited enumerator.

| Side slack \(v_N\) | Middle slack \(\sigma_N\) | Affine types |
|--:|--:|--:|
| 0 | 0 | 1 |
| 0 | 1 | 4 |
| 0 | 2 | 10 |
| 1 | 0 | 28 |
| 1 | 1 | 127 |
| 1 | 2 | 341 |

These counts are before nonnegativity is imposed; a type can have no feasible allocation at a small count. `data/structure136.json` verifies all six totals across the 33 residues. The counts follow from the bounded multiset and weak-composition enumeration above, not from sampling large ticket counts.

The requirements satisfy
\[
 M(N+33)=M(N)+(22,11,18,9,6,22,11)=M(N)+M(33).
\]
For beta, the identity follows because adding six to j adds eleven to j+ceil(j/2)+ceil(j/3). For alpha it follows directly from its floor formula. All slacks and types are therefore periodic with period 33. At a fixed type the parameter shift is
\[
 (y,S,L,M,Q)\longmapsto(y+9,S+2,L+5,M+9,Q+4).
\]
Consider the three core allocations
\[
 \begin{aligned}
 t_\ell&=(9,0,2,0,7,9,6),\\
 t_p&=(9,2,0,0,5,11,6),\\
 t_w&=(9,0,0,2,9,9,4).
 \end{aligned}
\]
Each has 33 tickets and count vector exactly \(M(33)\).

**Lemma 1 (sharp three-translate cover).** For every N at least 83,
\[
 \mathcal O_N=(t_\ell+\mathcal O_{N-33})\cup
               (t_p+\mathcal O_{N-33})\cup
               (t_w+\mathcal O_{N-33}),
\]
and every two of these three sets intersect. The uniform threshold 83 is the least possible for these specified translations.

**Proof.** For every type at each of the 33 base counts 83 through 115, the saved finite table gives
\[
 y\ge9,\quad S\ge4,\quad L\ge5,\quad M\ge9,\quad Q\ge4.
\]
The minima across the entire table are (21,4,11,22,9). The positive parameter shifts extend these inequalities to every N at least 83. Since \(p+\ell+w=S\) is at least four, one of the three coordinates is at least two. Subtract its corresponding translation. That coordinate decreases by two and the type constants decrease by (9,2,5,9,4); the displayed bounds ensure every remaining coordinate is nonnegative. The remainder has total \(N-33\) and counts dominating \(M(N-33)\).

Conversely any member of \(\mathcal O_{N-33}\) plus any t_i belongs to \(\mathcal O_N\). To see a pairwise intersection, choose any type and set its two selected triangle coordinates to two and its third to S-4. The same bounds make this allocation feasible and permit either selected subtraction.

At \(N=82\) exactly three optimal allocations are uncovered. One is
\[
 \begin{aligned}
 23ABCD+ACBD+ACDB+ADBC+ADCB\\
 {}+17CABD+25CADB+13CBAD.
 \end{aligned}
\]
Its \(p,\ell,w\) coordinates all equal one, so none of the three translations can be subtracted. The seven inequalities verify its optimality directly. The three uncovered vectors are saved in `data/structure136.json`. Failure at 82 prevents every smaller uniform threshold. This proves the lemma. □

Adding the same t_i to every vertex of a batch path preserves every rewrite cost. Adding it to a serial path preserves each addition or removal and raises every layer by 33 without changing the excess above its base. Thus connectivity lifts from each translated copy, and pairwise intersections connect the copies. The required finite starting cases are only N=1 through 82. At those counts, the saved certificates contain 27,870 batch spanning edges and 1,914 serial edges connecting all required base vertices at the proposed finite buffers. The second implementation rebuilds every vertex from the inequalities and checks each edge and each connected component. Lemma 1 therefore proves the upper bounds for all counts by induction, rather than extrapolation from a finite scan.

## 4. Lower bounds for batch rewrites

Suppose N is not congruent to one modulo three. Then v_N=0. The first-stage and third-stage lower bounds each sum to N, so every ticket starts in A or C and ends in D or B, and all these margins are fixed. A one-ticket rewrite retaining optimality must preserve both the first and last labels of the rewritten ticket. Hence
\[
 J(x)=\#\{\text{tickets starting in A and ending in D}\}
\]
is invariant along every one-ticket path.

For each of the 22 residues not congruent to one modulo three, `data/induction136.json` gives two optimal allocations with different J values. Residue zero is represented there by 33. For residues three and six the first nontrivial witnesses are at 36 and 39. For every other residue the witnesses are at its representative between 1 and 33. Adding \(t_\ell\) increases J by nine in both endpoints, so the difference persists for all larger counts of the same residue. Thus these nonsingleton layers require capacity at least two.

At three tickets the sole allocation has one ticket of each order ABCD, CADB and CBAD. At six it has two ABCD, one CABD, two CADB and one CBAD. All other layers through 33 have at least two members; translating two distinct members by \(t_\ell\) proves the same for all later layers of those residues. The witnesses at 36 and 39 handle the two remaining residues. In particular, counts congruent to one modulo three require capacity at least one. Together with the induction upper bounds, this proves Theorem 1. □

## 5. The twenty residues with no finite serial buffer

For the nineteen residues
\[
 1,2,4,5,7,9,10,13,16,18,19,20,22,24,25,27,28,29,31,
\]
there is an optimal allocation to which no ticket can be added optimally. One explicit witness per residue is stored in `data/induction136.json`. For every witness the checker tries all 24 possible added orders and finds a violated count inequality. Translating by \(t_\ell\) preserves the difference between the current count vector and the next layer's requirements, so these witnesses extend to all positive counts of their residues. The lower barrier forbids a first removal. Each witness is consequently isolated in every allowed serial graph, irrespective of its upper count. Each base layer has another allocation, as established in Section 4.

Residue 23 requires a different argument. At 23 tickets, the allocation
\[
 x=6ABCD+2ADCB+7CABD+5CADB+2CBAD+CDAB
\]
is optimal. Both layers 23 and 24 have v_N=0. An addition from 23 to 24 must increase the first-C and third-ABC margins by one; the only possible added orders are CABD and CBAD. Their reverse removals are the only edges back. Therefore the number of CDAB tickets is invariant while the path stays in those two layers.

At layer 25 the three middle-stage requirements sum to 25. Every ticket must contribute in that stage, whereas CDAB contributes zero. No optimal allocation at 25 can contain CDAB. Starting from x, the path cannot reach 25 and is trapped in layers 23 and 24. It cannot reach an optimal 23-ticket allocation without CDAB, one of which is also provided in the certificate. Translating by \(m t_\ell\) preserves all three layer conditions and the CDAB count. The same trap exists at every N=33m+23.

These are obstructions under the specified lower barrier. Allowing counts below the initial N would define a different problem, to which these impossibility proofs do not apply.

## 6. Complete affine graphs for finite-buffer lower bounds

For each of the thirteen finite residues, we show that one less spare ticket than in Theorem 2 fails. Write \(\ell=S-p-w\) and embed the core vectors
\[
 U=(0,1,-1,0,-1,1,0),\qquad
 V=(0,0,-1,1,1,0,-1)
\]
in all 24 coordinates, with zeros outside the core. At a fixed type i and layer, the allocation has the form
\[
 x=B_i+pU+wV,
\]
where \(B_i\) is its \(p=w=0\) vector. \(B_i\) need not be nonnegative. At each relevant layer we retain every affine type from Section 3, even when it has no nonnegative state.

Here is the entire edge-enumeration rule. For every two consecutive layers, every ordered pair of their types i,j, and every order o among all 24, form
\[
 D=e_o+B_i-B_j.
\]
The ACBD coordinate of D is \(\Delta p\) and its ADCB coordinate is \(\Delta w\). Admit the edge if and only if all 24 coordinates satisfy
\[
 D=(\Delta p)U+(\Delta w)V.
\]
Record its type endpoints, both integer changes and order o. Reverse traversal negates both changes. No nonnegativity tests are imposed: this deliberately enlarges the graph. Every actual feasible serial edge is represented because its endpoint types are unique and its difference is exactly \(e_o\). This establishes completeness of the finite graph before potentials are used.

For residue r, let b be the proposed buffer minus one and take layers r through r+b, representing residue zero by 33. The certificate gives the component containing the selected base type and an integer potential \(\phi_i\). Every edge in the full enumerated graph is checked for component closure. On that component all edges satisfy
\[
 \phi_j-\phi_i=\Delta p,
\]
except for residue eight, where the right side is \(\Delta w\). Therefore \(p-\phi_i\), or \(w-\phi_i\) in the exception, is constant along every actual serial path staying in these layers. Two valid allocations of the selected base type differ by U, or V at residue eight; their invariants differ by one. They cannot be joined.

| Residue | Forbidden buffer b | Type vertices | All linear edges | Invariant coordinate |
|--:|--:|--:|--:|:--|
| 3 | 1 | 29 | 4 | p |
| 6 | 4 | 161 | 40 | p |
| 8 | 4 | 38 | 16 | w |
| 11 | 2 | 346 | 98 | p |
| 12 | 1 | 345 | 96 | p |
| 14 | 5 | 162 | 44 | p |
| 15 | 4 | 161 | 43 | p |
| 17 | 2 | 33 | 14 | p |
| 21 | 1 | 29 | 4 | p |
| 26 | 2 | 33 | 10 | p |
| 30 | 4 | 257 | 54 | p |
| 32 | 2 | 129 | 25 | p |
| 0 | 1 | 128 | 24 | p |

The table totals 472 edges. Type-vertex counts refer to the relaxed graphs, not counts of feasible allocations. At residues three and six, the witness pairs become feasible at 36 and 39; the periodic graph can still be constructed at three and six. All other witnesses are feasible at their stated representative.

After adding 33 to every layer, every \(B_i\) increases by the same \(t_\ell\). Thus \(B_i-B_j\), the full edge list and the potential equations remain unchanged. The two witnesses also translate by \(t_\ell\) and stay feasible. This proves the lower bounds at all counts of all thirteen residues. The nineteen dead-end families, the residue-23 trap and the upper-bound induction complete Theorem 2. □

The stored potentials alone would not prove a lower bound if edges had been omitted. The second implementation separately enumerates all external multisets, slack compositions, type pairs and orders by the rules above, and demands exact equality with the saved edge lists before checking any potential. The certificate is a finite, reproducible calculation coupled to the period identity; it does not assume that finite-count disconnection continues indefinitely.

## 7. A sharp twelve-operation example

At \(m=0\), the endpoints of Theorem 3 are \(B_0\) and \(B_0+U\) in the residue-14 certificate. They are feasible and their positive and negative differences each sum to two. A batch replacing ACDB and CABD by ACBD and CADB has cost two.

The following sequence is a serial realization. Each displayed order denotes one added or removed ticket.

| Operations | Excess after successive operations |
|:--|:--|
| +CABD, +ABCD, +CADB, +CBAD, +ACBD, +CADB | 1, 2, 3, 4, 5, 6 |
| -ACDB, -CABD, -CBAD, -ABCD, -CADB, -CABD | 5, 4, 3, 2, 1, 0 |

All thirteen allocations, including the initial one, are in `data/serial_example136.csv`. Substituting their seven counts verifies the appropriate M(n) at each step. Adding \(m t_\ell\) to every allocation preserves every step and its validity, proving the upper bound for all m.

The residue-14 invariant proves that the endpoints cannot be joined within layers N through N+5. Any serial path between them, even when no upper bound is specified, must therefore reach N+6 or higher. Starting and ending at N then requires at least six additions and six removals. The displayed path attains twelve operations and buffer six. This proves Theorem 3. □

## 8. Persistent rank 86

**Theorem 4.** In the error-ranking problem inherited from [1],
\[
 \boxed{K(86)=3{,}113=K(85)+36}.
\]
On \(2m+1\) arms, rank the interior backward spans \(1\le d\le2m-3\) by decreasing absolute error. \(K(r)\) is the least odd arm count from which the final r spans, in reverse order, have strict ranks 1 through r at every subsequent odd count. `RANK86.md` defines the signed error exactly and derives the certificate degree bounds.

Direct binomial sums and the separate moment calculation agree at all 21,763 spans across the seven odd sizes 3,107 through 3,119. At 3,111 arms, span 3,022 ranks 87th and span two ranks 86th. At 3,113, span 3,024 ranks 86th and span two ranks 87th. Thus the preceding size fails. A finite window alone does not establish persistence; the following coefficient certificate handles every larger count.

Set \(m\ge1556,\ q=85,\ s=d+3,\ p=2m-s\) and \(w=4m-s\). With U_s and N_s as defined in the supplement, write
\[
 E_p=\frac{U_s}{4mw^4}-\frac{N_s}{B_s},\qquad
 B_s=s(s-1)(s-2)\binom{2m}{s},
\]
\[
 L_p=(2m+p)^4(2m)_{p+3},\qquad P_p=4mL_pE_p.
\]
Here \((x)_t\) is a falling factorial. For every \(0\le p<85\), clearing and cancelling the adjacent difference \(E_p-E_{p+1}\) gives numerator and denominator polynomials with nonnegative coefficients in \(m-1556\) and positive constant terms.

For the remaining spans, form both signs of
\[
 (2m-s)_{85}\left[P_{85}w^4B_s
       \ \pm\ L_{85}(U_sB_s-4mw^4N_s)\right].
\]
All clearing factors are positive when p is at least 85. Expand in \(\binom mj\), put \(a=2j-s,\ b=s-j\), and let \(\nu=182\). Supported indices satisfy \(a\ge0\) and \(b\ge-182\). Scale each coefficient by the positive factor
\[
 \frac{2^{2\nu}(b+\nu)!a!(j-1)_{\nu+3}}{2^a j!}.
\]
On the quadrants based at \((0,600)\) and \((1200,-182)\), this is a polynomial in a,b of total degree at most \(3\nu+6=552\). The supplement derives this bound from the binomial multiplication recurrence and falling-factorial cancellation. It is not inferred from interpolation samples.

Outside the two quadrants a supported index has a less than 1200 and b less than 600, so \(s=a+2b\) is at most 2397. The quadrants therefore cover every supported coefficient for s at least 2398. Each triangular Newton table has 153,181 entries. The four tables contain 612,724 coefficients in total, all nonnegative; their exact sign totals are recorded in `data/ray86.json`.

On b=600 the first positive horizontal orders are 85 for plus and 86 for minus, and the subsequent orders through 87 are positive. For even s use a=86 for either sign. For odd s use a=85 for plus and a=87 for minus. These choices have the required parity, give b at least 600 and \(j=(s+a)/2\) at most m when p is at least 85 for plus or strictly larger than 85 for minus. They supply a strictly positive contributing coefficient.

For \(4\le s\le2397\), all 4,788 signed rows are nonnegative in a binomial basis, translating 1,467 rows to \(m_0=1556\) when necessary. Each is positive at its base. The plus inequality at p=85 gives \(E_{85}>0\), and both signs give \(E_{85}>|E_p|\) for p greater than 85. The adjacent inequalities then place the final 86 spans in strict order ahead of every other span. Together with failure at 3,111 arms this proves the theorem. □

## 9. Shortest chains for every 207-arm pool

**Theorem 5.** Label leaves 0 through 206 around a directed rim, with both arcs between each leaf and the centre. Besides the rim arcs there are 42,435 optional ordered pairs of distinct leaves. For every starting leaf b and every fixed pool S of these arcs, the shortest-chain length is 104. With \(C=206!/2^{103}\), the number of shortest chains is
\[
 \boxed{N_b(S)=3C+\sum_{(u,v)\in S}
 w\bigl((u-b)\bmod207,(v-b)\bmod207\bigr)}.
\]
The table `data/arcs.tsv` supplies weights at start zero and hence covers all \(2^{42\,435}\) pools without listing them individually.

**Proof of the pool reduction.** States are inclusion-minimal strongly connected spanning subgraphs. A step deletes at most two arcs and may add arcs simultaneously. The start is the directed rim with the two centre arcs at b, and the end is the bidirectional star. Deleting all 207 rim arcs needs at least 104 steps. The empty pool attains this length with 3C chains [4]. At length 104, charging the rim deletions leaves just one deletion slot. Any optional arc used must later be removed, so at most one optional arc can appear, during one uninterrupted interval. Minimality depends on the present arcs, not unused members of the pool. Thus the weights of different optional arcs add. Cyclic relabelling of both endpoints gives every starting leaf. □

The exact formulas in `TIMING207.md` specify the contribution for each pair of introduction and removal times \(1\le i<j\le104\). There are 5,356 time bins per arc. For example,
\[
 w(0,2)=2\cdot204!/2^{103}=C/21{,}115.
\]
A singleton pool containing this arc at start zero has \((3+1/21115)C\) shortest chains.

| Family | Arcs | Profiles | Positive bins | Zero bins |
|:--|--:|--:|--:|--:|
| Start-incident | 410 | 205 | 21,218 | 2,174,742 |
| Forward | 20,910 | 204 | 111,973,050 | 20,910 |
| Interior backward | 20,706 | 203 | 108,768,618 | 2,132,718 |
| One boundary contact | 408 | 204 | 759,934 | 1,425,314 |
| Both contacts | 1 | 1 | 103 | 5,253 |
| Total | 42,435 | 817 | 221,522,923 | 5,758,937 |

The timing formulas and compressed-profile reconstruction agree entry by entry on 4,375,852 profile integers. Two separately implemented expansions, one from the formulas and the other from the compressed profiles, agree in byte count, whole-stream SHA-256 and all 23 part SHA-256 values for the 227,281,860 labelled bins, including zeros. The canonical ASCII stream has 81,574,149,755 bytes including its header. It is processed incrementally and is never stored as one expanded file. Each part covers nine consecutive tails, ending with tails 198 through 206, and is below 27,500,000,000 bytes.

The rotation check covers both endpoints in all 8,784,045 start-arc pairs. The pool reader treats repeated input arcs as one set member and rejects invalid optional arcs. This section specializes the inherited timing identities and graph model to 207 arms; the reproduction checks do not independently rederive that inherited theory.

## 10. Certificates, reproduction and scope

The construction program uses the unchanged all-law enumerator from [3]. The second implementation imports neither that enumerator nor either new construction module. It builds the 24 contribution columns from permutations, obtains the stage optima by finite maximization, and searches the nonnegative multiplicities directly. It agrees with all 72,363 allocations at counts 1 through 132, including each layer's sorted-state digest, and builds layers through 138 for path checks.

The spanning certificates contain actual edges. At a fixed count, state indices refer to lexicographically sorted 24-coordinate vectors. Serial indices concatenate layers in increasing count order. The checker verifies every endpoint, every batch cost or single-ticket change, and connectivity of every required base vertex. It also reconstructs the complete relaxed type graphs, their 472 edges, closed components and thirteen potentials. The six type totals, 33 residue shifts, singleton exceptions and failure of the three-translate cover at 82 receive additional checks.

These are author-side computations, including the second implementation. They are not independent external verification. The all-count reconfiguration theorems combine finite proof certificates with explicit exhaustive type rules, periodic lower bounds and the analytic induction cover. The rank theorem uses proved polynomial degree bounds and exact coefficient signs. The pool theorem uses the inherited model and timing identities with new exact numerical specializations. External review of these arguments and their implementation remains pending.

Run `python -B -X utf8 verify136.py` in a clean extraction. The default run includes the complete rank certificate and both full stream expansions. `--quick` omits those large reruns; `--manifest-only` checks packaged bytes only. Numerical generators accept `--write` for a working copy; changing data invalidates the distribution manifest. Python 3 and Node.js are required for numerical checks; the PDF build additionally uses XeLaTeX.

Calculations use exact integers or rational numbers. The driver runs tasks sequentially under the 27,500,000,000-byte budget, with a process-tree job limit on Windows and an address-space limit on Linux. No expanded stream is retained. The package includes source lineage, source changes, complete metadata, the English manuscript and PDF, a Japanese proof note, execution records and a per-file SHA-256 manifest.

### References

1. Okino, K. (2026). Generative Structural Theory v2.135 — Reconfiguring Optimal Coverage Lotteries at a Fixed Ticket Count: Two-Ticket Exchanges, Three-Ticket Minimum Cost, Serial Realization with Two Spares, and Shortest-Chain Counts for Every 205-Arm Pool. Zenodo. DOI 10.5281/zenodo.24938466

2. Okino, K. (2026). Generative Structural Theory v2.134 — Growing Coverage Lotteries One Ticket at a Time: 768 Append-Only Blocks, Nine Rewrites, a Unique Set of Six Orders, and Shortest-Chain Counts for Every 203-Arm Pool. Zenodo. DOI 10.5281/zenodo.24981736

3. Okino, K. (2026). Generative Structural Theory v2.133 — Equal-Ticket Coverage Lotteries, a Unique Set of Five Orders for Every Ticket Count, and Shortest-Chain Counts for Every 201-Arm Pool. Zenodo. DOI 10.5281/zenodo.24938456

4. Okino, K. (2026). Generative Structural Theory v2.37 — Counting Shortest Chains on Odd Unit-Arm Stars, with Exact Weights for Seven and Nine Arms. Zenodo. DOI 10.5281/zenodo.24575476

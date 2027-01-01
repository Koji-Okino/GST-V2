# Generative Structural Theory v2.135

## Reconfiguring Optimal Coverage Lotteries at a Fixed Ticket Count: Two-Ticket Exchanges, Three-Ticket Minimum Cost, Serial Realization with Two Spares, and Shortest-Chain Counts for Every 205-Arm Pool

Koji Okino · SD Lab LLC  
ORCID 0009-0003-9273-9813 · December 9, 2026  
DOI 10.5281/zenodo.24938466 · Preprint · CC BY 4.0

### Abstract

We reconfigure a completed equal-ticket coverage lottery while preserving optimality. At \(N=33m\) tickets, all optimal allocations on the 24 orders of four maximal price families form an integer triangle with \((2m+1)(m+1)\) points. Single-ticket rewrites cannot move between them. Two-ticket exchanges give the triangle's axial graph, while three-ticket exchanges add its unit diagonals. For endpoint coordinate differences \(a,b\) in absolute value, two-ticket exchanges require \(a+b\) batches and \(2(a+b)\) rewrites. Three-ticket exchanges attain the unrestricted rewrite distance \(D=a+b+\max(a,b)\) in \(\max(a,b)\) batches. We count the shortest two-ticket paths and all minimum-cost three-ticket paths. More strongly, one-ticket additions and removals realize every change in exactly \(2D\) operations, keeping every intermediate lottery optimal and never exceeding \(N+2\) tickets; one spare ticket never suffices for a nontrivial change. We classify connectivity under a six-order support bound, prove \(K(85)=3{,}077\), and give shortest-chain counts for every optional-arc pool on 205 arms. The infinite statements use explicit constructions and polynomial certificates; the computational checks are author-side.

## 1. The experiment and the reconfiguration problem

The growth problem in [1] starts with no tickets and adds one at each step. Here a lottery is already complete. Its ticket count stays fixed during a batch rewrite, or temporarily increases by at most two during a sequence of additions and removals. These are different operation models.

We use the fixed experiment of [1,2]: 70 compatible continued-fraction histories form 42 observational classes, with 41 interval query types and a trusted indexed increment tail fixing denominator 1,003,944. A fixed design assigns integer reading multiplicities to the query types. Substitution and marked-erasure budgets \(e,u\) require separation distance \(k=2e+u+1\). For a positive price vector, all minimum-cost designs, including ties, are covered. Coverage by \(r\) price settings is normalized by the maximum attainable at the same \(r,k\).

The benchmark knows the coverage target before choosing its lottery, but not the distance. The tested lottery knows neither. Both target and distance are fixed independently of the realized draw. Each of \(N\) equally likely tickets specifies a permutation of four full maximal families, labelled \(A=00,B=01,C=10,D=11\). The first \(r\) labels supply the settings at stage \(r\). We retain the same family representatives as [2]. Our allocations and paths are on their 24 permutations; we do not classify paths on arbitrary price vectors.

Here is a self-contained form of the inherited optimality test. For a ticket allocation, count prefixes of types \(C,A,AC,AB,AD\text{ or }BC,ABC,ACD\), where the first two tests concern the first label and all longer prefixes are unordered sets. Denote the seven counts by \((C_1,A_1,Z,Y,D_2,R,T)\). The stage factors are
\[
 \frac1N\bigl(\min(C_1,2A_1),\min(Z,2Y,3D_2),\min(R,2T),N\bigr).
\]
Put
\[
 \alpha_N=\lfloor2N/3\rfloor,\qquad
 \beta_N=\max\{j\ge0:j+\lceil j/2\rceil+\lceil j/3\rceil\le N\}.
\]
The four separate maxima are \((\alpha_N/N,\beta_N/N,\alpha_N/N,1)\) and can be attained simultaneously [2]. Thus an allocation is optimal exactly when its seven counts dominate
\[
 M(N)=(\alpha_N,\lceil\alpha_N/2\rceil,\beta_N,
       \lceil\beta_N/2\rceil,\lceil\beta_N/3\rceil,
       \alpha_N,\lceil\alpha_N/2\rceil).
\]
The new fixed-count assertions concern \(N=33m\), with positive integer \(m\). At the two intermediate counts in the serial model, optimal means the sharp factors for that current count, which can be smaller than the unrestricted factors.

For equal-size allocations \(x,y\), the minimum number of tickets to rewrite directly is
\[
 c(x,y)=\sum_o(x_o-y_o)_+=\tfrac12\|x-y\|_1.
\]
A batch of capacity \(B\) joins distinct optimal allocations with \(c(x,y)\le B\). A path has a number of batches and a cumulative rewrite cost, the sum of its edge costs. Rewriting the same physical ticket again incurs another cost. We count allocation sequences, not physical ticket identities or matchings between removed and replacement tickets.

## 2. The complete triangle of optimal allocations

Number the following orders from one to seven:
\[
 (ABCD,ACBD,ACDB,ADCB,CABD,CADB,CBAD).
\]

**Theorem 1 (all allocations and all small exchanges).** At \(33m\) tickets every optimal allocation uses these seven orders and has the unique form
\[
 \boxed{x_m(p,w)=(9m,p,2m-p-w,w,7m-p+w,9m+p,6m-w)},
\]
where \(T_m=\{(p,w)\in\mathbb Z_{\ge0}^2:p+w\le2m\}\). The number of allocations is \((2m+1)(m+1)\). If the absolute coordinate differences are \(a,b\), then
\[
 \boxed{c(x_m(p,w),x_m(p',w'))=a+b+\max(a,b)}.
\]
Consequently the two-ticket edges are exactly the feasible moves \(\pm(1,0),\pm(0,1)\). Capacity three adds exactly \(\pm(1,1),\pm(1,-1)\). Capacity one has no edges.

**Proof.** At \(33m\),
\[
 M=M(33m)=(22m,11m,18m,9m,6m,22m,11m).
\]
The requirements in each of the three stages sum to \(33m\). Therefore every inequality is an equality, and every used order must contribute once at each stage. Enumerating the prefixes of the 24 permutations leaves exactly the seven displayed orders. Solving their seven count equalities, with the second and fourth multiplicities denoted by \(p,w\), gives the formula. Its nonnegativity is equivalent to membership in \(T_m\), since coordinates 1,5,6,7 are always strictly positive. Summing \(2m-p+1\) over \(0\le p\le2m\) gives the count.

Write \(u=p'-p,v=w'-w\). The allocation difference is
\[
 (0,u,-u-v,v,-u+v,u,-v).
\]
Thus \(2c=2|u|+2|v|+|u+v|+|u-v|\). The last two terms sum to \(2\max(|u|,|v|)\). For a nonzero integer move the minimum is two; costs at most two or three give precisely the listed moves. This conclusion allows all 24 orders at batch endpoints. □

The support of an allocation is four plus the number of positive members of \(p,2m-p-w,w\).

| Support | Number | Location |
|:--|--:|:--|
| 5 | 3 | Vertices |
| 6 | \(6m-3\) | Edges excluding vertices |
| 7 | \((2m-1)(m-1)\) | Interior |

The following four exchanges and their reverses exhaust the possibilities. Entries in the middle columns are order numbers with multiplicity.

| Move | Remove | Add | Cost |
|:--|:--|:--|--:|
| \((1,0)\) | 3,5 | 2,6 | 2 |
| \((0,1)\) | 3,7 | 4,5 | 2 |
| \((1,1)\) | 3,3,7 | 2,4,6 | 3 |
| \((1,-1)\) | 4,5,5 | 2,6,7 | 3 |

There are \(2m(2m+1)\) undirected two-ticket edges. The added diagonals number \(4m^2\), giving \(2m(4m+1)\) edges at capacity three. These are graph edges between allocations, not choices of individual tickets.

## 3. Exact batch counts and cumulative costs

Let \(a=|p'-p|,b=|w'-w|\), \(M_0=\max(a,b)\), and \(k_0=\min(a,b)\). The symbol \(k_0\) here is a coordinate difference, not the separation distance of Section 1.

**Theorem 2 (sharp capacities).** The least number of batches \(L_B\) and least cumulative rewrite cost \(E_B\) are
\[
 \boxed{L_2=a+b,\quad E_2=2(a+b),\qquad
 L_3=M_0,\quad E_3=2M_0+k_0=c(x,y)}.
\]
For each capacity a path attains both minima simultaneously. Capacity two is the smallest connecting all allocations. Capacity three is the smallest attaining the unrestricted rewrite cost for every pair.

**Proof.** A two-ticket move changes exactly one coordinate by one. At least \(a+b\) moves are required. First perform all required decreases, and then all increases. Each coordinate remains between its endpoint values, and the sum cannot exceed the larger endpoint sum during the increasing portion. This is a feasible path of \(a+b\) edges, each costing two.

For capacity three, move both coordinates toward their targets until one arrives, then finish the other coordinate. There are \(k_0\) diagonal moves and \(M_0-k_0\) axial moves. With equal signs the sum is monotone; with opposite signs it stays constant during the diagonal moves and is then monotone. The path stays in \(T_m\). Its length is \(M_0\) and its cost is \(3k_0+2(M_0-k_0)=2M_0+k_0\). No move changes a coordinate by more than one, proving the length lower bound. The triangle inequality for the allocation-space \(L^1\) norm gives the cost lower bound \(c(x,y)\).

Capacity one has no nontrivial moves. For the endpoints \((2m,0),(0,2m)\), capacity two costs \(8m\) whereas the unrestricted distance is \(6m\). Both capacity thresholds follow. □

The saving from capacity three is exactly \(k_0\). For distinct endpoints, \(E_2/E_3\le4/3\), with equality exactly when \(a=b>0\).

| Capacity | Largest minimum batch count | Largest minimum rewrite cost |
|:--|--:|--:|
| 2 | \(4m\) | \(8m\) |
| 3 | \(2m\) | \(6m\) |

## 4. Counting allocation paths

**Theorem 3 (complete path counts).** All minimum-cost capacity-three paths have exactly \(M_0\) batches, and their number is
\[
 \boxed{C_3=\binom{M_0}{k_0}}.
\]
For capacity two, let \(u=p'-p,v=w'-w\). If \(uv\ge0\), the shortest-path count is \(\binom{a+b}{a}\). If \(uv<0\), let \(U\) be the positive coordinate increment, \(V\) the magnitude of the negative increment, and \(h=2m-p-w\). Then
\[
 \boxed{C_2=\binom{U+V}{U}-\binom{U+V}{U-h-1}}.
\]
An out-of-range lower binomial index means zero. Equal endpoints have one empty path.

**Proof.** To analyze cost, choose the dominant coordinate as the first coordinate and orient each coordinate toward its target. The endpoint difference is \((M_0,k_0)\). The linear functional \(2\Delta x+\Delta y\) is at most the cost of every allowed move, with equality only for \((1,0)\) and \((1,1)\). A minimum-cost path must use equality moves only. It therefore has \(k_0\) diagonal and \(M_0-k_0\) axial moves. Returning to the original coordinates, every ordering is feasible: for equal signs the coordinate sum is monotone, and for opposite signs only the axial moves change that sum, always in the same direction. Each coordinate stays between its endpoints. Choosing the diagonal positions proves the formula. The sign changes are used to analyze the cost; no symmetry of the triangle under those changes is assumed.

Every shortest two-ticket path is coordinatewise monotone. When the two changes have the same sign, all orderings are feasible. With opposite signs, nonnegativity is automatic and only the upper bound on the sum can fail. Among the \(\binom{U+V}{U}\) words of increases and decreases, reflect the prefix ending at the first excess of \(h+1\). This bijects the invalid words with unrestricted words having \(U-h-1\) increases. Endpoint feasibility ensures the inverse reflection is defined. Subtraction proves the formula. □

For the two endpoints \((2m,0),(0,2m)\), the counts are the classical Catalan number and one, respectively:
\[
 \boxed{C_2=\frac1{2m+1}\binom{4m}{2m},\qquad C_3=1}.
\]
The Catalan identity is a consequence of this particular allocation geometry, not a new identity for Catalan numbers.

| Tickets | Shortest capacity-two paths | Minimum-cost capacity-three paths |
|:--|--:|--:|
| 33 | 2 | 1 |
| 66 | 14 | 1 |
| 99 | 132 | 1 |
| 132 | 1,430 | 1 |
| 165 | 16,796 | 1 |

The capacity-three count is for minimum cost. A minimum-length path need not have minimum cost; for example, from \((0,0)\) to \((2,0)\), the path through \((1,1)\) has two batches but costs six instead of four.

## 5. Connectivity with bounded support

The \(6m\) allocations with support at most six are exactly the boundary of \(T_m\).

**Theorem 4 (support constraint).** For \(m\ge2\), the capacity-two graph induced on these boundary allocations has one component of size \(4m+3\) and \(2m-3\) isolated vertices. Capacity three connects all \(6m\) boundary allocations while keeping support at most six. For connectivity between every pair of boundary allocations, the Pareto-minimal pairs (batch capacity, permitted intermediate support) are exactly
\[
 \boxed{(2,7),\ (3,6)\qquad(m\ge2)}.
\]
For \(m=1\), capacity two already connects the six boundary allocations, so the sole minimal pair is \((2,6)\).

**Proof.** The two axial sides have \(4m+1\) points and form a connected path. For \(m\ge2\), the two interior points of the sloping side with \(p=1\) or \(w=1\) can decrease that coordinate to reach an axial side. Every other sloping-side point has \(p,w\ge2\); an axial increase leaves the triangle and an axial decrease enters its interior. Such a point is isolated in the induced boundary graph. There are \(2m-3\) of them. At \(m=1\) the two mentioned attachment points coincide and all six points are connected.

The moves \((1,-1)\) and \((-1,1)\), available at capacity three, connect successive points of the sloping side. This proves boundary connectivity. Allowing support seven permits all of \(T_m\), which capacity two connects. Capacity one never connects distinct points, and a support cap below six excludes some required endpoints. The component obstruction at \((2,6)\) proves the stated Pareto classification. □

This is a connectivity result. It does not assert that support six always permits the unrestricted minimum cost. If only the three support-five vertices are required and all intermediate allocations must also have support five, the pairwise costs are \(4m,4m,6m\); capacity \(4m\) is necessary and sufficient to connect those three vertices.

## 6. Optimal serial realization with two spare tickets

In the serial model an operation adds one ticket or removes one ticket; a retained ticket is never rewritten. Fix the base count \(N=33m\). Every intermediate count must lie between \(N\) and \(N+r\), and every intermediate allocation must be optimal at its own count. The last count is again \(N\). The buffer \(r\) bounds simultaneous excess tickets, not the total number of additions.

**Theorem 5 (sharp buffer and operation count).** For any two optimal allocations \(x,y\) at \(33m\), a buffer of two realizes the change using exactly \(D=c(x,y)\) additions and \(D\) removals. These counts are minimal. A buffer of one cannot realize any nontrivial change, even when all 24 orders are allowed at intermediate counts.

**Lower bounds.** The terminal multiplicity deficits require at least \(D\) additions, and the surpluses require at least \(D\) removals. With buffer one, operations must alternate between adding at \(N\) and removing at \(N+1\). Each return to \(N\) changes at most one ticket. By Theorem 1 it returns to the same allocation. Iterating cannot reach a different allocation.

**Construction.** The three requirement vectors are
\[
 M(N)=M(N+1)=M,\qquad M(N+2)=M+(1,1,0,0,0,1,1).
\]
Here \(M\) is the vector in Section 2. In the following table \(+i\) adds order \(i\) and \(-i\) removes it.

| Move | Serial operations | Excess counts |
|:--|:--|:--|
| \((1,0)\) | +2,+6,-3,-5 | 1,2,1,0 |
| \((0,1)\) | +4,+5,-3,-7 | 1,2,1,0 |
| \((1,1)\) | +2,+6,-3,+4,-3,-7 | 1,2,1,2,1,0 |
| \((1,-1)\) | +2,+6,-5,+7,-5,-4 | 1,2,1,2,1,0 |

For clarity, the seven contribution vectors of the orders are
\[
 \begin{aligned}
 h_1&=(0,1,0,1,0,1,0),&h_2&=(0,1,1,0,0,1,0),\\
 h_3&=(0,1,1,0,0,0,1),&h_4&=(0,1,0,0,1,0,1),\\
 h_5&=(1,0,1,0,0,1,0),&h_6&=(1,0,1,0,0,0,1),\\
 h_7&=(1,0,0,0,1,1,0).
 \end{aligned}
\]
Adding and subtracting these vectors along each row verifies every intermediate lower bound. At excess two the cumulative contribution dominates \((1,1,0,0,0,1,1)\); at excess one it is nonnegative; at the endpoint it is zero. The reverse move uses the reversed sequence with all signs reversed and visits the same valid allocations backward.

All removals are available whenever the move's two endpoints belong to \(T_m\). The first two rows require at least one copy of order 3; the third requires at least two. The fourth requires \(w\ge1\) for order 4, and order 5 has at least \(5m\ge5\) copies. Orders 5 and 7 are always positive. The corresponding reverse removals follow from the same endpoint conditions.

Replace each batch of a minimum-cost capacity-three path by its row of serial operations. A batch of cost \(c\) uses \(c\) additions and \(c\) removals. Since the batch costs sum to \(D\), the serial construction uses exactly \(2D\) operations. It returns to \(N\) between batches and never exceeds \(N+2\). This meets both lower bounds. □

The serial construction imposes no support-six constraint. Its guarantee is intermediate optimality and a buffer of two. No claim is made here about minimum serial buffers at base counts outside the multiples of 33.

## 7. Persistent rank 85

**Theorem 6.** In the separate error-ranking problem of [1],
\[
 \boxed{K(85)=3{,}077=K(84)+38}.
\]
On \(2m+1\) arms, rank the interior backward spans \(1\le d\le2m-3\) by decreasing absolute error. The definition of \(K(r)\) requires the last \(r\) spans in reverse order to have strict ranks 1 through \(r\) at every odd arm count from \(K(r)\) onward.

Direct binomial sums and a moment calculation agree at all 21,511 spans across the seven odd sizes 3,071 through 3,083. At 3,075 arms, span 2,987 ranks 86th and span two ranks 85th; at 3,077, span 2,989 ranks 85th and span two ranks 86th. The smaller size fails. The following certificate establishes persistence at every larger odd count.

Set \(m\ge1538,q=84,s=d+3,p=2m-s,w=4m-s\). With the numerators defined in `RANK85.md`, write
\[
 E_p=\frac{U_s}{4mw^4}-\frac{N_s}{B_s},\quad
 B_s=s(s-1)(s-2)\binom{2m}{s},\quad
 L_p=(2m+p)^4(2m)_{p+3},\quad P_p=4mL_pE_p.
\]
For \(0\le p<84\), clearing and cancelling the adjacent difference \(E_p-E_{p+1}\) gives numerator and denominator polynomials with nonnegative coefficients in \(m-1538\) and positive constants.

For all remaining spans, form both signs of
\[
 (2m-s)_{84}\left[P_{84}w^4B_s
       \ \pm\ L_{84}(U_sB_s-4mw^4N_s)\right].
\]
All clearing factors are positive for \(p\ge84\). Expand in \(\binom mj\), put \(a=2j-s,b=s-j\), and let \(\nu=180\). Supported indices satisfy \(a\ge0,b\ge-180\). Scale each coefficient by the positive factor
\[
 \frac{2^{2\nu}(b+\nu)!a!(j-1)_{\nu+3}}{2^a j!}.
\]
On the quadrants based at \((0,600)\) and \((1200,-180)\), the scaled coefficient is a polynomial in \(a,b\) of total degree at most \(3\nu+6=546\). The supplement proves this bound by the binomial multiplication recurrence and falling-factorial cancellation. It is not inferred from interpolation samples.

Outside these quadrants, a supported index has \(a<1200,b<600\), so \(s=a+2b\le2397\). The quadrants cover every supported index for \(s\ge2398\). Their four triangular Newton tables have 149,878 entries each. All 599,512 coefficients are nonnegative; the exact sign totals are in `data/ray85.json`.

On the edge \(b=600\), the first positive horizontal orders are 84 for plus and 85 for minus, and all subsequent orders through 86 are positive. For even and odd \(s\), use \(a=84,85\) for plus, respectively, and \(a=86,85\) for minus. Each chosen coefficient has the needed parity, \(b\ge600\), and \(j\le m\) when \(p\ge84\) for plus or \(p>84\) for minus. Hence a positive coefficient contributes.

For \(4\le s\le2397\), all 4,788 signed rows are nonnegative in a binomial basis, after translation of 1,450 rows where needed to
\[
 m_0=\max(1538,\lceil(s+84)/2\rceil)=1538.
\]
Every such row is positive at its base. The plus inequality at \(p=84\) proves \(E_{84}>0\), and both signs give \(E_{84}>|E_p|\) for \(p>84\). Together with the adjacent inequalities and the failure at 3,075 arms, this proves the theorem.

## 8. Shortest chains for every 205-arm pool

**Theorem 7.** Label leaves 0 through 204 around a directed rim, with both arcs between each leaf and the centre. Besides rim arcs, there are 41,615 optional ordered pairs of distinct leaves. For every starting leaf \(b\) and each fixed pool \(S\) of such arcs, the shortest-chain length is 103. With \(C=204!/2^{102}\), its number of shortest chains is
\[
 \boxed{N_b(S)=3C+\sum_{(u,v)\in S}
 w\bigl((u-b)\bmod205,(v-b)\bmod205\bigr)}.
\]
The table `data/arcs.tsv` gives the weights for start zero, and thereby covers all \(2^{41615}\) pools.

**Proof of the pool reduction.** States are inclusion-minimal strongly connected spanning subgraphs. A step deletes at most two arcs and may add arcs simultaneously. The starting state is the directed rim with both centre arcs at \(b\); the terminal state is the bidirectional star. All 205 original rim arcs must be deleted, so at least 103 steps are needed. The empty pool attains this length with \(3C\) chains [3]. At length 103 only one deletion slot remains after charging the rim arcs. An optional arc, once used, must eventually be removed. Thus at most one optional arc can be used, during one uninterrupted interval. State minimality depends on the arcs present, not on unused pool members, so the contributions add. Cyclic relabelling of both endpoints gives every starting leaf. □

The specialized exact formulas in `TIMING205.md` specify each weight as a sum over \(1\le i<j\le103\), where \(i\) introduces and \(j\) removes the arc. There are 5,253 bins per arc. For example,
\[
 w(0,2)=2\cdot202!/2^{102}=C/20706.
\]
A singleton pool with this arc and start zero therefore has \((3+1/20706)C\) shortest chains.

| Family | Arcs | Profiles | Positive bins | Zero bins |
|:--|--:|--:|--:|--:|
| Start-incident | 406 | 203 | 20,808 | 2,111,910 |
| Forward | 20,503 | 202 | 107,681,756 | 20,503 |
| Interior backward | 20,301 | 201 | 104,570,451 | 2,070,702 |
| One boundary contact | 404 | 202 | 738,310 | 1,383,902 |
| Both contacts | 1 | 1 | 102 | 5,151 |
| Total | 41,615 | 809 | 213,011,427 | 5,592,168 |

The formulas and compressed-profile reconstruction agree entry by entry on 4,249,677 profile integers. The formula expansion and a separate decoder produce identical byte counts, whole-stream SHA-256 and all 23 part SHA-256 values for the 218,603,595 labelled bins, including zeros. The logical text stream has 77,556,493,733 bytes including its header. It is hashed incrementally and is never retained as one file. Parts cover nine consecutive tails, with the last part covering tails 198 through 204. Each part is below 27,500,000,000 bytes.

The rotation check covers both endpoints in all 8,531,075 start-arc pairs. The pool reader treats repeated arcs as one set member and rejects invalid optional arcs. It evaluates the sum without enumerating the power set.

## 9. Reproduction, provenance and scope

The formulas, exchange generators and serial witnesses are implemented in `reconfigure135.py`. The graph comparison enumerates all 24-order optimal laws using the inherited enumerator, constructs edges from positive multiplicity differences, and uses breadth-first and weighted searches. For \(m=1,\ldots,12\), all 324,778 ordered endpoint pairs agree on capacity-two distance and count, capacity-three minimum length, minimum cost and minimum-cost count. The same calculation verifies the boundary components. A further full 24-order search at all three serial layers for m from one through six checks 15,707 ordered endpoint pairs: buffer one returns only to the original allocation, while buffer two has distance exactly twice the direct rewrite cost. This search does not import the serial templates. All 10,712 directed elementary moves have valid two-spare realizations, and the six complete serial examples comprise 104 rows including their initial rows.

The graph comparison imports the closed formulas and constructed paths as comparison targets; its full-law enumeration and edge costs do not use them. It is a separate implementation sharing the inherited seven-count specification, not independent verification. The same distinction applies to the timing formula, compression and decoder checks.

Run `python -B -X utf8 verify135.py` in a clean extraction. The default run includes the complete rank certificate and both full stream expansions. `--quick` omits those large reruns; `--manifest-only` checks packaged bytes only. All calculations use exact integers or rational numbers and run sequentially under the 27,500,000,000-byte process-tree limit. Expanded streams are not saved. The manuscript, source lineage, source differences, verification records and per-file SHA-256 manifest are included.

The arbitrary-\(m\) reconfiguration results follow from the solved linear system, norm lower bounds, reflection bijection and explicit exchange and serial constructions. The finite checks do not substitute for those arguments. Rank persistence uses its proved polynomial degree bounds and exact coefficient signs. The pool statement inherits the timing identities and graph model while specializing and checking them at 205 arms. Independent verification remains pending.

### References

1. Okino, K. (2026). Generative Structural Theory v2.134 — Growing Coverage Lotteries One Ticket at a Time: 768 Append-Only Blocks, Nine Rewrites, a Unique Set of Six Orders, and Shortest-Chain Counts for Every 203-Arm Pool. Zenodo. DOI 10.5281/zenodo.24981736
2. Okino, K. (2026). Generative Structural Theory v2.133 — Equal-Ticket Coverage Lotteries, a Unique Set of Five Orders for Every Ticket Count, and Shortest-Chain Counts for Every 201-Arm Pool. Zenodo. DOI 10.5281/zenodo.24938456
3. Okino, K. (2026). Generative Structural Theory v2.37 — Counting Shortest Chains on Odd Unit-Arm Stars, with Exact Weights for Seven and Nine Arms. Zenodo. DOI 10.5281/zenodo.24575476

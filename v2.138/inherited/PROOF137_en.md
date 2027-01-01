# Generative Structural Theory v2.137

## Serial Reachability of Optimal Coverage Lotteries, Exact Restart Capacities, Isolated Allocations, and Shortest-Chain Counts for Every 209-Arm Pool

Koji Okino · SD Lab LLC  
ORCID 0009-0003-9273-9813 · December 9, 2026  
DOI 10.5281/zenodo.24975268 · Preprint · CC BY 4.0

### Abstract

An optimal coverage lottery may have no legal move. We prove that every allocation with at least one legal addition or removal can reach the empty allocation while staying optimal at every ticket count. Four spare tickets always suffice. Exactly three allocations at seven tickets and four at each subsequent count congruent to seven modulo 33 require all four spares. We determine the minimum for every allocation and give exact counts for all five finite capacities and for isolation. The cumulative isolated fraction tends to \(774/1081\). Two further results establish \(K(87)=3{,}149\) and give shortest-chain counts for every optional-arc pool on 209 arms.

## 1. When can a lottery restart?

At four tickets, 27 of the 34 optimal allocations admit no addition or removal. At seven tickets a different obstacle appears. One can make a move yet remain trapped until the ceiling reaches eleven. We ask how to recognize these situations from an allocation.

In the fixed experiment [1, 2], 70 continued-fraction histories at denominator 1,003,944 form 42 observational classes for 41 interval query types. A design gives reading multiplicities. Each pair of classes must differ in at least \(k=2e+u+1\) readings for \(e\) substitutions and \(u\) marked erasures. A price setting covers all minimum-cost designs, including ties. Coverage is the union size divided by the maximum for the same stage and distance.

A ticket orders four fixed maximal price families \(A=00,B=01,C=10,D=11\). The first \(j\) labels determine the settings at stage \(j\). The benchmark chooses a law knowing the target alone. The test lottery knows neither target nor distance. Both are fixed independently of the draw. At stage \(j\), a draw succeeds when coverage reaches the target \(\rho\). Let \(P_j(\rho)\) be the best worst-distance success probability of the benchmark. The guarantee is the infimum over \(k\ge1\) and \(0<\rho\le1\) of the ticket law's success probability divided by \(P_j(\rho)\) [2].

Write \(x_o\) for the multiplicity of order \(o\) among \(N\) equally likely tickets. All 24 orders are available. The seven indicators \(h(o)\) test the following unordered prefixes, grouped by length,
\[
 (C,A),\qquad (AC,AB,AD\text{ or }BC),\qquad (ABC,ACD).
\]
Put \(H=\sum_o x_o h(o)\). By the endpoint tests in [2], the four guarantees multiplied by \(N>0\) are
\[
 (\min(H_1,2H_2),\ \min(H_3,2H_4,3H_5),\ \min(H_6,2H_7),\ N).
\]
The last stage is automatic. The remaining three determine which additions and removals preserve optimality. The four representatives are fixed throughout. We count multiplicities of orders, so permuting ticket labels has no effect.

## 2. The component containing zero

Write \(a=\lfloor 2N/3\rfloor\) and \(b=\max\{j\in\mathbb Z_{\ge0}:j+\lceil j/2\rceil+\lceil j/3\rceil\le N\}\). Disjointness within each stage gives upper bounds \(a,b,a\) on the first three numerators. Simultaneous attainment follows from [2]. Equivalently, an optimal allocation satisfies
\[
 \begin{aligned}
 M(N)&=(a,\lceil a/2\rceil,b,\lceil b/2\rceil,\lceil b/3\rceil,a,\lceil a/2\rceil),\\
 \mathcal O_N&=\{x\in\mathbb Z_{\ge0}^{24}:|x|=N,\ H(x)\ge M(N)\}.
 \end{aligned}
\]
Here \(|x|=\sum_o x_o\). The same inequalities give \(\mathcal O_0=\{0\}\), without a probability calculation at zero. Edges add or remove a single ticket. The count may fall below its initial value. No rewriting edge is allowed. A vertex with a neighbor is movable. All others are isolated.

**Theorem 1 (reachability).** All movable allocations belong to one infinite component containing zero. For movable \(x\) of size \(N\), let \(R(x)\) be the minimum over paths to zero of the maximum ticket count minus \(N\). Then \(R(x)\le4\). Reversing a path builds \(x\) from zero. Two movable allocations of sizes \(N,N'\) can be joined below or at \(\max(N,N')+4\).

### The finite base and three translations

Use the core order list
\[
 (ABCD,ACBD,ACDB,ADCB,CABD,CADB,CBAD).
\]
Only these seven orders score at all three stages. Fix the other tickets and the seven excesses over \(M(N)\). After subtracting the other tickets' contributions from the required totals including excesses, write the core totals as \((c,s,z,y,d,r',t)\). Solving the prefix equations gives
\[
 (y,p,\ell,w,L+2w+\ell,J+p,Q+p+\ell),\quad p+\ell+w=S,
\]
where \(S=s-y,\ L=z-t-S,\ J=t-S,\ Q=d-S\). Indeed the second, third and fourth coordinates can be read directly from an allocation. The remaining equations force the displayed entries. Keep precisely the nonnegative solutions. Section 4 enumerates the choices of excesses.

The increment of \(M\) over 33 tickets is \(M(33)=(22,11,18,9,6,22,11)\), since increasing \(j\) by six increases its middle-stage requirement by eleven. With the same outside tickets and excesses, \((y,S,L,J,Q)\) increases by \((9,2,5,9,4)\). The three vectors
\[
 t_\ell=(9,0,2,0,7,9,6),\quad t_p=(9,2,0,0,5,11,6),\quad t_w=(9,0,0,2,9,9,4)
\]
each score \(M(33)\). All omitted coordinates are zero. Adding any one of them to every vertex of a path preserves every edge and raises the peak by 33.

For sizes zero through 83 the 8,969 edges with lower end at most 82 have 7,940 distinct endpoints. A tree rooted at zero contains all of them. Checking the next layer as well shows that these are exactly the movable vertices through 83. Each tree path has peak at most \(\min(83,N+4)\). The three translations themselves reach zero at peak 33. The tree lists each vertex, parent, layer, path peak and depth. Each reported peak is the larger of the vertex's own size and its parent's peak. Depth records the chosen path length only.

## 3. From a uniform bound to an exact minimum

**Proof of Theorem 1.** For all types at sizes 83 through 115, the componentwise minima satisfy \((y,S,L,J,Q)\ge(9,4,5,9,4)\). Periodic increments carry the inequalities forward. At least one of \(p,\ell,w\) is at least two. Subtract the corresponding translation. The resulting triangle has that coordinate reduced by two and the other two unchanged. Its four remaining core coordinates are nonnegative by the parameter bounds.

For an edge with lower end of size at least 83, subtract this same translation from both ends. The upper end also stays nonnegative. The period identity proves optimality of both smaller endpoints. Thus a movable \(x\) of size \(N\ge84\) reduces to a movable vertex of size \(N-33\). Translate its inductive path back, then empty the translation itself. The peak is at most \(N+4\). Translating the reversed path to \(t_p\) by successive multiples of \(t_p\) proves infinitude. Every vertex outside this component has degree zero. □

### A family of closed components

Let \(x_*=2ABCD+3CADB+2CBAD\). For \(m\ge0\), let \(C_m\) be the component of \(x_*+mt_p\) when the ceiling is \(33m+10\). Only four layers occur.

| Component | \(33m+7\) | \(33m+8\) | \(33m+9\) | \(33m+10\) |
|:--|--:|--:|--:|--:|
| \(C_0\) | 3 | 1 | 3 | 7 |
| \(C_m,\ m\ge1\) | 4 | 1 | 3 | 7 |
| Minimum spares | 4 | 3 | 2 | 1 |

Here \(C_m\) is a component only with the indicated ceiling in force. Direct search gives the first two components at ceilings 10 and 43. For \(C_0\), all 672 signed candidate moves stay inside or are illegal. For \(C_1\), the coordinate minima on the support of \(t_p\), in core order, are \(11,2,4,13,7\). Translating by \(t_p\) cannot enable a new removal, since every increased coordinate was already positive. All indicator comparisons and the ceiling translate exactly. Hence \(C_m=C_1+(m-1)t_p\) for \(m\ge1\).

Every vertex of \(C_m\) needs peak at least \(33m+11\). To attain it, move inside the component to \(x_*+mt_p\), translate the following path by \(mt_p\), then remove the copies of \(t_p\) along translated tree paths.
\[
 \begin{aligned}
 &+ACBD,\ +CABD,\ +ABCD,\ -ACBD,\ +CABD,\ +ACDB,\\
 &-CADB,\ -ABCD,\ -CABD,\ -ACDB,\ -CBAD,\ -CABD,\\
 &-ABCD,\ -CADB,\ -CBAD,\ -ABCD,\ -CADB .
 \end{aligned}
\]
Its unshifted peak is eleven. We make no shortest-length assertion for these 17 moves. The peak proves sharpness even when reductions below the starting count are allowed.

## 4. Recognizing and counting every class

**Theorem 2 (individual capacity).** At zero take \(R(0)=0\). For a positive movable allocation write \(N=33m+r,\ 1\le r\le33\). Then
\[
 \boxed{R(x)=\begin{cases}
 11-r & x\in C_m,\\
 0 & x\notin C_m\text{ and a removal is legal},\\
 1 & x\notin C_m\text{ and only additions are legal}.
 \end{cases}}
\]
In particular the four-spare cases are the bottom rows of the components in Section 3. To identify them use \(z=x_*+mt_p+ACBD\), where an order denotes one ticket. Remove one of \(ACBD,CADB,CBAD\) from \(z\), or remove \(CABD\) instead when \(m\ge1\).

For example, \(z\) at \(m=1\) has core coordinates \((11,3,0,0,5,14,8)\). Removing \(CABD\) leaves the fourth 40-ticket case. This option first appears here because the corresponding coordinate at \(m=0\) is zero.

**Proof.** The last two lower bounds follow from the first move. For sizes through 83, the root-tree peaks attain all stated values. In the induction of Section 3 choose a downward edge whenever possible. Its reduction is still downward. If the original vertex has no removal, its reduction cannot have one, since a removal would translate back.

If the reduced vertex lies outside the special components, the desired zero or one spare follows by lifting its path. Otherwise it belongs to \(C_j\) with \(j\ge1\), since the reduced size is at least 51. Lifting by \(t_p\) returns to \(C_{j+1}\). For either other translation \(t\), the lifted vertex has the form
\[
 y+(j-1)t_p,\qquad y\in C_1+t,\qquad t\in\{t_\ell,t_w\}.
\]
All 30 choices of \(y\) are outside \(C_2\) at sizes 73 through 76. The tree certifies peak \(|y|\) for 22 with a removal and \(|y|+1\) for the other eight. Further copies of \(t_p\) preserve the removal test by support positivity. Translate the tree paths and empty the remaining copies. This closes the induction. □

### Enumerating the types

The side slack is \(v=N-a-\lceil a/2\rceil\) and the middle slack is \(\sigma=N-b-\lceil b/2\rceil-\lceil b/3\rceil\). The period formulas give \(v\in\{0,1\}\) and \(\sigma\in\{0,1,2\}\). Each noncore ticket loses at least one hit. Enumerate all multisets of at most \(2v+\sigma\) such tickets. Subtract their stage losses from \((v,\sigma,v)\), discard negative remainders and split the rest into weak compositions of lengths two, three and two. These are the excesses of Section 2. Each allocation fixes both its multiset and excesses uniquely.

In lexicographic order of \((v,\sigma)\) this gives \(1,4,10,28,127,341\) types, totaling 1,081 over the 33 residues. Some types have no allocation at small counts. The parameter minima for sizes 80 through 112 and the positive increments prove \(y,S,L,J,Q>0\) from 80 onward. This reduces enumeration to a triangle with three nonnegative coordinates.

## 5. Exact counts and the cumulative limit

**Theorem 3.** Write \(T,F,H_i\) for the total, isolated and minimum-\(i\)-spare counts. The table gives polynomials in \(m\) for \(N=33m+r\). Rows with \(F=H_1=0\) are omitted. All 33 total polynomials are in `data/counts137.json`.
 
| r | Total T | Isolated F | One spare H1 |
|:--|:--|:--|:--|
| 1 | \(254m^2+375m+156\) | \(190m^2+271m+114\) | \(16m^2+32m+18\) |
| 4 | \(56m^2+96m+43\) | \(48m^2+80m+35\) | \(4m+4\) |
| 7 | \(254m^2+375m+156\) | \(202m^2+291m+124\) | \(4m^2+12m+4\) |
| 9 | \(8m^2+18m+10\) | \(2m^2+5m+3\) | \(2m^2+3m\) |
| 10 | \(56m^2+96m+43\) | \(42m^2+65m+26\) | \(2m+9\) |
| 12 | \(8m^2+18m+10\) | \(0\) | \(4m^2+8m+4\) |
| 13 | \(682m^2+1523m+936\) | \(496m^2+1100m+699\) | \(2m^2+7m+5\) |
| 16 | \(254m^2+629m+407\) | \(200m^2+498m+330\) | \(6m^2+11m+5\) |
| 18 | \(8m^2+18m+10\) | \(4m^2+8m+4\) | \(0\) |
| 19 | \(56m^2+152m+105\) | \(36m^2+98m+69\) | \(2m+4\) |
| 22 | \(56m^2+152m+105\) | \(48m^2+128m+87\) | \(4m+6\) |
| 24 | \(20m^2+60m+46\) | \(6m^2+15m+10\) | \(0\) |
| 25 | \(56m^2+152m+105\) | \(30m^2+77m+51\) | \(1\) |
| 27 | \(8m^2+26m+21\) | \(2m^2+7m+6\) | \(2m^2+5m+3\) |
| 28 | \(56m^2+152m+105\) | \(42m^2+107m+69\) | \(2m+3\) |
| 31 | \(254m^2+883m+785\) | \(200m^2+698m+629\) | \(6m^2+17m+12\) |

For \(r=9,8,7\) respectively, \(H_2=3,H_3=1,H_4=4\), each zero away from its indicated residue. Always set \(H_0=T-F-\sum_{i=1}^4H_i\). For \(N=1,2,4,5,7,13\) replace \(T\) respectively by \(24,8,34,9,146,922\). Replace \(F(1),F(4),F(7),F(13)\) by \(0,27,115,685\), and set \(H_1(1)=0,H_1(4)=3,H_4(7)=3\). Apply these corrections before subtraction. The common threshold 14 is sharp. In residue 1, only \(N=1\) lacks isolated vertices.

**Proof.** A type has fixed hit vector \(h\). Additions require \(h+h(o)\ge M(N+1)\). Removals require \(h-h(o)\ge M(N-1)\) and a positive coordinate. The indicator tests are periodic. To count vertices without a removal, reject types where an always positive coordinate permits one. Force every removable triangle coordinate to zero. With \(q=3,2,1,0\) free coordinates, the counts are respectively
\[
 (S+1)(S+2)/2,\quad S+1,\quad 1,\quad 0.
\]
For \(N\ge80\) this follows from positivity and \(S=S_r+2m\). Separate these counts by whether an addition exists, giving the upward-only count \(U\) and the isolated count \(F\). The special components have \(4,0,1,0\) upward-only vertices by layer for \(m\ge1\). Thus \(H_1\) adjusts \(U\) by \(-4,-1,+7\) at residues 7, 9, 10. Direct enumeration below 80 gives precisely the corrections above.

The leading sums for \(H_0,H_1,H_2,H_3,H_4,F\) are \(572,42,0,0,0,1548\). Each residue contributes the same leading sum of squares up to a common cutoff. Hence
\[
 \lim_{B\to\infty}\frac{\sum_{N=1}^B F(N)}{\sum_{N=1}^B T(N)}
 =\frac{1548}{2162}=\frac{774}{1081}.
\]
This pools allocations. The single-layer fractions have different subsequential limits, for example at residues 3 and 7. □

## 6. Persistent rank 87

**Theorem 4.** Rank the interior backward spans \(1\le d\le2m-3\) on \(2m+1\) arms by decreasing absolute error [1]. Let \(K(r)\) be the least odd size from which the last \(r\) spans in reverse order have strict ranks 1 through \(r\) at every subsequent odd size. Then
\[
 \boxed{K(87)=3{,}149=K(86)+36.}
\]
The signed errors and all degree bounds are specified in `RANK87.md`. Direct sums and moment calculations agree on 22,015 spans across all odd sizes 3,143 through 3,155. At 3,147 arms, span 3,057 is 88th and span two is 87th. At 3,149 arms, span 3,059 is 87th and span two is 88th. The first comparison supplies the failure immediately below the claimed threshold.

### Proving persistence for every larger odd size

Take \(m\ge1574,\ q=86,\ s=d+3,\ p=2m-s,\ w=4m-s\). With \(U_s,N_s\) as defined in the supplement and \((x)_i\) a falling factorial, put
\[
 E_p=\frac{U_s}{4mw^4}-\frac{N_s}{B_s},\qquad B_s=(s)_3\binom{2m}s,
 \qquad L_p=(2m+p)^4(2m)_{p+3},\quad P_p=4mL_pE_p.
\]
For each of the 86 differences \(E_p-E_{p+1}\) with \(0\le p<q\), clearing denominators and cancelling common factors gives numerator and denominator polynomials with nonnegative coefficients in \(m-1574\) and positive constant terms. Interpolation goes through the proved degree bound. Thus each difference is strictly positive.

For the tail, certify both signs of
\[
 (2m-s)_q\left[P_q w^4 B_s\ \pm\ L_q(U_s B_s-4mw^4N_s)\right].
\]
For \(p\ge q\) the multiplier of \(E_q\pm E_p\) is positive. Expand in \(\binom mj\), set \(a=2j-s,\ b=s-j,\ \nu=184\). Support requires \(a\ge0,\ b\ge-\nu\). Scale each coefficient by
\[
 \frac{2^{2\nu}(b+\nu)!a!(j-1)_{\nu+3}}{2^a j!}.
\]
On the quadrants based at \((0,600)\) and \((1200,-184)\) the scaled coefficients are polynomials of total degree at most \(3\nu+6=558\). Across four triangular Newton tables of 156,520 entries each, 522,846 coefficients are positive and 103,234 are zero. Outside both quadrants \(s=a+2b\le2397\).

On \(b=600\) the first positive horizontal orders are 86 and 87 respectively for plus and minus, with subsequent orders through 88 positive. For \(s\ge2398\), take \(a=87\) for odd \(s\), and for even \(s\) take 86 for plus and 88 for minus. Then \(b\ge600\) and \(j=(s+a)/2\le m\) for plus at \(p\ge86\) and minus at \(p>86\). Nonnegative differences therefore give a strictly positive contribution.

For \(4\le s\le2397\), the 4,788 signed rows have nonnegative binomial coefficients after translating 1,484 rows to base 1,574. Each is positive there. Thus \(E_{86}>0\) by the plus sign at equality, and \(E_{86}>|E_p|\) for every \(p>86\). Together with the adjacent inequalities and the last failure this proves the theorem. □

## 7. Shortest chains for every 209-arm pool

**Theorem 5.** Label leaves 0 through 208 around a directed rim. Include both directions between each leaf and the centre. A pool \(S\) selects any subset of the 43,263 non-rim arcs between distinct leaves. For every starting leaf \(b\) and every such pool, shortest chains have length 105. Their number, with \(C=208!/2^{104}\), is
\[
 \boxed{N_b(S)=3C+\sum_{(u,v)\in S}
 w\bigl((u-b)\bmod209,(v-b)\bmod209\bigr).}
\]
The weight table `data/arcs.tsv` at start zero therefore specifies the answer for all \(2^{43\,263}\) pools. The same arc receives different labels when the starting leaf changes. Each weight counts shortest chains using that arc in the rotated coordinates.

**Proof.** A state is an inclusion-minimal strongly connected spanning subgraph. A step deletes at most two arcs and may add arcs simultaneously. The start consists of the rim and both centre arcs at \(b\). The end is the bidirectional star. Removing the 209 rim arcs needs at least 105 steps. The empty pool attains this bound with \(3C\) chains [3].

At length 105 there is at most one deletion beyond those required for the original rim. Every optional arc used must later be removed. Hence a shortest chain uses either no optional arc or a unique one in a single uninterrupted interval. Minimality depends only on present arcs. Summing disjoint contributions and rotating both endpoints proves the formula. □

### Timing data and full comparison

The inherited formulas in `TIMING209.md` give the counts by introduction and removal times \(1\le i<j\le105\). Thus each arc has 5,460 labelled bins. For example \(w(0,2)=2\cdot206!/2^{104}=C/21{,}528\). At start zero the singleton pool containing this arc gives \((3+1/21528)C\) chains.

| Family | Arcs | Profiles | Positive bins | Zero bins |
|:--|--:|--:|--:|--:|
| Start-incident | 414 | 207 | 21,632 | 2,238,808 |
| Forward | 21,321 | 206 | 116,391,339 | 21,321 |
| Interior backward | 21,115 | 205 | 113,091,940 | 2,195,960 |
| One boundary contact | 412 | 206 | 781,976 | 1,467,544 |
| Both contacts | 1 | 1 | 104 | 5,356 |
| Total | 43,263 | 825 | 230,286,991 | 5,928,989 |

Direct evaluation and compressed reconstruction agree on 4,504,500 profile integers. Formula expansion and a separate decoder agree on the byte count, whole-stream SHA-256 and all 24 part digests of the 236,215,980 labelled bins. The canonical ASCII stream has 85,891,509,189 bytes including the header. It is hashed incrementally. The first 23 parts each cover nine tails and the last covers 207 and 208. The largest part has 3,760,779,014 bytes. The rotation test covers all 9,041,967 start-arc pairs.

## 8. Scope and reproducible evidence

### What the move rule changes

In [1] the ticket count could never fall below its initial value. That problem asks for a single ceiling connecting an entire layer. Its largest finite minimum is six. Here we ask whether an individual allocation can reach zero. For example, the four-ticket allocation \(ABCD+BCAD+2CADB\) is isolated even with the lower barrier removed. The seven-ticket example in Section 3 can be emptied but must first reach eleven. Reversibility of each edge gives a construction in the opposite direction. Either direction may involve increases and decreases.

At 40 tickets there are 785 optimal allocations. Of these, 617 are isolated, 144 can restart without exceeding 40, 20 need one spare and four need four spares. No allocation at that size needs exactly two or three.

The cumulative fractions for zero and one spare are \(286/1081\) and \(21/1081\). The cases needing two, three or four spares each occur infinitely often, yet each contributes only a bounded number of allocations per 33 layers. Their cumulative proportions tend to zero. Among movable allocations alone the limiting share needing any spare is \(21/307\).

### Reproduction and limits of the checks

The construction enumerates affine types. A second implementation builds the 24 indicator columns directly, maximizes the stage scores by finite search and recursively enumerates multiplicities. Both obtain 72,363 allocations through 132 positive layers, of which 51,239 are isolated and 21,124 movable. The second search adds layers through 136 to recover the first ceiling at which each vertex becomes reachable. It checks the predicted minimum for each individual state and the peaks of all 7,939 tree edges through their parent paths.

The tree uses zero-based identifiers in order of size and then lexicographic order of the 24 multiplicities. The exceptional components, the 30 translated cases, the 1,081 type decisions and all residue coefficients accompany the paper. Finite tests establish the bases. The translation and positivity arguments extend them to all ticket counts.

The computations are author-side. Independent external verification remains open. The endpoint theory for the fixed coverage experiment and the general timing identities are inherited [1–3]. The present calculations check their stated specializations. They do not establish those results for a different experiment or move rule.

Run `python -B -X utf8 verify137.py` in a clean extraction with Python and Node.js. The default includes the full rank calculation and both timing expansions. The quick option omits those three reruns. The calculation limit is 27,500,000,000 bytes. The distribution contains a Japanese proof note, numerical supplements, the English source, execution records and a SHA-256 manifest.

### References

1. Okino, K. (2026). Generative Structural Theory v2.136 — Reconfiguring Optimal Coverage Lotteries at Every Ticket Count: Sharp One- and Two-Ticket Rewrite Bounds, a 33-Residue Classification of Serial Buffers, and Shortest-Chain Counts for Every 207-Arm Pool. Zenodo. DOI 10.5281/zenodo.24938496

2. Okino, K. (2026). Generative Structural Theory v2.133 — Equal-Ticket Coverage Lotteries, a Unique Set of Five Orders for Every Ticket Count, and Shortest-Chain Counts for Every 201-Arm Pool. Zenodo. DOI 10.5281/zenodo.24938456

3. Okino, K. (2026). Generative Structural Theory v2.37 — Counting Shortest Chains on Odd Unit-Arm Stars, with Exact Weights for Seven and Nine Arms. Zenodo. DOI 10.5281/zenodo.24575476

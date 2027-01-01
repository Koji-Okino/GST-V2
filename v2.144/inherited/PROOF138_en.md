# Generative Structural Theory v2.138

## Shortest Restarts of Optimal Coverage Lotteries with One Additional Spare, Exact Distance Profiles, and Shortest-Chain Counts for Every 211-Arm Pool

Koji Okino · SD Lab LLC  
ORCID 0009-0003-9273-9813 · December 9, 2026  
DOI 10.5281/zenodo.24975330 · Preprint · CC BY 4.0

### Abstract

How much extra capacity does a shortest path to the empty lottery require? We allow single-ticket additions and removals, keeping each intermediate allocation optimal at its own count. If the least feasible spare capacity is \(R\), then \(R+1\) always suffices for an unrestricted shortest path. At capacity \(R\) the penalty is zero, two or four moves. We classify every allocation by a finite table and prove its distance equations at all counts by translating entire neighborhoods. Among movable allocations pooled over increasing counts, the fraction benefiting from one extra spare tends to \(21/614\). We also establish \(K(88)=3{,}185\) and count shortest chains for every optional-arc pool on 211 arms.

## 1. A choice at thirteen tickets

Each ticket specifies an order of four price settings. A coefficient counts copies of an order. Consider the two allocations
\[
 Y=4ABCD+2CABD+4CADB+2CBAD,\qquad Z=Y+ADCB.
\]
At thirteen tickets, \(Z\) has exactly two legal moves. Removing \(ADCB\) returns to \(Y\). Adding \(CABD\) raises the count to fourteen. This one choice explains the largest possible saving from extra capacity.

| Start | Tickets | Ceiling 12 | Ceiling 13 | Ceiling 14 |
|:--|--:|--:|--:|--:|
| \(Y\) | 12 | Unreachable | 18 moves | 16 moves |
| \(Z\) | 13 | Below start | 19 moves | 15 moves |

At ceiling thirteen, \(Z\) must begin with the removal. The next eighteen moves empty \(Y\). At ceiling fourteen, adding \(CABD\) leaves a state that can be emptied entirely by removals. The first move reverses direction and the total drops by four.

For a path from size \(N\) to zero, every addition requires one further removal. Its length is therefore \(N+2A\), where \(A\) counts all additions. Spare capacity measures only the peak above \(N\). For example, the nineteen-move path from \(Z\) uses three additions without ever exceeding thirteen.

The previous work [1] determines the smallest feasible peak. We ask for the least length under every peak constraint. Section 2 states the classification. Sections 3 and 4 give the distance table and its proof. Sections 5 and 6 count the classes and give short checks for the examples. Sections 7 and 8 continue the rank and chain calculations.

## 2. The fixed experiment and the distance theorem

### What makes a move legal?

In the experiment of [1, 2], 70 continued-fraction histories at denominator 1,003,944 form 42 observational classes for 41 interval query types. A design specifies reading multiplicities that separate each pair in at least \(k=2e+u+1\) readings for \(e\) substitutions and \(u\) marked erasures. A setting covers all minimum-cost designs, including ties. Coverage is the size of their union across selected settings divided by the maximum attainable at the same stage and distance.

A ticket orders the four fixed maximal price families \(A=00,B=01,C=10,D=11\). Its first \(j\) letters select the settings at stage \(j\). Success means attaining a prescribed coverage fraction. The benchmark knows the target and maximizes worst-distance success probability. The lottery knows neither the target nor the distance. Both are fixed independently of the draw. Each stage guarantee is the infimum over targets and distances of success probability divided by the benchmark value.

All 24 permutations are available. Let \(x_o\) count tickets of order \(o\), and put \(N=|x|=\sum_o x_o\). For each order let \(h(o)\) test the following unordered prefixes of lengths one, two and three,
\[
 (C,A),\qquad(AC,AB,AD\text{ or }BC),\qquad(ABC,ACD).
\]
Write \(H(x)=\sum_o x_o h(o)\). For \(N>0\), the endpoint tests of [2] give the four guarantees multiplied by \(N\) as
\[
 (\min(H_1,2H_2),\ \min(H_3,2H_4,3H_5),\ \min(H_6,2H_7),\ N).
\]
Let \(a=\lfloor 2N/3\rfloor\) and \(t=\max\{j\in\mathbb Z_{\ge0}:j+\lceil j/2\rceil+\lceil j/3\rceil\le N\}\). Disjointness bounds the first three numerators by \(a,t,a\), simultaneously attainable [2]. Thus the vertices at size \(N\) are the nonnegative integer allocations satisfying
\[
 H(x)\ge M(N)=(a,\lceil a/2\rceil,t,\lceil t/2\rceil,\lceil t/3\rceil,a,\lceil a/2\rceil).
\]
This includes zero by convention. Edges add or remove one ticket. Sizes below the start are allowed. A vertex with a neighbor is movable. Every positive isolated vertex is unreachable from zero.

### Two quantities to minimize

For a start \(x\) of size \(N\), let \(D_b(x)\) be the shortest length to zero under the **fixed absolute ceiling** \(N+b\) for the entire path. Here \(b\ge0\) is integral. Use infinity for failure. Write \(D\) for unrestricted distance and \(R\) for the least feasible \(b\). At zero both are zero. For movable vertices \(R\le4\) by [1].

**Theorem 1.** For every movable allocation, put \(G=D_R-D\). Then
\[
 \boxed{D_{R+1}=D},\qquad
 D_b=\begin{cases}\infty& b<R,\\ D+G& b=R,\\ D& b>R.\end{cases}
\]
The possible pairs are \((0,0),(0,2),(0,4),(1,0),(1,2),(2,0),(3,0),(4,0)\). Each occurs. The least spare capacity giving length \(D\) is \(R+\mathbf 1_{G>0}\), always at most four. If \(G>0\), precisely two choices are undominated in capacity and length, namely \((R,D+G)\) and \((R+1,D)\).

## 3. Reading the distance table

### A triangle for each type

For \(N>0\) use \(N=33m+r\) with \(1\le r\le33\). Only seven orders score at every prefix length. Their multiplicities appear under the corresponding orders.
\[
 \begin{array}{ccccccc}
 ABCD&ACBD&ACDB&ADCB&CABD&CADB&CBAD\\
 y&p&\ell&w&L+2w+\ell&J+p&Q+p+\ell .
 \end{array}
\]
Here \(p+\ell+w=S\). To see this, fix the multiset of tickets outside the seven orders and the seven excesses \(H-M(N)\). Subtract the outside contributions from the target plus these excesses. If the required core totals are \((c,s,z,y,d',r',t')\), the prefix equations give
\[
 S=s-y,\quad L=z-t'-S,\quad J=t'-S,\quad Q=d'-S .
\]
The other equations follow from the equal stage totals. Conversely, direct substitution recovers the seven totals. Keep all and only nonnegative multiplicities.

At each stage, subtract the sum of its demands from \(N\) to get the available slack. Every outside ticket misses at least one stage, so the sum of the three slacks bounds their number. Enumerate those multisets, subtract their missed stages from the slacks and distribute the nonnegative remainders as weak compositions of lengths two, three and two. This gives each type once.

Increasing \(N\) by 33 adds \(M(33)=(22,11,18,9,6,22,11)\) to the demands. Indeed, increasing the middle numerator by six increases its required total by eleven. The slacks repeat. The parameters \((y,S,L,J,Q)\) increase by \((9,2,5,9,4)\). Across the 33 residues there are 1,081 types. At \(m=0\) all five parameters are at least \(-2\) and \(S_r=S|_{m=0}\le3\).

### From a given allocation to three integers

The columns of \(\texttt{data/bases138.csv}\) after the residue and type are in lexicographic order. Each row gives the formal multiplicities at \(m=p=w=0\), allowing negative coordinates. To locate the type of \(x\), add the following correction on the core and leave all outside coordinates unchanged,
\[
 (0,-p,p+w,-w,p-w,-p,w)-m(9,0,2,0,7,9,6).
\]
Match the result within residue \(r\) and call the zero-based type index \(j\). For \(m\ge1\) put \(d=p-m\) and read \(\texttt{data/labels138.csv}\) at
\[
 (r,j,\min(p,1),\min(\ell,2),\min(w,1),\max(-1,\min(d,2))).
\]
For the first block read \((r,j,p,\ell,w,9)\). Zero uses \((0,0,0,0,0,9)\). The last three columns are \((h,g,c)\). A value \(h=-1\) indicates isolation. Otherwise the proposed values are
\[
 R=h,\qquad G=2g,\qquad D=N+2c+\begin{cases}4\max(0,p-m)&m\ge1,\\0&m=0.\end{cases}
\]
For example, \(Z\) uses \((13,2,0,0,1,9)\), returning \((0,2,1)\). Thus \(D=15\) and \(D_0=19\). The next section proves that these lookups are defined and exact for every allocation.

## 4. Why the finite table proves every distance

**Proof of Theorem 1.** Let \(F_b\) denote the candidate from Sections 2 and 3. At zero set \(F_b=0\). For a positive vertex the equation to prove is
\[
 F_b(x)=1+\min_{z\sim x,\ |z|\le N+b} F_{b+N-|z|}(z),\qquad \min\varnothing=\infty .
\]
A removal frees one place and an addition consumes one. The ceiling stays fixed. The candidates are constant for \(b\ge4\). For \(b\ge5\) every neighbor has at least four places available, so checking \(b=0,\ldots,5\) suffices.

### Finite base

The generator adds layers in order and propagates distance improvements. On layers 0 through 367 it constructs 1,184,105 vertices and 401,234 edges. Recording five ceilings for each start through 363 gives 28,640 distinct keys, including 3,003 individual keys through size 33. Repeated keys agree.

The correctness test uses the equations themselves. A second construction rebuilds layers from the formal bases and joins each lower vertex to all legal one-ticket extensions. There are 390,550 edges through layer 364. At the 1,138,057 positive vertices through 363, including 810,291 isolated vertices, all 6,828,342 equations hold. Zero has the required boundary value. Finite candidates are at least \(N\). All keys occur and the eight stated pairs are exactly those observed. Every endpoint of an edge has finite unrestricted candidate.

### One translation for the entire neighborhood

For \(N\ge364\) we have \(m\ge11\). Subtract two units from \((p,\ell,w)\), preserving the coordinates clipped above at \((2,3,2)\) and the displacement clipped to \([-2,3]\). The smaller block index is \(m-1\).

**High displacement.** If \(d\ge4\), subtract two from \(p\). The new displacement is \(d-1\ge3\).

**Low displacement.** If \(d\le-3\), subtract two in total from the excess of \(\ell,w\) above 3 and 2. This is possible since \(\ell+w=m+S_r-d\ge m+1\). The new displacement is \(d+1\le-2\).

**Middle range.** If \(-2\le d\le3\), subtract one from \(p\) and one from the excess of \(\ell,w\) above those cutoffs. Here \(p\ge9\) and \(\ell+w\ge m-5\ge6\). The displacement stays fixed.

For decrements \((u,v,z)\) the full core vector to subtract is
\[
 T=(9,u,v,z,5+2z+v,9+u,4+u+v),\quad u+v+z=2 .
\]
It has size 33 and scores \(M(33)\). The four other core coordinates stay positive by the parameter bounds. Outside tickets stay fixed. Thus support is unchanged, preserving every possible removal. The demand shift preserves legality in both directions for each addition and removal. Translation gives a bijection on whole neighborhoods.

Each neighbor changes each triangle coordinate and \(d\) by at most one, even across a block boundary, since an upward crossing raises \(m\) by one and raises \(p\) by zero or one. The extra unit retained at each cutoff therefore preserves every neighbor key. A changed coordinate stays on the same clipped side after any single move. Outside tickets and excesses preserve each type. In the high case even the smallest adjacent displacement stays positive after reduction. In the low case even the largest stays nonpositive. In the middle case each displacement stays fixed. Thus every finite candidate falls by 37 in the high case and by 33 otherwise. Infinity and headroom changes persist. Induction transfers the equations and lower bounds. Section 5 completes the distance argument.

## 5. Exact lengths and class counts

### From the equations to shortest paths

Along any permitted path to zero, repeated use of the local inequality gives \(F_b(x)\) as a lower bound on path length. In particular an infinite candidate precludes such a path. From a finite value, choose a minimizing neighbor at every step. The value decreases by one, and only zero can have value zero. This produces a path of the claimed length. Every unrestricted finite path has some finite peak, so stabilization at four gives the unrestricted distance. The support argument also carries the distinction between isolated and movable vertices through the induction. This proves Theorem 1. □

### When the starting count is divisible by 33

**Corollary 2.** At \(N=33k\) with \(k\ge1\), let \(p\) count copies of \(ACBD\). Then
\[
 \boxed{D_0=D=33k+4\max(0,p-k).}
\]
Here \(r=33\) and \(m=k-1\). There is a single type with \(p+\ell+w=2k\). All noninitial rows have \(h=g=0\), with \(c=0\) for \(d\le0\) and \(c=-2\) for \(d\ge1\). Substitution proves the formula. The six allocations at 33 satisfy it by their individual rows. In particular, \(p\le k\) permits removals alone, while \(p=2k\) requires \(37k\) moves at the same zero spare capacity.

### The eight classes in a block of 33 layers

**Theorem 3.** Count each allocation once across \(33m+1,\ldots,33m+33\). The last column gives the actual first block. The polynomial column applies for every \(m\ge1\).

| \(R\) | \(G\) | Number for \(m\ge1\) | \(m=0\) |
|--:|--:|:--|--:|
| 0 | 0 | \((1105m^2+2623m+1610)/2\) | 791 |
| 0 | 2 | \((31m^2+89m+56)/2\) | 28 |
| 0 | 4 | \(4m^2+12m+6\) | 6 |
| 1 | 0 | \((81m^2+209m+152)/2\) | 57 |
| 1 | 2 | \((3m^2+9m+4)/2\) | 2 |
| 2 | 0 | 3 | 3 |
| 3 | 0 | 1 | 1 |
| 4 | 0 | 4 | 3 |

The total movable count is \(614m^2+1477m+925\) for \(m\ge1\) and 891 for \(m=0\). The three positive-penalty rows sum to \(21m^2+61m+36\) for every \(m\ge0\). Removals alone suffice for \(342m^2+834m+532\) allocations. The maximum of each of \(D-N\) and \(D_R-N\) is \(4m+10\), attained only in layer \(33m+7\).

For counts 1 through \(T\), pool all movable allocations with equal weight. As \(T\) grows, the fraction with \(G>0\) tends to \(21/614\) and the fraction with \(D=N\) tends to \(171/307\). These ratios follow from the quadratic leading coefficients. A partial final block contributes at most quadratically to a cubic cumulative total.

## 6. Proof of the counts and small witnesses

### Why three stable blocks suffice

**Proof of Theorem 3.** For \(m\ge12\) the four core entries outside the triangle are positive. Within each type, split \(\ell\) into \(0,1,\ge2\) and \(w\) into \(0,\ge1\). Let \(t\le3\) be the sum of their lower endpoints. Write \(U=2m+S_r-t>m+2\). If both coordinates are fixed, only \(p=U\) occurs, once. With one free coordinate each \(0\le p\le U\) occurs once. With two free coordinates it occurs \(U-p+1\) times.

Split the range of \(p\) into \(0,\ 1\ldots m-1,\ m,\ m+1,\ m+2\ldots U\). Each nonempty cell has a constant key, with endpoints affine in \(m\). Its population is at most quadratic in \(m\). For removals alone impose \(2\max(0,p-m)+c=0\). In the last interval \(c\ge-4\) permits this only at \(p=m+2\), still giving at most quadratic counts.

There are 23,782 stable cells. Summing the counts at \(m=12,13,14\) determines each polynomial by the degree bound. Direct enumeration checks each of these sums and handles \(m=0,\ldots,11\). The coefficients for each residue are in \(\texttt{data/cells138.json}\). Across the eight classes, isolation and removals alone, the only layers requiring an exception are 1, 2, 4, 5, 7 and 13.

Positive penalties occur in residues 1, 4, 9, 10, 12, 13, 19, 22, 25, 27 and 28 for every \(m\ge1\). In the initial block only 12, 13, 19, 22, 25, 27 and 28 occur. The stable support follows from the fixed list of nonempty cells. For \(d\le1\) even the constrained addition count is at most \(2+5+2=9\). In each last interval the maximum occurs at \(U\), giving \(2m+2(S_r-t)+c\) additions, plus \(g\) when constrained. Comparing these equal-slope expressions gives the largest intercept five only at residue seven for both objectives. The finite blocks give the same rule. □

### A direct lower bound at seven tickets

For \(X=2ABCD+3CADB+2CBAD\), the component below eleven has 3, 1, 3 and 7 vertices at sizes seven through ten [1]. It excludes zero. A path with only four additions must therefore add four times before its first removal, then use removals alone. Starting at \(X\), enumerate distinct successors by each forced sign using the seven inequalities. The successive set sizes are
\[
 \underbrace{1,2,4,1}_{\text{four additions}},\qquad
 \underbrace{3,2,1,3,0}_{\text{first five removals}}.
\]
The last zero rules out reaching size six. Five additions are necessary. The path from [1] below attains the bound \(7+2\cdot5=17\) at peak eleven.
\[
 \begin{aligned}
 &+ACBD,\ +CABD,\ +ABCD,\ -ACBD,\ +CABD,\ +ACDB,\\
 &-CADB,\ -ABCD,\ -CABD,\ -ACDB,\ -CBAD,\ -CABD,\\
 &-ABCD,\ -CADB,\ -CBAD,\ -ABCD,\ -CADB .
 \end{aligned}
\]
The separate program \(\texttt{witness138.py}\) verifies this calculation and the examples in Section 1. For each fixed ceiling it collects states at size \(n\) with exactly \(A\) additions from the start, taking removals from \((A,n+1)\) and additions from \((A-1,n-1)\). Increasing \(A\) and decreasing \(n\) within each row gives an exhaustive recurrence.

## 7. Persistent rank 88

**Theorem 4.** On \(2m+1\) arms rank the interior backward spans \(1\le d\le2m-3\) in decreasing order of absolute error [1]. Define \(K(r)\) as the least odd size from which the last \(r\) spans in reverse order have strict ranks 1 through \(r\) at every subsequent odd size. Then
\[
 \boxed{K(88)=3{,}185=K(87)+36.}
\]
Direct sums and binomial moments agree on all 22,267 spans at the seven odd sizes from 3,179 to 3,191. At 3,183 arms, span 3,092 ranks 89th and span two ranks 88th. At 3,185 arms, span 3,094 ranks 88th and span two ranks 89th. The first comparison rules out every earlier threshold.

### Adjacent comparisons and the remaining spans

**Proof.** The supplement \(\texttt{RANK88.md}\) specifies the signed errors, the polynomial degree bounds and the coefficient transformations. Take \(m\ge1592\), \(q=87\), \(s=d+3\), \(p=2m-s\) and \(w=4m-s\). Using falling factorials \((x)_i\), write
\[
 E_p=\frac{U_s}{4mw^4}-\frac{N_s}{B_s},\quad B_s=(s)_3\binom{2m}s,\quad
 L_p=(2m+p)^4(2m)_{p+3},\quad P_p=4mL_pE_p.
\]
For \(0\le p<87\), clear the denominators of \(E_p-E_{p+1}\) and cancel common linear factors. In all 87 cases the resulting numerator and denominator have nonnegative coefficients in \(m-1592\) and positive constants. Hence \(E_0>\cdots>E_{87}\).

For \(p\ge q\) certify both signs of
\[
 (2m-s)_q\left[P_q w^4 B_s\ \pm\ L_q(U_s B_s-4mw^4N_s)\right].
\]
This is a positive multiple of \(E_q\pm E_p\). Expand in \(\binom mj\) and put \(a=2j-s,\ b=s-j,\ \nu=186\). Support requires \(a\ge0,\ b\ge-\nu\). On the quadrants based at \((0,600)\) and \((1200,-186)\), multiply each coefficient by the positive factor
\[
 \frac{2^{2\nu}(b+\nu)!a!(j-1)_{\nu+3}}{2^a j!}.
\]
The result has total degree at most \(3\nu+6=564\). Across four triangular Newton tables of 159,895 entries each, 534,108 coefficients are positive and 105,472 are zero. None is negative. Outside the two quadrants, \(s=a+2b\le2397\).

### Strictness for both parities

On \(b=600\), the first positive horizontal orders are 87 for plus and 88 for minus. Subsequent orders through 89 are positive. For \(s\ge2398\) even, take \(a=88\) for both signs. For odd \(s\), take \(a=87\) for plus and 89 for minus. Then \(b\ge600\) and \(j=(s+a)/2\le m\) for plus at \(p\ge87\) and minus at \(p>87\), since \(p\) and \(s\) have the same parity. Nonnegative Newton coefficients and the indicated positive term give strict positivity.

For \(4\le s\le2397\), all 4,788 signed rows have nonnegative binomial coefficients about 1,592 and positive constants. 1,501 rows required translation before the sign test. Thus \(E_{87}>0\) by the plus sign at equality and \(E_{87}>|E_p|\) for all \(p>87\). This proves persistence. □

## 8. Shortest chains for every 211-arm pool

**Theorem 5.** Label leaves 0 through 210 around a directed rim. Include both directions between each leaf and the center. A pool \(S\) selects any subset of the 44,099 non-rim arcs between distinct leaves. For every starting leaf \(b\) and every such pool, the shortest chain length is 106. With \(C=210!/2^{105}\) the number of shortest chains is
\[
 \boxed{N_b(S)=3C+\sum_{(u,v)\in S} w\bigl((u-b)\bmod211,(v-b)\bmod211\bigr).}
\]
The table \(\texttt{data/arcs.tsv}\) gives the weights at start zero and hence answers all \(2^{44\,099}\) pool queries. An arc's weight counts shortest chains using that arc.

**Proof.** States are inclusion-minimal strongly connected spanning subgraphs. A step deletes at most two arcs and may add arcs simultaneously. Start with the rim and both center arcs at \(b\). End at the bidirectional star. Deleting all 211 rim arcs takes at least 106 steps. The empty pool attains this length with \(3C\) chains [3].

There are at most 212 deletions in 106 steps. Each optional arc used must be deleted before the end. Thus a shortest chain either uses none or uses a single optional arc over one uninterrupted interval. Minimality depends only on the arcs present. The contributions are disjoint, and rotating both endpoints gives the formula. □

### Timing profiles and labelled bins

The inherited identities in \(\texttt{TIMING211.md}\) count introductions at step \(i\) and removals at step \(j\) for \(1\le i<j\le106\). Each arc has 5,565 bins. For example, \(w(0,2)=2\cdot208!/2^{105}=C/21{,}945\). A singleton pool containing that arc gives \((3+1/21945)C\) chains at start zero.

| Family | Arcs | Profiles | Positive bins | Zero bins |
|:--|--:|--:|--:|--:|
| Start-incident | 418 | 209 | 22,050 | 2,304,120 |
| Forward | 21,736 | 208 | 120,939,104 | 21,736 |
| Interior backward | 21,528 | 207 | 117,542,880 | 2,260,440 |
| One boundary contact | 416 | 208 | 804,440 | 1,510,600 |
| Both contacts | 1 | 1 | 105 | 5,460 |
| Total | 44,099 | 833 | 239,308,579 | 6,102,356 |

The formula evaluation and compressed reconstruction agree on 4,635,645 profile integers. A separate decoder expands the labelled bins from the compressed profiles. Its output and the direct expansion agree in byte count, whole-stream SHA-256 and all 24 part digests, including the zero bins.

The canonical stream contains 245,410,935 data rows and 90,260,361,457 ASCII bytes including the header. It is hashed incrementally. The first 23 parts each cover nine tails and the last covers 207 through 210. The largest part has 3,914,078,840 bytes. The rotation check covers all 9,304,889 start-arc pairs.

## 9. Reproduction and scope

### Reading a shortest path

An allocation is specified by its nonzero multiplicities. The query program returns the minimum spare count, the length at that capacity, the unrestricted length and the least capacity giving that length. With a specified ceiling it selects neighbors whose remaining distance drops by one. The same ceiling is used at every step. Reversing the output gives a shortest construction from zero under that ceiling.

For \(Z\) at ceiling fourteen, the following path illustrates the single addition followed by fourteen removals. The signs specify additions and removals of the indicated orders.
\[
 \begin{aligned}
 &+CABD,\ -ABCD,\ -CADB,\ -CBAD,\ -CADB,\\
 &-ABCD,\ -CABD,\ -ADCB,\ -CABD,\ -CABD,\\
 &-ABCD,\ -CADB,\ -CBAD,\ -ABCD,\ -CADB .
 \end{aligned}
\]
The six paths in \(\texttt{data/examples138.json}\) give every successive size as well as the orders. A shortest path may have several realizations.

### Computational checks

The generator uses affine types. A separate enumeration constructs the 24 indicator columns directly and runs a new breadth-first search from zero at each ceiling from 0 through 136. For the 72,363 allocations of sizes 1 through 132, all 361,815 distances at spare budgets zero through four agree with the table, including unreachable cases.

Of the 21,124 movable allocations in that range, 20,320 attain the unrestricted length at minimum capacity, 652 save two moves with another spare, and 152 save four. Exactly 11,920 need only removals. The first saving occurs at twelve tickets.

The finite Bellman equations and the neighborhood reduction prove the all-count result. The separate searches check the implementation on a finite range. The coverage endpoint reduction, error convention, empty-pool formula and general timing identities are inherited [1–3]. The conclusions refer to the stated experiment and move rules. All computations are author-side. Independent external verification remains open.

To reproduce the calculations, run `python -B -X utf8 verify138.py` in a clean extraction with Python and Node.js. The default verifies the manifest and recomputes the rank and both complete streams. The `--quick` option checks the saved evidence for those three calculations and repeats the smaller tests. The calculation limit is 27,500,000,000 bytes. The distribution includes the proof sources, supplements, tables, execution records and SHA-256 manifest.

### References

1. Okino, K. (2026). Generative Structural Theory v2.137 — Serial Reachability of Optimal Coverage Lotteries, Exact Restart Capacities, Isolated Allocations, and Shortest-Chain Counts for Every 209-Arm Pool. Zenodo. DOI 10.5281/zenodo.24975268

2. Okino, K. (2026). Generative Structural Theory v2.133 — Equal-Ticket Coverage Lotteries, a Unique Set of Five Orders for Every Ticket Count, and Shortest-Chain Counts for Every 201-Arm Pool. Zenodo. DOI 10.5281/zenodo.24938456

3. Okino, K. (2026). Generative Structural Theory v2.37 — Counting Shortest Chains on Odd Unit-Arm Stars, with Exact Weights for Seven and Nine Arms. Zenodo. DOI 10.5281/zenodo.24575476

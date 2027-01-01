# Generative Structural Theory v2.139

## Counting Shortest Restarts of Optimal Coverage Lotteries, a Sharp Factor of 64 Every 33 Tickets, Ten Patterns of Spare Use, and Shortest-Chain Counts for Every 213-Arm Pool

Koji Okino · SD Lab LLC  
ORCID 0009-0003-9273-9813 · December 9, 2026  
DOI 10.5281/zenodo.24975370 · Preprint · CC BY 4.0

### Abstract

We count the shortest ways to empty an optimal coverage lottery by adding or removing one ticket at a time. Every intermediate lottery must remain optimal at its own size. At each starting size, the minimum and the greatest common divisor of the positive path counts coincide. Both multiply by 64 every 33 tickets. Even under an absolute ceiling, if we fix every size along a shortest path, the count for that history is divisible by the minimum at its peak size. Across all movable starts, there are exactly ten possible sets of spare capacities attained by shortest paths. Three have gaps. We give exact population formulas and a generating polynomial for paths consisting entirely of removals. Two further results establish rank persistence at \(K(89)=3{,}221\) and count shortest chains for every optional-arc pool on 213 arms.

## 1. Why no shortest path peaks at 19 tickets

A ticket lists four price settings in order. Consider the following lottery with 18 equally likely tickets, where coefficients give multiplicities.
\[
 T=5ABCD+ACBD+2CABD+6CADB+4CBAD.
\]
It takes 22 moves to empty \(T\). Every shortest path therefore includes two additions and twenty removals. Only two pairs of positions for the additions occur among all 128 shortest paths.

| Addition steps | Successive runs of moves | Peak | Paths |
|:--|:--|--:|--:|
| 1 and 2 | Add 2, remove 20 | 20 | 64 |
| 10 and 11 | Remove 9, add 2, remove 11 | 18 | 64 |

At ceiling 19, all 64 paths in the second row remain available. Every shortest path that reaches 19 also reaches 20. Raising the ceiling from 18 to 19 changes nothing, while raising it to 20 doubles the count. Section 8 gives a direct way to reproduce both rows.

This example separates three questions. How many spare places permit a restart? How many permit a shortest restart? Which numbers of spare places do shortest restarts actually use? The distance theorem of [1] answers the first two. We answer the third and count the paths.

\newpage

## 2. The graph and the counting rule

### Optimal allocations

In the fixed identification experiment of [1, 2], 70 continued-fraction histories at denominator 1,003,944 form 42 observational classes for 41 interval query types. With \(e\) substitutions and \(u\) marked erasures, each pair must be separated by at least \(2e+u+1\) readings. A price setting covers all designs of minimum cost, including ties. Coverage at a stage is the size of the union divided by the largest union possible at that stage and distance.

A ticket orders the four maximal price families \(A=00,B=01,C=10,D=11\). Its first \(j\) letters select the settings at stage \(j\). Success means reaching a prescribed coverage fraction. A benchmark knows the target and maximizes worst-distance success probability. The lottery knows neither parameter. Both are fixed independently of the draw. Each stage guarantee is the infimum over targets and distances of success probability relative to the benchmark.

All 24 orders are available. Let \(x_o\) be the nonnegative integer count of order \(o\), \(N=|x|=\sum_o x_o\), and \(H(x)=\sum_o x_o h(o)\). The seven entries of \(h(o)\) test the following unordered prefixes of lengths one, two and three, respectively.
\[
 (C,A),\qquad (AC,AB,AD\text{ or }BC),\qquad (ABC,ACD).
\]
For positive \(N\), the four guarantees multiplied by \(N\) are [2]
\[
 (\min(H_1,2H_2),\ \min(H_3,2H_4,3H_5),\ \min(H_6,2H_7),\ N).
\]
Put \(a=\lfloor 2N/3\rfloor\) and \(t=\max\{i\in\mathbb Z_{\ge0}:i+\lceil i/2\rceil+\lceil i/3\rceil\le N\}\). The simultaneous maxima are \((a,t,a,N)\). Thus the vertices, including zero, satisfy
\[
 H(x)\ge M(N)=(a,\lceil a/2\rceil,t,\lceil t/2\rceil,\lceil t/3\rceil,a,\lceil a/2\rceil).
\]

### Distances, ceilings and peaks

A restart is a path to zero. An edge adds or removes one ticket. A path may fall below its initial size. Its signed sequence of orders identifies it uniquely from a fixed start. Copies of the same order are indistinguishable. A positive vertex with a neighbor is movable. Other positive vertices are isolated.

Let \(D_b\) be the distance to zero with absolute ceiling \(N+b\) fixed throughout, \(D\) the unrestricted distance, \(R\) the least feasible \(b\), and \(G=D_R-D\). On movable starts [1],
\[
 D_b=\infty\ (b<R),\qquad D_R=D+G,\qquad D_b=D\ (b>R).
\]
The peak of a path is its largest size, including the start. Write \(C_j(x)\) for the number of length-\(D\) paths with peak exactly \(N+j\), and \(P(x)=\{j:C_j(x)>0\}\). When \(D_b=D\), the capped count is \(\sum_{j\le b} C_j(x)\). If \(D_b>D\) is finite, a separate count at the longer length is required.

\newpage

## 3. Ten ways to use spare capacity

**Theorem 1.** The following list gives every possible \(P(x)\) for a positive movable start. Each row records the first size and the nonzero counts for one witness at that size, in increasing order of spare use. The last column gives every compatible pair \((R,G)\).

| \(P(x)\) | First size | Counts for one witness | Possible \((R,G)\) |
|:--|--:|:--|:--|
| \(\{0\}\) | 1 | 1 | \((0,0)\) |
| \(\{1\}\) | 4 | 2 | \((0,2),(0,4),(1,0)\) |
| \(\{2\}\) | 9 | 8 | \((1,2),(2,0)\) |
| \(\{3\}\) | 8 | 8 | \((3,0)\) |
| \(\{4\}\) | 7 | 8 | \((4,0)\) |
| \(\{0,1\}\) | 13 | 16, 32 | \((0,0)\) |
| \(\{0,2\}\) | 18 | 64, 64 | \((0,0)\) |
| \(\{1,2\}\) | 22 | 16, 16 | \((1,0)\) |
| \(\{0,1,3\}\) | 35 | 6,144, 6,144, 1,024 | \((0,0)\) |
| \(\{1,2,4\}\) | 34 | 12,288, 6,144, 1,024 | \((1,0)\) |

There are thirteen joint classes. **Every unrestricted shortest path uses at most four spares.** The least capacity admitting one such path is \(\min P=R+\mathbf1_{G>0}\). Admitting all requires \(\max P\), at most three more. When \(G>0\), every shortest path uses exactly \(R+1\) spares.

For example, let \(U=9ABCD+2ACBD+4CABD+12CADB+7CBAD\). Starting at \(U\) gives 19,456 paths of length 42. Starting at \(U+ABCD\) gives 13,312 paths of length 41. Both attain the same absolute peaks, 35, 36 and 38. The shift of the starting size changes the support from \(\{1,2,4\}\) to \(\{0,1,3\}\). The two examples attain the bound of three.

### Proof of Theorem 1. The local identity

Give zero the single empty path, with \(C_0(0)=1\). At a positive movable vertex retain exactly the neighbors \(y\) satisfying \(D(y)=D(x)-1\). Splitting off the first move gives
\[
 P(x)=\bigcup_{y\sim x,\ D(y)=D(x)-1}
       \{\max(0,j+|y|-|x|): j\in P(y)\}.
\]
For the counts, add \(C_j(y)\) to the entry indexed by the displayed maximum for every such pair \((y,j)\). Distinct first moves give disjoint sets of paths. Strict decrease of distance gives uniqueness by induction. To certify the supports at every size, we now verify this identity for a finite table and transfer the identity to larger sizes.

\newpage

## 4. From a finite table to every size

### Types and table addresses

Use \(N=33m+r\), \(1\le r\le33\), in Sections 4 and 5. A type fixes the multiset outside the seven orders below and all seven excesses \(H(x)-M(N)\). The core equations of [1] give
\[
\begin{array}{ccccccc}
ABCD&ACBD&ACDB&ADCB&CABD&CADB&CBAD\\
y&p&\ell&w&L+2w+\ell&J+p&Q+p+\ell .
\end{array}
\]
Here \(p+\ell+w=2m+S_r\), where \(S_r\) also depends on the type. Increasing \(m\) by one adds \((9,2,5,9,4)\) to \((y,2m+S_r,L,J,Q)\). At \(m=0\) each parameter is at least \(-2\) and \(S_r\le3\). Each outside order misses at least one stage, so the sum of the three stage slacks bounds the outside multiset. Distributing the remaining slacks among the indicators gives 1,081 types over the 33 layers.

To find the zero-based type index \(i\), add the following vector on the core, leaving the other entries unchanged, then match the formal row in `data/bases138.csv` for \(r\).
\[
 (0,-p,p+w,-w,p-w,-p,w)-m(9,0,2,0,7,9,6).
\]
For \(m\ge1\), put \(d=p-m\). The key is
\[
 (r,i,\min(p,1),\min(\ell,2),\min(w,1),\max(-1,\min(d,2))).
\]
At \(m=0\) use \((r,i,p,\ell,w,9)\), and at zero use \((0,0,0,0,0,9)\). In `data/labels138.csv` a final triple \((h,g,c)\) with \(h<0\) means isolation. Otherwise [1] gives
\[
 R=h,\quad G=2g,\quad D=N+2c+4\mathbf1_{m\ge1}\max(0,p-m).
\]
The same key in `data/peaks139.csv` gives the candidate mask \(\sum_{j\in P}2^j\). Isolated states have mask zero and are omitted. The empty state has mask one.

### Checking the equations

The candidate generator uses layers 0 through 367. A separate construction rebuilds the formal types and tries all 24 additions from each lower endpoint. It checks 390,550 edges through layer 364 and the identity at all 1,138,057 positive centers through 363. There are 327,766 movable and 810,291 isolated centers. Every one of the 28,640 keys occurs, including 7,982 with a nonzero mask.

For an upward first move the suffix mask shifts left one bit. For a downward move it shifts right one bit with the old low bit retained by union. No high bit is discarded. Thus a path needing five spares would violate a checked equality. Zero has the required boundary value.

\newpage

## 5. Translating neighborhoods and counting starts

### One translation for every neighbor

For \(m\ge11\), decrease \((p,\ell,w)\) by \((u,v,z)\) of sum two. Take \(u=2\) for \(d\ge4\), \(u=0\) for \(d\le-3\), and \(u=1\) otherwise. Take the rest from the excesses of \(\ell,w\) above 3 and 2. In the low case \(\ell+w\ge m+1\). In the middle case \(p\ge9\) and \(\ell+w\ge m-5\ge6\). These bounds ensure the required decrements exist. Subtract the core vector
\[
 V=(9,u,v,z,5+2z+v,9+u,4+u+v).
\]
It has size 33 and scores \(M(33)=M(N)-M(N-33)\). The four other core entries remain positive. All removals and additions therefore correspond in both directions. Outside orders and excesses stay fixed. The retained cutoffs \((2,3,2)\) and \([-2,3]\) leave one unit of margin for a neighbor. Even across a block boundary \(d\) changes by at most one per move.

The keys agree at corresponding centers and neighbors. In the high case all their positive parts of \(d\) decrease by one, in the low case they vanish on both sides, and in the middle case \(d\) is unchanged. Every finite distance decreases uniformly by 37 in the high case and 33 otherwise. The signs and distance drops of all relevant edges agree. Induction on the center size transfers the set identity. Induction on distance now identifies the masks with the true supports. The observed keys give exactly the rows of Theorem 1. This argument transfers supports without assuming equality of path counts. \(\square\)

### Populations in a block

**Theorem 2.** Count each movable allocation once over sizes \(33m+1,\ldots,33m+33\). The first block is listed separately.

| Spare use \(P\) | Population for \(m\ge1\) | At \(m=0\) |
|:--|:--|--:|
| \(\{0\}\) | \(507m^2+1225m+761\) | 748 |
| \(\{1\}\) | \((119m^2+319m+216)/2\) | 90 |
| \(\{2\}\) | \((3m^2+9m+10)/2\) | 5 |
| \(\{3\}\) | \(1\) | 1 |
| \(\{4\}\) | \(4\) | 3 |
| \(\{0,1\}\) | \((83m^2+153m+76)/2\) | 37 |
| \(\{0,2\}\) | \((7m^2+19m+12)/2\) | 6 |
| \(\{1,2\}\) | \(m+2\) | 1 |
| \(\{0,1,3\}\) | \(m(m+1)/2\) | 0 |
| \(\{1,2,4\}\) | \(m(m+1)/2\) | 0 |
| **Total** | \(614m^2+1477m+925\) | **891** |

\newpage

### Proof of Theorem 2

For \(m\ge12\) the four core entries outside the triangle are positive. Split \(\ell\) into \(0,1,\ge2\) and \(w\) into \(0,\ge1\). If \(t\) is the sum of the lower endpoints, set \(U=2m+S_r-t>m+2\). When both coordinates are fixed, \(p=U\) occurs once. With one or two free coordinates, each \(0\le p\le U\) has weight 1 or \(U-p+1\), respectively. Split this range into
\[
 0,\quad 1\ldots m-1,\quad m,\quad m+1,\quad m+2\ldots U .
\]
Each cell has a constant key and affine endpoints. Summing its weights gives a polynomial of degree at most two. The 23,782 stable cells at \(m=12,13,14\) thus determine all formulas. Enumeration checks blocks 0 through 14. The residue formulas in `data/census139.json` have exceptions only at sizes 1, 2, 4, 5 and 7. This proves the table. \(\square\)

For the thirteen joint counts, only two rows need splitting. By [1] the \((0,2)\) and \((0,4)\) parts of \(\{1\}\) have sizes \((31m^2+89m+56)/2\) and \(4m^2+12m+6\). The remainder for \((1,0)\) is \(40m^2+103m+74\) for \(m\ge1\), and 56 at zero. Within \(\{2\}\), exactly three starts have \((2,0)\) in every block. The rest have \((1,2)\).

### Where gaps occur

A gap means a missing integer between the smallest and largest spare uses. Checking every key gives a gap precisely when \(p>m+\mathbf1_{r=33}\) and the pair \((r,i)\) appears below.

| Support | Residue and type index |
|:--|:--|
| \(\{1,2,4\}\) | \((1,6)\) |
| \(\{0,1,3\}\) | \((2,1)\) |
| \(\{0,2\}\) | \((3,0),(18,0),(18,2),(21,0),(24,1),(24,4),(33,0)\) |

Summing the three rows gives \(3(m+1)(3m+4)/2\) starts with a gap in every block. Exactly \(m(m+1)\) starts have three possible spare uses. More than one use occurs for \(46m^2+88m+46\) starts when \(m\ge1\), and for 44 starts when \(m=0\).

Pooling all movable allocations from size one through a growing upper bound, with each allocation weighted equally, gives the following limiting fractions.
\[
 \Pr(|P|>1)\to\frac{23}{307},\qquad
 \Pr(\text{gap})\to\frac{9}{1228},\qquad
 \Pr(|P|=3)\to\frac1{614}.
\]
These are ratios of the quadratic leading coefficients. An incomplete last block contributes at most quadratically to a cubic cumulative total.

\newpage

## 6. A sharp divisor for every size history

**Theorem 3.** Let \(S=\{2,8,14,17,26,32\}\). For \(M=33k+r\), now with \(0\le r<33\), define
\[
 e(M)=6k+|\{s\in S:s\le r\}|,\qquad B(M)=2^{e(M)}.
\]
Fix a start and, optionally, an absolute ceiling. Among shortest paths in that problem, fix the entire sequence of sizes from the start to zero. If its maximum is \(M\), the number of paths with that sequence is divisible by \(B(M)\). In particular \(B(N+j)\mid C_j(x)\).

At any starting size \(N\), the minimum and the greatest common divisor of the positive total shortest-path counts both equal \(B(N)\). This holds without a ceiling and for each fixed ceiling at least \(N\), restricting to reachable starts. In particular,
\[
 \boxed{B(N+33)=64B(N).}
\]

### Last visits select disjoint segments

**Proof.** Every positive height \(q\le M\) is visited on the way from the peak to zero. For each \(q\) whose residue belongs to \(S\), select the last visit to \(q\). The next two moves must be removals. An addition at either step would force another visit to \(q\). At residue 26, Section 7 proves that the first five moves must be removals. The corresponding height intervals are disjoint, including across the block boundary, so these segments share no move.

Fix the endpoints of a segment. Read it backwards as successive additions. For each type at the lower end, start with its score vector. At each step try all 24 orders, retaining exactly the extensions meeting the next demand vector. Group by the multiset added. The lower type fixes the scores. Translating both scores and demands by multiples of \(M(33)\) preserves all tests. Even a formal base with negative entries supplies the correct scores for this test, since additions from an actual lower endpoint preserve nonnegativity.

| Residue of \(q\) | Removals | Lower type and multiset pairs | Legal orders per pair |
|--:|--:|--:|:--|
| 2 | 2 | 8 | 2 each |
| 8 | 2 | 2 | 2 each |
| 14 | 2 | 3 | 2 each |
| 17 | 2 | 1 | 2 |
| 26 | 5 | 3 | 4, 6, 2 |
| 32 | 2 | 1 | 2 |

Partition the paths by the segment endpoints and all moves outside the segments. Every combination of legal internal orders preserves the size history, the ceiling and the length. Hence it is shortest. Each part has size equal to a product of \(e(M)\) even factors. Summing proves the claimed divisor, first by history and then by peak. Since \(M\ge N\), it also proves divisibility by \(B(N)\) for the total.

\newpage

## 7. The five removals and sharpness

### Last visit to a height congruent to 26

At \(q=33m+26\), every movable row of [1] has \(R=G=0\). A shortest suffix with any fixed ceiling at least \(q\) therefore has unrestricted length. Indeed a suffix of a capped shortest path is optimal at that same ceiling, and a length-\(D\) suffix is already available at ceiling \(q\). Every subsequent move decreases unrestricted distance by one.

After \(i\) successive distance-decreasing removals from \(q\), test for a distance-decreasing addition. For \(i=1,3,4\) there is none. For \(i=2\) such an addition can occur, but then every distance-decreasing next move is an addition back to \(q\). This contradicts the choice of the last visit. Thus five removals are forced. The finite test in `cuts139.py` starts with all 6,390 movable vertices for \(0\le m\le19\). At each depth it takes all decreasing removals, tests all increasing-size successors with distance drop one, and checks the extra step in the second case.

### Why radius five suffices for all larger blocks

For \(m\ge20\) the unique type at residue 26 has \(p+\ell+w=2m+2\). Preserve the center coordinates clipped above at \((6,7,6)\) and \(d=p-m\) clipped to \([-6,7]\). Use the vector \(V\) of Section 5 with the following choices.

- If \(d\ge8\), take two from \(p\). The new displacement is at least 7.
- If \(d\le-7\), take two from the excess of \(\ell,w\) above 7 and 6. Their sum is at least \(m+9\), and the new displacement is at most \(-6\).
- Otherwise take one from \(p\) and one from those excesses. Here \(p\ge14\) and \(\ell+w\ge m-5\ge15\). The displacement stays fixed.

Every sequence of up to five signed moves stays in residues 21 through 31. The four other core entries exceed five after reduction. A reduced triangle coordinate starts at least five above its key cutoff. All other coordinates agree. Thus nonnegativity and each score test agree in both directions along every such sequence. All keys match, since the displacement changes by at most five. The distance shift throughout is 37 in the high case and 33 otherwise. This transfers the local test by induction. Its longest probes use four removals and one addition, or two removals, an addition and a further move.

At residue 26 the three removed multisets in Section 6, in the order of their counts 4, 6 and 2, are
\[
\begin{aligned}
 &ABCD+ACBD+2CADB+CBAD,\\
 &ABCD+ACDB+CABD+CADB+CBAD,\\
 &ABCD+ADCB+2CABD+CADB.
\end{aligned}
\]
The other fifteen pairs and all three of these are recorded in `data/cuts139.json`.

\newpage

### Attaining the divisor at every size

Put \(T_w=9ABCD+2ADCB+9CABD+9CADB+4CBAD\). At size \(33m\), the sole optimal allocation without \(ACBD\) or \(ACDB\) is \(mT_w\). There are 64 removal paths from \(T_w\). For each \(1\le r\le33\), the witness list in `data/cuts139.json` gives a start \(y_r\) with neither order and exactly \(B(r)\) removal paths. These small counts follow from assigning one path to zero and summing over all legal single removals at each successive size.

Every removal path from \(mT_w+y_r\) passes through \(mT_w\). The prefix removes precisely \(y_r\), so subtracting \(mT_w\) leaves a nonnegative path from \(y_r\) to zero, and conversely. The score shift preserves optimality. Apply the same argument to the remaining blocks. The product is \(B(r)64^m=B(33m+r)\). Removals alone attain the length lower bound, so every shortest path of this start is counted under any admissible ceiling. This proves sharpness, and hence the gcd assertion of Theorem 3. \(\square\)

## 8. Multiples of 33 and explicit paths

**Corollary 4.** At \(N=33k\), let \(p,\ell,w\) count \(ACBD,ACDB,ADCB\). The number of removal-only paths from that start is
\[
 \boxed{[P^p L^\ell W^w]\big\{64(L+W)(3L+W+2P)\big\}^{k}.}
\]
Here \(P,L,W\) are formal variables. The sum over all starts is \(768^k\).

**Proof.** At multiples of 33 all scores equal their demands. The multiset removed between two consecutive such sizes therefore has scores \(M(33)\). Subtracting the lower endpoint identifies the segment with a removal path from that multiset to zero. Conversely a path on this multiset can be added to any lower endpoint. The five positive one-block counts are

| \((p,\ell,w)\) | \((0,2,0)\) | \((0,1,1)\) | \((0,0,2)\) | \((1,1,0)\) | \((1,0,1)\) |
|:--|--:|--:|--:|--:|--:|
| Paths | 192 | 256 | 64 | 128 | 128 |

The triangle and \(k\) uniquely specify the start. Multiplication records ordered blocks and adds their exponents. Setting all variables to one gives the total. \(\square\)

By [1] and Sections 3–5 the distance and support are
\[
 (D,P(x))=\begin{cases}
 (33k,\{0\})&p\le k,\\
 (33k+4(p-k),\{0,2\})&p>k.
 \end{cases}
\]
In the second case the coefficient vanishes. For example, \(9ABCD+2ACBD+5CABD+11CADB+6CBAD\) takes 37 moves. Six size histories give 512 paths each. Only the pair of additions at steps 1 and 2 uses two spares. The other five pairs start at steps 7, 10, 13, 16 and 25 and use no spare capacity.

\newpage

### Selecting a path by rank

For a fixed absolute ceiling, keep edges along which the distance at that ceiling drops by one. At every state, aggregate suffix counts by absolute peak in order of increasing distance. For a requested exact peak, a suffix qualifies when the larger of its peak and the peak already seen equals the requested value. This also works for unrestricted paths with the corresponding distance function.

The program `query139.py` orders removals before additions and uses lexicographic order within each sign. For a one-based rank, subtract whole groups of qualifying suffixes until reaching the group that contains the rank. Follow its first edge and repeat. The memory requirement depends on the shortest-path graph reachable from the given start. The distribution records first and last examples for each nonempty peak class of the ten witnesses.

### A direct count for the opening example

For a given allowance of exactly \(a\) additions, try each legal removal and, if \(a>0\), each legal addition with the remaining allowance decreased by one. The quantity \(N+2a\) drops by one in either case. Stop on reaching zero and accept only if the allowance is exhausted. Record the positions of the additions and sum over choices of ticket order. The first successful allowance gives the shortest paths.

This calculation uses only the seven inequalities. It produces two size histories for \(T\), six for the 33-ticket example, and thirteen each for \(U\) and \(U+ABCD\). The full lists appear in `data/histories139.json`. At 34 tickets the six histories peaking at 35 contribute 2,048 paths each. The six peaking at 36 and the one peaking at 38 contribute 1,024 each. At 35 tickets all thirteen contribute 1,024 each.

### Capped counts at the earlier witnesses

Write \(X=2ABCD+3CADB+2CBAD\), \(Y=4ABCD+2CABD+4CADB+2CBAD\) and \(Z=Y+ADCB\), as in [1]. Counts refer to shortest paths at the ceiling in that row.

| Start | Size | Ceiling | Moves | Paths |
|:--|--:|--:|--:|--:|
| \(X\) | 7 | 11 | 17 | 8 |
| \(Y\) | 12 | 13 | 18 | 16 |
| \(Y\) | 12 | 14 | 16 | 32 |
| \(Z\) | 13 | 13 | 19 | 16 |
| \(Z\) | 13 | 14 | 15 | 8 |

For \(Z\), the higher ceiling saves four moves and halves the shortest-path count. The sixteen paths of length nineteen still exist at ceiling fourteen. They cease to be shortest. This explains why a change of ceiling can decrease the count when it changes the distance.

\newpage

## 9. Persistence at rank 89

The remaining two problems concern odd stars. Their notation is local to each section. For \(2m+1\) arms, order the interior backward spans \(1\le d\le 2m-3\) by decreasing absolute error. Let \(K(r)\) be the least odd arm count from which the last \(r\) spans, in reverse order, occupy the first \(r\) positions strictly at every larger odd count as well.

**Theorem 5.** \(K(89)=3{,}221\), an increase of 36 over \(K(88)=3{,}185\).

**Proof.** Direct and moment calculations agree on all 22,519 signed fractions at the seven odd sizes 3,215 through 3,227. At 3,219 arms span 3,127 ranks 90th and span 2 ranks 89th. At 3,221 arms span 3,129 ranks 89th and span 2 ranks 90th. It remains to prove persistence.

Use the signed error in `RANK89.md`, with \(q=88\), \(s=d+3\), \(p=2m-s\), \(w=4m-s\) and falling factorials \((x)_i\). The supplement specifies the numerators and derives the degree bounds. Write
\[
 E_p=\frac{U_s}{4mw^4}-\frac{N_s}{B_s},\quad B_s=(s)_3\binom{2m}s,\qquad
 L_p=(2m+p)^4(2m)_{p+3},\quad P_p=4mL_p E_p.
\]
For \(0\le p<88\) clear the denominators of \(E_p-E_{p+1}\) and cancel common linear factors. In all 88 cases numerator and denominator have nonnegative coefficients in \(m-1610\) with positive constant terms. Hence \(E_0>\cdots>E_{88}\) for \(m\ge1610\).

For \(p\ge q\), test both signs of the following positive multiple of \(E_q\pm E_p\).
\[
 (2m-s)_q\left[P_q w^4 B_s\ \pm\ L_q(U_sB_s-4mw^4N_s)\right].
\]
In the basis \(\binom mj\), put \(a=2j-s,\ b=s-j,\ \nu=188\). Support requires \(a\ge0,b\ge-\nu\). On the quadrants based at \((0,600)\) and \((1200,-188)\), scale each coefficient by
\[
 \frac{2^{2\nu}(b+\nu)!a!(j-1)_{\nu+3}}{2^a j!}.
\]
The result has total degree at most \(3\nu+6=570\). Four triangular Newton tables of 163,306 entries each contain 545,490 positive and 107,734 zero coefficients. None is negative. Outside both quadrants \(s=a+2b\le2397\). For \(4\le s\le2397\) all 4,788 signed rows have nonnegative binomial coefficients about 1,610 and positive constants. Of these, 1,519 required translation.

On \(b=600\) positive horizontal orders start at 88 for plus and 89 for minus and continue through 90. For \(s\ge2398\) choose \(a=89\) for odd \(s\) and \(a=88,90\) for even \(s\) in the plus and minus tests, respectively. Since \(s\) and \(p\) have equal parity, \(b\ge600\) and \(j=(s+a)/2\le m\) for plus at \(p\ge q\) and minus at \(p>q\). A positive Newton term therefore contributes. Plus at equality yields \(E_q>0\), and both signs yield \(E_q>|E_p|\) for \(p>q\). The failure at 3,219 proves minimality. \(\square\)

\newpage

## 10. Shortest chains for every 213-arm pool

Label the leaves from 0 through 212 around a directed rim. Include both directions between the center and each leaf. A pool \(S\) selects any subset of the 44,943 non-rim arcs between distinct leaves. States are inclusion-minimal strongly connected spanning subgraphs. A step deletes at most two arcs and may add arcs simultaneously. Start with the rim and the two center arcs at leaf \(b\). End at the bidirectional star.

**Theorem 6.** For every start \(b\) and every one of the \(2^{44\,943}\) pools, the shortest length is 107. Put \(C=212!/2^{106}\). The shortest-chain count is
\[
 \boxed{N_b(S)=3C+\sum_{(u,v)\in S}w\big((u-b)\bmod213,(v-b)\bmod213\big).}
\]
The weight \(w(u,v)\) counts shortest chains using that arc when the start is zero.

**Proof.** Removing 213 rim arcs requires at least 107 steps. The empty pool already attains this length with \(3C\) chains [3]. At most 214 deletions are available. Every optional arc used must be deleted before the end. Thus at most one such arc occurs, over one uninterrupted interval. Whether a state is minimal depends only on its present arcs. The classes counted by different optional arcs are disjoint, and rotation of both endpoints reduces every start to zero. \(\square\)

### From timing profiles to labelled counts

The inherited formulas in `TIMING213.md` count chains by introduction step \(i\) and removal step \(j\), with \(1\le i<j\le107\). Each arc has 5,671 timing bins. For example, only \((i,j)=(1,2)\) contributes to \(w(0,2)=2\cdot210!/2^{106}=C/22{,}366\). Thus the singleton pool containing this arc gives \((3+1/22{,}366)C\) chains at start zero.

| Family | Arcs | Profiles | Positive bins | Zero bins |
|:--|--:|--:|--:|--:|
| Start-incident | 422 | 211 | 22,472 | 2,370,690 |
| Forward | 22,155 | 210 | 125,618,850 | 22,155 |
| Interior backward | 21,945 | 209 | 122,123,925 | 2,326,170 |
| One boundary contact | 420 | 210 | 827,330 | 1,554,490 |
| Both contacts | 1 | 1 | 106 | 5,565 |
| **Total** | **44,943** | **841** | **248,592,683** | **6,279,070** |

The 841 profiles contain 4,769,311 integers. Direct formula expansion and a separate decoder for compressed profiles agree on all 254,871,753 labelled bins, including zero bins, as checked by byte count and SHA-256 for the complete stream and 24 contiguous parts. The stream has 94,793,403,433 ASCII bytes including its header. The first 23 parts cover nine tails each, the last covers tails 207 through 212, and the largest has 4,071,499,045 bytes. The rotation test covers 9,572,859 start-arc pairs.

\newpage

## 11. Reproduction and scope

### Checks on the lottery graph

The support proof uses the finite equations and the two inductions in Sections 3–5. The divisibility proof uses the disjoint segments and the radius-five argument in Sections 6–7. The following finite checks test the implementations.

| Calculation | Range or object | Checked |
|:--|:--|--:|
| Raw breadth-first searches | Ceilings 0 through 136 | 137 |
| Start and ceiling comparisons | Sizes 1 through 132 | 361,815 |
| Reachable comparisons | Spare allowances 0 through 4 | 103,989 |
| Exact nonzero peak counts | Sizes 0 through 363 | 351,261 |
| Complete size histories | Sizes 1 through 66 | 59,734 |
| Removal polynomial | Multiples of 33 through 363 | 1,221 starts |
| Joint class populations | 13 classes in 15 blocks | 195 |
| Radius-five comparison | Layer 686 to layer 653 | 946 starts |

The raw search constructs the 24 columns directly and compares all five allowances for 72,363 starts. All distances agree. When the unrestricted length is feasible, the capped counts equal the corresponding partial sums. In 804 cases the minimum feasible ceiling increases the length, by two moves in 652 and by four in 152. These longer optima are counted separately. All reachable counts pass the divisibility test. The size-history test covers 19,201 reachable start-ceiling pairs. The check of the first radius-five translation compares 136,801 paired states and 225,298 directed legal steps, counted separately for each center.

### Reproducing the calculations

In a clean extraction run `python -B -X utf8 verify139.py` with Python 3.10 or later, assertions enabled, and Node.js 20 or later. The full run verifies the manifest, repeats the numerical checks and regenerates the rank certificate and both logical streams. The `--quick` option uses stored evidence for the three large calculations. The driver runs sequentially with a calculation limit of 27,500,000,000 bytes. The streams are processed incrementally. See `README.md` for table conventions and example queries.

The endpoint reduction, distance theorem, signed error convention, empty-pool count and general timing formulas are inherited [1–3]. The lottery results concern the stated 24 orders and single-ticket moves. The star results use the separate graph of Section 10. All computations are author-side. Independent external verification remains open.

### References

1. Okino, K. (2026). Generative Structural Theory v2.138 — Shortest Restarts of Optimal Coverage Lotteries with One Additional Spare, Exact Distance Profiles, and Shortest-Chain Counts for Every 211-Arm Pool. Zenodo. DOI 10.5281/zenodo.24975330

2. Okino, K. (2026). Generative Structural Theory v2.133 — Equal-Ticket Coverage Lotteries, a Unique Set of Five Orders for Every Ticket Count, and Shortest-Chain Counts for Every 201-Arm Pool. Zenodo. DOI 10.5281/zenodo.24938456

3. Okino, K. (2026). Generative Structural Theory v2.37 — Counting Shortest Chains on Odd Unit-Arm Stars, with Exact Weights for Seven and Nine Arms. Zenodo. DOI 10.5281/zenodo.24575476

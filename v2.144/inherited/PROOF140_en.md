# Generative Structural Theory v2.140

## Counting Shortest Restarts of Optimal Coverage Lotteries, 260 Minimizing Allocations per Stable Block, Widening Gaps, Sharp Bounds at Every Degree, and Shortest-Chain Counts for Every 215-Arm Pool

Koji Okino · SD Lab LLC  
ORCID 0009-0003-9273-9813 · December 9, 2026  
DOI 10.5281/zenodo.24975418 · Preprint · CC BY 4.0

### Abstract

We count shortest paths from an optimal coverage lottery to the empty allocation. Each move adds or removes one ticket and preserves optimality at the resulting size. We divide each path count by the minimum at its own starting size. Among sizes \(33m+1\) through \(33m+33\), exactly 260 allocations attain that minimum for every \(m\ge1\). For \(m\ge3\) the five smallest distinct quotients are \(1,2,3,4,2m\). A class \(J\) defined by the first boundary reached gives the sharp lower bound \(2^J\binom mJ\). Exactly 227 allocations attain it in each intermediate class. Below the top class, the quotients are polynomials in the binomial basis with nonnegative integer coefficients. Any fixed number of successive classes eventually separate by growing gaps. We also prove \(K(90)=3{,}259\) and count shortest chains for every optional-arc pool on 215 arms.

## 1. Four lotteries with 333 tickets

At 333 tickets there are 231 movable allocations. The four below all take 333 moves to empty. They differ in how many shortest paths are available. Each row gives the multiplicities of seven orders of four price families. The other seventeen multiplicities vanish.

| ABCD | ACBD | ACDB | ADCB | CABD | CADB | CBAD | Quotient |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 91 | 0 | 0 | 20 | 90 | 91 | 41 | 1 |
| 91 | 1 | 0 | 19 | 88 | 92 | 42 | 20 |
| 91 | 0 | 1 | 19 | 89 | 91 | 42 | 40 |
| 91 | 2 | 0 | 18 | 86 | 93 | 43 | 180 |

The common divisor used here is \(2^{61}=2{,}305{,}843{,}009{,}213{,}693{,}952\), the minimum path count at this size. The second row has twenty times as many paths. No other allocation at 333 tickets has a count between those two values. In fact each displayed value occurs once, and every other count is larger.

Multiplying the last column by the minimum gives, in order,
\[
\begin{array}{rr}
 2{,}305{,}843{,}009{,}213{,}693{,}952 & 46{,}116{,}860{,}184{,}273{,}879{,}040\\
 92{,}233{,}720{,}368{,}547{,}758{,}080 & 415{,}051{,}741{,}658{,}464{,}911{,}360 .
\end{array}
\]

Section 8 explains the four values for all sizes \(33m+3\) with \(m\ge6\). Pooling 33 consecutive sizes gives a different distribution. The first question is how many times the minimum occurs in such a block.

\newpage

## 2. The graph and the first boundary

### Optimality and paths

The underlying experiment [1, 2] has 70 histories in 42 observational classes and 41 interval query types. A ticket orders four fixed maximal price families \(A,B,C,D\). The first \(i\) letters specify the settings available at stage \(i\). The lottery is chosen before either the coverage target or the separation distance is known. We use the following equivalent description of simultaneous optimality, which suffices to define the graph.

Let \(x_o\) count tickets of order \(o\) among the 24 permutations. Write \(N=|x|=\sum_o x_o\). The seven indicators \(h(o)\) test whether the unordered prefixes of lengths one, two and three are respectively
\[
 (C,A),\qquad (AC,AB,AD\text{ or }BC),\qquad (ABC,ACD).
\]
Put \(H(x)=\sum_o x_oh(o)\), \(a=\lfloor2N/3\rfloor\) and \(t=\max\{i\in\mathbb Z_{\ge0}:i+\lceil i/2\rceil+\lceil i/3\rceil\le N\}\). An allocation is a vertex if its counts are nonnegative integers and
\[
 H(x)\ge M(N)=(a,\lceil a/2\rceil,t,\lceil t/2\rceil,\lceil t/3\rceil,a,\lceil a/2\rceil).
\]
A move adds or removes one ticket. Every positive vertex with a neighbor is movable and can reach zero [2]. Let \(D(x)\) be its distance to zero and \(F(x)\) the number of shortest paths, with no ceiling. A path is determined by its signed sequence of orders. Copies of the same order are indistinguishable. Let \(F_b(x)\) count shortest paths whose largest size is exactly \(N+b\).

### Comparing different sizes

Let \(e(N)\) count positive integers up to \(N\) in residues \(2,8,14,17,26,32\) modulo 33. By [1], \(B(N)=2^{e(N)}\) is both the minimum and the greatest common divisor of the positive shortest-path counts at size \(N\). Write
\[
 N=33m+r,\quad 1\le r\le33,\qquad Q(x)=F(x)/B(N),\quad B(N)=64^mB(r).
\]
Thus a multiple of 33 ends a block. We normalize each size before pooling.

**Theorem 1.** Block zero has 400 minimizing allocations. Each block \(m\ge1\) has 260. For \(m\ge3\) the five smallest distinct quotients and their multiplicities are

| Quotient | 1 | 2 | 3 | 4 | \(2m\) |
|:--|--:|--:|--:|--:|--:|
| Allocations | 260 | 37 | 1 | 2 | 227 |

In particular no quotient lies in \(5\le Q<2m\). At \(m=10\), pooling sizes 331 through 363 introduces quotients 2, 3 and 4 while leaving all integers from 5 through 19 absent.

\newpage

### Coordinates and the distance formula

Use the following seven core orders in the indicated order [1, 2].
\[
\begin{array}{ccccccc}
ABCD&ACBD&ACDB&ADCB&CABD&CADB&CBAD\\
y&p&\ell&w&L+2w+\ell&J_0+p&Q_0+p+\ell
\end{array}
\]
A type fixes the outside tickets and the seven slacks \(H(x)-M(N)\). Within a type, \(p+\ell+w=2m+S_r\), where \(S_r\) depends also on the type. Increasing \(m\) by one adds \((9,5,9,4)\) to \((y,L,J_0,Q_0)\). All five initial parameters, including \(S_r\), are at least \(-2\). To obtain the zero-based type index \(t_0\), add the following vector on the core and match the formal row at \(r\) in \(\texttt{data/bases138.csv}\).
\[
 (0,-p,p+w,-w,p-w,-p,w)-m(9,0,2,0,7,9,6).
\]

For \(m\ge1\) put \(\Delta=p-m\). The key in \(\texttt{data/labels138.csv}\) is
\[
 (r,t_0,\min(p,1),\min(\ell,2),\min(w,1),\max(-1,\min(\Delta,2))).
\]
A negative first output marks isolation. Otherwise the last output \(c\) gives \(D=N+2c+4\max(0,\Delta)\). At \(33k\) tickets the direct formula is \(D=33k+4\max(0,p-k)\). The inherited proofs give the type construction and distance equations.

### A class defined by all shortest paths

Stop each shortest path at its first visit to size \(33m\) or \(33(m+1)\). For \(r=33\) it stops immediately at the upper boundary. At a stop \(z\), let \(\delta(z)=p(z)+\ell(z)\). Let \(E(x)\) be the largest such value over all shortest paths from \(x\), and put \(J(x)=\min(m,E(x))\). The maximum is over first visits, even when a path later returns to the same size.

**Theorem 2.** For \(m\ge1\) the class sizes, minima and equality counts are as follows. The middle row applies separately to each \(j\).

| Class | Allocations | Minimum \(Q\) | Attaining it |
|:--|--:|--:|--:|
| \(J=0\) | \(300\) | \(1\) | \(260\) |
| \(1\le J=j<m\) | \(307j+286\) | \(2^j\binom mj\) | \(227\) |
| \(J=m\) | \((921m^2+2689m+1822)/2\) | \(2^m\) | \(460\) |

**Theorem 3.** Fix \((r,t_0,p,\ell)\) in a class \(j<m\). This family exists in class \(j\) for every \(m\ge j+1\). Its quotient has degree exactly \(j\) in \(m\) and nonnegative integer coefficients in the basis \(\binom mi\). Each \(F_b/B(N)\) has the same coefficient property and may have smaller degree or vanish. The top class is treated separately.

\newpage

## 3. Lower bounds at a boundary

### The boundary count

At size \(33k\), \(p+\ell+w=2k\). If \(p\le k\), the shortest paths consist entirely of removals. By the one-block polynomial of [1, §8], their count divided by \(64^k\) is
\[
\begin{aligned}
 R_k(p,\ell)&=[P^p L^\ell]\{(1+L)(1+3L+2P)\}^k\\
 &=2^p\binom kp\sum_i\binom ki\binom{k-p}{\ell-i}3^{\ell-i}.
\end{aligned}
\]
Here \(P,L\) are indeterminates and the sum runs over valid indices. For \(\delta=p+\ell\le k\), select linear terms from exactly \(\delta\) factors. This gives
\[
 R_k(p,\ell)\ge\binom k\delta\binom\delta p2^p4^\ell
 \ge 2^\delta\binom k\delta .
\]
Equality with the last expression holds exactly when \(\ell=0\). If \(\delta\ge k\), choose \(p\) copies of \(2P\) and \(k-p\) copies of \(3L\) from the second factors. The first factors can supply the remaining \(\ell-k+p\) copies of \(L\). This gives at least \(2^p3^{k-p}\). At \(p=k\) the exact value is \(2^k\binom k\ell\). Hence equality with \(2^k\) requires and suffices that \(p=k\) and \(\ell\in\{0,k\}\).

If \(p>k\), put \(d=p-k\). Split the start into \(d,\ell,w\) blocks of the following respective types. Their normalized one-block counts follow from [1, §8].

| Triangle \((p,\ell,w)\) | Number of blocks | Moves per block | Paths divided by 64 |
|:--|--:|--:|--:|
| \((2,0,0)\) | \(d\) | 37 | 48 |
| \((1,1,0)\) | \(\ell\) | 33 | 2 |
| \((1,0,1)\) | \(w\) | 33 | 2 |

There are \(k\) blocks because \(\ell+w=k-d\). Fix their order and empty each while leaving the later blocks in place. The identity \(M(n+33)=M(n)+M(33)\) preserves legality. The resulting length \(33k+4d\) is shortest. The cut positions are fixed, so distinct choices give distinct signed paths. Consequently \(F/64^k\ge48^d2^{k-d}>2^k\).

### Counting prefixes separately

A prefix ends at the first boundary hit. For each such prefix, every shortest suffix at its endpoint gives a shortest path from the start. Different prefixes give disjoint sets of paths because the cutting time is determined by the path. The lower boundary needs a divisibility argument to compensate for the factor \(B(r)\) in the normalization.

\newpage

### A divisor that survives the first cut

Fix a lower endpoint and the size history of a shortest prefix. Write its maximum as \(33m+u\). The number of prefixes with these data is divisible by \(B(u)\). To see this, take the last visit **within the prefix** to each height \(33m+s\) with \(s\le u\) in the six distinguished residues. The next two moves must be removals. At residue 26 the next five must be removals, by the local test of [1, §7].

In detail, after one, three or four descending removals at residue 26 no distance-decreasing addition is possible. After two removals an addition would force a second addition back to the same height. This return would occur above the lower boundary and hence within the prefix, contradicting the last visit chosen there. A later visit in the suffix has no bearing on this argument.

| Residue of the last visit | 2 | 8 | 14 | 17 | 26 | 32 |
|:--|--:|--:|--:|--:|--:|--:|
| Forced removals | 2 | 2 | 2 | 2 | 5 | 2 |
| Legal reorderings per endpoint pair | 2 | 2 | 2 | 2 | 2, 4 or 6 | 2 |

These segments share no move. The lowest ends at \(33m\). Fix their endpoints and every move outside them. The even counts in the table are the local counts in [1, §6]. Each reordering preserves the size history, both endpoints and first arrival at the boundary. The choices multiply, giving a factor of \(2^{e(u)}\) in every part of the partition. Summing proves the claim.

Since \(u\ge r\), a lower endpoint contributes at least its own normalized path count to \(Q\). For an upper endpoint a single prefix already carries the factor \(64/B(r)\ge1\) times that endpoint's normalized count.

### Applying the bound to the class

If \(E=j<m\), take an endpoint with \(\delta=j\). At the lower boundary the bound is \(2^j\binom mj\). At the upper boundary the corresponding bound uses \(m+1\) and is at least as large.

If \(E\ge m\), choose a stop with \(\delta\ge m\). At the lower boundary this gives \(2^m\). At the upper boundary, \(\delta=m\) gives at least \(2^m\binom{m+1}m>2^m\), and \(\delta\ge m+1\) gives at least \(2^{m+1}\). Thus in every case
\[
 \boxed{\displaystyle F(x)\ \ge\ B(N)\,2^{J(x)}\binom m{J(x)}.}
\]
The remaining tasks are to identify the class from the start and count equality cases. A single shortest path need not reveal the maximum over the first stops.

\newpage

## 4. A finite rule for all blocks

### Reading the 1,208 rows

The table in \(\texttt{data/templates140.json}\) uses the key \((r,t_0,[p>0],[\ell>0])\). A row stores \(h\in\{-1,0,1\}\), the excess \(D-N\) and the signed first moves that reduce distance by one before the first boundary. At \(r=33\) the move list is empty.

**Rule.** If a row exists and \(p+\ell+h<m\), use \(J=p+\ell+h\) and the stored excess and moves. Every formal address satisfying the row flags and this inequality exists and is movable. All other movable starts have \(J=m\). The move list is used only below this cap.

At either boundary the value is \(\min(m,p+\ell)\). For an interior start the equation is
\[
 J(x)=\max_{y\sim x,\ D(y)=D(x)-1} J(y).
\]
The boundary values and these equations uniquely determine the answer by increasing distance. At the lower boundary we use the value for the current block.

### Finite verification

The program \(\texttt{exits140.py}\) computes the untruncated maximum by increasing distance. A separate calculation in \(\texttt{local140.py}\) rebuilds the formal types from the seven tests, constructs the layers and checks the rule in both directions for \(1\le m\le10\).

| Object checked | Count | Object checked | Count |
|:--|--:|:--|--:|
| Allocations | 1,135,055 | Edges | 382,935 |
| Isolated | 808,180 | Interior equations | 325,660 |
| Below the cap | 66,525 | Signed moves below the cap | 76,945 |
| At the cap | 260,350 | Distinct rows used | 1,208 |

All predicted lower addresses occur. No lower row at \(r=32\) permits an addition.

### Five cases for decreasing the block index

Take \(m\ge11\). Subtract \((u,v,z)\) from \((p,\ell,w)\) using the first applicable case below. The corresponding vector on the seven core coordinates is
\[
 V=(9,u,v,z,5+2z+v,9+u,4+u+v).
\]

| Case | Condition after earlier cases have been excluded | \((u,v,z)\) |
|:--|:--|:--|
| 1 | \(\Delta\ge4\) | \((2,0,0)\) |
| 2 | \(w\ge3,\ p\ge3\) | \((1,0,1)\) |
| 3 | \(w\ge3,\ p\le2,\ \ell\ge4\) | \((0,1,1)\) |
| 4 | \(w\ge3,\ p\le2,\ \ell\le3\) | \((0,0,2)\) |
| 5 | \(w\le2\) | \((1,1,0)\) if \(p\ge3\), else \((0,2,0)\) |

\newpage

### Why the same vector works for every neighbor

In case 4, \(w\ge2m-7\). In case 5, \(\ell\ge m-7\ge4\), and if \(p\le2\) then \(\ell\ge2m-6\). Each coordinate that decreases retains at least its corresponding margin in \((2,3,2)\). The other four core entries stay positive by their linear formulas. One move changes a triangle coordinate by at most one. The margins therefore preserve the clipped keys of all neighbors as well as the center.

Each vector has size 33 and scores \(M(33)\). In the definition of \(t\), increasing the argument \(i\) by 18 increases the demand sum by 33. Also \(a(N+33)=a(N)+22\). Thus \(M(N+33)=M(N)+M(33)\). Subtracting \(V\) preserves the outside tickets, slacks and legality of every signed move in both directions.

If \(u=2\), the positive \(\Delta\) drops by one throughout the neighborhood while its clipped value stays fixed. If \(u=0\), both values remain negative with the same clipped key. If \(u=1\), \(\Delta\) stays fixed. Use the direct distance formula at the lower boundary. All distances therefore decrease by 37 in case 1 and by 33 otherwise. The distance-decreasing moves correspond exactly.

### Passing the maximum equation to the next block

**When \(u+v=1\),** both \(p+\ell\) and the cap fall by one, so all candidate values fall by one. In particular a missing row remains at the cap.

**When \(u+v=2\),** \(p+\ell-m\ge4\) at the center, by case 1 or \(w\le2\) in case 5. At every translated neighbor the difference is still at least two. Even \(h=-1\) gives a capped value on both sides.

**When \(u+v=0\),** case 4 leaves \(p,\ell\) unchanged. Their sum is at most five at the center and six at a neighbor. For every present row,
\[
 p+\ell+h\le7<10\le m-1.
\]
Thus the strict test remains true after the cap falls. Present rows and the lower boundary keep their values. Missing rows remain at the cap, strictly above every uncapped value. This preserves the maximum equation both with and without a capped successor.

In the converse direction a predicted lower address has \(p+\ell\le m\), so \(w\ge m-2\) and the four other entries are positive. Its reduction again predicts a lower address. Lifting a legal neighbor from the smaller block proves movability. The excess and move lists transfer because a lower center cannot be in case 1. This proves the rule by induction.

As a check, the first reduction from block 11 to 10 covers 91,141 movable interior centers and 208,051 incident steps. The five cases occur 13,621, 45,660, 14,532, 3,636 and 13,692 times, respectively.

\newpage

## 5. Population and polynomial formulas

### Counting the lower classes

The two positivity flags divide the 1,208 rows as follows.

| \(p\) | \(\ell\) | \(h=-1\) | \(h=0\) | \(h=1\) |
|:--|:--|--:|--:|--:|
| Zero | Zero | 0 | 255 | 42 |
| Positive | Zero | 23 | 238 | 42 |
| Zero | Positive | 22 | 237 | 42 |
| Positive | Positive | 31 | 234 | 42 |

For each row solve \(p+\ell=s=j-h\). The numbers of solutions with the specified flags are \([s=0]\), \([s\ge1]\), \([s\ge1]\) and \(\max(0,s-1)\), respectively. This gives \(255+23+22=300\) starts for \(j=0\) and \(307j+286\) for each \(1\le j<m\). The total below the cap is
\[
 300+\sum_{j=1}^{m-1}(307j+286)=\frac{307m^2+265m+28}{2}.
\]
Subtracting from the movable population \(614m^2+1477m+925\) in [1] gives the population of the capped class in Theorem 2. The fraction below the cap tends to \(1/4\).

### Counting by the exact number of spares used

Fix a lower address of class \(j\). Along an interior shortest prefix the class never increases. No lower row at \(r=32\) allows an addition, so a start with \(r<33\) always exits below. There \(a=p(z), b=\ell(z)\) satisfy \(a+b\le j<m\), and every shortest suffix uses only removals.

Increasing \(m\) by one at the same address adds the 33-ticket vector
\[
 W=9ABCD+2ADCB+9CABD+9CADB+4CBAD.
\]
This preserves the type and the two flags. The same signed move preserves the difference \(W\), so every successor type and its \(p,\ell\) also agree. By the rule, the entire set of first-hit prefixes is fixed for \(m\ge j+1\).

Let \(n(a,b,c)\) count prefixes to \((a,b)\) with peak \(33m+r+c\), divided by \(B(r)\). Section 3 makes these nonnegative integers. Since the suffix cannot raise the peak,
\[
 \frac{F_c(x)}{B(N)}=\sum_{a,b} n(a,b,c)R_m(a,b)\qquad (r<33).
\]
At \(r=33\) the prefix is empty. Here \(Q=R_{m+1}(p,\ell)\) and only \(c=0\) occurs.

\newpage

### Proof of Theorem 3

Put \(G=2P+4L+2PL+3L^2\). Expanding \((1+G)^m\) gives
\[
 R_m(a,b)=\sum_{i=0}^{a+b}\binom mi [P^aL^b]G^i.
\]
All coefficients are nonnegative integers. The coefficient at \(i=a+b\) is \(\binom{a+b}a2^a4^b\). Pascal's identity puts \(R_{m+1}\) in the same basis. Some endpoint has \(a+b=j\), and no other term can cancel its contribution. Thus \(Q\) has degree exactly \(j\). The expansion also gives nonnegative integer coefficients for \(Q-2^j\binom mj\). This proves Theorem 3.

## 6. Equality below the cap

### The 260 minimizing starts

Evaluating the 300 constant families by the prefix formula gives \(260,37,1,2\) occurrences of \(1,2,3,4\), respectively. All positive classes have lower bound at least two. At \(m=0\) direct counting gives 400 minima among 891 movable starts. The file \(\texttt{data/minima140.csv}\) lists these 400 starts and all 260 seeds in block one. Add \((m-1)W\) to each seed to obtain the entire list in block \(m\ge1\).

The following counts give the multiplicities of the minimum at each successive position within a stable block. Each row contains eleven consecutive positions.

| Positions \(r\) | 1st | 2nd | 3rd | 4th | 5th | 6th | 7th | 8th | 9th | 10th | 11th |
|:--|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| 1–11 | 24 | 12 | 1 | 6 | 5 | 1 | 24 | 1 | 2 | 5 | 1 |
| 12–22 | 3 | 68 | 1 | 1 | 24 | 1 | 2 | 10 | 4 | 1 | 5 |
| 23–33 | 3 | 6 | 12 | 1 | 2 | 5 | 2 | 1 | 24 | 1 | 1 |

A path of length \(D\) makes \((D-N)/2\) additions. A minimum has exactly one size history because every realized history contributes at least \(B(N)\) paths by [1]. Different orders can realize this same history. Counting the seed histories gives the following joint distribution, preserved by translation.

| Additions | No spare used | One spare used | Total |
|:--|--:|--:|--:|
| 0 | 222 | 0 | 222 |
| 1 | 29 | 6 | 35 |
| 2 | 2 | 1 | 3 |
| **Total** | **253** | **7** | **260** |

In particular, 31 minimizing starts require an addition but never exceed their starting count. The number of additions and the maximum number of spares used measure different features of a path.

\newpage

### Why 227 equality cases persist at every positive lower degree

Fix \(1\le j<m\). The upper start \(r=33\) cannot give equality since \(\binom{m+1}j>\binom mj\). At an interior start, at least one stop has \(a+b=j\). By Section 3 it contributes at least the full lower bound. Any additional endpoint contributes positively. The exact criterion is therefore that every prefix ends at \((a,b)=(j,0)\) on the lower boundary and that the number of prefixes equals \(B(r)\). Conversely these conditions give equality since \(R_m(j,0)=2^j\binom mj\). The prefix divisor also forces a single peak in this case.

Every lower row has \(D-N\le6\). The suffix has no addition, so an interior prefix has at most three additions and length at most \(32+6=38\). Ending at \(a=j\) requires \(p\ge j-3\). Since \(p+\ell=j-h\) and \(h\ge-1\), this gives \(\ell\le4\).

Use the offset address \((r,t_0,p-j,\ell)\). For \(1\le j\le43\), the signed-move recursion in \(\texttt{polynomial140.py}\) checks all addresses through degree ten and all candidates with \(p\ge j-3\) thereafter. The 43 equality lists coincide in these coordinates. The 227 offsets in \(\texttt{data/sharp140.json}\) split as follows.

| \((p-j,\ell)\) | \((0,0)\) | \((-1,0)\) | \((1,0)\) | \((0,1)\) |
|:--|--:|--:|--:|--:|
| Equality cases | 181 | 22 | 17 | 7 |

### A bijection beyond the finite list

For \(j\ge43\) each candidate starts with \(p\ge40\). Even after 38 removals of that order, \(p\ge2\). Increase \(j,p,m\) simultaneously by one, keeping \(r,t_0,\ell\) fixed. The change in triangle coordinates is \((1,0,1)\), so the full difference is \(V=(9,1,0,1,7,10,5)\). It preserves outside orders and slacks. The initial candidate tests correspond in both directions.

At each step the two \(p\)'s are positive, the two \(\ell\)'s agree, and the same move preserves the difference \(V\). The lower-class test is unchanged since both the proposed degree and the cap increase by one. Induction along each prefix gives identical signed moves in both directions. At the lower boundary \(a-j,b\) agree, as do the prefix counts. This is a bijection of equality lists. Theorem 3 permits the starting block to be chosen as \(m=j+1\) throughout.

An additional check reconstructs the legal first moves from the seven tests and the distance table. At \(j=43,44,1000,10^9\), each run checks 1,213 candidates, 1,657 visited states and 1,957 descending edges. Each gives the same 227 offsets. The bijection proves the result for all intervening and larger degrees.

\newpage

## 7. The 460 equality cases at the cap

When \(J=m\), some endpoint has \(\delta\ge m\). Section 3 rules out an upper hit for this endpoint in an equality case. At the lower boundary the only possibilities for equality are
\[
 A=(m,0,m),\qquad B=(m,m,0)
\]
in triangle coordinates. These letters denote endpoints only in this section. A contributing endpoint of this kind already accounts for the full bound \(2^m\). Every prefix must therefore end at the same one of these endpoints and the number of prefixes must be \(B(r)\). These conditions are sufficient as well.

### Two separate recurrences

For a designated endpoint \(T\) put \(f_T=1\) there and zero at all other boundary vertices. For an interior start write \(S(x)=\{y\sim x:D(y)=D(x)-1\}\). Define
\[
 f_T(x)=
 \begin{cases}
 0 &\text{if any }y\in S(x)\text{ has } f_T(y)=0,\\
 \displaystyle\sum_{y\in S(x)} f_T(y)&\text{otherwise}.
 \end{cases}
\]
Induction on distance shows that the value counts prefixes when they all reach \(T\), and is zero otherwise. Even one prefix to a different endpoint disqualifies the start. Combining the two designated endpoints before applying the recurrence would lose this test.

For blocks 1 through 10, \(\texttt{tail140.py}\) checks 325,660 interior centers for each endpoint. The positive rows, including the counts, coincide across blocks. They are recorded in \(\texttt{data/tail140.json}\).

| Endpoint | Address after \(r,t_0\) | Positive rows | Rows with \(f_T=B(r)\) |
|:--|:--|--:|--:|
| \(A\) | \(p-m,\ell\) | 302 | 227 |
| \(B\) | \(p-m,w\) | 332 | 233 |

### Transferring both zero and positive values

In both tables \(-1\le p-m\le2\) and the last coordinate is zero or one. For \(m\ge11\), consider a proposed positive center or any center with a proposed positive successor, including a designated lower hit. All other centers and all their successors have proposed value zero. In the cases to check, \(-2\le p-m\le3\) and the last coordinate is at most two.

Subtract \(V\) with triangle decrement \((1,0,1)\) for \(A\), or \((1,1,0)\) for \(B\). Here \(p\ge m-2\) and the other decremented coordinate is at least \(2m+S_r-p-2\ge m-7\ge4\). The neighborhood retains its keys, legality, offsets and designated boundary flag. Every distance falls by 33. Thus the recurrence transfers, including all zero tests. Adding the same vector realizes every positive row. The two equality sets are disjoint, giving \(227+233=460\) and completing Theorem 2.

\newpage

## 8. Where the gaps begin

Put \(g_m(j)=2^j\binom mj\). The ratio \(g_m(j+1)/g_m(j)=2(m-j)/(j+1)\) strictly decreases. Hence on any interval of indices the minimum is at an endpoint. For \(m\ge3\), \(2m<2^m\), so the smallest bound over \(j\ge1\) occurs only at \(j=1\). Together with the constant families and their multiplicities this proves Theorem 1. At \(m=2\) both positive classes reach 4, the largest constant.

### All 21 linear forms

The 593 addresses of degree one give the following forms, counted as polynomials. Two different forms may agree at a particular integer.

| Quotient | Starts | Quotient | Starts | Quotient | Starts |
|:--|--:|:--|--:|:--|--:|
| \(2m\) | 227 | \(6m\) | 2 | \(8m+4\) | 1 |
| \(2m+2\) | 47 | \(6m+1\) | 3 | \(8m+8\) | 2 |
| \(2m+3\) | 1 | \(6m+2\) | 1 | \(10m+2\) | 2 |
| \(4m\) | 84 | \(6m+6\) | 2 | \(12m\) | 1 |
| \(4m+1\) | 138 | \(6m+8\) | 1 | \(12m+2\) | 2 |
| \(4m+2\) | 6 | \(8m\) | 10 | \(12m+4\) | 1 |
| \(4m+4\) | 48 | \(8m+2\) | 13 | \(16m+2\) | 1 |

For \(m\ge10\), \(16m+2<2m(m-1)<2^m\). The last inequality holds at 10 and persists since the quadratic grows by a factor \((m+1)/(m-1)<2\). The first 893 starts are exactly the constant and linear families. The next 227 attain the quadratic minimum. At \(m=9\) the linear maximum 146 exceeds the quadratic minimum 144.

### The maximum among 43 quadratic forms

The 900 quadratic addresses attain their maximum \(22m+64\binom m2=32m^2-10m\) at exactly \((r,t_0,p,\ell)=(23,2,1,2),(24,5,1,2)\). Indeed, shifting \(a+bm+c\binom m2\) to the binomial basis in \(m-3\) gives \((a+3b+3c,b+3c,c)\). The maximum has vector \((258,214,64)\). In the other 42 vectors the first entry is strictly smaller and neither remaining entry is larger. This proves dominance for all \(m\ge3\).

For \(m\ge27\), \(32m^2-10m<8\binom m3<2^m\). The first inequality reduces to \(4m^2-108m+38>0\). The second holds at 27 and persists by the ratio \((m+1)/(m-2)<2\). At \(m=26\) the two polynomial values are 21,372 and 20,800. At 27 the first 1,793 starts end at 23,058 and the next 227 have value 23,400. Thus 3, 10 and 27 are sharp thresholds for the first three strict separations.

\newpage

### Any fixed number of gaps

Fix \(d\ge0\) and write \(U_d(m)=\max_{J(x)\le d}Q(x)\) in block \(m>d\). This is a maximum of finitely many fixed polynomials. For \(i\le d\), counting a subset inside a \(d\)-subset gives \(\binom mi\le\binom md\binom di\). Nonnegativity of every coefficient then gives
\[
 U_d(m)\le\binom md U_d(d+1).
\]
Each polynomial may be evaluated formally at \(d\), even if its address first occurs at \(d+1\). For sufficiently large \(m\) both
\[
 2^{d+1}\frac{m-d}{d+1}>U_d(d+1),\qquad
 2^m>2^{d+1}\binom m{d+1}
\]
hold. The endpoint argument therefore gives
\[
 U_d(m)<\min_{J(x)>d}Q(x)=2^{d+1}\binom m{d+1}.
\]
There are \(300+286d+307d(d+1)/2\) starts before the jump and 227 at its upper endpoint. The number of missing integers is the endpoint difference minus one, with leading term \(2^{d+1}m^{d+1}/(d+1)!\). Taking the largest of finitely many thresholds proves simultaneous gaps for any fixed number of levels. The claim keeps \(d\) fixed as \(m\) grows.

### Returning to a single size

At \(r=3\) there is just one type. For all four flags \(h=0\). Below the cap, first remove \(CBAD\), then \(ABCD\) and \(CADB\) in either order. These are all the prefixes. Both end at \((p,\ell)\), and \(B(3)=2\), so \(Q=R_m(p,\ell)\). The first four values for \(m\ge6\) are
\[
 \begin{array}{c|cccc}
 (p,\ell)&(0,0)&(1,0)&(0,1)&(2,0)\\ \hline
 Q&1&2m&4m&2m(m-1).
 \end{array}
\]
The degree-two minimum is unique in this layer. All higher classes have strictly larger lower bounds since \(2^m>2m(m-1)\) from \(m=6\) onward and the successive ratios decrease. At \(m=5\) two starts give 32 before 40. This proves the cutoff and the opening example.

More generally, \((p,\ell)=(j,0)\) gives \(2^j\binom mj\) for \(0\le j<m\). At \(m=10^9,\ j=5\) the start has 33,000,000,003 tickets and exactly
\[
 2^{6{,}000{,}000{,}001}\cdot32\binom{1{,}000{,}000{,}000}{5}
\]
shortest paths. The query program returns the exponent and the quotient separately, without constructing the graph or expanding this product in decimal.

\newpage

## 9. Persistence at rank 90

For an odd star with \(2m+1\) arms, rank interior backward spans \(1\le d\le2m-3\) by decreasing absolute error. Let \(K(r)\) be the least odd count from which the last \(r\) spans in reverse order strictly occupy the first \(r\) positions at every subsequent odd count, including that count. Symbols in this section are local.

**Theorem 4.** \(K(90)=3{,}259\). The increase from \(K(89)=3{,}221\) is 38, following the increase of 36 from \(K(88)=3{,}185\) in [1, 2].

Direct and moment calculations agree on 22,785 signed fractions at the seven odd sizes from 3,253 through 3,265. At 3,257 arms span 3,164 ranks 91st and span 2 ranks 90th. At 3,259 arms span 3,166 ranks 90th and span 2 ranks 91st. We prove persistence as follows.

### Clearing denominators and checking all larger counts

Use \(q=89,\ s=d+3,\ p=2m-s,\ w=4m-s\) and falling factorials \((x)_i\). The supplement \(\texttt{RANK90.md}\) gives \(U_s,N_s\) and derives the degree bounds. Put
\[
 E_p=\frac{U_s}{4mw^4}-\frac{N_s}{B_s},\quad B_s=(s)_3\binom{2m}s,\quad
 L_p=(2m+p)^4(2m)_{p+3},\quad P_p=4mL_pE_p .
\]
For \(0\le p<89\), clear denominators in \(E_p-E_{p+1}\) and cancel common factors. In all 89 pairs the numerator and denominator have nonnegative coefficients in \(m-1629\) and positive constants. Thus \(E_0>\cdots>E_{89}\) for \(m\ge1629\). For \(p\ge q\), test each sign of the positive multiple of \(E_q\pm E_p\) given by
\[
 (2m-s)_q\left[P_q w^4 B_s\ \pm\ L_q(U_sB_s-4mw^4N_s)\right].
\]
In the basis \(\binom mj\) let \(a=2j-s,\ b=s-j\). The shift bound \(\nu=190\) implies \(a\ge0,\ b\ge-\nu\) on the support. On the quadrants with corners \((0,600)\) and \((1200,-190)\), multiply each coefficient by \(2^{2\nu}(b+\nu)!a!(j-1)_{\nu+3}/(2^a j!)\). The resulting polynomial has total degree at most \(3\nu+6=576\). Four triangular Newton tables of 166,753 entries each give 556,992 positive, 110,020 zero and no negative coefficients.

Outside both quadrants \(s=a+2b\le2397\). All 4,788 signed rows for \(4\le s\le2397\) have nonnegative coefficients about 1,629 and positive constants, with 1,537 rows translated. On \(b=600\) positive horizontal orders begin at 89 for plus and 90 for minus and continue through 91. For \(s\ge2398\) choose \(a=89,91\) respectively at odd \(s\), and 90 for both at even \(s\). Then \(b\ge600\) and \(j=(s+a)/2\le m\) by parity, using \(p>q\) for minus. A positive term contributes. Plus at \(p=q\) gives \(E_q>0\), and both signs yield \(E_q>|E_p|\) for \(p>q\). The failure at 3,257 proves minimality.

\newpage

## 10. Shortest chains for every 215-arm pool

Label the leaves 0 through 214 around a directed rim and allow both center arcs at each leaf. A pool \(S\) is any subset of the 45,795 non-rim arcs between distinct leaves. States are inclusion-minimal strongly connected spanning subgraphs. Each move deletes at most two arcs and may add arcs simultaneously. Start with the rim and both center arcs at leaf \(b\). End at the bidirectional star.

**Theorem 5.** For all \(2^{45{,}795}\) pools and every start \(b\), the shortest length is 108. With \(C=214!/2^{107}\), the shortest-chain count is
\[
 N_b(S)=3C+\sum_{(u,v)\in S}w\big((u-b)\bmod215,(v-b)\bmod215\big).
\]
Removing the 215 rim arcs requires at least 108 moves. The empty pool attains this with \(3C\) chains [3]. A shortest chain has at most 216 deletions. Every optional arc used must be deleted, so only one such arc can occur and only over one uninterrupted interval. Minimality depends only on present arcs. The resulting classes are disjoint, and rotating both endpoints gives the formula. Here \(w(u,v)\) counts chains using the indicated arc when \(b=0\).

The five formulas in \(\texttt{TIMING215.md}\) give the counts by introduction and removal steps \(1\le i<j\le108\). Each profile has 5,778 bins. For example only \((1,2)\) contributes to \(w(0,2)=2\cdot212!/2^{107}=C/22{,}791\).

| Family | Arcs | Profiles | Positive bins | Zero bins |
|:--|--:|--:|--:|--:|
| Start-incident | 426 | 213 | 22,898 | 2,438,530 |
| Forward | 22,578 | 212 | 130,433,106 | 22,578 |
| Interior backward | 22,366 | 211 | 126,837,586 | 2,393,162 |
| One boundary contact | 424 | 212 | 850,650 | 1,599,222 |
| Both contacts | 1 | 1 | 107 | 5,671 |
| **Total** | **45,795** | **849** | **258,144,347** | **6,459,163** |

Direct expansion and separate profile decoding agree by byte count and SHA-256 over 99,663,002,160 bytes and all 24 contiguous parts. Rotation checks cover 9,845,925 start-arc pairs. The archive supplies 4,905,522 profile integers in compressed form.

### Verification and scope

For sizes 1 through 363 the distance graph gives 327,766 movable starts. Blocks 1 through 10 match the exact-spare polynomials at 66,525 starts and the top bound and equality counts at 260,350. A separate breadth-first search checks all 72,363 starts through size 132 at ceiling 136, sufficient by [1]. Run \(\texttt{python -B -X utf8 verify140.py}\) in a clean extraction. These checks are author-side. Independent external verification remains open.

### References

1. Okino, K. (2026). Generative Structural Theory v2.139 — Counting Shortest Restarts of Optimal Coverage Lotteries, a Sharp Factor of 64 Every 33 Tickets, Ten Patterns of Spare Use, and Shortest-Chain Counts for Every 213-Arm Pool. Zenodo. DOI 10.5281/zenodo.24975370

2. Okino, K. (2026). Generative Structural Theory v2.138 — Shortest Restarts of Optimal Coverage Lotteries with One Additional Spare, Exact Distance Profiles, and Shortest-Chain Counts for Every 211-Arm Pool. Zenodo. DOI 10.5281/zenodo.24975330

3. Okino, K. (2026). Generative Structural Theory v2.37 — Counting Shortest Chains on Odd Unit-Arm Stars, with Exact Weights for Seven and Nine Arms. Zenodo. DOI 10.5281/zenodo.24575476

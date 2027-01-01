# Generative Structural Theory v2.142

## Counting Shortest Restarts of Optimal Coverage Lotteries, a Cubic Order Reversal Without a Tie, Permanent Rankings Through Degree 64, and Shortest-Chain Counts for Every 219-Arm Pool

Koji Okino · SD Lab LLC  
ORCID 0009-0003-9273-9813 · December 10, 2026  
DOI 10.5281/zenodo.24975488 · Preprint · CC BY 4.0

### Abstract

When two path counts change order between consecutive blocks, they can pass one another without ever being equal at an integer block. We construct two optimal coverage lotteries of the same size and shortest restart length in every degree \(3n\). Their counts reverse exactly once. The last block before reversal is the floor of a cubic in \(n\), with a one-block correction only at \(n=21\). The order of the contributions using no spare never reverses. For degrees one through 64 we determine both the last equal evaluation and the first block of permanent strict order among all distinct normalized count polynomials. At degree eight these blocks are 48 and 367. We also establish \(K(92)=3{,}331\) and count shortest chains for every optional-arc pool on 219 arms.

## 1. A reversal between 211 and 244 tickets

Both lotteries below have 211 tickets and take 213 moves to empty. Every other order has multiplicity zero. To pass to the next block add the last row to each of the first two.

| Lottery | ABCD | ACBD | ACDB | ADCB | CABD | CADB | CBAD |
|:--|--:|--:|--:|--:|--:|--:|--:|
| A | 58 | 1 | 2 | 10 | 53 | 59 | 28 |
| B | 58 | 0 | 3 | 10 | 54 | 58 | 28 |
| Added | 9 | 0 | 0 | 2 | 9 | 9 | 4 |

Divide the shortest-path count by the minimum positive count at its starting size. Split this quotient according to the exact number of spare places used. Both starts at 244 tickets have shortest length 246.

| Tickets | Lottery | No spare | One spare | Total |
|--:|:--|--:|--:|--:|
| 211 | A | 1,140 | 5,184 | 6,324 |
| 211 | B | 2,592 | 3,796 | 6,388 |
| 244 | A | 1,932 | 8,596 | 10,528 |
| 244 | B | 4,298 | 6,202 | 10,500 |

The difference A minus B goes from \(-64\) to \(+28\). A still has fewer paths using no spare. Its advantage among paths using one spare has grown enough to change the total order. This is the first member of an infinite family.

\newpage

## 2. The graph and the cubic law

A ticket is one of the 24 orders of four price families \(A,B,C,D\). For order \(o\), the seven indicators \(h(o)\) test the unordered prefixes of lengths one, two and three against
\[
 (C,A),\qquad (AC,AB,AD\text{ or }BC),\qquad (ABC,ACD).
\]
For nonnegative integer counts \(X_o\), write \(N=\sum_o X_o,\ a=\lfloor 2N/3\rfloor\) and \(t=\max\{i\in\mathbb Z_{\ge0}:i+\lceil i/2\rceil+\lceil i/3\rceil\le N\}\). The vertex condition [1, 2] is
\[
 \sum_o X_oh(o)\ge(a,\lceil a/2\rceil,t,\lceil t/2\rceil,\lceil t/3\rceil,a,\lceil a/2\rceil).
\]
Add or remove one ticket at each move, remaining at a vertex. Count unrestricted shortest paths to zero by signed sequences of orders. Equal tickets are indistinguishable. Write \(D\) for the distance. By [3] the minimum positive count at size \(N\) is \(B(N)=2^{e(N)}\), where \(e(N)\) counts positive integers through \(N\) in residues \(2,8,14,17,26,32\) modulo 33. Write \(Q_c\) for the number of shortest paths of peak size \(N+c\) divided by \(B(N)\), and \(Q=\sum_cQ_c\).

### Which polynomials are compared?

Write \(N=33m+r,\ 1\le r\le33\). On each shortest path stop at the first visit to \(33m\) or \(33(m+1)\) tickets. The stop is immediate for \(r=33\). Take the maximum, over the paths, of the sum of the counts of \(ACBD,ACDB\) at the stop, then truncate at \(m\). The result is \(J\). We use \(J=j<m\) throughout. An address \((r,t_0,p,\ell)\) records the layer, the zero-based type of [2] and the starting counts of these two orders. The type fixes the seven slacks and the other seventeen non-core counts.

At fixed address, \(Q\) is a polynomial in \(m\) of degree \(j\), valid at every integer \(m>j\). In the basis \(\binom mi\), all coefficients are nonnegative integers. Count identical polynomials once. There are 21 at degree one and \(18j+7\) at every \(j\ge2\) [1]. At a fixed \(m\), different polynomials may take the same value.

### Two starts with the same size and distance

**Theorem 1.** For \(n\ge1\), let \(j=3n\) and use the two addresses
\[
 A_n=(13,8,n,2n),\qquad B_n=(13,8,n-1,2n+1).
\]
Both have \(N=33m+13\) and \(D=N+2\). Define
\[
 \boxed{T_n=\left\lfloor\frac{432n^3+396n^2+246n-89}{144}\right\rfloor
             -\mathbf1_{\{n=21\}}.}
\]
For \(j<m\le T_n\), \(Q(A_n)<Q(B_n)\). For \(m>T_n\), \(Q(A_n)>Q(B_n)\). No admissible integer gives a tie. For all \(m>j\) we have \(Q_0(A_n)<Q_0(B_n)\). The same total comparison holds for the unnormalized counts because the sizes agree.

\newpage

## 3. One sign change in the binomial basis

Let \(H=(1+L)(1+3L+2P)\) and \(R_m(x,y)=[P^xL^y]H^m\), with negative indices giving zero. For the two addresses, \(x=p+1,\ y=\ell-1,\ x+y=j\). The type rows in [2] give the stated excess of two. The address table of [1] gives code 12120 at both cells. With \(S_x=R_m(x,j-x)+R_m(x,j-x-1)\), it gives
\[
 Q_0=S_x,\qquad Q_1=2S_{x-1},\qquad Q_c=0\quad(c\ge2).
\]
Indeed the clipped keys \((\min(p,3),\min(\ell,3))\) are \((1,2),(0,3),(2,3),(1,3),(3,3)\) across the two families. All have offsets \((1,-1)\) and the same four relative terms. Thus \(x=n+1\) for A and \(x=n\) for B.

### Coefficients of the difference

Set \(P=zL,\ U=4+2z,\ V=3+2z\). Then \(H-1=LU+L^2V\). Define
\[
 \Delta(a,b)=[z^{n+1}](1-z)(1+2z)U^aV^b,\qquad W=[z^n]U^{3n}.
\]
Write \(Q(A_n)-Q(B_n)=\sum_t d_t\binom m{j-t}\). In \((1+L)(H-1)^{j-t}\) the factor \(1+L\) allows either \(t\) or \(t-1\) quadratic choices. Hence
\[
 d_t=\sum_{\substack{h\in\{t,t-1\}\\0\le h\le j-t}}
 \binom{j-t}h\Delta(j-t-h,h),\qquad 0\le t\le\lfloor(j+1)/2\rfloor .
\]
Using \([z^k]U^a=2^k4^{a-k}\binom ak\) gives
\[
 \frac{d_0}W=\frac1{(n+1)(2n+1)},\quad
 \frac{\Delta(j-1,0)}W=-\frac1{4(n+1)},\quad
 \frac{\Delta(j-2,1)}W=-\frac{2n-1}{4(n+1)(3n-1)} .
\]
In particular \(d_1/d_0=-n(2n+1)/2\).

### Why the lower coefficients cannot change sign again

Replacing \(U^2\) by \(V\) can only decrease the ratio of two consecutive coefficients, upper index over lower. Here is the precise comparison. The remaining product \(C\) of positive linear factors has a log-concave coefficient sequence without internal zeros. Indeed, if \(b_i=u a_i+v a_{i-1}\), then \(b_i^2-b_{i-1}b_{i+1}\) is the sum of two old log-concavity differences with weights \(u^2,v^2\) and the term \(uv(a_i a_{i-1}-a_{i-2}a_{i+1})\). All three are nonnegative by the ordered consecutive ratios, starting from a single factor. With zero extension, for \(i<k\),
\[
 C_{n+1-i}C_{n-k}\le C_{n-i}C_{n+1-k}.
\]
The ratios of the coefficients of \(V\) to those of \(U^2\) are \(3/16,2/16,0\). Pairing terms \(i<k\) in the cross product gives
\[
 [z^{n+1}](CV)\,[z^n](CU^2)\le [z^n](CV)\,[z^{n+1}](CU^2).
\]

\newpage

Apply this inequality separately to the branches \(h=t\) and \(h=t-1\), including \(1+2z\) in \(C\). Each increment of \(t\) replaces \(U^2\) by \(V\). The two starting signs at \(t=1\) are negative by Section 3. If the lower coefficient vanishes because the degree is too small, the upper one also vanishes. Thus \(d_t\le0\) for all \(t\ge1\). For the zero-spare difference omit \(1+2z\). At the start of the first branch, \(t=0\), the ratio is \(n/(n+1)\). At the start of the second, \(t=1\), it is \((2n-1)/(2n+2)\). Both are less than one. This proves the strict zero-spare comparison.

## 4. Locating the reversal to one integer

Write \((j)_t\) for a falling factorial and \(s=m-j+1\). Set \(B_t=-(j)_t d_t/d_0\) for \(t\ge1\), taking missing coefficients as zero. Dividing the difference by \(d_0\binom mj\) and multiplying by \(s\) gives
\[
 F(s)=s-\sum_{t\ge1}\frac{B_t}{(s+1)\cdots(s+t-1)},\qquad
 B_1=\frac{3n^2(2n+1)}2 .
\]
An empty product is one. All \(B_t\) are nonnegative, so \(F\) is strictly increasing for \(s>0\). It is negative at \(s=2\) and eventually positive. Its unique positive root determines the reversal.

### A uniform bound on the omitted terms

Put \(s_*=(432n^3+396n^2-186n+55)/144\). For \(n\ge32\), both \(s_*\) and \(s_*-1/144\) exceed \(3n^3\). Since \(V\) is coefficientwise at most \(U\), the negative part of each \(\Delta(j-t-h,h)\) is bounded by
\[
 [z^n](1+2z)U^{j-t}\le 4^{-t}[z^n](1+2z)U^j < 3\cdot4^{-t}W .
\]
The sum of the two binomial weights is \(\binom{j-t+1}t\le j^t/t!\). Thus for \(s\ge3n^3\) the omitted sum beginning at \(t=6\) satisfies
\[
 0\le \sum_{t\ge6}\frac{B_t}{\prod_{i=1}^{t-1}(s+i)}
 \le 9(n+1)(2n+1)n^3\sum_{t\ge6}\frac{(3/(4n))^t}{t!}
 <\frac1{20n}.
\]
For the last inequality use \((n+1)(2n+1)\le3n^2\) for \(n\ge32\) and bound the series by twice its first term.

### Two polynomial sign tests

Define \(P(s)=\prod_{i=1}^4(s+i)\) and
\[
 G(s)=sP(s)-\sum_{t=1}^5 B_t\prod_{i=t}^4(s+i).
\]
We will prove, for every integer \(n\ge32\),
\[
 -G(s_*-1/144)>0,\qquad 20nG(s_*)-P(s_*)>0 .
\]
Together with the tail bound these place the root strictly between \(s_*-1/144\) and \(s_*\).

\newpage

### Why a finite difference table suffices

For \(t\le5\), \(B_t\) is a polynomial in \(n\) of degree at most \(2t+2\) on this range. To see this, expand \(V^h=(U-1)^h\). A term then contains \(U^{j-l}\) with \(l=t+i,\ 0\le i\le h\). For \(b=-1,0,1\) the three needed coefficient ratios are
\[
 \frac{[z^{n+b}]U^{j-l}}W
 =\frac{2^{-b}}{4^l}\frac{(2n)_{l+b}}{(3n)_l}
 \begin{cases} n & b=-1,\\ 1 & b=0,\\ 1/(n+1)& b=1.\end{cases}
\]
The factor \((j)_t\binom{j-t}h=(3n)_{t+h}/h!\) cancels \((3n)_l\). The factor \(W/d_0=(n+1)(2n+1)\) clears the remaining denominator. Each term has degree at most \(t+h+2\le2t+2\).

Consequently the two tests have degrees at most 16 and 17. The program `cubic142.py` evaluates both at \(n=32,\ldots,51\) in exact rational arithmetic. All forward differences at 32 through order 12 are positive in each test, with higher orders zero. The full vectors are in `data/cubic142.json`. The degree bounds make these expansions identities. At every integer \(n\ge32\) each binomial basis function about 32 is nonnegative, proving the two strict inequalities.

Returning to \(m=s+3n-1\), the upper endpoint becomes
\[
 M_n=\frac{432n^3+396n^2+246n-89}{144}.
\]
Its numerator is congruent to one modulo six, so its fractional part is at least \(1/144\). The open interval \((M_n-1/144,M_n)\) contains no integer. Hence the last negative integer block is \(\lfloor M_n\rfloor\).

### The small range and the unique correction

For \(1\le n\le31\) the same program evaluates the exact difference at \(T_n,T_n+1\) using Section 3. The signs are strictly negative and positive in all 31 cases. The only correction is \(n=21\), where \(M_{21}=29{,}031+1/144\). The reversal is between 29,030 and 29,031. Strict monotonicity of \(F\) finishes the proof of Theorem 1.

| \(n\) | Degree | Last \(Q(A_n)<Q(B_n)\) | First \(Q(A_n)>Q(B_n)\) |
|--:|--:|--:|--:|
| 1 | 3 | 6 | 7 |
| 2 | 6 | 37 | 38 |
| 8 | 24 | 1,725 | 1,726 |
| 21 | 63 | 29,030 | 29,031 |
| 32 | 96 | 101,174 | 101,175 |

The formula concerns this particular pair. A later reversal may occur elsewhere in the same degree.

\newpage
## 5. Last ties and permanent strict order

For degree \(j\ge1\), let \(L_j\) be the largest integer \(m>j\) at which two distinct polynomials in [1] agree. Let \(S_j\) be the least integer \(m>j\) from which the strict order of all these polynomials remains unchanged at every subsequent integer. The ultimate order is increasing lexicographic order of the vectors \((C_j,C_{j-1},\ldots,C_0)\) for \(Q(m)=\sum C_i\binom mi\). Each difference has the eventual sign of its highest nonzero coefficient. Finiteness gives \(S_j\), and [1] gives a tie at \(3j-1\) for \(j\ge2\). Degree one has its last tie at four.

**Corollary.** We have
\[
 S_j\ge L_j+1,\qquad S_{3n}\ge T_n+1,\qquad
 \liminf_{n\to\infty}\frac{S_{3n}}{(3n)^3}\ge\frac19 .
\]
The second bound follows from the strict reversal in Theorem 1. It gives a cubic lower bound along the multiples of three. It gives no upper bound on the time needed by other pairs.

**Theorem 2 (finite census).** The table in Section 6 gives \(L_j,S_j\) for \(1\le j\le64\). Within each of these degrees no pair reverses more than twice, counting sign changes after deleting zero values. The first double reversal occurs in degree six.

### Certifying the permanent order

Use the three regional tables of [1], with cells \((x,y)\) satisfying \(x+y=j\). A stored term \((i,k,c)\) contributes \(cR_m(x-i-k,y+k)\). At degree one combine equal vectors. The program `order142.py` forms the coefficient vectors directly from powers of \(H-1\). For each proposed \(S_j\) it checks two facts in the ultimate order.

1. At \(S_j-1\) at least one adjacent difference, higher minus lower, is nonpositive.
2. At \(S_j\) every adjacent difference has a positive constant and nonnegative higher coefficients in the basis \(\binom{m-S_j}k\).

Indeed the translated coefficient at order \(k\) is \(\sum_{i\ge k} C_i\binom{S_j}{i-k}\), applied to the difference. This proves positivity for all later integer blocks and failure immediately before. The bisection used to propose a block requires no assumption of monotonicity for the proof. Both endpoint checks must succeed.

### Counting all ties

For each pair take the ultimately positive difference and translate its coefficients to \(j+1\), writing \(f(t)=\sum_i a_i\binom ti\) with \(t=m-j-1\). If \(k\) is the first nonzero index, \(0,\ldots,k-1\) are exactly the initial zeros. After those, a vector with no sign change is strictly positive. With one change from negative to positive, let \(h\) be the first positive index. Values from \(k\) to \(h-1\) are negative. From \(h\) onward divide by \(\binom th\). The ratios for \(i<h\) strictly decrease and those for \(i>h\) are nondecreasing. The quotient strictly increases, so bisection locates the first nonnegative value and detects any tie.

\newpage

With two coefficient changes the program advances the entire difference vector one integer at a time until its entries are nonnegative with a positive constant. Updating \(a_i\) to \(a_i+a_{i+1}\) implements Pascal's identity. The permanent-order certificate guarantees termination by \(S_j\). After initial zeros the signs start and end positive. If a negative value occurs there are exactly two changes. To see the upper bound, the binomial transform on any finite prefix cannot increase sign changes. Starting at the last index and moving downwards, one pass of adjacent additions on indices \(i\ge1\) replaces each entry by itself plus its predecessor. Repeat on \(i\ge2\), then \(i\ge3\), and so on. Pascal's identity gives the values \(f(0),f(1),\ldots\) from the coefficients padded with zeros. Each addition keeps the old sign or takes the sign of its nearest predecessor, possibly passing through zero. Deleting zeros, this cannot add a change. All tested coefficient vectors have at most two changes.

## 6. Results through degree 64

The census compares 14,733,894 unordered pairs within degrees, drawn from 37,884 distinct polynomials. The last equality and the first permanent order are reported separately. The full list of tied blocks and pair indices is in `data/order142.json`.

| \(j\) | \(L_j\) | \(S_j\) | \(j\) | \(L_j\) | \(S_j\) | \(j\) | \(L_j\) | \(S_j\) | \(j\) | \(L_j\) | \(S_j\) |
|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| 1 | 4 | 5 | 17 | 50 | 5,323 | 33 | 98 | 269,574 | 49 | 146 | 66,584 |
| 2 | 8 | 21 | 18 | 53 | 9,397 | 34 | 101 | 50,485 | 50 | 149 | 161,023 |
| 3 | 13 | 47 | 19 | 56 | 7,774 | 35 | 104 | 297,372 | 51 | 152 | 115,780 |
| 4 | 11 | 89 | 20 | 59 | 4,515 | 36 | 107 | 27,847 | 52 | 155 | 309,523 |
| 5 | 17 | 109 | 21 | 62 | 6,063 | 37 | 110 | 29,199 | 53 | 158 | 483,943 |
| 6 | 17 | 501 | 22 | 65 | 9,924 | 38 | 113 | 28,458 | 54 | 161 | 100,809 |
| 7 | 20 | 295 | 23 | 68 | 53,261 | 39 | 116 | 35,215 | 55 | 164 | 422,630 |
| 8 | 48 | 367 | 24 | 71 | 8,541 | 40 | 119 | 65,574 | 56 | 167 | 146,226 |
| 9 | 26 | 1,307 | 25 | 74 | 57,260 | 41 | 122 | 696,493 | 57 | 170 | 753,571 |
| 10 | 29 | 845 | 26 | 77 | 37,269 | 42 | 125 | 94,198 | 58 | 173 | 96,529 |
| 11 | 32 | 1,231 | 27 | 80 | 327,690 | 43 | 128 | 201,378 | 59 | 176 | 106,179 |
| 12 | 35 | 1,178 | 28 | 83 | 56,257 | 44 | 131 | 43,596 | 60 | 179 | 222,685 |
| 13 | 38 | 2,861 | 29 | 86 | 16,432 | 45 | 134 | 80,703 | 61 | 182 | 1,004,410 |
| 14 | 41 | 1,665 | 30 | 89 | 48,161 | 46 | 137 | 66,865 | 62 | 185 | 179,174 |
| 15 | 44 | 2,349 | 31 | 92 | 128,435 | 47 | 140 | 588,445 | 63 | 188 | 925,707 |
| 16 | 47 | 6,475 | 32 | 95 | 37,589 | 48 | 143 | 134,188 | 64 | 191 | 432,870 |

For every degree from 9 through 64 the last tie occurs at \(3j-1\). The largest order threshold in this range is 1,004,410 at degree 61, where the last tie is at 182. Of all pairs, 13,542,752 never reverse, 1,190,861 reverse once and 281 reverse twice. There are 652 instances of a tied pair at an integer block.

### Two changes of order in degree six

In the notation \((y,\text{code})\) of [1], subtract \((2,10430)\) from \((6,10200)\). The difference has ascending coefficient vector
\[
 (0,0,9,243,432,-752,256).
\]
At blocks \(9,10,18,19\) its values are \(1{,}920,-15{,}459,-169{,}167,112{,}974\). Thus both reversals are strict. The two sign changes in the coefficient vector exclude any further reversal.

\newpage

### How long can the order keep changing?

At degree eight the 151 polynomials yield 150 values at 48 and 151 at every later integer [1]. Yet the order at 366 still differs from the ultimate order. For \((4,11000)\) minus \((6,11582)\) the difference at 366 is \(-60{,}680{,}625{,}833{,}107{,}800\). At 367 it is \(466{,}189{,}315{,}260{,}507{,}216\). All 150 adjacent differences pass the permanence test at 367. The earlier certificate at 512 in [1] was sufficient for distinctness and did not assert minimality.

The largest separation in the census occurs at degree 61. The ordered pair \((60,10430),(17,10000)\) is still out of order at 1,004,409. The final tie anywhere in that degree occurred at 182. At every degree from two through 64 exactly one adjacent comparison fails just before permanent order, and it is a strict inversion.

### A second calculation of the order thresholds

The program `direct142.py` starts from \([P^a]H^m=2^a\binom ma(1+L)^m(1+3L)^{m-a}\) for \(a\le m\), with zero for \(a>m\). Differentiating in \(L\) and multiplying by \((1+L)(1+3L)\) gives, for \(R_b=R_m(a,b)\),
\[
 (b+1)R_{b+1}=(4m-3a-4b)R_b+(6m-3a-3b+3)R_{b-1}.
\]
Starting from \(R_{-1}=0,\ R_0=2^a\binom ma\), this reconstructs the coefficient vectors from evaluations at \(0,\ldots,j\). We use the polynomial extensions at these arguments. Only \(m>j\) describes the lottery families. The resulting ordered vectors match the convolution calculation. Evaluating at \(S_j,\ldots,S_j+j\) recovers every translated difference by subtraction. The program also checks \(S_j-1,L_j,L_j+1\) and both sides of the cubic reversal for \(1\le n\le100\). The two routes share the regional tables. Exhaustiveness of the tie list comes from the pair calculation in Section 5.

## 7. Persistence of rank 92

For \(2m+1\) arms order the interior backward spans \(d=1,\ldots,2m-3\) by decreasing absolute error. Let \(K(r)\) be the least odd arm count from which the last \(r\) spans in reverse order strictly occupy the first \(r\) ranks at every odd arm count.

**Theorem 3.** \(K(92)=3{,}331\), an increase of 36 from \(K(91)=3{,}295\) in [1].

Direct summation and binomial moments agree on 23,289 signed fractions over the seven odd sizes from 3,325 to 3,337. At 3,329 arms span 3,234 ranks 93rd and span 2 ranks 92nd. At 3,331 arms span 3,236 ranks 92nd and span 2 ranks 93rd.

Use \(s=d+3,\ p=2m-s,\ q=91,\ w=4m-s\). The supplement `RANK92.md` specifies the signed error \(E_p\), its numerators and the interpolation bounds. With falling factorials set
\[
 B_s=(s)_3\binom{2m}s,\quad E_p=\frac{U_s}{4mw^4}-\frac{N_s}{B_s},\quad
 L_p=(2m+p)^4(2m)_{p+3},\quad P_p=4mL_pE_p.
\]
For \(p=0,\ldots,90\), clearing denominators in \(E_p-E_{p+1}\) and cancelling common factors gives numerators and denominators with nonnegative coefficients in \(m-1665\) and positive constants. Thus \(E_0>\cdots>E_{91}\) for \(m\ge1665\).

\newpage

For \(p\ge q\) test the positive multiples of \(E_q\pm E_p\) given by
\[
 (2m-s)_q\left[P_q w^4 B_s\ \pm\ L_q(U_sB_s-4mw^4N_s)\right].
\]
For the coefficient of \(\binom mj\) write \(a=2j-s,\ b=s-j\). The shift bound \(\nu=194\) gives support \(a\ge0,\ b\ge-\nu\). On the quadrants starting at \((0,600)\) and \((1200,-194)\), multiply by \(2^{2\nu}(b+\nu)!a!(j-1)_{\nu+3}/(2^a j!)\). The scaled polynomial has total degree at most \(3\nu+6=588\). Each of the four triangular Newton tables has 173,755 entries.

Across all four tables, 580,356 entries are positive, 114,664 are zero and none is negative. All 4,788 signed rows for \(4\le s\le2397\) have nonnegative coefficients about 1,665 and strictly positive constants. The calculation translates 1,571 rows explicitly.

Outside both quadrants \(s=a+2b\le2397\). For \(s\ge2398\), choose horizontal orders \(91,93\) for plus and minus at odd \(s\), and 92 for both signs at even \(s\). These vertical-order-zero coefficients on the first quadrant are positive. Since \(p\) and \(s\) have the same parity and minus only needs \(p>91\), we have \(a\le p,\ j=(s+a)/2\le m,\ b\ge600\). A positive term contributes. Plus at \(p=q\) gives \(E_{91}>0\), and both signs for \(p>q\) give \(E_{91}>|E_p|\). The failure at 3,329 proves minimality.

## 8. Counting shortest chains on 219 arms

Number the leaves 0 through 218 around a directed rim, with both center arcs available at each leaf. A pool \(S\) is any subset of the 47,523 non-rim arcs between distinct leaves. A state is an inclusion-minimal strongly connected spanning subgraph. A move deletes at most two arcs and may add arcs simultaneously. Start with the rim and both center arcs at leaf \(b\), and end at the bidirectional star.

**Theorem 4.** For all \(2^{47{,}523}\) pools and every start the shortest length is 110. With \(C=218!/2^{109}\), the number of shortest chains is
\[
 N_b(S)=3C+\sum_{(u,v)\in S} w\big((u-b)\bmod219,(v-b)\bmod219\big).
\]
Here \(w(u,v)\) counts shortest chains using that optional arc at start zero. Removing the 219 original rim arcs takes at least 110 moves. The empty pool attains this length with \(3C\) chains [4]. At most 220 deletions are available. Each use interval of an optional arc needs a deletion, so at most one such interval occurs in the entire chain. Minimality depends only on the arcs present. Hence the chains using a given arc coincide with those using it in the singleton pool. These classes are disjoint, and rotation gives the formula.

The five timing formulas inherited from [1] are specialized in `TIMING219.md`. For instance, only introduction at step one and removal at step two contribute to
\[
 w(0,2)=2\cdot216!/2^{109}=C/\binom{218}{2}=C/23{,}653.
\]

\newpage

### Timing profiles and labelled streams

Each profile counts chains by introduction and removal steps \(1\le i<j\le110\). This gives 5,995 bins per profile. The compressed representation stores 865 profiles covering 5,185,675 integers. The last two columns below count bins across all labelled arcs.

| Family | Arcs | Profiles | Positive bins | Zero bins |
|:--|--:|--:|--:|--:|
| Start-incident | 434 | 217 | 23,762 | 2,578,068 |
| Forward | 23,436 | 216 | 140,475,384 | 23,436 |
| Interior backward | 23,220 | 215 | 136,672,920 | 2,530,980 |
| One boundary contact | 432 | 216 | 898,596 | 1,691,244 |
| Both contacts | 1 | 1 | 109 | 5,886 |
| Total | 47,523 | 865 | 278,070,771 | 6,829,614 |

The rotation check covers 10,407,537 start-arc pairs. Direct expansion and separate profile decoding agree on the byte count and SHA-256 of the whole logical stream and all 25 parts. The stream consists of 284,900,385 rows plus a header, totalling 109,740,608,337 bytes. The first 24 parts cover nine consecutive tails each. Part 25 covers tails 216 through 218. Neither calculation saves the expanded stream.

### Verification and scope

Run `python -B -X utf8 verify142.py` on a clean extraction. The quick option checks the cubic certificate, the second order calculation, the seven rank windows, parity witnesses, compressed profiles, weights, rotations and saved evidence. The full run also repeats the exhaustive pair calculation, the rank certificate and both complete streams. The proof for the selected pair covers every \(n\ge1\). The classification of all pairs and the two-reversal bound are limited to degrees one through 64. These are author-side calculations. Independent external verification remains open.

### References

1. Okino, K. (2026). Generative Structural Theory v2.141 — Counting Shortest Restarts of Optimal Coverage Lotteries, 18j+7 Polynomials at Every Degree j ≥ 2, Identification by Three Leading Coefficients, and Shortest-Chain Counts for Every 217-Arm Pool. Zenodo. DOI 10.5281/zenodo.24975451

2. Okino, K. (2026). Generative Structural Theory v2.140 — Counting Shortest Restarts of Optimal Coverage Lotteries, 260 Minimizing Allocations per Stable Block, Widening Gaps, Sharp Bounds at Every Degree, and Shortest-Chain Counts for Every 215-Arm Pool. Zenodo. DOI 10.5281/zenodo.24975418

3. Okino, K. (2026). Generative Structural Theory v2.139 — Counting Shortest Restarts of Optimal Coverage Lotteries, a Sharp Factor of 64 Every 33 Tickets, Ten Patterns of Spare Use, and Shortest-Chain Counts for Every 213-Arm Pool. Zenodo. DOI 10.5281/zenodo.24975370

4. Okino, K. (2026). Generative Structural Theory v2.37 — Counting Shortest Chains on Odd Unit-Arm Stars, with Exact Weights for Seven and Nine Arms. Zenodo. DOI 10.5281/zenodo.24575476

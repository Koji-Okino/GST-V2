# Generative Structural Theory v2.141

## Counting Shortest Restarts of Optimal Coverage Lotteries, \(18j+7\) Polynomials at Every Degree \(j\ge2\), Identification by Three Leading Coefficients, and Shortest-Chain Counts for Every 217-Arm Pool

Koji Okino · SD Lab LLC  
ORCID 0009-0003-9273-9813 · December 9, 2026  
DOI 10.5281/zenodo.24975451 · Preprint · CC BY 4.0

### Abstract

We classify the polynomials that count shortest paths from optimal coverage lotteries to the empty allocation. We normalize by the minimum path count at each starting size. Below the cap on the first-boundary class, the \(307j+286\) families of degree \(j\ge2\) give exactly \(18j+7\) distinct polynomials and \(25j+12\) profiles by exact spare use. Three leading coefficients in the binomial basis identify the polynomial. Two suffice except at positive multiples of five, where exactly one pair remains. In every block \(m>j\), seven formulas describe the first 301 allocations in increasing order of normalized count. The next 62 share a strictly larger value. At degree eight, 151 polynomials give only 150 values at \(m=48\) and give 151 at every integer \(m\ge49\). We also establish \(K(91)=3{,}295\) and count shortest chains for every optional-arc pool on 217 arms.

## 1. Two lotteries with 211 tickets

The second row replaces one ticket of order \(ABCD\) with one of order \(ACBD\). Every unlisted order has multiplicity zero. Here \(D\) is the shortest length and \(Q\) is the normalized path count.

| Start | ABCD | ACBD | ACDB | ADCB | CABD | CADB | CBAD | \(D\) | \(Q\) |
|:--|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| A | 58 | 0 | 4 | 9 | 52 | 58 | 30 | 213 | 73,930 |
| B | 57 | 1 | 4 | 9 | 52 | 58 | 30 | 211 | 71,940 |

Each row extends to a family by adding 33 tickets at a time. At block \(m=6\) we see the two starts above. Their polynomials are
\[
\begin{aligned}
 Q_A&=2560\binom m5+2688\binom m4+854\binom m3+78\binom m2,\\
 Q_B&=2560\binom m5+2688\binom m4+774\binom m3+52\binom m2 .
\end{aligned}
\]
The two leading coefficients agree. The third differs by 80, and the values at six differ by 1,990. Multiplying either value by \(2^{38}\) gives the actual number of paths. For A, the contributions from zero and one spare are 56,940 and 16,990 after normalization. Every shortest path from B uses zero spares. Section 5 explains why this ambiguity first occurs at degree five.

\newpage

## 2. The graph and the classification

A ticket orders four price families \(A,B,C,D\). Let \(X_o\) count tickets of order \(o\) among all 24 permutations and set \(N=\sum_o X_o\). The seven entries of \(h(o)\) test whether the unordered prefixes of lengths one, two and three are respectively
\[
 (C,A),\qquad (AC,AB,AD\text{ or }BC),\qquad (ABC,ACD).
\]
The third test at length two accepts either \(AD\) or \(BC\). Put \(a=\lfloor2N/3\rfloor\) and \(t=\max\{i\in\mathbb Z_{\ge0}:i+\lceil i/2\rceil+\lceil i/3\rceil\le N\}\). As in [1], a vertex is a nonnegative integer allocation satisfying
\[
 \sum_o X_oh(o)\ \ge\ (a,\lceil a/2\rceil,t,\lceil t/2\rceil,\lceil t/3\rceil,a,\lceil a/2\rceil).
\]
A move adds or removes one ticket and ends at a vertex. A movable start admits a path to zero. Count unrestricted shortest paths by their signed sequences of orders, treating copies of one order as indistinguishable. Write \(F\) for their number and \(F_c\) for the number with maximum size exactly \(N+c\).

### First visits and addresses

Write \(N=33m+r\), \(1\le r\le33\). Let \(e(N)\) count positive integers through \(N\) in the residues \(2,8,14,17,26,32\) modulo 33. By [2] the minimum positive count at size \(N\) is \(B(N)=2^{e(N)}=64^mB(r)\). Set \(Q=F/B(N)\) and \(Q_c=F_c/B(N)\).

On each shortest path stop at the first visit to \(33m\) or \(33(m+1)\) tickets, immediately if \(r=33\). At the stop add the multiplicities of \(ACBD\) and \(ACDB\). Maximize this sum over all shortest paths and truncate at \(m\) to obtain \(J\). We classify **only \(J=j<m\)**. The cap \(J=m\) and block zero lie outside the classification.

An address \((r,t_0,p,\ell)\) records the layer, the zero-based type in `data/bases138.csv` and the starting counts of \(ACBD,ACDB\). The type fixes the seven slacks and the tickets outside the seven orders in Section 1. By [1, §§2–5] a fixed address below the cap exists for every \(m\ge j+1\). Increasing \(m\) by one adds \(9ABCD+2ADCB+9CABD+9CADB+4CBAD\). In the basis \(\binom mi\), \(Q\) has degree \(j\) and each \(Q_c\) has degree at most \(j\) or vanishes. All coefficients are nonnegative integers.

**Theorem 1.** Count equal polynomials once. A profile is the whole tuple \((Q_c)_{c\ge0}\), with equality in every component.

| Degree | Addresses | Polynomials \(Q\) | Profiles |
|:--|--:|--:|--:|
| \(0\) | 300 | 4 | 8 |
| \(1\) | 593 | 21 | 33 |
| \(j\ge2\) | \(307j+286\) | \(18j+7\) | \(25j+12\) |

**Theorem 2.** For \(j\ge2\), the coefficients at orders \(j,j-1,j-2\) determine \(Q\). The first two leave exactly one ambiguous pair when \(5\mid j\) and none otherwise. Several addresses or profiles may give that same \(Q\).

**Theorem 3.** For every \(m>j\ge2\), seven formulas give the 301 smallest quotients with multiplicity in class \(j\). The next 62 allocations share one strictly larger value.

\newpage

## 3. From addresses to three finite tables

Use indeterminates \(P,L\) and write
\[
 H=(1+L)(1+3L+2P),\qquad R_m(a,b)=[P^a L^b]H^m .
\]
A negative index gives zero. For \(r<33\), the prefix decomposition of [1] expresses each \(Q_c\) as a sum of \(R_m(a,b)\). The weights count prefixes to lower endpoints \((a,b)\) with peak \(33m+r+c\), divided by \(B(r)\). The suffix uses removals only since \(a+b\le j<m\). The prefix divisibility in [1] makes each weight integral. At \(r=33\) the entire contribution is \(R_{m+1}(p,\ell)\) at \(c=0\). Expanding one factor \(H\) brings it to the same basis.

Among terms with \(a+b=j\), let \(y\) be the least \(b\) and put \(x=j-y\). A term now has the form
\[
 n_{ikc}R_m(x-i-k,y+k),\qquad i=j-a-b,\quad k=b-y.
\]
Store only positive weights, and set \(n_{ik}=\sum_c n_{ikc}\) for totals.

### 3.1. Why clipping at three suffices

The 1,208 rows of [1] use \((r,t_0,[p>0],[\ell>0])\) to specify \(h\), excess \(D-N\) and the signed first moves. Here \(j=p+\ell+h\). For any fixed address choose \(m\) large enough to stay below the cap. At \((\min(p,3),\min(\ell,3))\) store the offsets \(x-p,y-\ell\) and the relative terms \((i,k,c,n_{ikc})\). This gives 4,872 rows in `data/addresses141.json`.

The program `catalog141.py` compares all 7,625 valid addresses with \(0\le p,\ell\le4\) to their clipped versions. It checks 8,860 transitions in the interior and 25 immediate stops at the upper boundary. No interior move reaches the upper boundary. Each interior step lowers
\[
 r+(D-N)=D-33m
\]
by one. A lower stop has \(D=33m\) and contributes a single endpoint. At the upper stop expansion by \(H\) only distinguishes index values \(0,1,\ge2\).

Induct on the decreasing quantity in the interior. First reduce each coordinate above four to four. The flags and first moves agree. Each changed coordinate in the two children is at least three, since one move changes it by at most one. This includes both removal at four and addition at four. Outside tickets and slacks change identically, hence the child types agree. By induction their offsets and relative terms agree. Moving back to the parents translates the endpoint indices by precisely the original coordinate differences. Taking the minimum second index at top degree respects this translation. The peak update and normalization also agree. The finite comparison now reduces four to three, completing the induction.

### 3.2. Translation in both directions

Every saved row satisfies \(|x-p|,|y-\ell|\le1\), \(0\le i\le3\), \(-3\le k\le1\), \(0\le i+k\le2\). For \(x\ge4\), incrementing \(p\) carries the cell at \(x\) to that at \(x+1\). Conversely an address at \(x+1\) has \(p\ge x\), so decrementing leaves \(p\ge3\) and preserves the clipped key. The same argument applies to \(y,\ell\). Neither translation changes which terms survive in the translated coordinate.

\newpage

Use the representative cells \((5,0),(5,5),(0,5)\). At any cell in the same region discard terms with a negative index. The 24 nonzero cells of \(0\le x,y\le4\) suffice to test the rule. In each, the restricted rows match the actual lists with multiplicity and remain distinct as lists. The origin is counted separately.

| Region | Addresses per cell | Total lists | Profile lists |
|:--|--:|--:|--:|
| \(y=0,\ x>0\) | 314 | 15 | 23 |
| \(x,y>0\) | 307 | 18 | 25 |
| \(x=0,\ y>0\) | 279 | 10 | 14 |

For \(j\ge1\) there are \(j-1\) interior cells and two ends. This gives \(307j+286\) addresses, \(18j+7\) total lists and \(25j+12\) profile lists. We still have to decide when different lists define the same polynomial.

## 4. Separating different positions

### 4.1. The two highest coefficients

Label each representative total row by the five digits
\[
 (a,b,c,d,e)=(n_{0,0},n_{0,1},n_{1,-1},n_{1,0},n_{1,1}).
\]
Here \(c\) denotes a digit. The code is taken before restricting the row. Codes are distinct within each region. The interior codes and their address counts are as follows.

| Code | Count | Code | Count | Code | Count |
|:--|--:|:--|--:|:--|--:|
| 10000 | 62 | 10100 | 158 | 10120 | 2 |
| 10200 | 5 | 10420 | 42 | 10430 | 1 |
| 11000 | 1 | 11110 | 3 | 11120 | 1 |
| 11462 | 2 | 11582 | 1 | 12120 | 2 |
| 20000 | 6 | 20200 | 12 | 20840 | 5 |
| 22000 | 1 | 22220 | 2 | 30400 | 1 |

Put \(T=2^{j+y}\binom jy\), \(f_j(y)=y(4j-y-3)\) and \(Q=\sum_i C_i\binom mi\). Define
\[
\begin{aligned}
 A&=a(y+1)+2bx,\\
 E&=(4x+2y-4)2bx+4cy(y+1)+8dx(y+1)+16ex(x-1).
\end{aligned}
\]
Then
\[
 C_j=\frac{TA}{y+1},\qquad 16j\,\frac{C_{j-1}}{C_j}=f_j(y)+\frac EA .
\]
Indeed \(\binom mi\) selects \((H-1)^i\). The linear part \(2P+4L\) gives \(T\) for \(R_m(x,y)\). One quadratic \(2PL+3L^2\) among \(j-1\) factors gives the ratio \((4xy+3y(y-1))/(16j)\) to \(T\). The other leading term \(R_m(x-1,y+1)\) has top coefficient \(2xT/(y+1)\). Adding the three rows of degree \(j-1\) gives the displayed equations. The factors \(x,y,x(x-1)\) account for terms lost at small indices.

\newpage
### 4.2. Only eleven shifts need testing

Every row satisfies \(0\le E/A\le24x+22y\). For \(b=0\), use \(c\le4a,\ d\le3a,\ e=0\). For \(b>0\) the tables give \(c\le5a,\ d\le3a+5b,\ e\le2b\). The terms proportional to \(a\) are bounded by \(a(y+1)(20y+24x)\). After removing \(2bx\), the remaining bound is
\[
 (4x+2y-4)+20(y+1)+16(x-1)=20x+22y .
\]
This calculation applies for \(x\ge1\). At \(x=0\) just the term \(4cy(y+1)\) remains. All surviving terms are nonnegative.

For a shift \(1\le s\le x\) at fixed \(j\),
\[
 f_j(y+s)-f_j(y)=s(4x+2y-3-s)\ge s(3x+2y-3).
\]
When \(s\ge12\), this exceeds \(24x+22y\) since \(x\ge12\). Thus the ratios, and hence the two leading coefficients together, cannot agree across such a shift.

### 4.3. Exact elimination for shifts one through eleven

Use primes for the second row evaluated at \((x-s,y+s)\) and \((x)_s\) for a falling factorial. Clearing positive denominators in the equations for \(C_j\) and the ratio gives
\[
\begin{aligned}
 U&=A\prod_{i=2}^{s+1}(y+i)-2^s(x)_s A'=0,\\
 V&=EA'-\{E'+s(4x+2y-3-s)A'\}A=0 .
\end{aligned}
\]
For two interior cells \(x\ge s+1,\ y\ge1\). For each of \(18^2\) row pairs per shift, `separate141.py` takes the resultant in \(x\). The total degrees of \(U,V\) are bounded by \(D=s+1,3\). Let their \(x\)-degrees be \(u,v\). Each product in the Sylvester determinant contains \(v\) coefficients of \(U\) and \(u\) of \(V\). Their selected \(x\)-indices sum to \(uv\), by subtracting the row shifts from the sum of column indices. The degree in \(y\) is at most \(vD+3u-uv\le3D\).

The samples \(y=1,\ldots,3D+2\) suffice to find the generic degrees since each coefficient has smaller degree than the sample count. We keep that matrix size at every specialization. Even if a leading coefficient vanishes, a common finite root forces the determinant to vanish. Converting differences to powers multiplies the two inputs by fixed nonzero factorials. Fraction-free elimination with row swaps gives 3,564 nonzero resultant polynomials. The last sample checks the degree bound.

**Integer roots.** Start with forward differences at the first allowed integer. Remove trailing zeros. Record a root whenever the first entry vanishes. Advance by adding the next entry to each entry except the last, using the old values. Once all entries have one strict sign, they retain it. For a nonzero polynomial each retained difference eventually has the sign of the leading coefficient. The iteration therefore terminates. The program fails if its guard is reached.

| Shift \(s\) | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
|:--|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Positive roots by pair | 13 | 7 | 7 | 9 | 7 | 7 | 7 | 7 | 7 | 7 | 7 |
| Common solutions | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

For each candidate \(y\), all roots of \(U\) from \(x=s+1\) fail \(V=0\). Setting \(y=0\) or \(x=s\) gives 2,970 and 1,980 one-variable tests. The two ends give 1,650 pair slots at \((s,0)\), with \(s=1\) excluded for degree one. None agrees for \(j\ge2\).

\newpage

## 5. The unique exception at a fixed position

There are 105, 153 and 45 unordered pairs within the three regions, respectively. On each axis the one-variable test for \(j\ge2\) gives no agreement. In the interior, different leading digit pairs \((a,b)\) require
\[
 2(b-b')x=(a'-a)(y+1).
\]
Only 26 pairs permit a positive ratio. Write \(x=ut,\ y=vt-1\) with \(u,v\) coprime and positive. Substituting into \(V\) at shift zero gives no integer root with \(y\ge1\).

When \((a,b)=(a',b')\), all but one pair have componentwise ordered triples \((c,d,e)\) with a strict difference in \(c\) or \(d\). The positive coefficients of these two digits in \(E\) separate the rows. The exception consists of **10120 and 10200**. Their difference in \(E\) is \(4(y+1)(4x-y)\). Thus the first two coefficients agree precisely at \(y=4x\), or \(j=5x\) with \(x\ge1\).

Writing \(R=R_m\), the full rows give
\[
 Q_{10120}-Q_{10200}
 =2R(x-1,y)-R(x,y-1)+2R(x-1,y-1)-R(x,y-2).
\]
At \(y=4x\), take the second coefficient of the first two terms and the leading coefficient of the last two by Section 4.1. This gives
\[
\begin{aligned}
 \Delta C_{j-2}
 &=\frac{T}{64j(j-1)}\{4x(4j-2y-6)+16xy-4y(y-1)\}\\
 &=\frac{T x(6x-1)}{8j(j-1)}>0.
\end{aligned}
\]
There are two addresses for the first row and five for the second. At \(x=1\) the difference is 80, as in Section 1. This proves Theorem 2 and the total count in Theorem 1 for \(j\ge2\).

## 6. Profiles and multiplicities

For positive degrees below the cap, only zero and one spare occur. Different totals force different profiles. Within a total row, compare the term weights for one spare. The program `catalog141.py` checks every pair for componentwise ordering with a strict difference in a term surviving at the smallest coordinates of the region. Every surviving term is positive for \(m\ge j+1\). Thus profiles of the same row remain distinct even after evaluation.

| Region | One profile | Two profiles | Three profiles |
|:--|--:|--:|--:|
| \(y=0,\ x>0\) | 10 | 2 | 3 |
| Each interior cell | 13 | 3 | 2 |
| \(x=0,\ y>0\) | 6 | 4 | 0 |
| Total for \(j\ge2\) | \(13j+3\) | \(3j+3\) | \(2j+1\) |

Weighting the last row by \(1,2,3\) gives \(25j+12\). For degrees zero and one we expand every address and group equal coefficient vectors. At degree one, 25 total lists give 21 polynomials and 37 profile lists give 33 profiles. At the origin the counts are four and eight. This completes Theorem 1.

\newpage

### How many addresses give the same polynomial?

For \(j\ge1\) the spare sets \(\{0\},\{1\},\{0,1\}\) occur at \(274j+264,\ 21j+22,\ 12j\) addresses respectively. At \(j=0\) these counts are 272, 25 and 2. The remaining address \((22,1,0,0)\) uses \(\{1,2\}\). Summing the representative multiplicities gives the following distribution for \(j\ge2\).

| Addresses | Polynomials | Addresses | Polynomials | Addresses | Polynomials |
|--:|--:|--:|--:|--:|--:|
| 1 | \(6j+4\) | 10 | \(1\) | 47 | \(1\) |
| 2 | \(4j\) | 12 | \(j-1\) | 62 | \(j-1\) |
| 3 | \(j\) | 13 | \(1\) | 64 | \(1\) |
| 4 | \(1\) | 20 | \(1\) | 138 | \(1\) |
| 5 | \(2j-1\) | 42 | \(j-1\) | 158 | \(j-1\) |
| 6 | \(j-1\) | 44 | \(1\) | 227 | \(1\) |

Only the sharp minimum in [1] has multiplicity 227. Different degrees give different polynomials. Summing from zero through \(d\ge1\) yields \(9d^2+16d\) polynomials and \((25d^2+49d+8)/2\) profiles.

## 7. The first 301 allocations and the next 62

For \(m>j\ge2\) use the class minimum as a unit. Write
\[
 A=2^j\binom mj,\qquad u=\frac{2^{j-1}\binom m{j-1}}{A}=\frac{j}{2(m-j+1)}.
\]
The seven rows at \(y=0,\ b=0\) are listed below. Their relative order depends on \(u\).

| \(Q/A\) | Allocations | \(Q/A\) | Allocations |
|:--|--:|:--|--:|
| \(1\) | 227 | \(2\) | 20 |
| \(1+2u\) | 47 | \(2+2u\) | 1 |
| \(1+3u\) | 1 | \(2+4u\) | 4 |
| \(3\) | 1 | Total | 301 |

Their maximum is \(\max(3,2+4u)\le j+2\). The next value is attained exactly by the 62 addresses of code 10000 at \((j-1,1)\).
\[
 \boxed{\frac{R_m(j-1,1)}{A}=2j+(j-1)u>j+2.}
\]
Indeed this coefficient of \(H^m\) is \(2^{j-1}\binom m{j-1}(4m-3j+3)\). At \(y=0,\ b>0\) a row contains this term and at least \(A\). At \(y=1\) every row contains this term and all but 10000 add a positive contribution.

For \(y\ge2\) the leading coefficient alone gives \(Q/A\ge2^y\binom jy\). Successive ratios decrease, so the minimum is at an end and is at least \(\min(2j(j-1),2^j)\). For \(j\ge3\) both exceed \(2j+j(j-1)/4\). The exponential comparison starts at \(8>7.5\), and the right side grows by a factor less than two. For \(j=2\), \(R_m(0,2)=16\binom m2+3m>16\binom m2+2m=R_m(1,1)\). This proves Theorem 3.

\newpage

### Crossings among the seven formulas

Equating the seven affine functions in pairs gives exactly five positive crossing ratios. Keep only integer \(m>j\). The last column counts distinct values among the 301 starts.

| \(u\) | \(m\) | Equal expressions | Values |
|:--|:--|:--|--:|
| \(1/4\) | \(3j-1\) | \(2+4u=3\) | 6 |
| \(1/3\) | \(5j/2-1\) | \(1+3u=2\) | 6 |
| \(1/2\) | \(2j-1\) | \(1+2u=2,\quad 2+2u=3\) | 5 |
| \(2/3\) | \(7j/4-1\) | \(1+3u=3\) | 6 |
| \(1\) | \(3j/2-1\) | \(1+2u=3,\quad 1+3u=2+2u\) | 5 |

Otherwise all seven values differ. The last crossing among these seven occurs at \(m=3j-1\) for every \(j\ge2\). At \(m=2j-1\) exactly five values occur. For example, at \(j=5,\ m=9\) the values \(1,2,5/2,3,4\) have multiplicities \(227,67,1,2,4\). The next 62 have value 12 in the same units.

## 8. The last equal evaluation at a fixed degree

At fixed degree, each nonzero polynomial difference has finitely many roots. Thus all distinct polynomials eventually give distinct values. To find the last integer equality, `census141.py` tests every pair in degrees one through twelve. If \(C_i\) are the coefficients of the difference, its order-\(k\) forward difference at \(j+1\) is
\[
 \sum_{i\ge k} C_i\binom{j+1}{i-k}.
\]
The sign test of Section 4.3 needs no assumed upper bound on the last root.

| \(j\) | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 |
|:--|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|--:|
| Last \(m\) | 4 | 8 | 13 | 11 | 17 | 17 | 20 | 48 | 26 | 29 | 32 | 35 |

At degree eight the addresses \((29,0,7,0)\) and \((25,1,7,1)\) give, respectively,
\[
 1152\binom m6+5504\binom m7+4352\binom m8,\qquad
 1344\binom m6+6784\binom m7+4096\binom m8 .
\]
Subtracting the second expression from the first and factoring yields
\[
 \frac{32}{7}\binom m6(m-5)(m-48).
\]
Only the root 48 lies in the admissible range \(m\ge9\). At \(m=48\), their sizes are 1,613 and 1,609. Both quotients are \(2{,}061{,}614{,}016{,}000\), each normalized at its own size. This is the only equal pair among the 151 polynomials. Thus the last crossing among the seven in Section 7 can precede the last equality in the class. We claim no general last-block formula beyond degree twelve.

### A second certificate for degree eight

Starting from the three catalogues, `audit141.py` builds the coefficient of \(\binom mk\) directly by convolving \((H-1)^k\). It recovers the polynomial counts through degree twelve. At degree eight it counts 150 values at 48 and 151 values at every integer from 49 through 511. Order the polynomials at 512. For every one of the 150 adjacent differences, larger minus smaller, the coefficients in \(\binom{m-512}k\) are nonnegative and the constant is positive. The order therefore stays strict for every integer \(m\ge512\). The file `data/audit141.json` gives both coefficient vectors for each row.

\newpage
### Scope of the graph and polynomial checks

The census covers 263,480 addresses at degrees zero through 40. For the 27,678 addresses through degree twelve, all total and exact-spare coefficients also agree with the prefix recursion of [1]. The program `graph141.py` uses the type generator of [3] to construct the graph through 367 tickets without reading the distance table. Breadth-first search from zero gives distances. Along each edge to the next distance layer, update the absolute peak by taking the larger of the old peak and the new size.

The graph has 1,184,105 states and 401,234 edges. By the four-spare bound in [2], it includes every shortest path from sizes through 363. Among 1,138,057 starts of sizes 1 through 363, 327,766 are movable. The exact-spare counts agree with the new tables at all 66,525 starts below the cap in blocks one through ten.

## 9. Persistence of rank 91

For \(2m+1\) arms, order the interior backward spans \(d=1,\ldots,2m-3\) by decreasing absolute error. Let \(K(r)\) be the least odd arm count from which the last \(r\) spans, in reverse order, strictly occupy the first \(r\) ranks at every odd arm count.

**Theorem 4.** We have \(K(91)=3{,}295\), an increase of 36 from \(K(90)=3{,}259\) in [1].

Direct sums and moment formulas agree on all 23,037 signed fractions at the seven odd sizes from 3,289 through 3,301. At 3,293 arms span 3,199 ranks 92nd and span 2 ranks 91st. At 3,295 arms span 3,201 ranks 91st and span 2 ranks 92nd. The earlier failure establishes minimality once persistence is proved.

### A sign certificate for all larger sizes

Use the signed errors of `RANK91.md`. Write \(s=d+3,\ p=2m-s,\ q=90,\ w=4m-s\). With \((x)_k\) denoting a falling factorial, put
\[
 E_p=\frac{U_s}{4mw^4}-\frac{N_s}{B_s},\quad B_s=(s)_3\binom{2m}s,\quad
 L_p=(2m+p)^4(2m)_{p+3},\quad P_p=4mL_pE_p.
\]
The supplement specifies \(U_s,N_s\) and derives the interpolation bounds. For \(p=0,\ldots,89\), clear denominators in \(E_p-E_{p+1}\). After cancellation the numerator and denominator have nonnegative coefficients in \(m-1647\) and positive constants in all 90 cases. Thus \(E_0>\cdots>E_{90}\) for \(m\ge1647\).

For \(p\ge q\), the following expression equals \(E_q\pm E_p\) times the positive factor \((2m-s)_q\,4mL_qw^4B_s\).
\[
 (2m-s)_q\left[P_q w^4 B_s\ \pm\ L_q(U_s B_s-4mw^4N_s)\right].
\]
In the basis \(\binom mj\) let \(a=2j-s,\ b=s-j\). Multiplication shifts the index right by at most \(\nu=192\). The support therefore has \(a\ge0,\ b\ge-\nu\). At the quadrants based at \((0,600)\) and \((1200,-192)\), multiply each coefficient by the positive scale
\[
 \frac{2^{2\nu}(b+\nu)!\,a!\,(j-1)_{\nu+3}}{2^a j!}.
\]
The scaled coefficient is a polynomial in \(a,b\) of total degree at most \(3\nu+6=582\).

\newpage

For each sign and quadrant the triangular grid determines all \(\binom{584}2=170{,}236\) Newton coefficients. The following counts are computed by `ray91.mjs`.

| Corner | Sign | Positive | Zero | Negative |
|:--|:--|--:|--:|--:|
| \((0,600)\) | \(+\) | 120,783 | 49,453 | 0 |
| \((0,600)\) | \(-\) | 120,292 | 49,944 | 0 |
| \((1200,-192)\) | \(+\) | 163,815 | 6,421 | 0 |
| \((1200,-192)\) | \(-\) | 163,724 | 6,512 | 0 |
| Total | | 568,614 | 112,330 | 0 |

Every coefficient on either integer quadrant is consequently nonnegative. Outside both quadrants \(s=a+2b\le1199+2\cdot599=2397\). For \(4\le s\le2397\), translating 1,554 of the 4,788 signed rows suffices. All rows have nonnegative coefficients in the binomial basis about 1,647 and strictly positive constants.

For \(s\ge2398\) we need one strictly positive term. On the first quadrant the horizontal Newton coefficients of vertical order zero are positive at orders 90 through 92 for plus and 91 through 92 for minus. Use \(a=91\) for both signs at odd \(s\), and \(a=90,92\) respectively at even \(s\). For minus we require \(p>90\). Since \(p,s\) have the same parity, \(a\le p\), so \(j=(s+a)/2\le m\) and \(b=(s-a)/2\ge600\). The indicated horizontal coefficient contributes positively. Plus at \(p=q\) gives \(E_{90}>0\). Both signs at \(p>q\) give \(E_{90}>|E_p|\). This proves persistence and Theorem 4.

## 10. Shortest chains for every 217-arm pool

Number the leaves 0 through 216 around a directed rim. Allow both center arcs at each leaf. A pool \(S\) is a subset of the 46,655 non-rim arcs between distinct leaves. States are inclusion-minimal strongly connected spanning subgraphs. Each move deletes at most two arcs and may add arcs simultaneously. Start with the rim and the two center arcs at leaf \(b\). End at the bidirectional star.

**Theorem 5.** For all \(2^{46{,}655}\) pools and all starting leaves the shortest length is 109. With \(C=216!/2^{108}\), the number of shortest chains is
\[
 N_b(S)=3C+\sum_{(u,v)\in S} w\big((u-b)\bmod217,(v-b)\bmod217\big).
\]
Here \(w(u,v)\) counts shortest chains that use the indicated optional arc when the start is zero.

The 217 original rim arcs must all be deleted. This takes at least 109 steps, and the empty pool already gives \(3C\) chains of that length [4]. At most 218 deletions are available. Any optional arc used must disappear before the end. Two distinct optional arcs, or two separate intervals of use of the same arc, would require at least two extra deletions. Thus the chains partition into those using none and those using a unique arc for one interval. Minimality depends only on the arcs present, so each latter class is identical to the class in the corresponding singleton pool. Rotating both endpoints gives the formula.

\newpage

### Weights, timing profiles and reproduction

We use the timing formulas inherited from [1] at the new arm count. The five cases in `TIMING217.md` specify the contributions for introduction and removal steps \(1\le i<j\le109\). For instance only \((1,2)\) contributes to the arc \((0,2)\), giving
\[
 w(0,2)=\frac{2\cdot214!}{2^{108}}=\frac{C}{\binom{216}{2}}=\frac{C}{23{,}220}.
\]
There are \(\binom{109}2=5{,}886\) bins per profile. Equal profiles share storage. The counts in the last two columns include every labelled arc.

| Family | Arcs | Profiles | Positive bins | Zero bins |
|:--|--:|--:|--:|--:|
| Start-incident | 430 | 215 | 23,328 | 2,507,652 |
| Forward | 23,005 | 214 | 135,384,425 | 23,005 |
| Interior backward | 22,791 | 213 | 131,686,398 | 2,461,428 |
| One boundary contact | 428 | 214 | 874,404 | 1,644,804 |
| Both contacts | 1 | 1 | 108 | 5,778 |
| Total | 46,655 | 857 | 267,968,663 | 6,642,667 |

The compressed table represents 5,044,302 integers. Rotation tests cover 10,124,135 start-arc pairs. Direct formula expansion and separate profile decoding agree in byte count and SHA-256 over 274,611,330 labelled rows plus one header. The logical stream contains 104,577,074,399 bytes. All 25 part hashes agree. Each of the first 24 parts covers nine tails and the last covers only tail 216. The largest part has 4,407,689,065 bytes. Both computations use bounded buffers without saving expanded parts.

### Verification scope

Run `python -B -X utf8 verify141.py` in a clean extraction for the full calculation. Quick mode checks the parity witnesses and omits the full rank and stream runs. The evidence audit checks stored reports and receipts. The second degree-eight calculation shares the three regional tables with the main census and uses a different coefficient construction and tail test. These are author-side checks. External verification remains open.

### References

1. Okino, K. (2026). Generative Structural Theory v2.140 — Counting Shortest Restarts of Optimal Coverage Lotteries, 260 Minimizing Allocations per Stable Block, Widening Gaps, Sharp Bounds at Every Degree, and Shortest-Chain Counts for Every 215-Arm Pool. Zenodo. DOI 10.5281/zenodo.24975418

2. Okino, K. (2026). Generative Structural Theory v2.139 — Counting Shortest Restarts of Optimal Coverage Lotteries, a Sharp Factor of 64 Every 33 Tickets, Ten Patterns of Spare Use, and Shortest-Chain Counts for Every 213-Arm Pool. Zenodo. DOI 10.5281/zenodo.24975370

3. Okino, K. (2026). Generative Structural Theory v2.138 — Shortest Restarts of Optimal Coverage Lotteries with One Additional Spare, Exact Distance Profiles, and Shortest-Chain Counts for Every 211-Arm Pool. Zenodo. DOI 10.5281/zenodo.24975330

4. Okino, K. (2026). Generative Structural Theory v2.37 — Counting Shortest Chains on Odd Unit-Arm Stars, with Exact Weights for Seven and Nine Arms. Zenodo. DOI 10.5281/zenodo.24575476

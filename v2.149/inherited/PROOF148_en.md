# Generative Structural Theory v2.148

## Two Order Reversals Without Integer Ties, a Prime-Power Test for Adjacent Coefficients, and Shortest-Chain Counts for Every 231-Arm Pool

Koji Okino · SD Lab LLC  
ORCID 0009-0003-9273-9813 · December 11, 2026  
DOI 10.5281/zenodo.25003589 · Preprint · CC BY 4.0

### Abstract

Can two shortest restart counts agree at the first of their two crossings? At degree \(3n\), compare codes 10420 and 10120 at positions \(n+1\) and \(n-1\). For every integer \(n\ge2\) the counts differ at every admissible integer block. Thus for \(n\ge4\) both reversals take place between consecutive blocks. We prove a more general exclusion by bounding the greatest common divisor of two adjacent coefficients of a product of binomials. A prime power dividing both coefficients forces a degree inequality after reduction modulo the prime. For primes larger than the coefficient index the test is exact. We also establish \(K(98)=3{,}549\) and count shortest chains for every optional-arc pool on 231 arms.

## 1. Can the first crossing land on a block?

At degree 12 the difference of the normalized counts changes sign twice [1]. The changes occur between blocks 14 and 15 and between blocks 21 and 22.

| Block | \(A\) | \(B\) | \(B-A\) |
|--:|--:|--:|--:|
| 14 | 2,164,420,177,920 | 2,169,823,615,960 | +5,403,438,040 |
| 15 | 6,303,500,915,712 | 6,288,422,260,120 | −15,078,655,592 |
| 21 | 889,679,056,166,208 | 889,560,454,126,960 | −118,602,039,248 |
| 22 | 1,716,043,154,504,448 | 1,719,515,730,403,240 | +3,472,575,898,792 |

The earlier real-root argument gives two crossings in every degree \(3n\) from 12 onward. It locates the last crossing strictly between integers. For the first crossing it leaves open the possibility of an exact tie when \(n\ge16\).

We settle this by studying a rational number formed from adjacent coefficients. Equality of the counts would force its reduced numerator to divide a polynomial of degree five. A divisibility argument makes the numerator too large. This also applies to positions and degrees away from the original sequence.

\newpage

## 2. The comparison and the results

In an optimal coverage lottery a ticket specifies an order of four price families. A move adds or removes one ticket while preserving optimality at each size. The polynomial catalogue [4] counts shortest signed sequences to the empty allocation, normalized by the smallest positive count at the starting size. We use its region below the first-boundary cap.

Take integers \(x=n+1\ge3,\ y\ge1,\ j=x+y\), and an integer block \(m>j\). For \(H_*=(1+L)(1+3L+2P)\) put
\[
\begin{aligned}
 A&=Q_{10420}(x;m)=[P^xL^y]H_*^{m+1},\\
 B&=Q_{10120}(x-2;m)=[P^{x-2}L^{y+2}](1+L)(1+2P)H_*^m.
\end{aligned}
\]
Write \(D=B-A\). A tie means \(D=0\) at an admissible integer m.

**Theorem 1 (an explicit region without ties).** We have \(D\ne0\) whenever
\[
 \boxed{\quad n\ge2,\qquad 2y\ge3n,\qquad n+1+y<m\le43n/10.\quad}
\]
For \(n\ge21\) we prove a stronger bound on every integer relation between two adjacent coefficients in this region.

**Theorem 2 (the complete critical sequence).** Set \(y=2n-1\), so \(j=3n\). For all \(n\ge2\) and all integers \(m>3n\), \(A\ne B\). For \(n\ge4\) the signs of D form three nonempty consecutive runs
\[
 \boxed{+\quad\longrightarrow\quad-\quad\longrightarrow\quad+.}
\]
Each transition occurs across two consecutive integers. At \(n=2,3\) the only transition is from negative to positive.

Theorem 1 is independent of the earlier root localization. Theorem 2 uses that localization [1]. Section 8 also treats every fixed integer \(c\) along \(j=3x-c\), with an unspecified onset depending on c.

\newpage

## 3. A prime-power obstruction

Let \(a,b,r,s\) be positive integers. Define
\[
 F(z)=(1+rz)^a(1+sz)^b=\sum_i C_i z^i,\qquad
 g_y=\gcd(C_{y-1},C_y),\quad 2\le y\le a+b.
\]
For a prime p, reduce r and s modulo p. Drop any zero residue and add the exponents of coincident residues. Write \(e_u\) for the resulting exponent at each distinct nonzero residue u. For \(Q=p^h,\ h\ge1\), put
\[
 d_p(Q)=\sum_{u\ne0}(e_u\bmod Q)
\]
using least nonnegative residues.

**Theorem 3.** If \(Q\mid g_y\) then \(d_p(Q)\le y-2\). For primes \(p>y\),
\[
 p\mid g_y\quad\Longleftrightarrow\quad d_p(p)\le y-2.
\]

**Proof.** Truncate \(F\) just before degree y, writing \(T=\sum_{i<y} C_i z^i\). Set \(W=(1+rz)(1+sz)\), \(V=ar+bs+rs(a+b)z\). Since \(WF'=VF\), only two terms can survive in
\[
 WT'-VT=-yC_y z^{y-1}-rs(a+b-y+1)C_{y-1}z^y.
\]
If \(Q\mid g_y\), every coefficient on the right is divisible by Q. In the integer formal power series ring both W and F are units. Hence
\[
 (T/F)'=(WT'-VT)/(WF)\in Q\,\mathbb Z[[z]].
\]
Write \(T/F=\sum_i t_i z^i\). Then \(p^h\mid i t_i\) for each \(i>0\). If \(Q\nmid i\), this forces \(p\mid t_i\). Thus after reduction modulo p the quotient has only powers of \(z^Q\).

To finish, we must transfer this restriction on a series to the degrees of polynomial factors. The argument also covers the cases when the two factors merge or one disappears.

\newpage

### From the series to a polynomial divisor

Use bars for reduction modulo p. The reduced series \(\overline T/\overline F\) is a rational function of \(z^Q\). Indeed, multiplying it by \(\overline F^Q\), a polynomial in \(z^Q\) by Frobenius, gives the polynomial \(\overline T\,\overline F^{Q-1}\) supported on multiples of Q. Dividing back proves the assertion.

Every nonzero rational function of \(z^Q\) over \(\mathbb F_p\) is a Qth power there, since each scalar is fixed by the Qth power map. Consequently every zero and pole has multiplicity divisible by Q. At each root of \(1+uz\) the orders of \(\overline T\) and \(\overline F\) are congruent modulo Q. The distinct linear factors are coprime, so
\[
 \prod_{u\ne0}(1+uz)^{e_u\bmod Q}\ \mid\ \overline T .
\]
The constant term of \(\overline T\) is one. Its term of degree \(y-1\) vanishes, so \(d_p(Q)\le\deg\overline T\le y-2\).

Conversely, for \(p>y\) split each exponent into a multiple of p and its residue. Frobenius gives \(\overline F=R(z)S(z^p)\) with \(\deg R=d_p(p)\) and \(S(0)=1\). If \(\deg R\le y-2\), the coefficients at \(y-1,y\) both vanish modulo p. This proves Theorem 3. \(\square\)

### Reading the test at the exceptional primes

For \(r=1,s=3\), the degrees in the obstruction are

| Prime | Reduced factors | \(d_p(Q)\) |
|:--|:--|:--|
| 2 | \((1+z)^{a+b}\) | \((a+b)\bmod Q\) |
| 3 | \((1+z)^a\) | \(a\bmod Q\) |
| \(p\ge5\) | \((1+z)^a(1+3z)^b\) | \((a\bmod Q)+(b\bmod Q)\) |

### A limit of the converse

For \(F=(1+z)^{25}(1+3z)^{25}\) and \(y=5\) one gets
\[
 C_4=3{,}572{,}300,\qquad C_5=64{,}368{,}720,\qquad g_5=20.
\]
Here \(d_5(25)=0\), yet \(25\nmid20\). The necessary test for powers cannot in general be reversed, even when the power exceeds y.

\newpage

## 4. The common divisor in the lottery comparison

From now on write
\[
 a=m+1,\quad b=m-n,\quad N=a+b,\quad
 C_i=[z^i](1+z)^a(1+3z)^b,\quad L_b=\operatorname{lcm}(1,\ldots,b).
\]
Throughout Theorem 1 we have \(2\le y\le b-2,\ b<a<2b,\ N<3b\).

**Lemma 1.** In this region \(g_y\mid12L_b\).

**Proof.** At a prime \(p\ge5\), the two residues 1 and 3 are distinct and nonzero. If \(p^h>b\), the second exponent contributes b to \(d_p(p^h)\), already too large. At 3 the second factor disappears, so a power dividing \(g_y\) is at most a. At 2 the factors merge, so such a power is at most N. The largest 3-power at most a is at most three times the largest one at most b. The corresponding multiplier at 2 is at most four, since \(N<3b\). Multiplying gives the assertion. \(\square\)

### What equality would require

For clarity, define \(A_i=a+3b-4i\). The differential equation gives
\[
 (i+1)C_{i+1}=A_i C_i+3(N-i+1)C_{i-1}.
\]
Extracting P in Section 2, or using [3, Section 3], gives
\[
 D=\frac{2^{x-2}\binom{m+1}{x-2}}{(m+1)x(x-1)}\,S,
\]
\[
\begin{aligned}
 S={}&x(x-1)[(m+1)C_{y+2}+3(m+x-1)C_{y+1}+9(x-2)C_y]\\
 &-4(m+1)(m+3-x)(m+2-x)C_y .
\end{aligned}
\]
In the extraction for B, the two choices from \(1+2P\) leave an extra factor \(1+3L\) or \((1+3L)^2\), respectively. Pascal's identity combines their constant terms. These identities apply for all admissible integer blocks.

\newpage

## 5. Bounding the reduced numerator

Use the recurrence twice. With
\[
 K=x(x-1)[(m+1)A_{y+1}+3(y+2)(m+x-1)]
\]
we obtain
\[
 (y+1)(y+2)S=G C_y+J C_{y-1},\qquad J=3K(N-y+1),
\]
where
\[
\begin{aligned}
 G={}&KA_y+x(x-1)[3(m+1)(y+1)(N-y)+9(x-2)(y+1)(y+2)]\\
 &-4(y+1)(y+2)(m+1)(m+3-x)(m+2-x).
\end{aligned}
\]
Since \(A_{y+1}=4(m-j)+x>0\), both K and J are positive. In our region
\[
 x(x-1)\le3n^2/2,\quad m+1<5n,\quad A_{y+1}<9n,\quad
 y+2<4n,\quad m+x-1<6n .
\]
Thus \(K<176n^4\). From \(N-y+1=2m-n-y+2\le6.1n+2\) we obtain \(3(N-y+1)<22n\), whence \(0<J<4096n^5\).

For any relation \(u C_y+v C_{y-1}=0\) with nonzero integer v, coprimality after division by \(g_y\) forces \(C_y/g_y\mid v\). We will show that
\[
 \boxed{\qquad C_y/g_y>4096n^5\qquad(n\ge21).\qquad}
\]
This excludes the relation \((u,v)=(G,J)\).

Set \(k=\lceil n/2\rceil\). Retaining just the term of index n from \((1+3z)^b\) gives
\[
 C_y\ge3^n\binom bn\binom{b+n+1}{y-n}
 \ge V_n(b):=3^n\binom bn\binom{b+n}k .
\]
Indeed \(k\le y-n\) and \((b+n)-(y-n)\ge2n+2\). Symmetry and unimodality give the second bound. By Lemma 1 it suffices to prove \(V_n(b)>12\cdot4096 n^5 L_b\).

\newpage

## 6. An exponential estimate for all \(n\ge720\)

First \(L_b\le4^b\). For \(b=2d\) or \(2d+1\) the quotient \(L_b/L_{\lceil b/2\rceil}\) divides \(\binom bd\). Indeed each new prime power in the upper half contributes a single factor p, visible in the factorial valuation at that power. The central binomial is at most \(4^d\) in both cases, by the binomial sum and the two equal maxima for odd b. Induction from \(L_1=1\) proves the claim.

For fixed n and \(n+k+2\le b\le B_0=\lfloor33n/10\rfloor\),
\[
 \frac{V_n(b+1)}{V_n(b)}
 =\frac{b+n+1}{b+n+1-k}\frac{b+1}{b+1-n}
 \le\frac54\cdot3<4 .
\]
Here \(5k\le b+n+1\) and \(2(b+1)\ge3n\). Thus \(V_n(b)/4^b\) is smallest at \(B_0\).

For \(M=B_0+n\) use a binomial distribution with success probability \(5/43\). A mode is \(\lfloor(M+1)5/43\rfloor=\lfloor n/2\rfloor\), as follows by taking ratios of successive probabilities. The unweighted binomial coefficient at k is at least as large as at that index. For \(M=B_0\) and probability \(10/33\), a mode is n. Each modal probability is at least \(1/(M+1)\). This yields
\[
 \binom{B_0+n}k\ge
 \frac{(43/38)^{B_0+n}(38/5)^{\lfloor n/2\rfloor}}{B_0+n+1},
 \qquad
 \binom{B_0}n\ge
 \frac{(33/23)^{B_0}(23/10)^n}{B_0+1}.
\]
Consequently
\[
 \frac{V_n(B_0)}{4^{B_0}}>
 \frac{\Lambda^{n/10}}{120n^2},\qquad
 \Lambda=\frac{3^{10}\cdot43^{43}\cdot33^{33}}{4^{33}\cdot5^5\cdot38^{38}\cdot10^{10}\cdot23^{23}}.
\]
Indeed the two lengths fall short of \(43n/10,33n/10\) by less than one. Their correction factors are at least \(38/43,23/33\), whose product exceeds \(1/2\); also \(4^{-B_0}\ge4^{-33n/10}\). The remaining floor requires a separate loss. Put \(\varepsilon=n/2-\lfloor n/2\rfloor\in\{0,1/2\}\). Then
\[
 (38/5)^{\lfloor n/2\rfloor}
 =(38/5)^{n/2}(5/38)^\varepsilon
 >\tfrac13(38/5)^{n/2},
\]
since \(5/38>1/9\). The two denominators have product below \(20n^2\): for \(n\ge720\), their product divided by \(n^2\) is at most \((43/10+1/720)(33/10+1/720)<20\). Combining these bounds gives the factor \(120=2\cdot3\cdot20\).

Integer arithmetic gives \(\Lambda^3>16\) and \(2^{96}>2^{23}\cdot720^7\). Since \((721/720)^{105}<4\), the ratio \(2^{2n/15}/n^7\) increases from 720 onward. Finally \(120\cdot12\cdot4096<2^{23}\), proving the required strict inequality.

\newpage

## 7. Completing the finite ranges

### Reduced numerators for \(21\le n\le719\)

The following finite test uses integer operations only. For each n put \(k=\lceil n/2\rceil,\ b_0=n+k+2,\ b_1=\lfloor33n/10\rfloor\). Build \(L_b\) in order by taking the least common multiple of \(L_{b-1}\) and b. Start the row from \(V_n(b_0)\) and update by the ratio of Section 6, testing the exact division each time. Over all 464,345 pairs the smallest ratio
\[
 \frac{V_n(b)}{12\cdot4096 n^5 L_b}
\]
occurs at \((22,71)\) and equals
\[
 \frac{117699060128104808379}{70461371981127221248}>1 .
\]
The program `height148.py` saves every row minimum and checks the final value by direct binomial evaluation. The second traversal `audit148.py` fixes b, builds the least common multiple by prime powers and increases n. All 699 row minima and their first attaining indices agree.

### Direct comparisons for \(2\le n\le20\)

For each n take every b in the same range. For each b take every integer \(n+k\le y\le b-2\) and \(m=b+n\). This enumerates the entire remaining domain once. The catalogue evaluation uses
\[
 R_m(i,l)=2^i\binom mi\sum_{t=0}^l\binom mt\binom{m-i}{l-t}3^{l-t},
\]
with negative indices giving zero. The program `strip148.py` checks the exact value against Section 5 and the factorial recurrence in [1]. Of 4,222 differences, 2,042 are positive and 2,180 negative. The file `data/strip148.json` records every value.

This completes the proof of Theorem 1. The split at 21 is a sufficient bound for the stronger numerator estimate used here. We make no optimality claim for it or for the boundaries of the region. \(\square\)

\newpage

## 8. Consequences for the two reversals

### Proof of Theorem 2

When \(j=3n,\ x=n+1\), we have \(y=2n-1\) and \(2y\ge3n\) for \(n\ge2\). For \(n\ge16\), [1, Theorem 1] places the first real zero strictly between \(4n\) and \(43n/10\). Theorem 1 here rules out an integer zero throughout that interval. The last real zero lies strictly between consecutive integers by [1, Sections 6–7]. Those are the only two zeros on \(m\ge3n+1\).

For \(2\le n\le15\) the exact polynomial certificates of [1, Section 6] already isolate every zero in an open unit interval. The first two cases have a single upward crossing. In every other case the signs begin positive, turn negative and return to positive. This proves Theorem 2. \(\square\)

For \(n\ge4\) write \(m_-\) for the first negative block and \(m_+\) for the first subsequent positive one. We now have the strict classification
\[
 B<A\ \Longleftrightarrow\ m_-\le m<m_+,\qquad
 B>A\ \Longleftrightarrow\ m<m_-\ \text{or}\ m\ge m_+ .
\]
The second boundary is explicit from [1, Theorem 3],
\[
 m_+=\left\lceil n^2+\frac{3n}{4}-\frac{13}{16}
 +\frac{81}{32n}+\frac{2463}{256n^2}+\frac{128}{n^3}\right\rceil .
\]
For \(n\ge16\) one can find the first boundary by binary search from \(4n\) to \(\lceil43n/10\rceil\). The upper endpoint lies in the negative region of [1, Section 4]. Neither endpoint nor any intervening sample can be a tie.

### Other fixed critical positions

Fix any integer c and let \(j=3x-c\). Then \(y=2n+2-c\), so \(2y\ge3n\) eventually. By [3, Section 4], the only possible integer ties for large x are near the first transition or the large-block endpoint. The next page separates those two cases.

\newpage

## 9. Every fixed c eventually has no ties

**Corollary.** For each fixed integer c and all sufficiently large x, the comparison with \(j=3x-c\) has no integer tie at any \(m>j\). The number of strict transitions is one for \(c\le2\) and two for \(c\ge3\).

**Proof.** Use the interpolating functions of [3, Section 4] in \(\rho=j/m\), which match the normalized integer samples. They converge with one derivative to a function with simple zeros only at \(0\) and \(1/\kappa\) on the closed interval, where
\[
 48\kappa^3-72\kappa^2+11\kappa-6=0,\quad
 1.400087287<\kappa<1.400087288.
\]
Outside small neighborhoods of these two points the absolute value stays bounded away from zero. Since \(j/n\to3\) and \(3\kappa<4.3\), the interior neighborhood can be chosen so every integer sample in it satisfies \(m/n<4.3\) eventually. Theorem 1 excludes all those ties.

Near zero the derivative is strictly negative. For \(c\le2\) the value at zero is negative by [3], so no tie occurs there. For \(c\ge3\) use the actual polynomial ratio and its local convergence in [2, Lemma 1]. Its only zero in this region is \(Q_c(j)+o(1)\) in the m coordinate. The rational quadratic \(Q_c\) has a fixed denominator for fixed c and never takes integral values on the sequence [2]. Its distance to the integers has a positive lower bound. Hence the last zero avoids integers eventually. The reversal counts follow from [3]. \(\square\)

### Additional arithmetic checks

For \(1\le a,b\le40,\ 2\le y\le a+b\), `gcd148.py` tests primes through 97 and the five choices
\[
 (r,s)\in\{(1,3),(2,5),(3,6),(5,5),(4,9)\}.
\]
 Across 320,000 adjacent pairs it checks 7,966,133 prime-power implications and 5,270,080 equivalences for \(p>y\). The proof of Theorem 3 uses no sampling.

The two signs flanking all 531 earlier first transitions in `data/tail146.json` agree with the recurrence. In 519 cases both samples lie inside Theorem 1. The remaining cases impose no additional restriction on the theorem.

\newpage

## 10. Persistence of rank 98

For \(2m+1\) arms use the signed errors of [1]. Let K(r) be the least odd size from which the last r interior backward spans in reverse order strictly occupy the first r ranks by absolute error at every odd size.

**Theorem 4.** \(K(98)=3{,}549\), an increase of 36 from \(K(97)=3{,}513\).

Direct sums and binomial moments agree on 24,815 signed fractions at seven odd sizes from 3,543 to 3,555. At 3,547 arms span 3,446 ranks 99th and span 2 ranks 98th. At 3,549 arms span 3,448 ranks 98th and span 2 ranks 99th.

Using the numerators in `RANK98.md`, write \(s=d+3,\ p=2m-s,\ q=97,\ w=4m-s\). In this section subscripts refer to the rank calculation. With falling factorials, set
\[
 B_s=(s)_3\binom{2m}s,\quad E_p=\frac{U_s}{4mw^4}-\frac{N_s}{B_s},\quad
 L_p=(2m+p)^4(2m)_{p+3},\quad P_p=4mL_pE_p.
\]
After cancellation the 97 adjacent differences have numerator and denominator polynomials in \(m-1774\) with nonnegative coefficients and positive constants. Hence \(E_0>\cdots>E_{97}\) throughout \(m\ge1774\).

For the remaining comparisons, expand the following positive multiples of \(E_q\pm E_p\) in the binomial basis in m with s fixed.
\[
 (2m-s)_q[P_qw^4B_s\ \pm\ L_q(U_sB_s-4mw^4N_s)].
\]
For the coefficient of \(\binom mj\) set \(a=2j-s,\ b=s-j,\ \nu=206\). On the quadrants beginning at \((0,600)\) and \((1200,-206)\), use the positive scale
\[
 2^{2\nu}(b+\nu)!a!(j-1)_{\nu+3}/(2^a j!).
\]
The total degree bound \(3\nu+6=624\) gives 195,625 entries per triangular Newton table. In four tables, 653,328 entries are positive, 129,172 are zero and none is negative. Outside both quadrants \(s\le2397\). All 4,788 small sign rows pass, with 1,674 explicit translations.

For larger s choose horizontal orders for plus and minus of \((98,98)\) at even s and \((97,99)\) at odd s. Their coefficients at vertical order zero are positive. These choices ensure \(a\le p,\ b\ge600,\ j\le m\) in their required ranges. Plus at \(p=q\) gives \(E_q>0\). Both signs at \(p>q\) give \(E_q>|E_p|\). This proves persistence. The supplement derives the degree and coverage bounds.

\newpage

## 11. Shortest chains for every 231-arm pool

Number the leaves 0 through 230 around a directed rim, with both center arcs available at each leaf. A pool S is any subset of the 52,899 non-rim arcs between distinct leaves. A state is an inclusion-minimal strongly connected spanning subgraph. A move deletes at most two arcs and may add arcs simultaneously. Start with the rim and both center arcs at leaf b, and end at the bidirectional star.

**Theorem 5.** Every pool and every start have shortest length 116. With \(C=230!/2^{115}\), the shortest-chain count is
\[
 N_b(S)=3C+\sum_{(u,v)\in S}
 w((u-b)\bmod231,(v-b)\bmod231).
\]
Removing the 231 rim arcs requires at least 116 moves. The empty pool attains the bound with \(3C\) chains [5]. Among at most 232 deletions only one remains available for any optional arc. Such an arc must be removed by the end, so at most one optional use interval occurs. Minimality depends on the present arcs. The singleton contributions therefore add without overlap and rotate to any starting leaf as in [1].

Each of the 913 timing profiles has 6,670 pairs of steps \(1\le i<j\le116\). All 6,089,710 entries are checked against the five formulas in `TIMING231.md`. The singleton at \((0,2)\) contributes \(C/\binom{230}{2}=C/26{,}335\). The rotation audit covers 12,219,669 start-arc pairs.

| Family | Arcs | Profiles | Positive bins | Zero bins |
|:--|--:|--:|--:|--:|
| Start-incident | 458 | 229 | 26,450 | 3,028,410 |
| Forward | 26,106 | 228 | 174,100,914 | 26,106 |
| Interior backward | 25,878 | 227 | 169,630,290 | 2,975,970 |
| One boundary contact | 456 | 228 | 1,053,170 | 1,988,350 |
| Both contacts | 1 | 1 | 115 | 6,555 |
| Total | 52,899 | 913 | 344,810,939 | 8,025,391 |

The two streams agree on 352,836,330 data rows and 145,276,923,604 bytes including the header. Direct expansion and separate decoding give identical whole-stream and 26 part SHA-256 digests. Each part covers nine tail labels except the last, 225 through 230. Only the first part includes the header. Streaming avoids storing the expanded file.

\newpage

## 12. Scope and reproduction

The explicit region of Theorem 1 is for the stated two codes. The classification at degree 3n uses the earlier count and location of real zeros. The corollary treats c as fixed and gives no uniform onset. The prime-power implication applies to two binomial powers with arbitrary positive integer parameters.

### Reproduction

Run `python -B -X utf8 verify148.py --quick` on a fresh extraction. This checks the manifest, earlier sign certificates and finite prefix, prime-power examples, reduced numerators, small comparisons, rank boundary, weights, rotations, profiles and archived evidence. Omit `--quick` to regenerate the full rank tables and both streams.

The calculation limit is 27,500,000,000 bytes. The three large stages ran separately during generation. `CHECKS.txt` describes the staged arithmetic checks and final inventory. These are author-side checks. Independent verification remains open.

### References

1. Okino, K. (2026). Generative Structural Theory v2.147 — Exactly Two Order Reversals, Sharp Return Thresholds at 42, 8 and 5, and Shortest-Chain Counts for Every 229-Arm Pool. Zenodo. DOI 10.5281/zenodo.25003548

2. Okino, K. (2026). Generative Structural Theory v2.145 — Eventually Exact Quadratic Return Blocks, Sharp Periods of the Rounding Corrections, and Shortest-Chain Counts for Every 225-Arm Pool. Zenodo. DOI 10.5281/zenodo.25003449

3. Okino, K. (2026). Generative Structural Theory v2.144 — A Critical Position Boundary for Double Order Reversals, Quadratic Return Times, and Shortest-Chain Counts for Every 223-Arm Pool. Zenodo. DOI 10.5281/zenodo.25003361

4. Okino, K. (2026). Generative Structural Theory v2.141 — Counting Shortest Restarts of Optimal Coverage Lotteries, 18j+7 Polynomials at Every Degree j ≥ 2, Identification by Three Leading Coefficients, and Shortest-Chain Counts for Every 217-Arm Pool. Zenodo. DOI 10.5281/zenodo.24975451

5. Okino, K. (2026). Generative Structural Theory v2.37 — Counting Shortest Chains on Odd Unit-Arm Stars, with Exact Weights for Seven and Nine Arms. Zenodo. DOI 10.5281/zenodo.24575476

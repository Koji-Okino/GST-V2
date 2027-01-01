# Generative Structural Theory v2.147

## Exactly Two Order Reversals, Sharp Return Thresholds at 42, 8 and 5, and Shortest-Chain Counts for Every 229-Arm Pool

Koji Okino · SD Lab LLC  
ORCID 0009-0003-9273-9813 · December 11, 2026  
DOI 10.5281/zenodo.25003548 · Preprint · CC BY 4.0

### Abstract

When does a quadratic formula predict the final change of order of two shortest restart counts? We settle the open threshold in v2.146 on the critical sequence \(j=3n,\ x=n+1\). For every integer \(n\ge4\) the comparison has exactly two simple real zeros on \(m\ge j+1\). The quadratic ceiling and its first asymptotic correction both become exact at 42. The next two corrections reduce this sharp threshold to 8 and then 5. Allowing a free last coefficient gives an exact rounding rule from 4, with a complete interval of admissible coefficients. We prove an explicit enclosure of width \(120/n^5\) from 16 onward and strict decrease of a scaled residual from 4 onward. We also establish \(K(97)=3{,}513\) and count shortest chains for every optional-arc pool on 229 arms.

## 1. Two close calls

At \(n=41\) the quadratic gives 1710.9375. The first correction adds \(81/1312\), leaving the estimate just below 1711. The real return is above 1711. At \(n=45\) the real return stops just short of 2058. The intervals below use outward rounding of exact rational bounds.

| \(n\) | Real return | Quadratic ceiling | Actual block |
|--:|:--|--:|--:|
| 41 | \((1711.005529,1711.005530)\) | 1711 | 1712 |
| 42 | \((1794.753749,1794.753750)\) | 1795 | 1795 |
| 45 | \((2057.998927,2057.998928)\) | 2058 | 2058 |

The first and third rows constrain the same rounding rule from opposite sides. Sections 3–6 locate the two crossings using a recurrence of fixed order. Sections 7–8 turn the resulting bounds into exact integer statements. No unknown asymptotic onset enters the proof.

\newpage

## 2. Which two counts are compared?

In an optimal coverage lottery each ticket orders four price families. A move adds or removes one ticket while keeping the allocation optimal at its new size. Count the shortest signed order sequences to the empty allocation and divide by the minimum positive count at that starting size [1–4]. Below the first-boundary cap the catalogue gives polynomial counts indexed by degree, position and code. The common integer block is \(m>j\).

Let \(n\ge2\) be an integer. Set \(j=3n,\ x=n+1,\ y=2n-1\), so \(3x-j=3\). With \(H_*=(1+L)(1+3L+2P)\), compare
\[
\begin{aligned}
 A&=Q_{10420}(x;m)=[P^xL^y]H_*^{m+1},\\
 B&=Q_{10120}(x-2;m)=[P^{x-2}L^{y+2}](1+L)(1+2P)H_*^m.
\end{aligned}
\]
Write \(D=B-A\), continued polynomially in real m. An integer reversal is a sign change after zero samples are deleted. Write \(\mu=\mu_{3n}\) for the last real zero on \(m\ge j+1\) and \(k=m_+=\lfloor\mu\rfloor+1\) for the final return block.

**Theorem 1.** For every \(n\ge4\) there are exactly two simple real zeros on this domain. The integer signs run through positive, negative and positive, with no tie at the final crossing. For \(n=2,3\) there is only one zero, a negative-to-positive crossing. For \(n\ge16\) the first zero lies in \((4n,43n/10)\).

Define five successive approximations
\[
\begin{aligned}
 Q&=n^2+3n/4-13/16, & P_1&=Q+81/(32n),\\
 P_2&=P_1+2463/(256n^2), & P_3&=P_2+18291/(512n^3),\\
 P_4&=P_3+264447/(2048n^4). &&
\end{aligned}
\]
**Theorem 2.** For \(n\ge16\),
\[
 \boxed{P_4+440/n^5<\mu<P_4+560/n^5.}
\]
For \(n\ge4\), \(b_n=n^3(\mu-P_2)\) strictly decreases to \(18291/512\). The least integer thresholds from which the ceilings of \(Q,P_1,P_2,P_3,P_4\) always give k are respectively **42, 42, 8, 5, 5**.

\newpage

## 3. Eliminating all but two consecutive terms

Set \(U_{-1}=0\) and
\[
 U_l=l![L^l](1+L)^{m+1}(1+3L)^{m+1-x},\quad U_0=1.
\]
Logarithmic differentiation gives \(U_{l+1}=a_lU_l+b_l^*U_{l-1}\), where
\[
 a_l=4m+4-3x-4l,\qquad b_l^*=l(6m+9-3x-3l).
\]
In the proof below we abbreviate \(b_l^*\) by \(b(l)\). Throughout \(m\ge3n+1\) the coefficients \(a_l\) are positive and \(b(l)\ge0\) for \(0\le l\le y+1\). Thus every \(U_l\) used here is positive for \(l\ge0\).

Extracting P and applying Pascal's identity as in [3] gives
\[
 D=\frac{2^{x-2}\binom{m+1}{x-2}}{(m+1)x(x-1)(y+2)!}\,T,
\]
\[
\begin{aligned}
 T={}&x(x-1)\big[(m+1)U_{y+2}+3(y+2)(m+x-1)U_{y+1}\\
    &\hspace{30mm}+9(x-2)(y+1)(y+2)U_y\big]\\
    &-4(y+1)(y+2)(m+1)(m+3-x)(m+2-x)U_y.
\end{aligned}
\]
The prefactor is positive. Substituting the recurrence twice gives \(T=GU_y+HU_{y-1}\), with
\[
\begin{aligned}
 K&=x(x-1)[(m+1)a_{y+1}+3(y+2)(m+x-1)],\\
 G&=Ka_y+x(x-1)[(m+1)b(y+1)+9(x-2)(y+1)(y+2)]\\
  &\quad-4(y+1)(y+2)(m+1)(m+3-x)(m+2-x),\\
 H&=K b(y).
\end{aligned}
\]
Starting at \((G_0,H_0)=(G,H)\), set \(l=y-1-r\) and iterate
\[
 (G_{r+1},H_{r+1})=(a_lG_r+H_r,\ b(l)G_r).
\]
Then \(T=G_rU_{y-r}+H_rU_{y-r-1}\). Two coefficients of the same strict sign settle the sign of T. We need at most nine iterations for any \(n\ge16\).

\newpage

## 4. Signs on two intervals and at two points

Here and through Section 6 take \(u=n-16\ge0\). For an interval \([L_0,L_1]\), substitute \(m=(L_0+vL_1)/(1+v)\) with \(v\ge0\). More generally for \(m=M/d\) multiply \(G_r,H_r\) by \(d^{3+r},d^{4+r}\), respectively. Use \(d=1+v\) on intervals. For the point tests \(m=P_4+s/n^5\), take \(d=2048n^5\).

These scalings follow by replacing \(a_l,b(l)\) in the backward steps by \(d a_l,d^2b(l)\). For the initial pair use \(d^3G,d^4H\) by direct substitution. All are polynomials. The following table specifies the complete coefficient tests. Each pair of numbers in the last column counts nonzero monomials in the two polynomials. All have the indicated sign, including both constants.

| Region or point | \(r\) | Sign | \(G_r,H_r\) counts |
|:--|--:|:--|--:|
| \([3n+1,4n]\) | 8 | positive | 168, 195 |
| \([43n/10,Q-1]\) | 5 | negative | 132, 160 |
| \(P_4+440/n^5\) | 9 | negative | 79, 85 |
| \(P_4+560/n^5\) | 9 | positive | 79, 85 |

On the first two rows the degrees in v reach \(3+r,4+r\), with a nonzero coefficient at \(u^0\) in each highest v power. This includes the right endpoints by taking the limit after division by the scaling power. The point polynomials have degrees 78 and 84 in u.

### How the finite identities can be checked

The sparse tables in `data/first147.json` and `data/proof147.json` list every nonzero coefficient by its two exponents. For example, at a point test put
\[
 M=dQ+5184n^4+19704n^3+73164n^2+264447n+2048s.
\]
Expand in \(u\) after the nine backward steps. This yields the last two rows with integer coefficients. The certificate for \(3n+1\) is also tabulated separately. Section 9 describes an additional check using the recurrence in the forward direction.

\newpage

## 5. The first crossing is unique

Let \(r_l=U_l/U_{l-1}\) for \(l\ge1\), and take primes with respect to m. Then
\[
 r_1=a_0,\qquad r_{l+1}=a_l+b(l)/r_l,\qquad
 r'_{l+1}=4+6l/r_l-b(l)r'_l/r_l^2.
\]
For \(m\ge4n,\ 1\le l\le y\), we have \(r_l\ge a_{l-1}\ge5n\),
\(0<r'_l\le32/5\) and \(r'_l/r_l\le4/a_{l-1}\).
Indeed the base case is immediate. For the next step the derivative is at least
\[
 4-\frac{l(6x+12l-12)}{a_{l-1}r_l}\ \ge\ 4-60/25>0.
\]
The upper bound follows by dropping the subtracted term. For the logarithmic bound use \(6l/b(l)\le4/a_l\) and \(r'_l>0\) in the derivative of \(a_l+b(l)/r_l\).

On \(4\le t=m/n\le4.3\), tighter bounds give \(r'_y>3\). Here are the exact interval instructions. Divide each of \([4,4.3]\) and \([0,1/16]\) into four equal closed pieces, with \(h=1/n\) in the second interval. Start at \(l=y-8\) with \(r_l/n\in[5,26]\) and \(r'_l\in[0,32/5]\). To justify 26, use \(l-1=2n-10\) at this step. Then
\[
 a_{l-1}=4m-11n+41,\qquad b(l-1)=(2n-10)(6m-9n+36)\le12nm.
\]
Since \(r_{l-1}\ge5n\), the recurrence gives
\[
 \frac{r_l}{n}\le 4t-11+41h+\frac{12t}{5}
 \le \frac{32}{5}\cdot\frac{43}{10}-11+\frac{41}{16}
 =\frac{7633}{400}<26.
\]

For \(i=8,\ldots,1\) use \(l=y-i\). By endpoint arithmetic enclose
\[
 l/n=2-(1+i)h\in[e,f],\quad a_l/n=4t-11+(5+4i)h\in[a,b],
\]
\[
 b(l)/n^2=(l/n)[6t-9+(9+3i)h]\in[c,d].
\]
With current intervals \([p,q]\), \([r,s]\), replace them simultaneously by
\[
 [a+c/q,b+d/p],\quad
 [\max(0,4+6e/q-ds/p^2),\min(32/5,4+6f/p-cr/q^2)].
\]
The least final lower bound, rounded down to four decimals, is 3.0358.

At any zero, \(G=-H/r_y<0\). The derivative of \(T/U_y\) there equals
\((G'H-H'G-G^2r'_y)/H\). On this strip the polynomial
\((1+v)^6(G'H-H'G-3G^2)\) under Section 4's substitution has all 77 coefficients negative (degrees 10 and 6). Every zero crosses downwards. The endpoint signs therefore force exactly one simple zero.

\newpage

## 6. A strictly increasing comparison at the return

For \(m\ge Q-1\) we have \(m\ge n^2\). Put
\[
 A_0=a_{y-1},\quad B_0=a_{y-2},\quad W=A_0 B_0+b(y-1).
\]
Section 5 and the recurrence give
\[
 A_0\le r_y\le W/B_0,\qquad 0<r'_y\le4+6(y-1)/B_0.
\]
Both H and its derivative are positive. Differentiating \(T/U_y=G+H/r_y\) and using these bounds yields
\[
 (T/U_y)'\ge G'+\frac{H'B_0}{W}
       -\frac{H[4+6(y-1)/B_0]}{A_0^2}.
\]
Multiply the right side by \(WA_0^2B_0>0\). The result is
\[
 Z=G'WA_0^2B_0+H'A_0^2B_0^2-H[4B_0+6(y-1)]W.
\]
Substitute \(n=16+u,\ m=Q-1+v\). Direct multiplication gives degrees 15 and 7, with 72 nonzero coefficients, all positive including the constant. Thus \(T/U_y\) increases strictly. Section 4 now proves the enclosure in Theorem 2 and uniqueness and simplicity of the last zero. The two strips and the three intervening sign regions cover the entire domain.

### Small values and the integer signs

For \(2\le n\le15\) expand T at \(m=3n+1+z\) by Section 3. Ignoring zero coefficients, its signs have one variation at 2 and 3 and two at 4 through 15. The table lists the right endpoints of open unit intervals with opposite nonzero endpoint signs. Descartes' rule exhausts the roots with multiplicities. The constant terms are nonzero.

| \(n\) | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|:--|--:|--:|--:|--:|--:|--:|--:|
| First downward | -- | -- | 15 | 20 | 25 | 30 | 34 |
| Final upward | 10 | 15 | 22 | 30 | 41 | 55 | 70 |
| \(n\) | 9 | 10 | 11 | 12 | 13 | 14 | 15 |
| First downward | 38 | 43 | 47 | 51 | 55 | 60 | 64 |
| Final upward | 88 | 108 | 129 | 153 | 179 | 206 | 236 |

For \(n\ge16\), the negative interval in Section 4 contains an integer. The final root avoids integers by Section 7. A possible integer tie at the first zero leaves both reversals intact under the deletion convention. This completes Theorem 1.

\newpage

## 7. Strict decrease and the last failures

Put \(a=18291/512,\ c=264447/2048\). For \(n\ge16\) the real enclosure gives
\[
 a+c/n+440/n^2<b_n<a+c/n+560/n^2.
\]
The lower endpoint for n exceeds the upper one for \(n+1\). Multiplying the difference by \(n^2(n+1)^2\) gives
\[
 (c-120)n^2+(c+880)n+440>0.
\]
For \(4\le n\le16\), forty rational bisections in each final unit interval give disjoint, strictly descending intervals for \(b_n\). The floors of these thirteen values, in order, are
\[
 105,\ 95,\ 79,\ 69,\ 62,\ 58,\ 55,\ 52,\ 50,\ 49,\ 47,\ 46,\ 45.
\]
Thus the limit is a strict lower bound and the maximum occurs at 4. In particular the sharp integer constants in \(L<b_n<U\) are \(L=35,\ U=106\).

### Why checking through 45 suffices

For \(n\bmod4=0,1,2,3\), the distances from Q to the next larger integer are respectively \(13,1,5,9\) divided by 16. At 45 the positive sum
\[
 \frac{81}{32n}+\frac{2463}{256n^2}+
 \frac{18291}{512n^3}+\frac{264447}{2048n^4}+\frac{560}{n^5}
\]
is strictly below \(1/16\) and it decreases thereafter. All five ceilings therefore equal k from 45 onward. At 16 through 45 the two strict real bounds lie inside the same open unit interval at each n. For smaller n use Section 6. This also excludes all final integer ties.

| Approximation | All failures for \(n\ge4\) | Sharp onset |
|:--|:--|--:|
| \(Q\) | 4, 5, 6, 7, 9, 10, 13, 17, 21, 25, 29, 33, 37, 41 | 42 |
| \(P_1\) | 4, 5, 7, 10, 41 | 42 |
| \(P_2\) | 4, 5, 7 | 8 |
| \(P_3\) | 4 | 5 |
| \(P_4\) | 4 | 5 |

This proves Theorem 2. The first correction reduces the number of errors while leaving the last failure in place.

\newpage

## 8. Optimizing an integer prediction

Suppose we keep all earlier terms fixed and choose the last coefficient to predict the integer return. Set \(P_0=Q\). For each \(i=1,2,3\), consider a single real constant z for all n in
\[
 k=\left\lceil P_{i-1}+z/n^i\right\rceil.
\]
**Theorem 3.** The earliest possible starts and the complete coefficient intervals at those starts are as follows. The final columns identify the binding values of n.

| \(i\) | Start | Admissible \(z\) | Left witness | Right witness |
|--:|--:|:--|--:|--:|
| 1 | 11 | \((41/16,45/16]\) | 41 | 45 |
| 2 | 6 | \((315/32,405/32]\) | 7 | 45 |
| 3 | 4 | \((6465/64,17235/128]\) | 4 | 6 |

**Proof.** For a fixed n the necessary and sufficient constraint is
\[
 n^i(k-1-P_{i-1})<z\le n^i(k-P_{i-1}).
\]
Intersect the intervals from each stated start through 45 using the exact k values of Sections 6–7. The largest left endpoints and smallest right endpoints are attained at the witnesses shown. For \(n\ge45\) each left endpoint is negative. Each right endpoint is at least
\[
 n^i[1/16-(P_{i-1}-Q)].
\]
Both factors are positive and nondecreasing there. Equality holds at 45 because its residue is 1. Hence no later constraint shrinks these intersections.

At 10 the first rule requires \(z>25/8\), contradicting the upper bound at 45. At 5 the second requires \(z>445/32\), again too large. At 3 the final upward crossing requires \(z\le18315/256\) in the third rule, below the lower bound at 4. This proves sharpness, even allowing the one-crossing prefix. \(\square\)

In particular, every integer \(n\ge4\) satisfies
\[
 \boxed{k=\left\lceil n^2+\frac{3n}{4}-\frac{13}{16}
       +\frac{81}{32n}+\frac{2463}{256n^2}+\frac{128}{n^3}\right\rceil.}
\]
The coefficient 128 is convenient for rounding. The true asymptotic coefficient at this order is \(18291/512\). Choosing 128 sacrifices real precision to cover the case \(n=4\).

\newpage

## 9. Reproducing the certificates

The proof separates constant-size polynomial identities, a finite prefix and a larger regression sample. All sign decisions use integers or rational numbers.

### Polynomial and interval checks

`proof147.py` and `first147.py` perform sparse arithmetic and store the full tables, including the 16 derivative boxes. The lower endpoints for \(r'_y\), multiplied by 10,000 and rounded down, are shown by increasing t row and increasing h column.

| Row | 1 | 2 | 3 | 4 |
|--:|--:|--:|--:|--:|
| 1 | 30358 | 31456 | 32335 | 33049 |
| 2 | 31398 | 32314 | 33053 | 33661 |
| 3 | 32270 | 33041 | 33668 | 34191 |
| 4 | 33011 | 33662 | 34199 | 34653 |

`grid147.py` starts the forward recurrence from the two unit vectors at the cutoff. The two final T values recover the backward coefficients. For derivatives it uses the four-point centered difference at offsets \(-2,-1,1,2\), with weights \((1,-8,8,-1)/12\), exact for cubics. It checks 800 values of Z, 600 single-variable values and 2,080 interval-polynomial values. These 3,480 agreements supplement the explicit coefficient expansions.

### Root and catalogue checks

`finite147.py` retains all 14 small-degree coefficient lists, the 44 final intervals and bisections from 2 through 45, and the binding rounding constraints. `cross147.py` compares the reduced recurrence with the original catalogue convolution of [1],
\[
 R_m(a,b)=2^a\binom ma\sum_{l=0}^b\binom ml\binom{m-a}{b-l}3^{b-l}.
\]
The sample includes every n from 2 through 516 and also 1000, 1024 and 2000. The two evaluators check the signs at \(k-1,k\) and, from 16 onward, both rational enclosure endpoints. All 2,044 paired signs agree. The 511 overlapping final blocks match the previous archive. The remaining 20 previous examples have other values of the critical parameter and are outside the present theorem.

Both evaluators share the problem definitions. All calculations are author-side checks. External independent verification remains open.

\newpage

## 10. Persistence of rank 97

For \(2m+1\) arms use the signed errors of [1]. Let K(r) be the least odd size from which the last r interior backward spans in reverse order strictly occupy the first r ranks by absolute error at every odd size.

**Theorem 4.** \(K(97)=3{,}513\), an increase of 36 from \(K(96)=3{,}477\).

Direct sums and binomial moments agree on 24,563 signed fractions at seven odd sizes from 3,507 to 3,519. At 3,511 arms span 3,411 ranks 98th and span 2 ranks 97th. At 3,513 arms span 3,413 ranks 97th and span 2 ranks 98th.

Using the numerators in `RANK97.md`, write \(s=d+3,\ p=2m-s,\ q=96,\ w=4m-s\). In this section subscripts refer to the rank calculation. With falling factorials, set
\[
 B_s=(s)_3\binom{2m}s,\quad E_p=\frac{U_s}{4mw^4}-\frac{N_s}{B_s},\quad
 L_p=(2m+p)^4(2m)_{p+3},\quad P_p=4mL_pE_p.
\]
After cancellation the 96 adjacent differences have numerator and denominator polynomials in \(m-1756\) with nonnegative coefficients and positive constants. Hence \(E_0>\cdots>E_{96}\) throughout \(m\ge1756\).

For the remaining comparisons, expand the following positive multiples of \(E_q\pm E_p\) in the binomial basis in m with s fixed.
\[
 (2m-s)_q[P_qw^4B_s\ \pm\ L_q(U_sB_s-4mw^4N_s)].
\]
For the coefficient of \(\binom mj\) set \(a=2j-s,\ b=s-j,\ \nu=204\). On the quadrants beginning at \((0,600)\) and \((1200,-204)\), use the positive scale
\[
 2^{2\nu}(b+\nu)!a!(j-1)_{\nu+3}/(2^a j!).
\]
The total degree bound \(3\nu+6=618\) gives 191,890 entries per triangular Newton table. In four tables, 640,866 entries are positive, 126,694 are zero and none is negative. Outside both quadrants \(s\le2397\). All 4,788 small sign rows pass, with 1,657 explicit translations.

For larger s choose horizontal orders for plus and minus of \((96,98)\) at even s and \((97,97)\) at odd s. Their coefficients at vertical order zero are positive. These choices ensure \(a\le p,\ b\ge600,\ j\le m\) in their required ranges. Plus at \(p=q\) gives \(E_q>0\). Both signs at \(p>q\) give \(E_q>|E_p|\). This proves persistence. The supplement derives the degree and coverage bounds.

\newpage

## 11. Shortest chains for every 229-arm pool

Number the leaves 0 through 228 around a directed rim, with both center arcs available at each leaf. A pool S is any subset of the 51,983 non-rim arcs between distinct leaves. A state is an inclusion-minimal strongly connected spanning subgraph. A move deletes at most two arcs and may add arcs simultaneously. Start with the rim and both center arcs at leaf b, and end at the bidirectional star.

**Theorem 5.** Every pool and every start have shortest length 115. With \(C=228!/2^{114}\), the shortest-chain count is
\[
 N_b(S)=3C+\sum_{(u,v)\in S}
 w((u-b)\bmod229,(v-b)\bmod229).
\]
Removing the 229 rim arcs requires at least 115 moves. The empty pool attains the bound with \(3C\) chains [5]. Among at most 230 deletions only one remains available for any optional arc. Such an arc must be removed by the end, so at most one optional use interval occurs. Minimality depends on the present arcs. The singleton contributions therefore add without overlap and rotate to any starting leaf as in [1].

Each of the 905 timing profiles has 6,555 pairs of steps \(1\le i<j\le115\). All 5,932,275 entries are checked against the five formulas in `TIMING229.md`. The singleton at \((0,2)\) contributes \(C/\binom{228}{2}=C/25{,}878\). The rotation audit covers 11,904,107 start-arc pairs.

| Family | Arcs | Profiles | Positive bins | Zero bins |
|:--|--:|--:|--:|--:|
| Start-incident | 454 | 227 | 25,992 | 2,949,978 |
| Forward | 25,651 | 226 | 168,116,654 | 25,651 |
| Interior backward | 25,425 | 225 | 163,762,425 | 2,898,450 |
| One boundary contact | 452 | 226 | 1,026,266 | 1,936,594 |
| Both contacts | 1 | 1 | 114 | 6,441 |
| Total | 51,983 | 905 | 332,931,451 | 7,817,114 |

The two streams agree on 340,748,565 data rows and 138,694,884,802 bytes including the header. Direct expansion and separate decoding give identical whole-stream and 26 part SHA-256 digests. Each part covers nine tail labels except the last, 225 through 228. Only the first part includes the header. Streaming avoids storing the expanded file.

\newpage

## 12. Scope and reproduction

The effective results concern one critical sequence. The preceding asymptotic analysis [1,2] treats all fixed integers \(c\ge3\) along \(j=3x-c\). The argument here uses \(c=3\) throughout the return calculation. Neither an explicit general onset for \(c\ge4\) nor a conclusion about every position in a fixed interval is asserted.

Theorem 1 counts real zeros on the closed half-line beginning at the first admissible integer block. It does not classify real zeros to its left. It leaves open whether the first crossing can hit an integer for \(n\ge16\). The final crossing is strictly between successive integers for every \(n\ge2\).

The optimal starts in Section 8 concern one free coefficient with the earlier coefficients fixed. Other rounding rules may have different thresholds. The new rational bounds avoid any assumption on convergence of an infinite expansion.

### Reproduction

Run `python -B -X utf8 verify147.py --quick` on a fresh extraction. This checks the manifest, all polynomial and interval certificates for Theorems 1–3, the finite prefix, the rank windows and parity edges, profiles, weights, rotations and archived evidence. Omit `--quick` to recompute the larger catalogue comparison, four rank grids and both complete streams.

All twelve generation stages were run individually. The staged quick test and the final inventory are distinguished in `CHECKS.txt`. No second end-to-end full run is claimed. The calculation limit is 27,500,000,000 bytes. The English paper, Japanese proof, tables and programs are supplied for further review.

### References

1. Okino, K. (2026). Generative Structural Theory v2.146 — All-Orders Return-Root Expansions, Opposite Error Signs, and Shortest-Chain Counts for Every 227-Arm Pool. Zenodo. DOI 10.5281/zenodo.25003469

2. Okino, K. (2026). Generative Structural Theory v2.145 — Eventually Exact Quadratic Return Blocks, Sharp Periods of the Rounding Corrections, and Shortest-Chain Counts for Every 225-Arm Pool. Zenodo. DOI 10.5281/zenodo.25003449

3. Okino, K. (2026). Generative Structural Theory v2.144 — A Critical Position Boundary for Double Order Reversals, Quadratic Return Times, and Shortest-Chain Counts for Every 223-Arm Pool. Zenodo. DOI 10.5281/zenodo.25003361

4. Okino, K. (2026). Generative Structural Theory v2.141 — Counting Shortest Restarts of Optimal Coverage Lotteries, 18j+7 Polynomials at Every Degree j ≥ 2, Identification by Three Leading Coefficients, and Shortest-Chain Counts for Every 217-Arm Pool. Zenodo. DOI 10.5281/zenodo.24975451

5. Okino, K. (2026). Generative Structural Theory v2.37 — Counting Shortest Chains on Odd Unit-Arm Stars, with Exact Weights for Seven and Nine Arms. Zenodo. DOI 10.5281/zenodo.24575476

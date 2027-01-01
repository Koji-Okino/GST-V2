# Generative Structural Theory v2.143

## Double Order Reversals in Shortest Restart Counts, an Eventual Two-Reversal Bound in the Interior, and Shortest-Chain Counts for Every 221-Arm Pool

Koji Okino · SD Lab LLC  
ORCID 0009-0003-9273-9813 · December 10, 2026  
DOI 10.5281/zenodo.25003345 · Preprint · CC BY 4.0

### Abstract

How often can two normalized shortest restart counts change order as a lottery grows? We prove an eventual bound of two reversals for every pair of positions that stay a fixed positive fraction of the degree away from the endpoints. A separation of at least 15 positions lowers the bound to one. We construct linearly many double reversals at every sufficiently large degree. Their proportion among all pairs tends to zero. The proof uses a uniform coefficient estimate with two derivatives and finite polynomial sign tests. An exact census through degree 128, including both endpoints, finds 1,121 double reversals among 115,545,318 pairs and no third reversal. We also prove \(K(93)=3{,}367\) and count shortest chains for every pool on 221 arms.

## 1. Two changes of order

Consider two degree-12 polynomials from the catalogue of normalized counts [2]. The block number \(m\) increases by one each time the families advance by 33 tickets. The labels in the next section specify both polynomials exactly. Take \(A=(7,10420)\) and \(B=(9,10120)\), in the convention \((y,\mathrm{code})\).

| Block | A | B | B minus A |
|--:|--:|--:|--:|
| 14 | 2,164,420,177,920 | 2,169,823,615,960 | +5,403,438,040 |
| 15 | 6,303,500,915,712 | 6,288,422,260,120 | −15,078,655,592 |
| 21 | 889,679,056,166,208 | 889,560,454,126,960 | −118,602,039,248 |
| 22 | 1,716,043,154,504,448 | 1,719,515,730,403,240 | +3,472,575,898,792 |

\input{degree12plot.tex}

The value of B is smaller precisely at blocks 15 through 21. The same two codes will give two reversals at every sufficiently large degree. The position of each code matters.

We count sign changes of the difference on the integers \(m>j\), deleting zero values. The results below distinguish two questions. How often can a pair reverse? How numerous are pairs that attain the bound?

\newpage

## 2. The catalogue and the main results

A ticket specifies an order of four price families \(A,B,C,D\). For each of the 24 orders \(o\), let \(h(o)\) test the unordered prefixes of lengths one, two and three against
\[
 (C,A),\qquad (AC,AB,AD\text{ or }BC),\qquad (ABC,ACD).
\]
For multiplicities \(X_o\ge0\) with sum \(N\), put \(a=\lfloor2N/3\rfloor\) and let \(b\) be the largest integer with \(b+\lceil b/2\rceil+\lceil b/3\rceil\le N\). A vertex satisfies
\[
 \sum_o X_oh(o)\ge (a,\lceil a/2\rceil,b,\lceil b/2\rceil,\lceil b/3\rceil,a,\lceil a/2\rceil).
\]
Add or remove one ticket at a time, remaining at a vertex. Count shortest signed order sequences to the empty allocation. At each starting size divide by the minimum positive count [4]. For \(N=33m+r,\ 1\le r\le33\), we use the families below the first-boundary cap in [2, 3]. On each shortest path stop at the first visit to size \(33m\) or \(33(m+1)\). The maximum number of tickets of types \(ACBD,ACDB\) together at this stop, truncated at \(m\), is \(j<m\). Different families may have different residues. All comparisons use the normalized values at a common block.

### Positions and codes

Write \(x+y=j\) and define
\[
 H=(1+L)(1+3L+2P),\qquad R_m(x,y)=[P^xL^y]H^m.
\]
A negative index gives zero. A code \(A\) at position \(x\) specifies a short list of triples \((i,k,c)\) and the polynomial
\[
 Q_A(x;m)=\sum_{(i,k,c)\in A} cR_m(x-i-k,y+k).
\]
The three lists of codes for \(y=0,\ xy>0,\ x=0\) are in `data/catalog141.json` [2]. At an interior position there are 18 choices. The catalogue gives 21 distinct polynomials for \(j=1\) and \(18j+7\) for \(j\ge2\).

**Theorem 1.** Fix \(0<\epsilon<1/2\). For all sufficiently large \(j\), any two distinct polynomials with positions in \([\epsilon j,(1-\epsilon)j]\) reverse at most twice on all integers \(m>j\). If their positions differ by at least 15 they reverse at most once.

**Theorem 2.** At all sufficiently large degrees, every integer \(334j/1000\le x\le337j/1000\) gives exactly two reversals for code 10420 at \(x\) against 10120 at \(x-2\). In particular, the number of pairs with two reversals in the middle half of the positions is \(\Theta(j)\). Over the whole catalogue the proportion with at least two reversals tends to zero.

\newpage

## 3. A continuous parameter for the integer blocks

Put \(\alpha=x/j,\ \rho=j/m,\ h=(1-\alpha)/\alpha\). Throughout the analytic argument \(\alpha\) stays in a compact subinterval of \((0,1)\). Define \(v,t,z\) by
\[
 (1-\alpha)\rho=v+(1-\alpha\rho)\frac{3v}{1+2v},\quad
 t=\frac{v}{1-v},\qquad z=\frac{2+v}{h-v}.
\]
The first equation is the mean condition for the coefficient of \(L^y\) in \((1+L)^m(1+3L)^{m-x}\). Its right side is strictly increasing in \(v\). Implicit differentiation shows \(v\) increases smoothly with \(\rho\) from zero to \(v_0\) at \(\rho=1\), with derivative bounded above and away from zero. At this endpoint
\[
 h=\frac{v_0(1+2v_0)}{1-2v_0-2v_0^2},\qquad 0<v_0<(\sqrt3-1)/2<3/8.
\]
In particular \(h>v_0\). Along this curve \(dz/dv=z(1+z)/(2+v)\). The closed interval includes both limiting ends of the block range.

For an interior code write \(G_A(t,z)=\sum c t^i z^{i+k}\). We use convergence in \(C^2[0,1]\) in the variable \(\rho\), uniformly for the indicated positions. An extension means a function agreeing with the integer samples at every \(\rho=j/m\).

**Lemma 1.** For each fixed integer \(d\ge0\), the following ratios have real extensions with
\[
 \frac{Q_B(x-d;m)}{R_m(x,y)}\longrightarrow z^dG_B(t,z)
 \quad\text{in } C^2[0,1].
\]
The same statement for the single term \(R_m(x-1,y+1)\) has limit \(z\).

**Proof.** Take a summand and set \(r=d+i+k,\ s=d+k\), so \(r\ge0\) and \(r-s=i\ge0\). Extracting the power of \(P\) first gives
\[
 R_m(x,y)=2^x\binom mx[L^y](1+L)^m(1+3L)^{m-x}.
\]
For the shifted term, the ratio consists of a prefactor and a ratio of integrals. With \((x)_r\) falling, the prefactor is
\[
 \frac{(x)_r(1+3t)^r t^{-s}}{2^r\prod_{l=1}^r(m-x+l)}
 =t^{r-s}z^r\prod_{l=1}^r
 \frac{1-(l-1)/x}{1+l\rho/[j(1-\alpha\rho)]}.
\]
Here \(z=\alpha\rho(1+3t)/(2t(1-\alpha\rho))\) by the mean equation, with a removable singularity at zero. The product tends to one with two derivatives. We give the integral argument next because a uniform estimate of the values alone would allow extra oscillations near a double root.

\newpage

### Controlling two derivatives up to the endpoints

Let \(w=3v/(1+2v)\), \(b_p(\theta)=1+p(e^{i\theta}-1)\). At integer samples the denominator integral, up to a common normalization, is the integral over \([-\pi,\pi]\) of
\[
 b_v(\theta)^m b_w(\theta)^{m-x} e^{-iy\theta}.
\]
The numerator includes the additional multiplier \(b_w(\theta)^r e^{-is\theta}\). Near zero the common factor equals \(e^{j\phi}\), where
\[
 \phi=\frac{\log b_v+(1-\alpha\rho)\log b_w}{\rho}
          -i(1-\alpha)\theta .
\]
Use the logarithms continuous from \(\theta=0\). Since \(v,w=O(\rho)\) and are smooth at zero, division by \(\rho\) is removable. Uniformly with two parameter derivatives,
\[
 \phi=-\tfrac12 V\theta^2+O(|\theta|^3),\qquad
 V=\frac{v(1-v)+(1-\alpha\rho)w(1-w)}{\rho}.
\]
The linear term vanishes by construction. The variance factor extends to a positive function bounded away from zero. Indeed \(v/\rho\) has a positive limit and \(1-v>5/8\).

On a sufficiently small fixed central interval, \(\Re\phi\le-c\theta^2\) for some uniform \(c>0\). Set \(u=\sqrt j\,\theta\). Each of the first two derivatives of \(\phi\) in \(\rho\) is \(O(\theta^2)\). Thus the rescaled integrands and their first two derivatives are bounded by \(C(1+u^4)e^{-cu^2}\). Taylor expansion on bounded \(u\) and this tail bound give uniform convergence, with two derivatives, of both integrals times \(\sqrt j\) to \(\sqrt{2\pi/V}\). The multiplier tends to one with its parameter derivatives tending to zero.

### Extending the tails

Outside the central interval use \(|b_v|^2=1-4v(1-v)\sin^2(\theta/2)\). At every sample the tails are exponentially small in \(j\). For small \(\rho\), both probabilities are below \(1/4\), so the same logarithms work on the full circle. The tail and its first two derivatives are bounded there by \(C(1+j^2)e^{-cj}\), decreasing \(c\) if necessary.

Multiply that small-\(\rho\) extension by a smooth cutoff equal to one near zero and supported where these logarithms exist. The residual sample values occur only for \(\rho\ge\delta>0\). Their spacing is at least \(c_\delta/j\), since consecutive samples differ by \(j/[m(m+1)]\). Interpolate each residual by a disjoint smooth bump of radius \(c_\delta/(3j)\), value one at its center before scaling. Two derivatives cost at most a constant times \(j^2\). The correction remains exponentially small. Symmetry makes the integrals real. Their ratio tends to one in \(C^2\), proving the lemma.

\newpage

## 4. At most two zeros in the limiting comparison

**Lemma 2.** For every \(h>0\) and every fixed gap \(d\ge0\), the limiting difference
\[
 F=z^dG_B-G_A
\]
has at most two zeros, counted with multiplicity, on \(0\le v\le v_0\). At gap zero take distinct codes. For \(d\ge15\) there is at most one zero and it is simple.

### Large gaps

The code table has \(0\le i\le3,\ 0\le i+k\le2\), with \(G_A\ge1\). The following integers bound the logarithmic derivatives \(d\log G_A/d\log z\) strictly from above for \(0\le v<3/8,\ 0<z<2\) along the curve in Section 3.

| Code | Bound | Code | Bound | Code | Bound |
|:--|--:|:--|--:|:--|--:|
| 10000 | 1 | 12120 | 4 | 20000 | 1 |
| 11000 | 1 | 10100 | 4 | 22000 | 1 |
| 11110 | 4 | 10120 | 7 | 22220 | 4 |
| 11120 | 4 | 10200 | 8 | 20200 | 4 |
| 11462 | 11 | 10420 | 11 | 20840 | 11 |
| 11582 | 15 | 10430 | 11 | 30400 | 6 |

Here is the exact polynomial test for a listed bound \(e_A\). Put \(g=(1-v)^3G_A\). The required positive polynomial is
\[
 e_A(1+z)(1-v)g-(1-v)\big((2+v)g_v+z(1+z)g_z\big)-3(2+v)g .
\]
Substitute \(v=3X/[8(1+X)]\) and \(z=2Y/(1+Y)\), clearing by the respective denominator powers up to the two individual degrees. All coefficients are nonnegative and the constant is positive. This finite test uses the 18 lists directly.

If \(d\ge\max(8,e_A)\), the ratio \(z^dG_B/G_A\) increases strictly with positive derivative while \(z<2\), since every summand of \(G_B\) is nondecreasing. For \(z\ge2\), use \(t<3/5\) and \(G_A(3/5,2)<2^8\) for every code. The degree in \(z\) is at most two, so \(G_A(t,z)<2^8(z/2)^2\le z^d\). There is no zero in this region.

### The remaining comparisons

There are 153 unordered comparisons at gap zero, 324 ordered choices at each gap 1 through 7, 90 at each gap 8 through 10, and 18 at each gap 11 through 14. The next page gives the certificate for all 2,763 cases.

\newpage

### A finite certificate for a continuum of positions

An upper bound for \(v_0\) is \(H_0=3h/(3+8h)\), since
\[
 \frac1{v_0}-\frac1h=\frac{4+2v_0}{1+2v_0}>\frac83.
\]
The increasing map \(H\mapsto(1/h+(4+2H)/(1+2H))^{-1}\) fixes \(v_0\). Its second iterate at \(H_0\) gives a tighter upper bound \(H_2\). Use \(H_2\) only at gap five for the ordered pairs
\[
 (11462,11000),\ (11582,11120),\ (10420,10000),\ (20840,20000).
\]
For all other cases use \(H_0\). In either case write the bound as \(A_*/B_*\) with positive denominator. Set \(v=H u/(1+u)\), so the entire interval of interest lies at finite \(u\ge0\). Form
\[
 D=B_*(1+u),\quad X=A_*u,\quad W=D-X,\quad Z=2D+X,\quad Y=hD-X.
\]
Thus \(t=X/W\) and \(z=Z/Y\). Both denominators are positive on the required interval. Define
\[
 S_A=\sum c X^i W^{3-i}Z^{i+k}Y^{2-i-k},\qquad
 T=Z^dS_B-Y^dS_A .
\]
The factor relating \(T\) to \(F\) is \(W^3Y^{d+2}\). Multiplicities are preserved.

For fixed \(h>0\), read the coefficients of \(T\) in ascending powers of \(u\). Count the initial zeros, then add the number of sign changes after all zeros are deleted. By Descartes' rule of signs this bounds the roots on \([0,\infty)\) with multiplicities. The initial count includes the endpoint \(\rho=0\), which represents arbitrarily large blocks.

Each coefficient is a polynomial in \(h\). Nonzero coefficients of one sign certify that sign on the open positive axis. A mixed polynomial is allowed either sign or zero. A dynamic program retains the greatest count for each last nonzero sign and for the state with none seen yet. Reject an entirely zero possibility. Whenever the upper bound exceeds two, test \(h=1\) exactly and split into the substitutions \(h=r/(2+r)\) and \(h=1+2r\), \(r>0\). Clear a common power of \(2+r\) in the first part. Recurse on the new positive axes.

| Gap | Comparisons | Terminal intervals | Maximum depth |
|:--|--:|--:|--:|
| 0 | 153 | 412 | 9 |
| 1 to 4 | 1,296 | 14,257 | 14 |
| 5 | 324 | 4,764 | 18 |
| 6 to 7 | 648 | 10,392 | 15 |
| 8 to 10 | 270 | 5,312 | 12 |
| 11 to 14 | 72 | 1,700 | 10 |

The integer calculation in `limit143.py` certifies all 36,837 terminal intervals and every split point. The maximum depth is 18. The report lists the counts separately for each gap. This proves Lemma 2 without sampling a grid of ratios.

\newpage

## 5. From limiting zeros to integer reversals

### Bounded gaps

For a fixed pair of codes and gap, divide the difference by \(R_m(x,y)>0\). Lemma 1 gives extensions converging with two derivatives to the function of Lemma 2. The change of variable from \(\rho\) to \(v\) preserves multiplicities, including at both ends.

Suppose there were counterexamples at arbitrarily large degrees for a bounded set of gaps. Pass to a subsequence with fixed codes and gap and \(x/j\to\alpha_*\in[\epsilon,1-\epsilon]\). The extensions converge in \(C^2\) to the limiting comparison at \(\alpha_*\). Outside small disjoint neighborhoods of its zeros, the limit is bounded away from zero. Near a simple zero its derivative has a strict sign, and near a double zero its second derivative has a strict sign. These conditions persist on the subsequence. By Rolle's theorem the neighborhoods can contain at most one and two distinct zeros, respectively, also for one-sided neighborhoods. A sign change between successive nonzero samples requires a distinct zero. This proves the desired bounds for bounded gaps.

### Unbounded gaps

Write \(R_l=R_m(l,j-l)\). At the samples, the logarithm of the ratio of the second count to the first is
\[
 \log\frac{Q_B(x-d;m)}{R_{x-d}}-
 \log\frac{Q_A(x;m)}{R_x}
 +\sum_{l=x-d+1}^{x}\log\frac{R_{l-1}}{R_l}.
\]
Use Lemma 1 separately on each factor. The two code terms have uniformly bounded first derivatives, say by \(M\), since their limits are positive. For each summand the derivative converges uniformly to \(\partial_\rho\log z\) at \(\alpha=l/j\). This continuous function has a positive minimum on the compact rectangle. Thus every summand has derivative at least some \(c>0\) for all large \(j\), simultaneously over the positions.

The extended log ratio is strictly increasing when \(dc>2M\). This leaves finitely many gaps, covered by the first argument. Reading the samples in decreasing \(\rho\) preserves the number of sign changes. This proves Theorem 1.

### Consequence for generic pairs

In any fixed interior interval a double reversal needs gap at most 14, leaving only \(O(j)\) pairs since each position carries 18 codes. The omitted positions account for \(O(\epsilon j+1)\) polynomials, hence at most \(O(\epsilon j^2+j)\) pairs with an absolute implied constant. Divide by \(\binom{18j+7}{2}\), take the upper limit in \(j\), then let \(\epsilon\) decrease to zero. The proportion of all pairs reversing at least twice tends to zero.

\newpage

## 6. A linear supply of double reversals

For \(A=10420\) and \(B=10120\) the catalogue gives
\[
 G_A=(1+t)(1+3t+2zt),\qquad G_B=(1+t)(1+2zt).
\]
Set \(d=2\). After division by \(1+t\) the limiting difference becomes
\[
 f=(z^2-1)(1+2zt)-3t.
\]
Take \(167/500\le\alpha\le337/1000\). Throughout this interval \(z>1\) and \(f\) increases with \(\alpha\) at each fixed \(v\). The following endpoint tests therefore suffice. All three values of \(v\) are admissible in the closed parameter interval. At \(v=1/4\), even the largest \(\rho\) here is \(1500/1663<1\).

| v | Endpoint used | Exact value of f | Bound |
|:--|:--|:--|:--|
| 0 | 167/500 | 667/110889 | positive |
| 2/25 | 337/1000 | −479977994481/92470061987123 | negative |
| 1/4 | 167/500 | 372998803/1581167125 | positive |

These inequalities have uniform margins. By continuity the first test can be moved from zero to a fixed small positive \(v\). The three corresponding \(\rho\) values stay apart and away from the two endpoints. Rounding each \(j/\rho\) to a nearest integer changes \(\rho\) by \(O(1/j)\) uniformly. Lemma 1 now supplies three actual block samples with signs positive, negative, positive. Theorem 1 excludes any additional reversal.

Distinct integers \(x\) give distinct pairs by the catalogue classification. The number constructed is
\[
 \left\lfloor\frac{337j}{1000}\right\rfloor-
 \left\lceil\frac{334j}{1000}\right\rceil+1
 =\frac{3j}{1000}+O(1).
\]
Both positions lie in the middle half for large \(j\). Combined with Section 5 this proves Theorem 2.

The specific interval construction is not yet visible in the census through degree 128. It selects 13 pairs, at degrees 92, 95, \(\ldots\), 128; each reverses once, not twice. Thus the 1,121 double reversals in Section 7 occur outside this restricted construction. This finite observation does not give the starting degree in Theorem 2.

### What the bounds leave open

The argument gives no numerical starting degree for a chosen \(\epsilon\). It does not cover every sequence with \(x/j\to0\) or \(x/j\to1\). The finite computation below includes such positions at the degrees tested. Neither result rules out a third reversal somewhere beyond that computation near an endpoint. The integer 15 is a sufficient gap for the one-reversal bound. We make no claim of optimality for it.

\newpage

## 7. Exact census including the endpoints

**Theorem 3 (finite computation).** Across degrees one through 128, exactly 1,121 pairs reverse twice. None reverses three times. In this census every double reversal has position gap at most seven.

| Degrees | Forms | Pairs | No reversal | One | Two |
|:--|--:|--:|--:|--:|--:|
| 1 to 64 | 37,884 | 14,733,894 | 13,542,752 | 1,190,861 | 281 |
| 65 to 96 | 46,592 | 34,337,616 | 31,666,483 | 2,670,799 | 334 |
| 97 to 128 | 65,024 | 66,473,808 | 61,368,128 | 5,105,174 | 506 |
| Total | 149,500 | 115,545,318 | 106,577,363 | 8,966,834 | 1,121 |

At degree 117 compare \((83,10420)\) with \((87,30400)\), subtracting the first from the second. The difference is positive at 140, negative from 141 through 207,236, and positive from 207,237 onward. These 207,096 consecutive negative blocks form the longest middle interval among the 1,121 pairs.

### Counting all pairs with integer bit sets

Set \(b=m-j-1\) and expand each polynomial in \(\binom bi\) by forward differences. The recurrence from [1] at fixed first index \(a\) is
\[
 (l+1)R_{l+1}=(4m-3a-4l)R_l+(6m-3a-3l+3)R_{l-1}
\]
with \(R_l=R_m(a,l),\ R_{-1}=0,\ R_0=2^a\binom ma\). Sort the vectors in increasing lexicographic order from highest index down. For each pair take the later vector minus the earlier one. The first nonzero sign in this scan is positive.

For each earlier vector store sets of later indices as bit masks. In each column add an index to the first set on a negative comparison, to the second on a positive comparison after membership in the first, and to the third on a negative comparison after membership in the second. Equalities do nothing. After the last column the sets encode at least one, two and three coefficient variations. Their total sizes are 8,967,973, 1,139 and zero.

The binomial transform cannot increase sign variation. On any finite prefix, truncate or pad the coefficients to the desired length. Sweep down from the last index to one, adding each preceding entry, then repeat down to two, three and so on. Pascal's identity gives the values. Each addition preserves or reduces variations after zeros are deleted. Thus zero or one coefficient variation gives exactly that many reversals, by the first and eventual nonzero signs.

\newpage

### Resolving the 1,139 candidates

For two variations the first and last nonzero signs are positive. Translate one step at a time by replacing \(a_i\) simultaneously with \(a_i+a_{i+1}\), taking a missing entry as zero. The constant is the current value. Once it is positive and all coefficients are nonnegative, all later values are positive. This test eventually succeeds because each nontrivial forward difference has positive leading coefficient.

Exactly 1,121 candidates attain a negative value. The other 18 stay positive. No candidate has a tied integer block. The stored event records give both positions, both codes, every sign change, all ties for these candidates and the stopping block. We do not enumerate all ties among the other pairs here.

The second construction in `recheck143.py` builds \((H-1)^k\) by convolution and translates the resulting binomial vectors by \(j+1\). For a vector \(C\) the translated entry at \(i\) is \(\sum_{k\ge i} C_k\binom{j+1}{k-i}\). The product of the reversed vector and the ordinary binomial row computes all entries at once. The radix exceeds \(2^{j+1}\max C_k\), so no carry crosses a digit. All 128 ordered vector digests agree. Direct evaluations also check the two ends of every reversal interval. Both constructions use the same catalogue.

## 8. Persistence of rank 93

For \(2m+1\) arms order the interior backward spans \(d=1,\ldots,2m-3\) by decreasing absolute error as in [1]. Let \(K(r)\) be the least odd size from which the last \(r\) spans in reverse order strictly occupy the first \(r\) ranks at every odd size.

**Theorem 4.** \(K(93)=3{,}367\), an increase of 36 from \(K(92)=3{,}331\). Direct summation and binomial moments agree on 23,541 signed fractions over seven odd sizes from 3,361 through 3,373. At 3,365 arms span 3,269 ranks 94th and span 2 ranks 93rd. At 3,367 arms span 3,271 ranks 93rd and span 2 ranks 94th.

Set \(s=d+3,\ p=2m-s,\ q=92,\ w=4m-s\). The supplement `RANK93.md` gives the numerators and the polynomial degree bounds. Using falling factorials, put
\[
 B_s=(s)_3\binom{2m}s,\quad E_p=\frac{U_s}{4mw^4}-\frac{N_s}{B_s},\quad
 L_p=(2m+p)^4(2m)_{p+3},\quad P_p=4mL_pE_p .
\]
For \(0\le p\le91\), clearing denominators in \(E_p-E_{p+1}\) and cancelling common factors gives numerators and denominators with nonnegative coefficients in \(m-1683\) and positive constants. Hence \(E_0>\cdots>E_{92}\) for \(m\ge1683\).

\newpage

### All larger odd sizes

For \(p\ge q\) test the positive multiples of \(E_q\pm E_p\) given by
\[
 (2m-s)_q\left[P_qw^4 B_s\ \pm\ L_q(U_s B_s-4mw^4N_s)\right].
\]
For the coefficient of \(\binom mj\) write \(a=2j-s,\ b=s-j\). The shift bound \(\nu=196\) gives support \(a\ge0,\ b\ge-\nu\). On the quadrants starting at \((0,600)\) and \((1200,-196)\), multiply by \(2^{2\nu}(b+\nu)!a!(j-1)_{\nu+3}/(2^a j!)\). The resulting polynomial has total degree at most \(3\nu+6=594\). Each triangular Newton table has 177,310 entries.

Across all four tables, 592,218 entries are positive, 117,022 are zero and none is negative. The 4,788 signed rows for \(4\le s\le2397\) have nonnegative coefficients about 1,683 and positive constants. The calculation explicitly translates 1,588 rows.

Outside the two quadrants \(s=a+2b\le2397\). For \(s\ge2398\), choose horizontal orders 92 and 94 for plus and minus at even \(s\), and 93 for both at odd \(s\). These vertical-order-zero coefficients on the first quadrant are positive. As \(p\) and \(s\) have the same parity and minus needs only \(p>92\), one has \(a\le p,\ j=(s+a)/2\le m,\ b\ge600\). A positive term contributes. Plus at \(p=q\) gives \(E_{92}>0\). For \(p>q\) the two signs yield \(E_{92}>|E_p|\). The failure at 3,365 proves minimality.

## 9. Shortest chains for every 221-arm pool

Number the leaves 0 through 220 around a directed rim, with both center arcs available at each leaf. A pool \(S\) is any subset of the 48,399 non-rim arcs between distinct leaves. A state is an inclusion-minimal strongly connected spanning subgraph. A move deletes at most two arcs and may add arcs simultaneously. Start with the rim and both center arcs at leaf \(b\), and end at the bidirectional star.

**Theorem 5.** For all \(2^{48{,}399}\) pools and every start the shortest length is 111. With \(C=220!/2^{110}\), the number of shortest chains is
\[
 N_b(S)=3C+\sum_{(u,v)\in S} w\big((u-b)\bmod221,(v-b)\bmod221\big).
\]
Removing all 221 rim arcs takes at least 111 moves. The empty pool attains the bound with \(3C\) chains [5]. At most 222 deletions are available. Each use interval of an optional arc needs a deletion, so at most one interval can occur. Minimality depends only on the arcs present. The disjoint contributions are exactly those of the singleton pools, rotated to the chosen start. Here \(w\) counts chains using the arc at start zero.

\newpage

### Timing profiles and complete streams

The five formulas from [1] are specialized in `TIMING221.md`. Only introduction at step one and removal at step two contribute to
\[
 w(0,2)=2\cdot218!/2^{110}=C/\binom{220}{2}=C/24{,}090.
\]
Each profile gives counts at the 6,105 pairs of steps \(1\le i<j\le111\). The 873 profiles contain 5,329,665 entries. The two right columns count bins over all labelled arcs.

| Family | Arcs | Profiles | Positive bins | Zero bins |
|:--|--:|--:|--:|--:|
| Start-incident | 438 | 219 | 24,200 | 2,649,790 |
| Forward | 23,871 | 218 | 145,708,584 | 23,871 |
| Interior backward | 23,653 | 217 | 141,799,735 | 2,601,830 |
| One boundary contact | 436 | 218 | 923,230 | 1,738,550 |
| Both contacts | 1 | 1 | 110 | 5,995 |
| Total | 48,399 | 873 | 288,455,859 | 7,020,036 |

The rotation check covers 10,696,179 start-arc pairs. Direct expansion and separate profile decoding agree on the size and SHA-256 of the whole logical stream and all 25 parts. The stream has 295,475,895 rows plus a header, totalling 115,156,471,704 bytes. The first 24 parts each cover nine tails. Part 25 covers tails 216 through 220. Neither program stores the entire stream.

### Verification and scope

Run `python -B -X utf8 verify143.py` on a clean extraction. The quick option repeats the limiting polynomial certificates, seven rank windows, parity checks, compressed profiles, weights, rotations and evidence audit. The full run adds the census, second construction, rank grids and both streams. The uniform analytic estimates and their compactness argument require mathematical review. The computations are author-side checks. Independent external verification remains open.

### References

1. Okino, K. (2026). Generative Structural Theory v2.142 — Counting Shortest Restarts of Optimal Coverage Lotteries, a Cubic Order Reversal Without a Tie, Permanent Rankings Through Degree 64, and Shortest-Chain Counts for Every 219-Arm Pool. Zenodo. DOI 10.5281/zenodo.24975488

2. Okino, K. (2026). Generative Structural Theory v2.141 — Counting Shortest Restarts of Optimal Coverage Lotteries, 18j+7 Polynomials at Every Degree j ≥ 2, Identification by Three Leading Coefficients, and Shortest-Chain Counts for Every 217-Arm Pool. Zenodo. DOI 10.5281/zenodo.24975451

3. Okino, K. (2026). Generative Structural Theory v2.140 — Counting Shortest Restarts of Optimal Coverage Lotteries, 260 Minimizing Allocations per Stable Block, Widening Gaps, Sharp Bounds at Every Degree, and Shortest-Chain Counts for Every 215-Arm Pool. Zenodo. DOI 10.5281/zenodo.24975418

4. Okino, K. (2026). Generative Structural Theory v2.139 — Counting Shortest Restarts of Optimal Coverage Lotteries, a Sharp Factor of 64 Every 33 Tickets, Ten Patterns of Spare Use, and Shortest-Chain Counts for Every 213-Arm Pool. Zenodo. DOI 10.5281/zenodo.24975370

5. Okino, K. (2026). Generative Structural Theory v2.37 — Counting Shortest Chains on Odd Unit-Arm Stars, with Exact Weights for Seven and Nine Arms. Zenodo. DOI 10.5281/zenodo.24575476

# Generative Structural Theory v2.150

## Prime-Power Exponent Lattices, Exact Precision for Coefficient Windows, and Shortest-Chain Counts for Every 235-Arm Pool

Koji Okino · SD Lab LLC · ORCID 0009-0003-9273-9813  
December 11, 2026 · DOI 10.5281/zenodo.25003650 · Preprint · CC BY 4.0

### Abstract

How much exponent information determines a finite coefficient window modulo a prime power, including primes at which bases merge or disappear? For positive integer bases, we determine the exact exponent period of each factor in the truncated ring \((\mathbb Z/p^h\mathbb Z)[z]/(z^{y+1})\). A base not divisible by p has period \(p^{h+\lfloor\log_p y\rfloor}\); a base of positive p-adic valuation v has period \(p^{\max(0,h-v)}\). Reducing exponents by these periods gives an exact finite test for the p-adic valuation of every nonempty coefficient window.

For distinct bases \(r_1,\ldots,r_q\) and \(q\le y<p\), two exponent vectors give the same truncated product modulo \(p^h\) precisely when their difference lies in the kernel of \(V=(r_i^k)_{1\le k,i\le q}\) modulo \(p^h\). If the Smith invariant factors of V have valuations \(s_1,\ldots,s_q\), the number of distinct truncated products is
\[
 p^{\sum_{i=1}^q\max(0,h-s_i)}.
\]
For the cluster \(r_i=1+i p^t\), \(0\le i<q\), the valuations are \(0,t,\ldots,(q-1)t\). Explicit two-factor families show that the reduced-exponent obstruction of v2.149 can overestimate a block valuation by an arbitrarily large amount at an exceptional prime, even when \(p>y\).

Exact checks cover 76,405 window valuations, 171,636 exponent vectors and 1,152 exceptional-prime examples. The continuation establishes \(K(100)=3,621\). For 235 arms, shortest chains have length 118; direct expansion and separate decoding agree on 377,973,765 labelled timing bins. This is the final V2 version; the remaining verification and research scope is stated explicitly.

**Keywords.** Coefficient windows; prime powers; exponent periods; p-adic valuations; Smith normal form; Vandermonde matrices; rank persistence; minimal strong digraphs.

\newpage

### 1. Setting and the precision problem

Let \(q\ge1\), let the bases \(r_i\) be positive integers, and write
\[
 F_{\mathbf a}(z)=\prod_{i=1}^q(1+r_i z)^{a_i}
       =\sum_j C_j(\mathbf a)z^j.
\]
For comparing products we allow \(a_i\ge0\). For a window gcd assume \(a_i>0\), put \(A=\sum_i a_i\), and take
\[
 1\le l\le y\le A,\qquad
 G_{l,y}=\gcd(C_l,\ldots,C_y)>0.
\]
Repeated bases are permitted in the period and window results. Distinctness is imposed for the nonsingular matrix results. All valuations refer to a prime p; \(v_p(0)=+\infty\).

The preceding version [1] treats \(q\) consecutive coefficients ending at y. For bases distinct and nonzero modulo p it gives
\[
 \max(0,H-\lfloor\log_p y\rfloor)\le v_p(G_{y-q+1,y})\le H,
\quad H=\max\{h\ge0:\sum_i(a_i\bmod p^h)\le y-q\}.
\]
Thus the exponent digits alone give an exact answer when \(p>y\) and
\[
 p\nmid\Delta,\qquad
 \Delta=\left(\prod_i r_i\right)\prod_{i<j}(r_j-r_i).
\]
At primes dividing \(\Delta\), factors can merge or disappear after reduction. The necessary condition in [1] then uses sums of exponents at equal nonzero base residues. It does not generally determine the valuation.

Here we distinguish two questions. A coefficient-window test asks whether selected coefficients vanish. Exponent equivalence asks whether every coefficient through degree y agrees between two products. The matrix theorem concerns the second question. The modular window algorithm addresses the first, at every prime.

We use the truncated ring
\[
 R_{p,h,y}=(\mathbb Z/p^h\mathbb Z)[z]/(z^{y+1}).
\]
Every polynomial with constant term one is a unit there. Equality in this ring means coefficientwise congruence through degree y. No analytic convergence is involved.

\newpage

### 2. Exact factor periods at every prime

**Theorem 1 (factor period).** Let \(r,y,h\) be positive integers, let p be prime, and set \(s=\lfloor\log_p y\rfloor\) and \(v=v_p(r)\). The multiplicative order of \(1+rz\) in \(R_{p,h,y}\) is
\[
 \boxed{T(r;p,h,y)=
 \begin{cases}p^{h+s},&v=0,\\p^{\max(0,h-v)},&v>0.\end{cases}}
\]
Equivalently, T is the least positive period of the full truncated coefficient vector as the exponent varies over nonnegative integers.

**Proof.** For \(N=p^b\) and \(1\le k\le N\),
\[
 v_p\binom Nk=b-v_p(k).
\]
Indeed \(\binom Nk=(N/k)\binom{N-1}{k-1}\), and the latter binomial is a p-adic unit: in its product formula each pair \(N-j,j\), \(1\le j<N\), has the same valuation.

If \(v=0\), put \(b=h+s\). Since \(y<p^{s+1}\le p^b\), every positive-degree coefficient through y has valuation at least \(b-s=h\). Thus \((1+rz)^{p^b}=1\) in the truncated ring. For the proper divisor \(p^{b-1}\), choose \(k=p^s\le y\). Its coefficient has valuation exactly \(b-1-s=h-1\). Therefore that divisor is not an order. The order divides the p-power \(p^b\), so it must be \(p^b\).

If \(v\ge h\), the element is already one. Otherwise put \(b=h-v>0\). For every \(1\le k\le p^b\),
\[
 v_p\!\left(\binom{p^b}k r^k\right)
 =b-v_p(k)+vk\ge b+v=h.
\]
Here \(v(k-1)\ge v_p(k)\), since \(v\ge1\) and \(v_p(k)\le k-1\). Coefficients of higher degree are zero. The degree-one coefficient for exponent \(p^{b-1}\) has valuation \(b-1+v=h-1\), proving minimality. Finally, multiplication by any fixed power is invertible, so a period of the exponent sequence is exactly an exponent giving the identity. This proves the theorem.

The unit-base period is a vector form of classical binomial periodicity; see Kwong [2, Corollaries 3.4–3.5]. It is not claimed as a new binomial-period formula. The nonunit case and their joint use will keep the necessary precision explicit in the window calculation.

\newpage

### 3. An exact finite algorithm for every coefficient window

For a proposed divisibility level \(h\ge1\), set
\[
 t_i=T(r_i;p,h,y),\quad e_i=a_i\bmod t_i,\qquad
 \widetilde F_h=\prod_i(1+r_i z)^{e_i}\quad\hbox{in }R_{p,h,y}.
\]

**Theorem 2 (window valuation).** For all primes p, including those dividing bases or base differences,
\[
 p^h\mid G_{l,y}
 \quad\Longleftrightarrow\quad
 [z^j]\widetilde F_h=0\text{ in }\mathbb Z/p^h\mathbb Z
 \quad(l\le j\le y).
\]
Let \(R=\max_i r_i\), let \(b\) be the least nonnegative integer with \(p^b\ge AR\), and set \(B=lb\). Then \(v_p(G_{l,y})\le B\). Binary search between levels 0 and \(B+1\), using the displayed test, returns the exact valuation in at most \(\lceil\log_2(B+1)\rceil\) tests.

**Proof.** Theorem 1 gives \(F_{\mathbf a}=\widetilde F_h\) in the truncated ring, proving the equivalence. Regard the original product as A linear factors, each with base at most R. Then
\[
 0<C_l\le\binom AlR^l\le(AR)^l\le p^{lb}=p^B.
\]
Since \(G_{l,y}\mid C_l\), its valuation is at most B; level \(B+1\) is false. Level 0 is true. Divisibility is monotone in h, so each midpoint leaves a bracket containing the last true level and reduces its integer length to at most half, rounded up. A bracket initially of length \(B+1\) reaches length one within the stated number of tests. This includes \(B=0\), which requires no test.

The implementation uses binary powering and polynomial multiplication, truncating after degree y and reducing every coefficient modulo \(p^h\). It divides by no nonunit. Its coefficient storage is \(O(y)\) residues; for one test, ordinary dense multiplication takes \(O(qy^2(h+s)\log p)\) ring operations. This count excludes input reduction and bit costs. It is not a claim that the method is always faster than direct small-degree binomial evaluation.

The algorithm needs a specified prime. It does not factor the integer gcd. It handles large exponents without constructing the full integer polynomial. In the nonexceptional large-prime range, the closed formula of [1] remains a simpler option.

\newpage

### 4. The complete large-prime exponent lattice

Assume from now through Section 6 that the positive bases are pairwise distinct and \(q\le y<p\). Define
\[
 V=(r_i^k)_{1\le k,i\le q},\qquad
 \mathcal L_h=\{\boldsymbol\delta\in\mathbb Z^q:
                  V\boldsymbol\delta\in p^h\mathbb Z^q\}.
\]
This lattice contains \(p^h\mathbb Z^q\).

**Theorem 3 (moment criterion).** For nonnegative integer exponent vectors \(\mathbf a,\mathbf b\),
\[
 \boxed{F_{\mathbf a}=F_{\mathbf b}\text{ in }R_{p,h,y}
       \quad\Longleftrightarrow\quad
       \mathbf a-\mathbf b\in\mathcal L_h.}
\]
No restriction on base residues modulo p is needed. In particular, congruence of the first q coefficients implies congruence of every coefficient through y.

**Proof.** In the nilpotent ideal zR the finite formulas for \(\log(1+u)\) and \(\exp(u)\), truncated at degree y, are mutually inverse. All denominators that occur divide products of integers at most y, hence are units modulo \(p^h\). The formal identities over the rationals therefore hold in this ring. Taking logarithms gives
\[
 \log F_{\mathbf a}-\log F_{\mathbf b}
 =\sum_{k=1}^y\frac{(-1)^{k-1}}k
       \left(\sum_i(a_i-b_i)r_i^k\right)z^k.
\]
Thus equality of truncated products is equivalent to the vanishing of the first y moments of the exponent difference.

Let \(\sigma_j\) be the elementary symmetric functions of the bases. Every sequence \(m_k=\sum_i\delta_i r_i^k\) satisfies, for \(k>q\),
\[
 m_k=\sigma_1m_{k-1}-\sigma_2m_{k-2}
       +\cdots+(-1)^{q+1}\sigma_qm_{k-q}.
\]
This follows by substituting each \(r_i\) into its monic root polynomial and multiplying by \(\delta_i r_i^{k-q}\). Consequently the first q zero moments force all later moments to vanish. The first q moments are exactly \(V\boldsymbol\delta\). Applying the same logarithm argument at truncation degree q proves the last assertion.

The requirement \(p>y\) is substantive. At p=2 the exponents 0 and 2 with base 1 have the same first moment modulo 2, but their products through degree 2 are 1 and \(1+z^2\). Theorem 2 still applies at this prime with the longer period supplied by Theorem 1.

\newpage

### 5. Counting the distinct truncated products

The matrix V is nonsingular over the rationals because
\[
 \det V=\left(\prod_i r_i\right)\prod_{i<j}(r_j-r_i)=\Delta\ne0.
\]
Let \(d_1\mid\cdots\mid d_q\) be its positive integer Smith invariant factors, and put \(s_i=v_p(d_i)\).

**Corollary 4 (class count).** As \(\mathbf a\) ranges over \((\mathbb Z/p^h\mathbb Z)^q\), the number of distinct degree-y truncated products is
\[
 \boxed{[\mathbb Z^q:\mathcal L_h]
       =p^{\sum_i\max(0,h-s_i)}.}
\]
Each product has exactly \(p^{\sum_i\min(h,s_i)}\) exponent representatives in this box. Also \(\sum_i s_i=v_p(\Delta)\).

**Proof.** Smith normal form gives unimodular integer matrices U and W with \(UVW=\operatorname{diag}(d_1,\ldots,d_q)\). Their reductions are invertible modulo \(p^h\). Multiplication by \(d_i\) has kernel size \(p^{\min(h,s_i)}\) and image size \(p^{\max(0,h-s_i)}\). Multiply these counts and apply Theorem 3. Equality of all fiber sizes follows because this is a homomorphism from the exponent group to the unit group of the truncated ring. The determinant gives the valuation sum.

Smith normal form and its determinantal-divisor characterization are standard [3, Section 2]. In the verifier, the product \(d_1\cdots d_j\) is computed as the gcd of all j by j minors. The program uses exact fraction-free determinants, not numerical eigenvalues.

If \(p\nmid\Delta\), all \(s_i=0\). Hence the truncated polynomial identifies every exponent modulo \(p^h\). If \(p\mid\Delta\), the nontrivial kernel describes the exact ambiguity, including its higher-power depth. Positive exponents represent every class by adding multiples of \(p^h\), so the class count also applies when all exponents must be positive.

For two distinct bases r and s,
\[
 d_1=\gcd(r,s),\qquad d_2=\frac{|rs(s-r)|}{\gcd(r,s)}.
\]
The first is the gcd of all matrix entries and the product is the determinant. In particular, for two unit bases with \(v_p(s-r)=t\), the number of products is \(p^{h+\max(0,h-t)}\). The same count holds for bases \((p^t,1)\). These two mechanisms can therefore have identical class counts although one is merging and the other is disappearance.

\newpage

### 6. A complete family of clustered bases

**Corollary 5 (equally spaced p-adic cluster).** Let \(t\ge1\), \(1\le q\le y<p\), and take
\[
 r_i=1+i p^t\quad(0\le i<q).
\]
The Smith valuations of the moment matrix are \(0,t,\ldots,(q-1)t\). Thus the number of distinct truncated products modulo \(p^h\) is
\[
 \boxed{p^{\sum_{j=0}^{q-1}\max(0,h-jt)}.}
\]

**Proof.** Work over the integers localized at p, so each \(r_i\) is a unit. Factor \(r_i\) from column i. Integer row operations then replace powers \(r_i^k\), \(0\le k<q\), by \((r_i-1)^k=p^{kt}i^k\). The row transformation is triangular with diagonal entries one.

Next use the monic falling factorials \((X)_k=X(X-1)\cdots(X-k+1)\). The relation between \(X^k\) and \((X)_k\) is triangular with integer coefficients. In the scaled rows its coefficients are multiplied by \(p^{(k-j)t}\), which is integral for \(j\le k\). Therefore a further unimodular row transformation gives entries
\[
 p^{kt}(i)_k=p^{kt}k!\binom ik.
\]
The square matrix \((\binom ik)_{0\le k,i<q}\) is triangular with diagonal one and has an integer inverse. Right multiplication by that inverse gives diagonal entries \(p^{kt}k!\). Since \(k<p\), each \(k!\) is a p-adic unit. The resulting Smith valuations are \(kt\), as claimed. Corollary 4 supplies the count.

For q=3, p=5 and t=1, the bases are 1, 6 and 11. The effect of increasing precision is explicit:

| h | Exponent vectors modulo \(5^h\) | Distinct products | Vectors per product |
|--:|--:|--:|--:|
| 1 | 125 | 5 | 25 |
| 2 | 15,625 | 125 | 125 |
| 3 | 1,953,125 | 15,625 | 125 |
| 4 | 244,140,625 | 1,953,125 | 125 |

This table holds for y=3 or 4. The first two rows are also checked by complete enumeration. Once \(h\ge(q-1)t\), the kernel size is constant, namely \(p^{tq(q-1)/2}\); every additional precision digit then multiplies the number of products by \(p^q\).

\newpage

### 7. Exceptional-prime valuation loss is unbounded

The class count describes polynomial equality. The following families address the window gcd itself and sharpen the isolated exceptional examples of [1].

**Theorem 6 (two exact loss families).** Let p be an odd prime, let \(H,t\ge1\), put \(Q=p^H\), and take the first two positive-degree coefficients of either
\[
 F_M=(1+z)(1+(1+p^t)z)^{Q-1},\qquad
 F_D=(1+p^t z)(1+z)^Q.
\]
In both cases the reduced-exponent obstruction at y=q=2 has height H, whereas
\[
 \boxed{v_p\bigl(\gcd(C_1,C_2)\bigr)=\min(H,t).}
\]
Thus, even with \(p>y\), its overestimate is \(\max(0,H-t)\), which is unbounded.

**Proof.** Write \(d=p^t\) and \(r=1+d\). For the merging family,
\[
 C_1=Q+(Q-1)d,\qquad
 C_2=\frac{(Q-1)r}{2}\,[Q+(Q-2)d].
\]
The prefactor in \(C_2\) is a p-adic unit. If H and t differ, the bracket has valuation \(\min(H,t)\); here p is odd, so \(Q-2\) is a unit. If H=t, its bracket is \(Q(Q-1)\), still of valuation H. The first coefficient has valuation at least \(\min(H,t)\), proving the formula.

For the disappearance family,
\[
 C_1=Q+d,\qquad C_2=Q\left((Q-1)/2+d\right).
\]
The bracket in \(C_2\) is a unit, so its valuation is H. When \(t<H\), the first coefficient has valuation t; otherwise both coefficients are divisible by \(p^H\). This gives the same gcd valuation.

Modulo p the first family merges into \((1+z)^Q\). In the second the factor with base d disappears, leaving the same reduced factor. For either family, the necessary degree is \(Q\bmod p^b\), which is zero for \(b\le H\) and positive for \(b>H\). The obstruction height is therefore H.

For p=3, H=12 and t=1, the obstruction height is 12 but both gcds are 3:

| Family | \(C_1\) | \(C_2\) | gcd |
|:--|--:|--:|--:|
| Merging | 2,125,761 | 2,259,425,663,040 | 3 |
| Disappearance | 531,444 | 141,216,096,843 | 3 |

Theorem 2 computes these exact valuations without imposing a nonexceptional-prime hypothesis. The loss in this section is distinct from the sharp logarithmic loss at nonexceptional small primes established in [1].

\newpage

### 8. Exact computations and their scope

The programs use integer arithmetic, modular polynomial multiplication and fraction-free determinants. No floating-point decision enters a proof certificate.

| Check | Cases |
|:--|--:|
| Exact factor periods | 11,520 |
| Proper p-divisors rejected for nontrivial periods | 10,536 |
| Window valuations against integer gcds | 76,405 |
| Complete exponent boxes | 116 |
| Exponent vectors in those boxes | 171,636 |
| Cluster invariant/count instances | 294 |
| Exceptional-prime loss examples | 1,152 |
| Windows with exponents up to 61 decimal digits | 20 |

Period checks use p in \(\{2,3,5,7,11\}\), \(1\le h\le4\), \(1\le y,r\le24\). Direct binomial coefficients and modular binary powering agree; each nontrivial proposed period passes and its quotient by p fails.

For window checks, every exponent from 1 to the listed limit is used. At every y through the total degree, the starting indices are the distinct values among \(1,\max(1,y-q+1),y\). All five primes above are tested.

| Bases | Common exponent limit |
|:--|--:|
| (1), (3) | 16 |
| (1,3), (2,6), (1,4), (3,9) | 8 |
| (1,2,4), (1,6,11), (2,4,8) | 5 |

Integer convolution and the differential recurrence of [1] agree before the modular valuation comparison. The 116 exponent boxes are specified completely in data/lattice150.json. Every vector is enumerated; maps in both directions test equality of moment vectors and truncated products. The observed image sizes and every fiber size match the invariant-factor formulas. Cluster invariants are checked by all determinantal divisors for p in \(\{5,7,11\}\), \(1\le q\le\min(5,p-1)\), \(1\le t\le3\), and \(1\le h\le7\).

The exceptional families cover p in \(\{3,5,7,11\}\) and \(1\le H,t\le12\), for both mechanisms. Large-exponent tests use three factors and four windows at each of five primes, comparing against exact truncated integer coefficients. Data files include enumeration digests, all box counts and search traces. These are author-side checks of the implementations; the universal statements are proved in Sections 2–7. Independent verification has not been performed.

\newpage

### 9. Continuation: the hundredth persistent rank

Use the signed error convention of [1]. For \(2m+1\) arms and \(1\le d\le2m-3\), put \(z=2m\), \(s=d+3\), \(p=z-s\), \(w=2z-s\). In this section p is a position, not a prime. The errors are
\[
 E_p=\frac{U_s}{4mw^4}-\frac{N_s}{B_s},\qquad
 B_s=s(s-1)(s-2)\binom{2m}s,
\]
\[
 U_s=4ms^2w^2-s(48z^3-44sz^2+6s^2z-s^3)-2\mathbf1_{s=4}w^4.
\]
RANK100.md gives the complete binomial sum for \(N_s\), its small-s exceptions and the positive multipliers in the certificate. Ranks order absolute errors decreasingly. The threshold \(K(r)\) is the least odd arm count from which the first r ranks remain the candidates p=0 through p=r−1 in that order at every larger odd count. The candidate for rank 100 is p=99 and span \(d=2m-102\).

**Continuation result.** \(\boxed{K(100)=3,621.}\) Direct sums and binomial moments agree at all 25,319 spans for the seven odd sizes from 3,615 to 3,627. At 3,619 arms the candidate span 3,516 ranks 101st and span two ranks 100th. At 3,621 arms the candidate span 3,518 ranks 100th and span two ranks 101st.

For all larger sizes, ray100.mjs uses q=99 and base m=1810. All 99 adjacent differences have positive cleared constant terms and nonnegative coefficients. For the remaining comparisons, the rightward shift bound is \(\nu=210\); the normalized total-degree bound is \(3\nu+6=636\). On each of the quadrants beginning at \((0,600)\) and \((1200,-210)\), each sign has \(637\cdot638/2=203,203\) Newton coefficients. The four tables contain 678,612 positive and 134,200 zero entries, with none negative.

Outside the two quadrants, \(s\le2397\). All 4,788 small sign rows pass, with 1,709 explicit translations to the required base. For larger s choose horizontal orders (100,100) at even s and (99,101) at odd s for the plus and minus tests, respectively. They have the parity of s, do not exceed the allowed p, and leave vertical order at least 600. The minus test uses p>99; the plus test includes p=99. The chosen horizontal edge coefficients are positive.

It follows that \(E_0>\cdots>E_{99}>0\) and \(E_{99}\pm E_p>0\) for p>99. This proves persistence at every larger odd size. The failure at 3,619 proves minimality. The degree bound, interpolation support and strictness argument are detailed in RANK100.md; the full verification regenerates the tables.

\newpage

### 10. Continuation: every optional-arc pool on 235 arms

Continue the odd unit-arm-star construction [4] and the chain decomposition and timing formulas of [1]. Put
\[
 k=235,\qquad h=118,\qquad C=234!/2^{117}.
\]
There are \(k(k-2)=54,755\) optional arcs and \(2^{54,755}\) pools. For a pool S and starting leaf b, the shortest-chain count is
\[
 N_b(S)=3C+\sum_{(u,v)\in S}w((u-b)\bmod235,(v-b)\bmod235).
\]
Every pool has shortest length 118. Removing the 235 rim arcs requires at least this many moves. The empty pool attains it with 3C chains. Of at most 236 arc deletions, only one can be spent on an optional arc, which must also disappear by the end. Thus there is at most one optional-arc use interval. Minimality depends on the arcs currently present, so the single-arc contributions add without overlap. The weight table therefore determines every pool without enumerating the exponentially many pools.

For the singleton arc (0,2), the count is \(3C+C/27,261\), with \(27,261=\binom{234}{2}\). There are 26,796 interior backward arcs. The five timing formulas are provided in TIMING235.md and are checked against the compact representation.

An arc introduced at i and removed at j has \(1\le i<j\le118\), giving 6,903 bins per arc. The 929 profiles contain 6,412,887 integer entries. All labelled arcs together give 377,973,765 bins, including 369,520,787 positive and 8,452,978 zero bins. Rotation checks cover 12,867,425 starting-leaf/arc pairs.

Direct expansion computes every value from the timing formulas. A separate decoder reconstructs the stream from compressed profiles, checks all arc weights and verifies the full-pool total. Their whole-stream SHA-256 digests and all 27 part digests agree. The canonical stream has a tab-separated header with fields tail, head, introduced, removed, count; subsequent lines list these values in increasing tail/head/i/j order with LF newlines. Counts are integers after division by \(2^{117}\).

The stream has 158,980,939,278 bytes and is processed sequentially, without writing it as an expanded file. Parts are consecutive groups of at most nine tail labels. The calculation cap is 27,500,000,000 bytes. The distribution contains compact data, complete digests and execution receipts.

\newpage

### 11. Final V2 scope and reproduction

This version closes the V2 sequence with an exact modular treatment of exponent precision, a large-prime classification of exponent ambiguity, explicit exceptional-loss families, the hundredth persistent rank and the 235-arm continuation. It preserves the distinction between proven formulas, finite computation and uncompleted work.

The ingredients include classical binomial periodicity [2], finite formal logarithms and Smith normal form [3]. The present exposition applies these tools to the binomial products and coefficient windows continued from [1], and supplies explicit proofs and reproducible finite checks. It does not claim to originate these general methods. The literature comparison is limited; comprehensive priority investigation remains open.

The explicit eventual no-tie onset for every fixed integer c in the sequences \(j=3x-c\) of v2.148 [5] remains unresolved here. The editorial close of V2 does not supply a missing quantitative onset or independent verification. Historical source proofs retained in inherited/ are identified as sources.

The distribution contains PROOF_en.md, PROOF_ja.md, the English PDF, programs, compact data, execution records and a SHA-256 manifest. Python 3 and Node.js suffice for the mathematical checks; no third-party Python package is required. Run `python -B -X utf8 verify150.py --quick` for the arithmetic, boundary, parity, profile, weight, rotation and evidence checks. Omit `--quick` to regenerate the full rank certificate and both complete timing streams. All three large stages were executed during generation. Assertions must be enabled.

The PDF is built from the English source using Pandoc and pdfLaTeX. The optional PDF delivery audit uses PyMuPDF. Only the English PDF is distributed; the Japanese proof remains Markdown. All reported checking is on the drafting side.

### References

1. Okino, K. (2026). Generative Structural Theory v2.149 — Sharp Prime-Adic Bounds for Consecutive Coefficients, Exact Large-Prime Valuations, and Shortest-Chain Counts for Every 233-Arm Pool. Zenodo. DOI 10.5281/zenodo.25003628
2. Kwong, Y. H. H. (1989). Minimum Periods of Binomial Coefficients Modulo M. The Fibonacci Quarterly 27(4), 348–351. [https://doi.org/10.1080/00150517.1989.12429549](https://doi.org/10.1080/00150517.1989.12429549)
3. Stanley, R. P. (2016). Smith Normal Form in Combinatorics. Journal of Combinatorial Theory, Series A 144, 476–495. [https://doi.org/10.1016/j.jcta.2016.06.013](https://doi.org/10.1016/j.jcta.2016.06.013)
4. Okino, K. (2026). Generative Structural Theory v2.37 — Counting Shortest Chains on Odd Unit-Arm Stars, with Exact Weights for Seven and Nine Arms. Zenodo. DOI 10.5281/zenodo.24575476
5. Okino, K. (2026). Generative Structural Theory v2.148 — Two Order Reversals Without Integer Ties, a Prime-Power Test for Adjacent Coefficients, and Shortest-Chain Counts for Every 231-Arm Pool. Zenodo. DOI 10.5281/zenodo.25003589

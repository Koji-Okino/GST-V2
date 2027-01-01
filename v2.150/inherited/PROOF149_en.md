# Generative Structural Theory v2.149

## Sharp Prime-Adic Bounds for Consecutive Coefficients, Exact Large-Prime Valuations, and Shortest-Chain Counts for Every 233-Arm Pool

Koji Okino · SD Lab LLC · ORCID 0009-0003-9273-9813  
December 11, 2026 · DOI 10.5281/zenodo.25003628 · Preprint · CC BY 4.0

### Abstract

How much information about a common divisor of consecutive coefficients is contained in the exponents alone? Let \(F(z)=\prod_{i=1}^q(1+r_i z)^{a_i}=\sum_j C_jz^j\), with distinct positive integer bases and positive integer exponents, and let \(G_y=\gcd(C_{y-q+1},\ldots,C_y)\), where \(q\le y\le\sum_i a_i\). We extend the adjacent-coefficient obstruction of v2.148 to a block of q coefficients. If a prime power divides the block, the sum of the exponent remainders, after merging equal nonzero residues of the bases, is at most \(y-q\).

When the bases remain distinct and nonzero modulo p, let H be the largest h with \(\sum_i(a_i\bmod p^h)\le y-q\). We prove
\[
 \max(0,H-\lfloor\log_p y\rfloor)\le v_p(G_y)\le H.
\]
Both endpoints are attained, and the full logarithmic loss occurs already for two factors with bases 1 and 3. For \(p>y\) the bounds agree. This gives an exact valuation from the first nonzero exponent digits and an identity for the part of \(G_y\) coprime to \(y!\prod_i r_i\prod_{i<j}(r_j-r_i)\), using only gcds of shifted exponents. Exceptional primes can fail even when \(p>y\).

Exact computations check 122,492 coefficient blocks and 17,801 instances of the product identity. The continued rank calculation gives \(K(99)=3,585\). For 233 arms, shortest chains have length 117; direct timing expansion and separate decoding cover every optional-arc pool through 365,242,878 labelled timing bins.

**Keywords.** Consecutive coefficients; greatest common divisors; prime powers; p-adic valuations; binomial products; rank persistence; minimal strong digraphs.

\newpage

### 1. Definitions and main statements

Throughout Sections 1–7, q and all \(a_i,r_i\) are positive integers, the \(r_i\) are pairwise distinct, and
\[
 A=\sum_i a_i,\qquad q\le y\le A,\qquad
 F(z)=\prod_{i=1}^q(1+r_i z)^{a_i}=\sum_{j=0}^A C_jz^j.
\]
All coefficients in the indicated range are positive. Define
\[
 G_y=\gcd(C_{y-q+1},\ldots,C_y),\qquad
 \Delta=\left(\prod_i r_i\right)\prod_{i<j}(r_j-r_i).
\]
A prime is called nonexceptional if \(p\nmid\Delta\). This means precisely that the bases remain nonzero and distinct modulo p. Set \(v_p(0)=+\infty\).

For any prime p, add the exponents of factors with the same residue \(u=r_i\bmod p\), and discard residue zero. Write the resulting exponents as \(e_u\). For \(Q=p^h\), put
\[
 d_p(Q)=\sum_{u\ne0}(e_u\bmod Q).
\]
All remainders are least nonnegative remainders.

**Theorem 1 (block obstruction).** For every prime p and \(h\ge1\),
\[
 p^h\mid G_y\quad\Longrightarrow\quad d_p(p^h)\le y-q.
\]
If \(p>y\), then \(p\mid G_y\) if and only if \(d_p(p)\le y-q\). This last assertion includes exceptional primes.

**Theorem 2 (sharp valuation interval).** For a nonexceptional prime p define
\[
 H=\max\left\{h\ge0:\sum_i(a_i\bmod p^h)\le y-q\right\},
 \qquad s=\lfloor\log_p y\rfloor.
\]
Then H is finite and
\[
 \boxed{\max(0,H-s)\le v_p(G_y)\le H.}
\]
In particular, if \(p>y\), then \(v_p(G_y)=H\), and the prime-power condition in Theorem 1 is necessary and sufficient. Section 5 exhibits arbitrarily large losses s when \(p\le y\). Section 6 shows why the nonexceptional hypothesis cannot simply be removed.

\newpage

### 2. Proof of the block obstruction

Put
\[
 W(z)=\prod_i(1+r_i z),\qquad
 V(z)=\sum_i a_i r_i\prod_{j\ne i}(1+r_jz).
\]
The exact differential identity is \(WF'=VF\), with \(\deg W=q\) and \(\deg V\le q-1\). Assume \(Q=p^h\mid G_y\), and truncate before the block:
\[
 T(z)=\sum_{j=0}^{y-q}C_jz^j.
\]
Modulo Q, the series \(F-T\) has order at least \(y+1\). Therefore \(WT'-VT\) has order at least y modulo Q. Its degree is at most \(y-1\), so every coefficient is divisible by Q. Since W and F have constant term one, their inverses are integral formal power series, and
\[
 \left(\frac{T}{F}\right)'=
 \frac{WT'-VT}{WF}\in Q\mathbb Z[[z]].
\]
Write \(T/F=\sum_{j\ge0}t_jz^j\). Thus \(Q\mid jt_j\) for every \(j\ge1\). If \(Q\nmid j\), then \(v_p(j)<h\), whence \(p\mid t_j\). Consequently the reduction of \(T/F\) modulo p is a series in \(z^Q\).

Bars denote reduction modulo p. Frobenius gives \(\overline F^{\,Q}\in\mathbb F_p[z^Q]\), and hence
\[
 \overline T\,\overline F^{\,Q-1}
 =\overline F^{\,Q}(\overline T/\overline F)
 \in\mathbb F_p[z^Q].
\]
The left side is a polynomial, so its formal-series membership gives the displayed polynomial membership. Dividing by \(\overline F^{\,Q}\) proves that \(\overline T/\overline F\in\mathbb F_p(z^Q)\). Every such rational function is a Q-th power in \(\mathbb F_p(z)\). Its zero and pole orders are therefore multiples of Q.

At the distinct roots \(-u^{-1}\) of the nonconstant reduced factors, this implies
\[
 \operatorname{ord}_{-u^{-1}}\overline T\equiv e_u\pmod Q.
\]
The order is nonnegative, so \(\prod_{u\ne0}(1+uz)^{e_u\bmod Q}\) divides \(\overline T\). As \(T(0)=1\), this polynomial is nonzero and has degree at most \(y-q\). This proves the necessary condition.

For the prime converse assume \(p>y\). Writing \(e_u=p b_u+\alpha_u\) gives \(\overline F=R(z)S(z^p)\), where \(\deg R=d_p(p)\) and \(S(0)=1\). Through degree y only R contributes. If \(\deg R\le y-q\), all q coefficients of the block vanish. This proves Theorem 1.

\newpage

### 3. Valuation bounds and an exact digit formula

For fixed a and p, the sequence \(a\bmod p^h\) is nondecreasing with h. Its eventual value is a. Thus the H in Theorem 2 exists, includes h=0, and is finite because \(A>y-q\). For a nonexceptional prime there is no merging or disappearance of factors, so Theorem 1 immediately gives \(v_p(G_y)\le H\).

For the lower bound, only \(H>s\) needs proof. Write
\[
 a_i=u_i+p^H b_i,\qquad 0\le u_i<p^H,\qquad
 \sum_i u_i\le y-q.
\]
For \(1\le k\le y<p^H\), the identity
\[
 k\binom{p^H b_i}{k}=p^H b_i\binom{p^H b_i-1}{k-1}
\]
implies that \(\binom{p^H b_i}{k}\) is divisible by \(p^{H-v_p(k)}\), hence by \(p^{H-s}\). When \(b_i=0\), the relevant coefficients are simply zero. It follows, through degree y, that
\[
 F(z)\equiv\prod_i(1+r_i z)^{u_i}\pmod {p^{H-s}}.
\]
The right side has degree at most \(y-q\). All coefficients in the block are therefore divisible by \(p^{H-s}\). This proves Theorem 2.

**Corollary 3 (large-prime digits).** Suppose \(p>y\) and \(p\nmid\Delta\), and let \(\alpha_i=a_i\bmod p\). Then
\[
 v_p(G_y)=
 \begin{cases}
 0,&\sum_i\alpha_i>y-q,\\[2pt]
 \min_i v_p(a_i-\alpha_i),&\sum_i\alpha_i\le y-q.
 \end{cases}
\]
In the second case the minimum is finite. Otherwise every \(a_i=\alpha_i\), contradicting \(A\ge y>y-q\). Let that minimum be t. For \(1\le h\le t\), all exponent remainders are \(\alpha_i\). At h=t+1, at least one acquires a positive digit in position t, contributing at least \(p^t>y-q\). Hence H=t. Theorem 2 has s=0 and gives the result.

The formula determines the complete p-adic valuation, not merely divisibility by p. It does not require constructing any coefficient of F. Primes at most y and primes dividing \(\Delta\) remain outside this exact formula.

\newpage

### 4. An identity using gcds of shifted exponents

For a positive integer M, write \(\operatorname{cop}_M(n)\) for the largest divisor of the positive integer n that is coprime to M. Define the finite product
\[
 P_y(\mathbf a)=
 \prod_{\substack{u_1,\ldots,u_q\ge0\\u_1+\cdots+u_q\le y-q}}
 \gcd(a_1-u_1,\ldots,a_q-u_q).
\]
Gcds are nonnegative gcds of the absolute values. No factor is zero: simultaneous equality \(a_i=u_i\) would give \(A\le y-q\). The simplex has \(\binom yq\) integer points.

**Theorem 4 (coefficient-free product).** With \(M=y!|\Delta|\),
\[
 \boxed{\operatorname{cop}_M(G_y)=
        \operatorname{cop}_M(P_y(\mathbf a)).}
\]

**Proof.** Every prime not dividing M satisfies \(p>y\) and \(p\nmid\Delta\). At a simplex point, each \(u_i\le y-q<p\). Thus p can divide the corresponding gcd only when \(u_i=\alpha_i=a_i\bmod p\) for every i. There is at most one such point. It lies in the simplex exactly when \(\sum_i\alpha_i\le y-q\). If it does, the valuation of its gcd is \(\min_i v_p(a_i-\alpha_i)\); if it does not, the product valuation is zero. Corollary 3 gives equality with \(v_p(G_y)\) in both cases. Equality for every prime coprime to M proves the identity.

For q=2, the right side is the product over the triangular region \(u+v\le y-2\), with \(y(y-1)/2\) factors. In particular, the bases 1 and 3 have \(|\Delta|=6\). When \(y\ge3\), the entire part of the adjacent-coefficient gcd supported on primes greater than y depends only on a, b and y:
\[
 \operatorname{cop}_{y!}\!\left(\gcd(C_{y-1},C_y)\right)
 =\operatorname{cop}_{y!}\!\left(
 \prod_{u+v\le y-2}\gcd(a-u,b-v)\right).
\]
More generally, two choices of bases with the same exponents have identical block valuations at every prime greater than y that is nonexceptional for both choices.

The identity is a finite arithmetic description, not a claim that this product is always the fastest algorithm. Its number of factors grows as \(\binom yq\). The program compares the two coprime parts by repeated gcd removal, without factoring the coefficient gcd.

\newpage

### 5. The full logarithmic loss is attained

The lower bound in Theorem 2 cannot be uniformly increased, even for two adjacent coefficients with the fixed bases 1 and 3.

**Theorem 5 (sharpness).** Let \(p\ge5\) be prime and \(H\ge s\ge1\). Set
\[
 F(z)=(1+z)^{p^H}(1+3z)^{p^H},\qquad y=p^s.
\]
The exponent height of Theorem 2 is H and
\[
 v_p\!\left(\gcd(C_{y-1},C_y)\right)=H-s.
\]
For the same exponents and y=2, the valuation equals H, attaining the upper endpoint.

**Proof.** Put \(Q=p^H\). For \(1\le t\le Q\),
\[
 v_p\binom Qt=H-v_p(t).
\]
Indeed, \(\binom Qt=(Q/t)\binom{Q-1}{t-1}\), and the latter binomial is a p-adic unit: in its product representation the factors \(Q-j\) and j have the same p-adic valuation for \(1\le j<Q\).

In the convolution for \(C_y\), the two endpoint terms sum to
\[
 \binom Qy(1+3^y).
\]
As \(y=p^s\), Frobenius gives \(3^y\equiv3\pmod p\), so this sum has valuation exactly \(H-s\). For \(0<t<y\), both t and y−t have valuation at most s−1. Every interior term therefore has valuation at least \(2(H-s+1)>H-s\). Hence \(v_p(C_y)=H-s\), including the boundary case s=H.

For \(C_{y-1}\), the endpoint terms each have valuation H. All interior indices are below \(p^s\), giving valuation at least \(2(H-s+1)\). Consequently \(v_p(C_{y-1})\ge H-s+1\), proving the gcd formula.

The exponent remainders are both zero through \(p^H\), while at \(p^{H+1}\) their sum is \(2p^H>p^s-2\). Thus the height is exactly H. For y=2, Corollary 3 applies and gives H directly.

At p=5, H=2 and s=1, this recovers the v2.148 example: \(C_4=3,572,300\), \(C_5=64,368,720\), and their gcd is 20. The degree obstruction at 25 holds, but the gcd has 5-adic valuation one. The example is part of an unbounded sharp family.

\newpage

### 6. Exceptional primes, shorter blocks and examples

The restriction \(p\nmid\Delta\) is essential for the exact prime-power converse even if \(p>y\). Two examples with p=3, y=2 and Q=9 separate merging from disappearance:

| Product F | \(C_1\) | \(C_2\) | \(G_2\) | \(d_3(9)\) |
|:---|---:|---:|---:|---:|
| \((1+z)(1+4z)^8\) | 33 | 480 | 3 | 0 |
| \((1+3z)(1+z)^9\) | 12 | 63 | 3 | 0 |

In the first row the two bases merge modulo 3, leaving exponent 9. In the second, the base 3 disappears and exponent 9 remains. The necessary degree condition holds in both, but 9 does not divide either gcd. The prime equivalence of Theorem 1 remains valid.

The number q of consecutive coefficients also matters. For \((1+z)^2(1+4z)^2\), the single coefficient \(C_3=40\) vanishes modulo 5, while \(C_4=16\) does not and the reduced degree is four. For \((1+z)^2(1+2z)^2(1+4z)^2\), the two coefficients \(C_4=308\), \(C_5=224\) vanish modulo 7, while \(C_6=64\) does not and the reduced degree is six. Replacing the q-coefficient hypothesis by q−1 coefficients does not preserve the corresponding degree conclusion in these cases.

Here are exact large-prime examples. The indicated gcd is the gcd of the entire q-coefficient block ending at y, including primes other than p.

| Exponents \(\mathbf a\) | Bases \(\mathbf r\) | y | p | \(G_y\) | \(v_p(G_y)\) |
|:---|:---|---:|---:|---:|---:|
| (50,99) | (1,3) | 5 | 7 | 49 | 2 |
| (122,243,365) | (1,2,4) | 7 | 11 | 2,178 | 2 |
| (170,339,508,677) | (1,2,3,4) | 8 | 13 | 169 | 2 |

For the first row the residues are (1,1), with sum two at most y−q=3, and the differences are (49,98). Thus the valuation is two. Direct coefficients are \(C_4=576,194,381\) and \(C_5=38,739,861,727\). The other two rows have residues (1,1,2) and (1,1,1,1), respectively. Their differences are multiples of \(11^2\) and \(13^2\), with minimum valuation two. The complete integer blocks are in data/sharp149.json.

\newpage

### 7. Exact computation and its scope

The arithmetic code uses integer convolution of binomial coefficients. A second implementation uses the recurrence obtained from \(WF'=VF\); it checks every division for a zero remainder. Agreement of these two coefficient calculations is required before the divisibility tests. This is a separate computational route within the same authored distribution, not independent verification.

The following boxes include every positive exponent up to the stated common limit, every \(q\le y\le A\), and every prime at most 97.

| Bases | Exponent limit | Products | Blocks |
|:---|---:|---:|---:|
| (1), (3) | 80 each | 160 | 6,480 |
| (1,3) | 32 | 1,024 | 32,768 |
| (2,5), (1,4) | 24 each | 1,152 | 27,648 |
| (3,6) | 20 | 400 | 8,000 |
| (1,2,4), (1,3,7) | 10 each | 2,000 | 29,000 |
| (2,5,8) | 8 | 512 | 5,888 |
| (1,2,3,4), (1,3,5,7) | 5 each | 1,250 | 11,250 |
| (1,2,3,4,5) | 3 | 243 | 1,458 |
| Total | | 6,741 | 122,492 |

There are 3,062,300 block-prime tests. These include 1,033,804 dividing-prime-power necessary conditions, 2,343,377 prime equivalences, 2,780,116 valuation intervals and 2,331,416 exact large-prime valuations. Of the last group, 59,777 valuations are positive. The counters count the indicated assertions, not distinct polynomials.

The product-identity test covers 17,801 blocks in five boxes detailed in data/product149.json; 5,632 have a nontrivial coprime part. The sharpness test covers 32 lower-endpoint examples, 16 upper-endpoint examples, three exact large-prime examples, two exceptional-prime failures, two shorter windows, and the inherited example at 25. All checks pass.

Theorems 1–5 are proved for their full stated domains. The finite computations check implementations and examples; they do not supply the universal quantifiers. This version does not determine the explicit eventual onset for every fixed c in the no-tie series \(j=3x-c\) of v2.148 [1].

\newpage

### 8. Continuation: the ninety-ninth persistent rank

Use the signed-error convention of [1], reproduced with all formulas in RANK99.md. For \(2m+1\) arms, spans satisfy \(1\le d\le2m-3\). Put \(z=2m\), \(s=d+3\), \(p=z-s\), \(w=2z-s\), and
\[
 E_p=\frac{U_s}{4mw^4}-\frac{N_s}{B_s},\qquad
 B_s=s(s-1)(s-2)\binom{2m}s,
\]
\[
 U_s=4ms^2w^2-s(48z^3-44sz^2+6s^2z-s^3)
       -2\mathbf1_{s=4}w^4.
\]
The explicit binomial sum for \(N_s\), its small-s exceptions and both direct and moment implementations are retained. Rank orders absolute errors decreasingly. The persistent candidate for rank 99 has p=98 and span \(d=2m-101\). The threshold \(K(99)\) is the least odd arm count from which the first 99 ranks remain the p=0 through p=98 candidates in this order at every larger odd count.

**Continuation result.** \(K(99)=3,585\). Direct and moment sums agree at all 25,067 spans for arm counts 3,579 through 3,591. At 3,583 arms the candidate span 3,481 has rank 100 and span two has rank 99. At 3,585 arms the candidate span 3,483 has rank 99, while span two has rank 100.

For all larger counts, ray99.mjs uses q=98 and base m=1792. The 98 adjacent differences are strictly positive. For the remaining comparisons, cleared fixed-s numerators are expanded in the binomial basis, with rightward shift bound \(\nu=208\). Multiplication by the positive scale in RANK99.md gives total degree at most \(3\nu+6=630\). The two quadrants start at \((0,600)\) and \((1200,-208)\). For each sign there are \(631\cdot632/2=199,396\) Newton coefficients on each quadrant: 797,584 entries in total, all nonnegative. The stored report gives positive and zero counts.

Outside both quadrants, s is at most 2397; the 4,788 small sign rows are checked after translation to m=1792 when necessary. For larger s, the horizontal indices for the plus and minus tests are (98,100) at even s and (99,99) at odd s. The plus test includes p=q; the minus test requires p>q. These choices have the parity of s, do not exceed the permitted p, and leave vertical index at least 600. A positive Newton coefficient on each chosen horizontal index and vertical order zero makes the comparison strict.

Thus \(E_0>\cdots>E_{98}>0\), and both \(E_{98}+E_p\) and \(E_{98}-E_p\) are positive for p>98. This proves all-larger-count persistence; the failure at 3,583 proves minimality. The complete degree argument, positive factors and edge checks are in RANK99.md.

\newpage

### 9. Continuation: every optional-arc pool on 233 arms

Continue the odd unit-arm star construction of [3], using the chain decomposition and timing formulas carried in [1]. Let
\[
 k=233,\qquad h=117,\qquad C=\frac{232!}{2^{116}}.
\]
There are \(k(k-2)=53,823\) optional arcs, hence \(2^{53,823}\) pools. Starting at leaf zero, a shortest chain has length h. The inherited decomposition separates chains using no optional arc from those using one specified optional arc. If S is a pool and b a starting leaf, its shortest-chain count is
\[
 N_b(S)=3C+\sum_{(u,v)\in S}
 w\big((u-b)\bmod233,(v-b)\bmod233\big).
\]
Removing the 233 rim arcs requires at least 117 moves. The empty pool attains this bound with 3C chains. Among the at most 234 deletions, only one remains available for an optional arc, which must be removed by the end. Thus at most one optional use interval occurs. Minimality depends on the arcs presently in the graph, so the singleton contributions add without overlap.

Consequently a table of single-arc weights determines every pool; the exponentially many pools are not enumerated individually. The empty-pool and singleton counts are checked. For the singleton arc (0,2), the count is
\[
 3C+\frac{C}{26,796}.
\]
The denominator is \(\binom{232}{2}\). There are 26,335 interior backward arcs. TIMING233.md gives all five timing cases explicitly, with integer numerators and denominator \(2^{116}\).

An arc introduced at i and removed at j has \(1\le i<j\le117\), giving 6,786 timing bins per arc. The compressed representation has 921 profiles and 6,249,906 profile integers. All 53,823 labelled arcs together give 365,242,878 bins, including zeros. Rotation checks cover every starting leaf and optional arc, hence 12,540,759 pairs.

The direct expansion computes each labelled timing value from its case formula. The separate decoder reads the profile integers, reconstructs the labelled stream and independently sums each arc to its weight. The canonical byte stream has a tab-separated header with fields `tail`, `head`, `introduced`, `removed`, `count`. Subsequent lines list tail, head, i, j and the decimal integer count after division by \(2^{116}\), separated by tabs and terminated with LF. Arcs are in increasing tail/head order and times in increasing i/j order.

Whole-stream and 26 part SHA-256 digests agree between the two routes. The part boundaries are consecutive blocks of at most nine tail labels. The pool summary records positive/zero counts; data/expanded233.json and data/decoded233.json record byte counts and every part digest. The full stream is processed sequentially and is not stored or included in the ZIP. The calculation cap is 27,500,000,000 bytes; the compressed data and receipts are included.

\newpage

### 10. Relation to earlier work and reproduction

The adjacent-coefficient result in v2.148 [1] is the q=2 starting point. Classical prime-power congruences for individual binomial coefficients include Davis and Webb [2]. Kedlaya and Kopparty [4, Lemma 5 and Section 2.2] study coefficient gaps of polynomial powers using truncation and logarithmic derivatives. The present argument tracks integer formal derivatives modulo \(p^h\), allows independent exponents on several linear factors, and yields a valuation interval and a product of shifted-exponent gcds. We do not claim a new general coefficient-gap principle. This is a limited comparison with related literature, not an exhaustive priority investigation.

The distribution contains English and Japanese proof sources, the English PDF, exact arithmetic programs, continuation formulas, compact data, generation receipts and a SHA-256 manifest. Python and Node.js are used. Run `python -B -X utf8 verify149.py --quick` for the arithmetic tests, rank boundary, parity edges, compressed timing, weights and rotations. Omit `--quick` to regenerate the complete rank certificate and both full timing streams as well. The three large stages were executed during generation. A quick rerun deliberately omits them. Receipts identify the actual program and support-file hashes, exit codes, output hashes, runtime and observed child memory.

All reported checking is on the drafting side. Independent verification, a comprehensive literature investigation, and the explicit no-tie onset for each fixed c remain open. Review instructions identify these limits and the exact parts requiring attention. No Japanese PDF or expanded timing stream is distributed.

### References

1. Okino, K. (2026). Generative Structural Theory v2.148 — Two Order Reversals Without Integer Ties, a Prime-Power Test for Adjacent Coefficients, and Shortest-Chain Counts for Every 231-Arm Pool. Zenodo. DOI 10.5281/zenodo.25003589
2. Davis, K. S., and Webb, W. A. (1990). Lucas' Theorem for Prime Powers. European Journal of Combinatorics 11(3), 229–233. [https://doi.org/10.1016/S0195-6698(13)80122-9](https://doi.org/10.1016/S0195-6698(13)80122-9)
3. Okino, K. (2026). Generative Structural Theory v2.37 — Counting Shortest Chains on Odd Unit-Arm Stars, with Exact Weights for Seven and Nine Arms. Zenodo. DOI 10.5281/zenodo.24575476
4. Kedlaya, K. S., and Kopparty, S. (2024). On the Degree of Polynomials Computing Square Roots Mod p. In 39th Computational Complexity Conference (CCC 2024), LIPIcs 300, 25:1–25:14. [https://doi.org/10.4230/LIPIcs.CCC.2024.25](https://doi.org/10.4230/LIPIcs.CCC.2024.25)

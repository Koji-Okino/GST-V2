# Generative Structural Theory v2.123

## All 302,818,560 Separating Interval Repertoires, Optimal First Queries in 289,259,520 Repertoires at Every Error Budget, and Shortest-Chain Counts for Every 181-Arm Pool

Koji Okino · SD Lab LLC · ORCID 0009-0003-9273-9813  
Preprint · 7 December 2026 · DOI 10.5281/zenodo.24863839

### Abstract

The 41 interval types in a fixed 42-class experiment have exactly 302,818,560 separating repertoires. We characterize all of them by 22 irredundant conditions and classify their 1,080 inclusion-minimal members by size. Every prescribed first interval is classified at zero substitutions, with arbitrary marked erasures. For the 289,259,520 repertoires whose types other than 81 still separate the classes, we give the exact prescribed-first cost at every substitution and erasure budget. Two new dependencies occur at two errors: start 96 needs 104 together with 113 or 114; start 99 needs at least one of 104, 116 and 117. The earlier minimum-repertoire hypothesis is removed on this larger domain. The 13,559,040 repertoires that require type 81 for separation remain outside our positive-error classification. We also establish K(73)=2639 and count shortest chains for every fixed pool on 181 arms.

## 1. Model and inherited results

Use the experiment and numbering of [1–4]. The interval-only result through eight substitutions [5] precedes the all-budget formula [3]. The trusted indexed increment tail (354,1,0), whose acquisition is outside the cost, fixes denominator 1,003,944. The 70 compatible continued-fraction histories beginning with 5 form 42 classes, in the zero-based order of data/design115.json. A trial appends c,1 to the same prefix. The next partial quotients admitting a window with two runs each of strict upper and lower records of A(H)/H² in one convergent-denominator block form I_c. Here A(H) counts positive-frequency first-arrival vectors of increment patterns, accumulated through length H. Both interval endpoints constitute one reply symbol.

The interval universe is \(\mathcal I=\{81,\ldots,121\}\). Types are equality partitions within a modality. The full mixed family has 122 types. A repertoire is a subset P of the interval universe. It separates the classes precisely when every two classes have different truths at some available type. A query may be repeated. The adversary may substitute at most e ordinary replies and mark at most u other replies erased, for known nonnegative integer budgets. The prescribed first query is the first physical call and belongs to P.

Let \(D_0=5,D_1=8,D_e=3e+6\) for e≥2. Without erasures, the unrestricted mixed optimum is D_e [3]. Write T_{P,q}(e,u) for the least worst-case number of calls beginning at q, and S_e(P) for the available starts attaining the optimum at u=0. Previous results also supply the 13-label ordered strategy, the 23-label strategy for any initial cut 3 through 20, weighted continuations, the type-81 unequal-credit assembly and mixed lower lifts [1–3]. We identify exactly where their implementation needs range-separating queries.

## 2. Every separating repertoire

**Theorem 1.** P separates all 42 classes if and only if it contains
\[
 F_*=\{86,89,90,91,92,94,97,108,110\}
\]
and meets every set in the following five disjoint groups of constraints.

| Group | Required nonempty intersections |
|---|---|
| A | {85,93} |
| B | {99,100}; {101,102}; {103,104}; {84,98,100,102,104} |
| C | {105,106}; {106,107} |
| D | {111,113}; {112,113,114} |
| E | {87,117}; {115,116,117,118}; {118,120}; {81,119,120,121} |

The six remaining types 82,83,88,95,96,109 are unrestricted. There are exactly 302,818,560 such repertoires and 8,510,739,200 pairs (P,q) with q in P. There are 1,080 inclusion-minimal separating repertoires: 14 of size 17, 172 of size 18, 454 of size 19, 368 of size 20 and 72 of size 21.

*Proof.* For each of the 861 class pairs, form the set of interval types that distinguish it. There are 318 distinct sets. Delete strict supersets. Exactly 22 remain: the nine singletons of F_* and the thirteen displayed constraints. The pair witnessing each is supplied in data/repertoires123.json. A repertoire separates precisely when it meets every pair-separator, equivalently every minimal one. No displayed condition can be discarded: the complement of its set violates that condition and meets all other minimal constraints.

The five component counts are A = 3, B = 107, C = 5, D = 11 and E = 268. Thus
\[
 2^6\cdot3\cdot107\cdot5\cdot11\cdot268=302,818,560.
\]
For an independently reproducible count by size, write \(G(x)=x^9(1+x)^6 A(x)B(x)C(x)D(x)E(x)\), where
\[
\begin{aligned}
 A(x)&=2x+x^2,\\
 B(x)&=7x^3+28x^4+38x^5+25x^6+8x^7+x^8,\\
 C(x)&=x+3x^2+x^3,\\
 D(x)&=x+5x^2+4x^3+x^4,\\
 E(x)&=x^2+16x^3+54x^4+83x^5+70x^6+34x^7+9x^8+x^9.
\end{aligned}
\]
The coefficient of x^j counts j-type repertoires, and G'(1) counts repertoire/start pairs. A separate deletion–contraction recurrence on the 22 clauses gives the identical 42 coefficients. For each chosen type, the inclusion branch discards clauses it meets; the exclusion branch removes that type from every clause. An empty clause contributes zero, and unused types contribute (1+x). This recurrence is exhaustive.

The minimal-support polynomial, with no optional unused types, is
\[
 M(x)=2x^{17}(7+2x)(1+x)(1+2x)(1+9x).
\]
Each factor enumerates the inclusion-minimal transversals of one component. Alternatively, repeatedly extend a partial transversal by one element of the next unmet clause and delete nonminimal supersets. Both methods produce the same 1,080 sets, each checked to meet every clause and to fail after deletion of any member. Only 14 have minimum cardinality, agreeing with [4]. This distinction between minimum cardinality and inclusion-minimality is essential.

## 3. Zero errors on the whole domain

**Theorem 2.** For every separating P, every q in P and every u≥0,
\[
 T_{P,q}(0,u)=5+u+\mathbf1_{\{q\in E_0\}},\quad
 E_0=\{82,83,84,85,87,88,96,99,101,103,105\}.
\]
Exactly 6,567,034,624 of all 8,510,739,200 repertoire/start pairs attain 5+u.

*Proof.* Set \(G_0=[0,12],G_1=[13,35],G_2=[36,41]\). Every interval except 81 has disjoint answer alphabets across these ranges. Its answer blocks within each range are contiguous. A separating repertoire can implement every internal ordered cut: separating the two adjacent labels at that cut forces some contiguous partition to refine it. The checker verifies all 1,080·39=42,120 witnesses, allowing type 81.

For each start outside E_0 other than 81, its truthful reply identifies the range. The central zero-error recurrence succeeds with ordered binary continuations in four further calls; the outer blocks do too. Once the range is known and no substitutions occur, the ambiguous global alphabet of type 81 causes no difficulty in implementing a local cut. In the crossing reply to 81, type 97, which belongs to every P, splits the thirteen outer labels into 7 and 6 and the first nine central labels into 1 and 8 while distinguishing the ranges. Three binary calls finish. The pure replies leave at most fourteen central or six outer labels, also requiring at most four calls.

The central lower tests with all mixed continuations exclude every type in E_0 at depth five [1], and are replayed here. Ignoring an excluded first call and starting at the universally available type 91 proves the one-call upper bound. The unrestricted mixed lower bound supplies five. Erasures add exactly u by repeating erased calls and by the prescribed-start simulation in [1, Section 3]. Summing each eligible type's membership count gives the displayed pair count.

## 4. Every error budget when non-81 types suffice

Call P **range-separating** in this paper when P without type 81 still separates all 42 classes. This is a condition on the whole repertoire, not a new query modality.

**Theorem 3.** Among separating repertoires, this condition is equivalent to
\[
 P\cap\{119,120,121\}\ne\varnothing .
\]
There are 289,259,520 such repertoires, with 8,142,748,160 pairs (P,q). For every such pair,
\[
 T_{P,q}(e,u)=D_e+u+\mathbf1_{\{q\notin S_e(P)\}}.
\]

| e | Exact optimal-first rule |
|---|---|
| 0 | Remove E_0 from P. |
| 1 | Keep 91,107,116 when present; also keep 90 if 102 or 104 is present. |
| 2 | Remove 82,83. Keep 96 only if 104 and at least one of 113,114 are present. Keep 99 only if at least one of 104,116,117 is present. |
| 3 | Remove 82,83,96. Keep 87 only if 107 is present, and 99 only if 116 is present. |
| At least 4 | Remove 82,83,87,96,99. |

The five counts of optimal pairs are respectively
\[
 6,286,210,048;\quad871,487,232;\quad7,788,588,800;\quad
 7,539,958,016;\quad7,327,093,760.
\]
The full-universe lists still have 30,4,39,38,36 members. All 81,788,928 repertoires of [1] contain type 120. The rules agree on that domain and add 207,470,592 repertoires without any minimum 17-type subset.

*Counting proof.* Remove type 81 from the pair-separators in Theorem 1 and minimize again. Only the constraint {81,119,120,121} changes, becoming {119,120,121}. The removed assignments of component E have generating polynomial
\[
 W(x)=x^2(2x+x^2)(1+x)^2=2x^3+5x^4+4x^5+x^6.
\]
Indeed, they require 81 and 118, prohibit 119,120,121, choose a nonempty subset of {87,117}, and freely choose 115,116. Replacing E by E−W gives the exact size polynomial of the new domain and 268−12=256 assignments in that component. The domain has 864 inclusion-minimal members, enumerated by replacing 1+9x with 1+7x in M(x). Their size counts are 14,144,362,288,56. Each of their 33,696 ordered cuts has a non-81 witness.

For incidence totals, count component assignments conditional on the presence or absence of a named type. Inclusion–exclusion evaluates the rules. A separate sum of the rule indicator over the at-most-four relevant membership bits for each first type gives identical totals. No enumeration of 289 million decision trees is asserted.

## 5. Why the two-error conditions change

Every separating repertoire contains \(H_* =\{97,108,110\}\), together with 91 and 94. In the new domain all internal comparisons can be realized by range-separating available questions. The common-start combination of [1] therefore applies to local strategies. At e=0,1, the outer ranges are also checked after each successful range-separating first query.

At e=1, start 91 succeeds using ordered cuts and H_*; starts 107 and 116 do too. Start 90 succeeds with ordered cuts and either 102 or 104. Without both, even the remaining full interval family fails. The starts outside {90,91,107,116} fail even with all mixed continuations. The necessity of 102 or 104 for start 90 is asserted only for interval continuations. Thus the unrestricted optimum for every repertoire in the new domain is D_e: use 91, with H_* at e=1 and the universal ordered-cut theorem for e≥2. The full mixed lower bound applies by inclusion.

At e=2 the finite recurrence yields:

| Start | Sufficient central ternary choices beyond ordered cuts | Maximal failing family |
|---|---|---|
| 96 | H_* plus 104 and 113; replace 113 by 114 equivalently | All intervals with 104 removed; also all intervals with both 113 and 114 removed |
| 99 | Any one of 104,116,117 | All intervals with 104,116,117 removed |
| 87 | 108 | Not needed; 108 is mandatory |

The equality partitions of 113 and 114 coincide on G_1, with block sizes 7, 13 and 3 in that order. Every positive tree is traversed through all children. For negative tests all remaining interval ternary partitions and every ordered cut are allowed; hence the tests dominate any restricted repertoire. The recurrence on masks of residual credits is
\[
 X'_i=(X_i\cap R)\cup(X_{i+1}\setminus R),\qquad X_{e+1}=\varnothing.
\]
It succeeds for at most one live label; at depth zero multiple labels fail. Otherwise success means that some query has all children successful one call earlier. Refinement, contraction of constant actions and binary-subset volume/pair/triple bounds are justified as in [1]. The deadline strictly decreases, so the finite calculations are exact.

The next two repertoires satisfy Theorem 3. In each example the first query belongs to the repertoire, e=2 and u=0.

* Start 96: {85,86,89,90,91,92,94,96,97,99,101,104,106,108,110,111,112,117,120}. Type 104 is present but both 113 and 114 are missing. The prescribed optimum is 13, and adding either 113 or 114 reduces it to 12.
* Start 99: {85,86,87,89,90,91,92,94,97,99,102,103,106,108,110,113,118,119}. All three helpers 104,116,117 are absent. The prescribed optimum is 13; adding any one reduces it to 12.

These are absent from the old domain: every old minimum-containing repertoire already has 113 and 117. In that domain the extra condition for 96 is automatic once 104 is present, and 99 always works at two errors.

At e=3 the single-helper constructions 87/107 and 99/116 use only ordered cuts and the stated helper, so they extend directly. The all-mixed lower certificates exclude 96 from e=3 onward and 87,99 from e=4 onward; their 12,007 rows and 336,196 decisions are replayed unchanged. Types 82 and 83 are central constants. Precisely the range-separating types 82, 83, 87, 96 and 99 fail to refine a central cut from 3 through 20. The last three split the middle range into blocks of sizes (21,2), (1,22) and (2,21), respectively. For every range-separating first type other than 82, 83, 87, 96 and 99, [2, Lemma 3] applies for e≥2. All failures have the D_e+1 fallback at 91.

For type 81 at e≥2 the crossing reply uses the same common second query 94 and the same 15,313-row unequal-credit certificate as [1]. Queries realizing local comparisons are chosen from P without 81. For a pure reply, the virtual initial cut 9 can be implemented on return by any available type among 119,120,121, merging its local symbols; each refines that cut. On outer ranges use 94 and merge to a constant. Return replies do not advance a local strategy. The first 81 reply is charged only in its initial residual credits. This supplies the missing global assembly and completes Theorem 3, including the exact +u erasure term.

## 6. The remaining boundary is explicit

There are exactly 13,559,040 separating repertoires with 81 present and 119,120,121 absent. They necessarily contain 118. Their 216 inclusion-minimal members have sizes 18,19,20,21 with counts 28,92,80,16. Theorem 2 covers them at zero substitutions, with any number of erasures. Theorem 3 does not classify them at positive substitution budgets.

For these repertoires, the only question separating local central labels 8 and 9 is type 81. Its answer alphabet also crosses G_0 and G_1. Separation alone therefore does not justify the range-separating combination used for Theorem 3. We do not silently use the common-start lemma across this gap. Determining their positive-error optima and prescribed starts is the next open problem.

## 7. Rank 73

**Theorem 4.** \(K(73)=2639=K(72)+36\). Order the interior backward spans by decreasing absolute signed error as in [1, Section 7]. The threshold is the least odd size from which the longest 73 permanently head that list in decreasing length. Across the seven odd sizes 2631 through 2643, direct sums and binomial moments agree on 18,431 spans. At 2637 arms, span 2561 is 74th and span 2 is 73rd. At 2639 arms, span 2563 is 73rd and span 2 is 74th.

In the infinite comparison put q=72, m≥1319, s=d+3, p=2m−s and w=4m−s. As in [1], set
\[
 L_p=(2m+p)^4(2m)_{\underline{p+3}},\qquad P_p=4mL_pE_p.
\]
Interpolation uses the established degree bound p+8. All 72 adjacent error differences have reduced numerator and denominator coefficients nonnegative in m−1319, with positive constants. For \(E_{2m-s}=U_s/(4mw^4)-N/B\), expand
\[
 (2m-s)_{\underline{72}}
 [P_{72}w^4B\pm L_{72}(U_sB-4mw^4N)]
\]
in the binomial basis of m. At a=2j−s, b=s−j and ν=156, use the positive normalization
\[
 \frac{2^{2\nu}(b+\nu)!a!(j-1)_{\underline{\nu+3}}}{2^a j!}.
\]
The bivariate degree bound is 474. The four triangular difference tables have 113,050 entries each:

| Base and sign | Positive | Zero | Negative |
|---|---:|---:|---:|
| (0,600), plus | 80,598 | 32,452 | 0 |
| (0,600), minus | 80,197 | 32,853 | 0 |
| (1200,−156), plus | 108,528 | 4,522 | 0 |
| (1200,−156), minus | 108,455 | 4,595 | 0 |

The 452,200 differences prove nonnegativity by Newton expansion. For s≥2398 the two quadrants cover the support. At b=600 the first positive horizontal orders are 72 and 73, and the next orders through 74 are explicitly checked. For plus take a=72 at even s and a=73 at odd s. For minus take a=74 at even s and a=73 at odd s. In the respective domains p≥72 and p>72, parity gives j=(s+a)/2≤m; also b≥600. Thus a strictly positive term occurs. The equality case in plus gives E_72>0. For 4≤s≤2397 all 4,788 signed rows pass, with 1,243 translated to max(1319,ceil((s+72)/2)); their coefficients are nonnegative and base values positive. The last failing size proves minimality.

## 8. All fixed pools on 181 arms

**Theorem 5.** For every starting leaf b and every one of the \(2^{32399}\) fixed pools S, the shortest length is 91. Put \(C=180!/2^{90}\). The exact number is
\[
 N_b(S)=3C+\sum_{(u,v)\in S}
 w((u-b)\bmod181,(v-b)\bmod181).
\]
The underlying graph consists of the directed rim and both directions between centre and leaves; the pool is any subset of the other 181·179=32,399 directed distinct-leaf arcs. States are inclusion-minimal strongly connected spanning subgraphs, and a step deletes at most two arcs while permitting simultaneous additions. Begin with the rim and both centre arcs at b, and end at the bidirectional star.

Deleting 181 rim arcs needs at least 91 steps, achieved with the empty pool [6]. Only one deletion slot remains, so at most one optional arc can be introduced, once, and later removed. Empty-pool chains contribute 3C. Partition the remaining chains by that unique optional arc and rotate both endpoints. The exact timing formulas in TIMING181.md, obtained from [1,6] at 181 arms, give its weight. The interior term uses f(177,d), and w(0,2)=C/16110. For instance, at b=180 the single arc (180,1) rotates to (0,2). Its pool gives 3C+C/16110 shortest chains.

There are 713 profiles and 4,095 time pairs per profile. All 2,919,735 entries match the formulas. Direct expansion and separate decoding cover 132,673,905 labelled bins: 128,838,539 positive and 3,835,366 zero. The streams are partitioned by nine consecutive tails, except the final singleton tail 180. Their 21 part hashes and complete hash are compared in the verification. Exact byte counts and digests are recorded in the accompanying data and CHECKS.txt. No expanded stream file is stored.

## 9. Reproduction

These computations are author-side checks. The earlier lemmas cited in the proof are inherited. The positive-substitution problem in Section 6 remains open. See README.md for reproduction, CHECKS.txt for execution records and REFERENCES.txt for the six numbered references. The English PDF includes the timing formulas and all 22 witness pairs.

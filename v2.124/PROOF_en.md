# Generative Structural Theory v2.124

## Optimal First Queries at Every Error Budget in All 302,818,560 Separating Interval Repertoires, a Three-Block Reduction, and Shortest-Chain Counts for Every 183-Arm Pool

Koji Okino · SD Lab LLC · ORCID 0009-0003-9273-9813  
7 December 2026 · DOI 10.5281/zenodo.24891378

### Abstract

A fixed identification experiment has 41 interval query types and 42 observational classes. The remaining 13,559,040 separating repertoires in [1] depend on a query whose reply can cross a range boundary. We combine the two affected ranges into one ordered set of 36 labels. For 33 first types the maximal truthful blocks in this set are exactly three intervals. Three finite induction tables prove the required continuations for all substitution budgets at least two. Finite strategies settle the other positive cases. This yields exact first-query costs for all 8,510,739,200 available repertoire and first-type pairs at every substitution and marked-erasure budget. Type 91 is the unique first type that works optimally across all repertoires and budgets. We also obtain K(74) = 2,677 and a formula for every fixed pool on 183 arms.

## 1. Experiment and result

We use the experiment, indexing and class order of [1–6]. A trusted indexed increment tail (354,1,0) fixes denominator 1,003,944. Acquisition of the tail is outside the cost. The 70 compatible continued-fraction histories starting with 5 form 42 classes in the order of data/design115.json. A trial appends c,1 to the same prefix. The admissible next partial quotients form an interval whose two endpoints are read as one symbol. Admissibility asks for a window within a convergent-denominator block with two runs each of strict upper and lower records of $A(H)/H^2$. The sum A(H) accumulates the numbers of first-arrival vectors of positive limiting frequency for increment patterns of the stabilization threshold through length H.

A repertoire P is a subset of the 41 interval types 81 through 121. It separates if every pair of classes differs on some available type. Equivalent indices represent one type. Queries are adaptive and repeatable. Known budgets allow at most e substitutions and u marked erasures on distinct calls. An unregistered ordinary symbol may be mapped to a registered one without increasing any target's mismatch count. The prescribed q in P is the first physical call even if erased. T is the minimum worst-case cost. All continuation queries must be in P.

**Theorem 1.** For every separating repertoire P, every q in P and every pair of nonnegative integer budgets,
\[
 T_{P,q}(e,u)=D_e+u+\mathbf 1_{\{q\notin S_e(P)\}},\qquad
 D_0=5,\quad D_1=8,\quad D_e=3e+6\quad(e\ge2).
\]
Each row starts with available types only. The last column counts optimal pairs across the entire separating family.

| e | Exact rule for S | Optimal pairs |
|---|---|---:|
| 0 | Remove 82, 83, 84, 85, 87, 88, 96, 99, 101, 103 and 105. | 6,567,034,624 |
| 1 | Keep only 91, 107 and 116 when available, plus 90 exactly when 102 or 104 is present. | 912,126,336 |
| 2 | Remove 82 and 83. Retain 96 exactly when 104 and at least one of 113 and 114 are present. Retain 99 exactly when at least one of 104, 116 and 117 is present. Keep all remaining types. | 8,139,902,720 |
| 3 | Remove 82, 83 and 96. Remove 87 if 107 is absent and 99 if 116 is absent. | 7,879,496,192 |
| 4 or more | Remove 82, 83, 87, 96 and 99. | 7,656,709,760 |

Reference [1] proves the zero-substitution result and the entire formula for 289,259,520 repertoires. Its 22 conditions yield 302,818,560 separating repertoires in total. We supply the missing positive-substitution result for the other 13,559,040. Each contains 81 and 118 and lacks 119, 120 and 121. For the adjacent pair (21,22), only type 81 remains. There are 216 inclusion-minimal repertoires in this family. The proof uses all supersets within the family by monotonicity of available actions.

## 2. Combining the first two ranges

Number labels from zero. Write A = [0,12], B = [13,35], J = A union B, and F = [36,41], with closed integer intervals. Every interval type has disjoint reply alphabets on J and F. In particular the three global blocks of 81 are [0,21], [22,35], [36,41]. Its crossing reply is an ordinary block of J.

**Lemma 2.** If J and F have strategies of depth d at least 2e+1 starting with the same physical type, they combine at depth d.

*Proof.* Pad the local strategies. A local prefix of length at least d−2z cannot have two labels with at most e−z mismatches. Otherwise, in the remaining at most 2z calls alternate charges whenever their truths differ, keeping both feasible. Ask the common root and advance the named range. Thereafter ask the next question of the last named range, advancing that local tree only if the name repeats. A return leaves its question pending. On the next call to that range we ask this pending question again; if its local tree has not advanced, this is its root. Repetition is permitted and every physical call is counted. For any feasible label, z foreign replies cost z errors. Each return to its range is preceded by a distinct foreign reply, so there are at most z further calls on which its tree does not advance. Its local prefix therefore has length at least d−2z and at most e−z mismatches. Since z ≤ e and d ≥ 2e+1, its range is named d−z ≥ e+1 times and has a strict majority. Every label in the other range has at least d−z mismatches and is eliminated. The preceding local-prefix test leaves at most one label in the remaining range. A finer physical reply can always be merged before feeding a local tree. Every query still identifies J versus F even if the simulated local question is constant. This proves the lemma.

On F every internal cut is available by separation and within-range contiguity. The F strategy may start with any prescribed physical type and ignore that first reply. At one substitution, the six-label binary strategy needs seven further calls, as checked by the finite recurrence in verify_joint124.py. For e ≥ 2, apply the weighted argument of Section 4 directly to the six labels with residual deadline $d_F=3e+5$ and credit e for each label. Its normalized entries are all −5, and
\[
 6(151/200)^5=\frac{471016354506}{320000000000}<\frac74.
\]
Thus the F continuation needs at most 3e+5 further calls. This argument does not require the 13-label upper bound in [4]. Constant comparisons can be implemented by merging all F replies after separating J from F. The finite checker also verifies the six-label bound through five substitutions.

On J all 35 ordered cuts are implementable, including cut 22 via type 81. For cuts strictly inside A or B, separate the adjacent pair and merge local blocks. Every type except 81 distinguishes A from B. All cuts of B except local cut 9 have a non-81 witness because 81 is constant on their adjacent pair. Any non-81 type separates A and B at their boundary. The program checks the following stronger actions on all 216 minimal supports.

* For 1 ≤ j ≤ 12, split A at j and keep B as a single separate block.
* For 1 ≤ j ≤ 22 except 9, split B at j and keep A as a single separate block.
* For j = 9 in B, use exactly the two J-blocks of 81, including A with the first nine labels of B.
* Use the actual J partitions of 86, 89, 90, 91, 92, 94, 97, 108, 110 and 118. Each belongs to every repertoire under consideration.

## 3. Three maximal blocks

**Lemma 3.** Among starts from 81 through 118 other than 82, 83, 87, 96 and 99, the inclusion-maximal truthful blocks on J are exactly the following three. The collection here ranges over all 33 types, whether or not a particular P contains each type.

| Name | Global class interval | Size | Witness type |
|---|---|---:|---:|
| A0 | [0,21] | 22 | 81 |
| B0 | [13,32] | 20 | 85 |
| C0 | [16,35] | 20 | 101 |

*Proof.* For a non-81 type on this list, the partition of B refines some cut k from 3 through 20 [1]. A block on the left ends at most at global label 32, and one on the right starts at least at 16. Every block of A lies in A0. The two blocks of 81 on J lie in A0 and C0. The witnesses realize the three displayed intervals, which are incomparable. The checker reconstructs the maximal blocks from physical answers. The witness types 85 and 101 need not be available to use the corresponding continuation tables.

After a first reply in J, labels in its truthful block have e credits, all others e−1. Enlarge the block to one of the three above by granting credits. For e ≥ 2 the remaining deadline is d = 3e+5 = 11+3(e−2). Set $c_i=3b_i-d$ for residual credits $b_{i}$. The three entry vectors are −5 on the displayed interval and −8 elsewhere. Winning from these harder states suffices.

## 4. Simultaneous induction

**Lemma 4.** Each entry of Lemma 3 is solvable for every deadline 11+3h, h ≥ 0.

A certificate row consists of the least deadline l, an action and 36 signed entries c. It asserts success for every d = l+3h with budgets $(d+c_i)/3$. Negative budgets represent eliminated labels. The checker rejects nonintegral rows, checks the zero-time case and visits all rows reachable from the stated root. Induct on the actual deadline d. For a one-call action a truthful match adds 1 to $c_{i}$ and a mismatch subtracts 2. For an explicit path of length t choose the least nonnegative deadline n of the form l−t+3h. Raise each coordinate below −21+((−n) mod 3) to that value. This only grants credits, preserving residue. Each resulting state enters a row or satisfies the strict weighted test below.

| Entry | Rows | Ordinary | Pivot | Edges to rows | Weighted exits |
|---|---:|---:|---:|---:|---:|
| A0 | 10,322 | 2,937 | 7,385 | 10,987 | 12,805 |
| B0 | 157,321 | 15,964 | 141,357 | 179,044 | 150,766 |
| C0 | 139,921 | 13,912 | 126,009 | 159,006 | 134,475 |
| Total | 307,564 | 32,813 | 274,751 | 349,037 | 298,046 |

The total is a sum over three tables. No distinctness across tables is assumed. There are 647,083 explicit edges. Ordinary actions use every listed block, including the physical crossing block when 81 is asked.

**Pivot episodes.** We use [3, Sections 4–5] on the ordered 36 labels. A pivot j and initial side require l ≤ 2 and $c_{i}$ ≤ −2 off the pivot. Ask whether the label is on the current outside side. A negative switches sides, a positive stays. Empty sides use constant comparisons. Stop at the first positive time with 2m ≥ k, for m positive and k negative replies. In initial-side, pivot, opposite-side order, the two explicit paths are positive, with changes (1,−2,−2), and negative then positive, with changes (−4,−1,2).

If the deadline interrupts with k > 2m, every nonpivot has at least floor(k/2) charges and 3 floor(k/2) ≥ d−1, exceeding its available triple credit. Otherwise, after an initial negative, the first crossing has k = 2m or 2m−1. In the even case every label has at least m charges, so restart at d−3m. In the odd case with a positive on the initial side, every label again has at least m charges. Ignore one more call and restart if possible. If time ended at 3m−1, every nonpivot is eliminated. In the remaining odd case the charges are (2m,m,m−1). The changes (−3m−1,−1,2) are dominated by the two-step edge. The condition l ≤ 2 ensures that the nonnegative restart or transferred deadline has the required residue and lower bound. Each continuation uses less actual time.

**Weighted exits.** Write x = 151/200, β = x³ and r = 1/(1+x+x²). We choose this simple rational just above the positive root of x³+x² = 1 (approximately 0.754878). It satisfies every contraction and interruption inequality below with exact rational arithmetic; no rounded approximation is used in the certificates. The exit test is
\[
 \sum_i x^{-c_i}<7/4 .
\]
The checker scales every term by the common denominator 200²¹ · 151⁴⁰. It checks the hypotheses of the ordered weighted argument in [3]. For clarity, assign weight $\beta^{-b_i}$ even to labels with negative credit. Total weight starts below $(7/4)x^{-d}$. A cut having at least r of total weight on each side reduces it by a factor at most x. Otherwise take the first pivot reaching cumulative fraction r and start on the heavier outside side. Both outside weights are below r times the total. An immediate positive costs a factor at most β+r(1−β) ≤ x. When all labels incur m charges the factor is at most $\beta^m$. In the last odd case, for outside weights L ≥ R and starting total W,
\[
 W'/\beta^m=W-(1-\beta^m)L+(\beta^{-1}-1)R
 \le W+(1-\beta)^2R/\beta\le W/x.
\]
Completed episodes reduce weight by at least the required factor per call in aggregate. At the deadline two live labels would weigh at least 2. An interruption after t calls leaves each outside label below $r x^{t-1}$ times the entering total, hence below (7/4)r/x < 1. Only the pivot can remain. All required comparisons are available by Section 2. This proves Lemma 4. Cyclic references are allowed because actual remaining time strictly decreases.

An additional table of 17,969 rows starts at the four actual reply blocks of type 91 on J with least residual deadline 2 and the same −5/−8 prescription. It also checks the unrestricted common-start construction separately.

## 5. Small budgets, exceptions and lower bounds

For finite positive cases the supplied strategy tables operate on J itself, including the crossing reply even when both A and B still have live labels. Let $X_{i}$ consist of labels with residual credit i. On reply block R update
\[
 X'_i=(X_i\cap R)\cup(X_{i+1}\setminus R),\qquad X_{e+1}=\varnothing .
\]
If no live label has that truthful reply, map it to any live symbol. This only reduces mismatches. The verifier starts at every physical root block, follows every child with a live truth, and terminates only with at most one live label. Each explicit step reduces the deadline by one. Every supplied row must be reached.

The following common ternary choices on B suffice, namely 97, 108, 110 and 118, with A kept separate. In the following tests the indicated extra types are allowed in addition to these choices and the cuts of Section 2.

| e | Prescribed start | Sufficient additional choices |
|---|---|---|
| 1 | 91, 107, 116 | None |
| 1 | 90 | Either 102 or 104 |
| 2 | 87 | None |
| 2 | 96 | 104 and one of 113 and 114 |
| 2 | 99 | Any one of 104, 116 and 117 |
| 3 | 87 | 107 |
| 3 | 99 | 116 |

For the use of 114 in place of 113, the B-blocks in both cases have sizes 7, 13 and 3 in that order. All A replies are merged. The verifier also reconstructs direct finite strategies for the other positive starts through e = 5 as a cross-check of the unbounded result.

The lower tests in [1,2] restrict to B and apply without a range-separation assumption. At e = 1 the mixed tests exclude starts outside 90, 91, 107, 116. For each conditional failure in the table, allow all remaining interval partitions on B after the forbidden helpers are removed, and all ordered cuts. The inherited exact tests fail even with those enlarged actions. The helper necessities are interval-only claims. At e ≥ 2 types 82 and 83 are constant on B, whose mixed problem alone needs $D_{e}$ calls [4]. Mixed lower tables exclude 96 at e ≥ 3, and 87 and 99 at e ≥ 4 [2]. The 12,007 rows and 336,196 maximal-action checks are replayed.

Lemmas 2–4 and the finite strategies prove every positive entry. The mixed unrestricted lower bound [4] is attained by 91. Discarding an unsuccessful first call and restarting at 91 costs one extra call. For erasures repeat until an ordinary reply arrives. Conversely insert u simulated erasures immediately after the first ordinary call of an erasure-free simulation. This preserves the physical first type and saves u calls in the worst case, since any branch ending during the insertion used only one real call and the original worst-case cost is at least u+1. This proves Theorem 1.

## 6. Counts and a common first query

Conditional counts in the disjoint components of [1] and a second calculation fixing present types, applying deletion–contraction and excluding absent types by inclusion–exclusion agree. Summing the rule by first type gives the totals in Section 1. The newly covered family has 367,991,040 available pairs, with optimal counts 280,824,576, 40,639,104, 351,313,920, 339,538,176 and 329,616,000, respectively. Subtracting these recovers the five earlier totals exactly.

**Corollary 5.** For a fixed repertoire the intersection of the optimal-first sets over every budget is precisely its one-substitution set. Each of its members passes every other row of Theorem 1, and one substitution is among the budgets. These are the size counts.

| Common optimal starts | Repertoires |
|---:|---:|
| 1 | 6,040,320 |
| 2 | 68,188,032 |
| 3 | 144,650,880 |
| 4 | 83,939,328 |

They sum to 302,818,560. Weighting by the first column gives 912,126,336. Every repertoire contains type 91, represented by index 2831, and some have only 91 common to all budgets, so 91 is unique across all repertoires and budgets. The first type may be fixed before learning the budgets. The continuation may depend on them.

## 7. Rank 74

**Theorem 6.** K(74) = 2,677 = K(73)+38. Use the decreasing-absolute-error ordering of interior backward spans and normalization of [1, Sections 7–7a]. For seven odd sizes from 2,669 through 2,681, direct sums and moments agree on 18,697 spans. At 2,675 arms span 2,598 ranks 75th and span 2 ranks 74th. At 2,677 arms span 2,600 ranks 74th and span 2 ranks 75th.

For m ≥ 1338 put q = 73, s = d+3 for span d, p = 2m−s and w = 4m−s. With signed error $E_{p}$, let
\[
 L_p=(2m+p)^4(2m)_{\underline{p+3}},\qquad P_p=4mL_pE_p.
\]
Using the inherited degree bound p+8, the 73 adjacent differences have reduced numerator and denominator coefficients nonnegative in m−1338 with positive constants. Write $E_{2m-s}=U_s/(4mw^4)-N/B$ as in [1]. Expand
\[
 (2m-s)_{\underline{73}}[P_{73}w^4B\pm L_{73}(U_sB-4mw^4N)]
\]
in the binomial basis of m. Put a = 2j−s, b = s−j, ν = 158. Multiply coefficient j by the positive factor
\[
 2^{2\nu}(b+\nu)!a!(j-1)_{\underline{\nu+3}}/(2^a j!).
\]
The degree bound is 3ν+6 = 480. The four triangular Newton tables contain 115,921 entries each.

| Base | Sign | Positive | Zero | Negative |
|---|---|---:|---:|---:|
| (0,600) | + | 82,618 | 33,303 | 0 |
| (0,600) | − | 82,212 | 33,709 | 0 |
| (1200,−158) | + | 111,302 | 4,619 | 0 |
| (1200,−158) | − | 111,228 | 4,693 | 0 |

All 463,684 differences are nonnegative. The quadrants cover the support for s ≥ 2398 since a+2b = s. At b = 600 the first positive horizontal orders are 73 and 74 with positivity checked through 75. For plus choose a = 73 for odd s and 74 for even s. For minus choose 75 for odd s and 74 for even s. Then a ≤ p for p ≥ 73 in plus and p > 73 in minus, so j = (s+a)/2 ≤ m and b ≥ 600. A positive term gives strictness. For 4 ≤ s ≤ 2397 the 4,788 signed rows pass, with 1,260 translated to max(1338,ceil((s+73)/2)). Coefficients are nonnegative and base values positive. The equality case of plus gives $E_{73}>0$. Both signs then give $E_{73}>|E_p|$ for p > 73. The adjacent comparisons and last failure prove the claimed least threshold.

## 8. Every fixed pool on 183 arms

**Theorem 7.** At every starting leaf b and for each of the \(2^{33123}\) fixed pools S the shortest length is 92. With $C=182!/2^{91}$ the number of shortest chains is
\[
 N_b(S)=3C+\sum_{(u,v)\in S}w((u-b)\bmod183,(v-b)\bmod183).
\]
The base graph has a directed rim and both centre arcs at each leaf. S is any subset of the other 183·181 directed distinct-leaf arcs. States are inclusion-minimal strongly connected spanning subgraphs. A step deletes at most two arcs and permits simultaneous additions. Go from the rim with both centre arcs at b to the bidirectional star.

The 183 rim deletions need 92 steps, attained with the empty pool [7]. One deletion slot remains. Each optional arc used must be deleted later, so there is at most one, introduced once. Empty-pool chains contribute 3C. Partition the remaining chains by that arc and rotate both endpoints. The timing formulas of [1,7] at 183 arms are supplied in TIMING183.md. In particular the interior term uses f(179,d) and w(0,2) = C/16471.

There are 721 profiles and 4,186 time pairs, giving 3,018,106 entries. Direct expansion and separate decoding agree on 138,652,878 labelled bins (134,687,643 positive and 3,965,235 zero). Both 42,685,454,434-byte streams are processed incrementally. All 21 part hashes and the overall hash agree. The last part covers tails 180 through 182. This is an author-side computation. REFERENCES.txt supplies the numbered sources.


## 9. Reproduction and verification scope

The distribution contains the exact proof certificates, their replay programs,
the numerical data and the run records. Use 64-bit Python 3.10 or later with
assertions enabled and Node.js 18 or later. No external Python modules are
required. From the extracted distribution directory, run:

~~~text
python -B verify124.py --manifest-only
python -B verify124.py --quick
python -B verify124.py
~~~

The first command verifies file integrity. The quick command replays the
finite and simultaneous-induction certificates, inherited lower certificates,
incidence calculations and arc weights, and checks the saved rank and stream
summaries. Full mode additionally recomputes the seven boundary rows,
timing profiles, the infinite rank comparison and both labelled streams.
The two streams each contain 42,685,454,434 cumulative bytes; they are hashed
incrementally and are not written as files. The sequential launcher applies
a computational ceiling of 27,500,000,000 bytes. Detailed run scope and
measurements are in CHECKS.txt and checks/.

These are author-side proof and computation checks, not independent
validation. The confirmation revision retains all proposed theorem values
and certificate data. It adds the return accounting in Lemma 2, the direct
six-label weighted argument, and the explanation of the rational weight.

## References

1. Okino, K. (2026). Generative Structural Theory v2.123 — All 302,818,560 Separating Interval Repertoires, Optimal First Queries in 289,259,520 Repertoires at Every Error Budget, and Shortest-Chain Counts for Every 181-Arm Pool. Zenodo. DOI 10.5281/zenodo.24863839

2. Okino, K. (2026). Generative Structural Theory v2.122 — Optimal First Queries in 81,788,928 Interval Repertoires, Necessary and Sufficient Additional Types at Three Errors, and Shortest-Chain Counts for Every 179-Arm Pool. Zenodo. DOI 10.5281/zenodo.24860251

3. Okino, K. (2026). Generative Structural Theory v2.121 — Optimal First Queries for All Error Budgets in 78 Interval Repertoires, a Single Ternary Node at Two Errors, and Shortest-Chain Counts for Every 177-Arm Pool. Zenodo. DOI 10.5281/zenodo.24860240

4. Okino, K. (2026). Generative Structural Theory v2.120 — Exact Adaptive Identification for Every Error Budget with Each Minimum Interval Repertoire, a Common Optimal First Query, and Shortest-Chain Counts for Every 175-Arm Pool. Zenodo. DOI 10.5281/zenodo.24860233

5. Okino, K. (2026). Generative Structural Theory v2.119 — All Optimal Fixed Interval Designs, Minimum Query Repertoires for Error-Tolerant Adaptation, and Shortest-Chain Counts for Every 173-Arm Pool. Zenodo. DOI 10.5281/zenodo.24860215

6. Okino, K. (2026). Generative Structural Theory v2.118 — Optimal Adaptive Identification Using Only Admissible Intervals, Exact Costs through Eight Errors, and Shortest-Chain Counts for Every 171-Arm Pool. Zenodo. DOI 10.5281/zenodo.24860206

7. Okino, K. (2026). Generative Structural Theory v2.37. Counting Shortest Chains on Odd Unit-Arm Stars, with Exact Weights for Seven and Nine Arms. Zenodo. DOI 10.5281/zenodo.24575476

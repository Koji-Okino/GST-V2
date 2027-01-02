# Generative Structural Theory v2.120

## Exact Adaptive Identification for Every Error Budget with Each Minimum Interval Repertoire, a Common Optimal First Query, and Shortest-Chain Counts for Every 175-Arm Pool

Koji Okino · SD Lab LLC · ORCID 0009-0003-9273-9813  
Preprint · 6 December 2026 · DOI 10.5281/zenodo.24860233

### Abstract

In the fixed GST experiment with 70 histories and 42 observational classes, a repertoire of only 17 interval partitions attains the full mixed-query optimum. This holds separately for every one of the 14 smallest separating repertoires. For e substituted replies the exact worst-case number is 5 for e=0, 8 for e=1 and 3e+6 for every e≥2. Each marked erasure adds one to the worst-case budget. All repertoires and budgets share exactly one optimal initial query type. We prove a reduction to games with a prescribed first query and give finite certificates for ordered comparisons with unbounded error budgets. We also obtain K(70)=2531 and exact shortest-chain counts for all fixed pools on 175 arms.

## 1. Experiment and statements

Take the trusted indexed eventual increment tail (B,a,j)=(354,1,0) of [1,2]. It fixes the denominator 1,003,944. Its acquisition cost is excluded. The compatible continued-fraction histories beginning with 5 form 42 observational classes among 70 histories. Use zero-based class order from `data/design115.json`. One aims to recover the class. Histories inside the same class cannot be separated by these observations.

Each trial appends c,1 to the same prefix. The admissible interval I_c consists of next partial quotients permitting two runs each of strict upper and lower records of A(H)/H² in one block of convergent denominators. Here A(H) sums, through pattern length H, the counts of first-arrival vectors of positive limiting frequency in the increments of the least stabilization threshold. Both endpoints together form one reply. Mixed observations also allow the size of I_c or its change from c to c+1. Indices with the same equality partition within a modality represent a single type. The inherited finite reduction has 37 increment, 44 size and 41 interval types, in this order in `mix116.py`. The code uses zero-based type numbers. The inherited completeness of the reduction is an input. We recalculate all 70 × 122 representative replies.

Queries can repeat. An adversary can substitute at most e ordinary replies and erase at most u more, with erasures marked. Budgets are known nonnegative integers. One substituted repeat costs one error. Normalize any unregistered symbol to a fixed registered reply of that query. This never increases disagreement with any possible truth. Write T for the minimum worst-case number of calls, and use subscripts M, I and P for all mixed queries, all intervals and a specified repertoire.

By [1] a separating interval repertoire needs at least 17 types. The 14 minimum choices P have common members

\[
86,89,90,91,92,94,97,106,108,110,113,117,120
\]

and one member from each pair (85,93), (99,100), (101,102), (103,104), including at least one of 100,102,104. In that order the pairs have representative indices (705,3539), (5177,5309), (5413,5663), (5860,6017). The common members have indices 1060, 2123, 2477, 2831, 3185, 3893, 4601, 6725, 7433, 8849, 13451, 23009, 63011. These are physical indices, distinct from type numbers.

**Theorem 1.** For every such P and all e,u,

\[
T_M(e,u)=T_I(e,u)=T_P(e,u)=u+D(e),\qquad
D(e)=\begin{cases}5&e=0,\\8&e=1,\\3e+6&e\ge2.\end{cases}
\]

**Theorem 2.** Among these 14 repertoires, type 91, represented by \(I_{2831}\), is the unique type that can start an optimal strategy for every repertoire and every budget. For fixed P and every u the exact sets of optimal first types at e=0 and e=1 are as follows.

| Condition | First types |
|---|---|
| e=0 | P with 85, 99, 101, 103 removed where present |
| e=1 and P contains 100, 101, 103 | 91 only |
| e=1 in the other twelve repertoires | 90 and 91 |

For e≥2 both 90 and 91 work in every P. We leave open whether other first types also work in this range. The uniqueness assertion takes the intersection over repertoires **and** budgets. Equivalent physical indices are identified, and the recorded run for type 91 is [2831,2831].

For example, with nine substitutions and no erasures, adaptation uses 33 calls in the worst case. The shortest fixed design has length 17(2·9+1)=323 by [1]. At 100 substitutions the two lengths are 306 and 3417. These numbers concern the specified experiment. The classical literature [5,6] gives context for search with errors and liar games. We make no general priority claim about ordered search.

## 2. A prescribed first query and three ranges

For every P, each answer block lies in one of G₀=[0,12], G₁=[13,35], G₂=[36,41]. Every internal boundary of each range can be compared by some query of P. Indeed its blocks avoid straddling that cut, so a reply determines the side. `checks/check120.py` checks the range condition and 14(12+22+5)=546 witnesses. In G₁ the two blocks of types 90 and 91 divide the 23 classes after positions 11 and 12 respectively. A constant comparison can use any permitted call and ignore its value.

**Lemma 1 (common start).** Suppose all answer blocks of every allowed query each name a single range. For D≥2e+1, a prescribed first query q works globally in D ordinary calls exactly when it works on each range separately with e substitutions and the same D.

Necessity follows by restriction. Local strategies can map a reply outside their range to a fixed local symbol. For sufficiency pad any early leaf to depth D. At a prefix of length at least D−2z of a local strategy, at most one target can have at most e−z mismatches, for 0≤z≤e. Otherwise in the remaining at most 2z steps give a shared truth when possible and alternate whom to charge when the two truths differ. Both candidates survive, contradicting the depth guarantee. This argument works for adaptive queries and arbitrary finite alphabets.

Run the local strategies in parallel in memory. Ask q once and advance only the strategy of the range named by the first reply. Thereafter ask the next question of the range named by the preceding reply. Advance that strategy only when the new reply names the same range. On a change of range, leave all local states unchanged and change focus. Count global disagreements on **every** ordinary reply, including changes of range.

For a feasible candidate let z count replies naming other ranges. These all disagree. At most z additional replies naming its range occur just after a foreign reply. Its local game has therefore taken at least D−2z steps with at most e−z mismatches. The prefix property proves uniqueness within the range. A feasible range is named at least D−e>D/2 times, so only one range can be feasible. The true target survives. This proves the lemma.

**Lemma 2 (erasures).** Repeating the same query until an ordinary reply costs at most u extra calls. Erasing the first u proves the reverse inequality. The same additivity holds with the first query prescribed. For the latter lower bound, retain the first ordinary call and simulate u consecutive erasures immediately after it, then continue without erasures. A branch stopping before those erasures are exhausted already gives a one-call decision on that branch. The unrestricted lower bound ensures that the original depth minus u is at least one. Thus an optimal first type for a given e is independent of u. All applications here have ordinary depth at least one.

## 3. Two finite minimax calculations

For e≤1 let s,t be disjoint masks of candidates with one and zero substitutions left. Start with all candidates in s for e=1 or in t for e=0. Receiving answer block B gives

\[
(s',t')=(s\cap B,\ (t\cap B)\cup(s\setminus B)).
\]

With at most one live candidate, success is immediate. With two or more and no time left, success is impossible. Otherwise a query succeeds precisely if every child succeeds with one less call. Equal restricted partitions need only be tested once. A constant query can be dropped by contracting its truthful branch. At the forced first step we test even constant queries. A reply missing every live target may be mapped to any live block, since all live targets disagree with it. Equivalently the original child is dominated by that of a live block.

`small120.py` evaluates this exact recurrence separately for each range and intersects the three lists of successful first types, using Lemma 1. The complete lists appear in `data/small120.json`. At depth 5 with no errors, 3, 6, 4 and 1 repertoires admit respectively 14, 15, 16 and 17 first types. At depth 8 with one error the two exceptions are repertoires 3 and 10 (zero-based). The middle range already fails at depths 4 and 7 respectively. This proves the small-budget upper bounds and the corresponding classifications.

For purely binary ordered comparisons define B_n(e) as the optimum on n labels. In the one-error recurrence delete dead labels and try all nontrivial cuts in the remaining order. The volume test in Section 6 prunes impossible states. The two depth transitions are B₁₃(1)=8 and B₂₃(1)=9. The 23-label binary cost at one error exceeds the interval cost, explaining why we retain the full local symbols at that budget.

## 4. Finite certificates valid at arbitrarily large deadlines

**Lemma 3.** Ordered comparisons suffice on 13 labels in 3e+5 calls for all e≥0 and on 23 labels in 3e+6 calls for all e≥2. The latter strategy can start with the cut after 11 or, by reflection, after 12.

A candidate with b_i remaining substitutions is live when b_i≥0. Allow negative budgets. At d calls remaining set c_i=3b_i−d. A certificate row (l,c) asserts that for **every** d=l+3h, h≥0, the budgets (d+c_i)/3 admit a strategy leaving at most one live label. Congruences make these budgets integral. A truthful match adds 1 to c_i and a mismatch subtracts 2. Increasing c_i by a nonnegative multiple of three makes the problem at least as hard. Reversing order preserves it.

The files `data/rules13.tsv` and `data/rules23.tsv` give l, an action code, then the n components of c. Their roots are

\[
(2,(-5)^{13}),\qquad (12,(-6)^{23}),
\]

where the exponent denotes repetition. For the first root take h=e+1 and for the second h=e−2. The second root has action 11. We prove all row assertions simultaneously by strong induction on actual d. If d=0, the checker requires at most one nonnegative component. At a successor costing t calls take the smallest nonnegative l′ in the progression l−t+3h, h≥0. Raise each component to at least −18+((−l′) mod 3), and take the lexicographically smaller orientation. Both terms in the maximum are congruent to \(-l^\prime\) modulo three. Rounding can revive eliminated labels, which only strengthens the required guarantee. Each resulting row is stored or passes the weighted test of Section 5. The true remaining deadline is smaller. Cycles among row identifiers therefore cause no circular inference.

Action a with 1≤a<n asks whether the label lies among the first a. Check the two one-step successors directly. An action n+2j+s uses the zero-based pivot j, starting on its left for s=0 or right for s=1. Denote the starting outside side by L and the other by R. Require l≤2 and c_i≤−2 at every nonpivot. Ask whether the target belongs to the current outside side. An inward reply (no) charges that side and switches sides. An outward reply (yes) charges the pivot and opposite side and keeps the queried side. Stop the episode at the first positive time with 2m≥k, where k counts inward and m outward replies. A deadline can interrupt it.

Only two explicit successors are needed, expressed as changes to c on (L,pivot,R).

| Reply path | Cost | Change |
|---|---:|---|
| Outward | 1 | (+1,−2,−2) |
| Inward then outward | 2 | (−4,−1,+2) |

To see completeness, consider every other possible path.

1. At an unfinished deadline k>2m, so 3⌊k/2⌋≥k+m−1=d−1. Each outside label has at least ⌊k/2⌋ charges, exceeding its budget at most (d−2)/3. Only the pivot can survive.
2. After an initial inward reply the crossing is outward, with k=2m or 2m−1. In the even case each label has at least m charges in 3m calls. Restart the same row at d−3m. Because l≤2, every nonnegative smaller deadline of the same residue is allowed.
3. In the odd case the inward charges on L,R are m,m−1. If any outward reply queried L, every label has at least m charges. Use one ignored call if time remains and restart at d−3m. If no call remains then d=3m−1, and every nonpivot had budget at most m−1.
4. Otherwise all outward replies queried R. The charges are (2m,m,m−1), taking 3m−1 calls. The changes are (−3m−1,−1,+2), bounded above by the second explicit successor. The remaining deadline d−3m+1 is nonnegative and congruent to d−2 modulo three. Since \(l-2\le0\), the progression \(l-2+3h\), \(h\ge0\), starts at or below zero. It contains every nonnegative deadline of this residue, in particular \(d-3m+1\). Apply induction at that strictly smaller deadline.

For example, if \(l=d=5\) and \(m=2\), an odd transfer would leave zero calls, while the two-call successor would start at 3. The requirement \(l\le2\) rules out this gap.

This accounts for all paths, including a pivot at an end of the order. A constant test there can be implemented by ignoring a real reply. The exact checker `certify120.py` visits every stored row and checks all the stated conditions. The separate program `checks/cross120.py` recomputes each edge using actual budgets at its least eligible deadline. Increasing that deadline by three raises all budgets by one and preserves the normalized vector.

| Labels | Rows | Cut rows | Pivot rows | Edges to rows | Edges to weighted test | Distinct weighted states |
|---|---:|---:|---:|---:|---:|---:|
| 13 | 218 | 11 | 207 | 225 | 211 | 192 |
| 23 | 21,268 | 2,500 | 18,768 | 24,502 | 18,034 | 15,554 |

The construction heuristic in `build120.py` is dispensable for the proof. Only the verified finite inequalities, base cases and analytic rules are required.

## 5. The weighted continuation

Adapt the weighted comparison argument of [1,2] to unequal signed budgets. Set

\[
x=151/200,\quad \beta=x^3,\quad r=1/(1+x+x^2).
\]

If \(\sum_i x^{-c_i}<7/4\), the row is solvable. Indeed, keep even the dead candidates, giving i weight \(\beta^{-b_i}\). Total W at entry is \(x^{-d}\sum_i x^{-c_i}\). Every mismatch multiplies the corresponding weight by β. The exact rational inequalities used are

\[
r<1/2,\quad 1-r(1-\beta)=x,\quad \beta+r(1-\beta)\le x,\quad
1+r(1-\beta)^2/\beta\le1/x,\quad (7/4)r<x.
\]

If a cut has both sides of weight at least rW, ask it. Total weight contracts by a factor at most x. Otherwise use the first pivot where cumulative weight reaches rW. Each outside side has weight less than rW. Use the episode of Section 4, starting with the heavier side L, so L≥R, now denoting initial weights. An immediate outward reply leaves at most \(\beta W+(1-\beta)L\le xW\). In the even and odd restart cases each label was charged at least m times, leaving at most \(\beta^m W\) in 3m or 3m−1 calls. In this weighted strategy begin a new test immediately at each crossing. In the remaining odd case,

\[
W'/\beta^m=W-(1-\beta^m)L+(\beta^{-1}-1)R
\le W+(1-\beta)^2R/\beta\le W/x.
\]

Thus after every completed episode the total contracts by at least one factor x per call. At a completed deadline it is below 7/4, whereas two live labels require at least 2. If the last t calls form an unfinished episode, each outside label takes at least ⌊k/2⌋ charges. Its final weight is at most r times the weight at the start of that episode times \(x^{t-1}\), hence below \((7/4)r/x<1\). Only the pivot can be live. This proves the weighted test and completes Lemma 3.

## 6. Lower bounds and assembly of the optimum

We state the inherited obstruction [2, Appendix A, and 3] to make clear how the argument reaches every e. On any subset where every query has at most two truths, a pair with remaining budgets a,b needs a+b+1 calls. An adversary agrees with both when possible and otherwise charges one with credit remaining. Repetition of a separating query attains the bound. For a triple with budgets a,b,c the majority truth charges at most one candidate. If the third is eliminated first, at least c+1+(a−a′)+(b−b′) calls have elapsed, where a′,b′ are the surviving budgets. The pair bound gives a total of at least a+b+c+2.

On such a binary subset, if at least three labels cannot be resolved in d calls, adding h≥0 to all their budgets preserves impossibility in d+3h calls. For h>0 use induction on d. At d=0 any triple suffices. Every first question has a losing child at d−1. With at least three survivors apply induction. With exactly two, let their budgets be a,b. Then a+b+1>d−1. A third label was just eliminated and had zero budget. In the raised child the triple has budgets a+h,b+h,h−1, requiring at least a+b+1+3h more calls. This proves the lift.

A binary subset is also impossible when
\[
\sum_i\sum_{j=0}^{b_i}\binom dj>2^d .
\]
Restrict replies at each node to two including all truths on that subset, adding a spare reply for a constant test, or contract the constant test. Pad early leaves. For each target the error-position subsets give distinct paths, and paths of different targets must be disjoint.

On G₁ the entire mixed game can have more than two replies. Reconstruct all 117 distinct partitions and the 36 maximal refinements. Every coarser partition can be simulated by merging answers of a refinement without increasing the error count. The following inclusive subranges are binary for all queries.

\[
[13,28],\ [14,29],\ [17,30],\ [19,32],\ [21,34],\ [22,35].
\]

Each row of `data/lower117.json` gives d and masks S_i of targets with i errors left. For a reply B use \((S_i\cap B)\cup(S_{i+1}\setminus B)\), taking missing masks empty. Each row asserts impossibility after raising all budgets by h and the deadline by 3h, for all h≥0. Process rows by increasing d. A constant question can be contracted along its truthful branch in a shortest successful strategy. For each other maximal query find a reply giving a binary triple or a binary volume obstruction with at least three labels, or an earlier certified row. The binary obstructions lift as above, and any extra survivors may be ignored. The algorithm `lower117.py` checks 36 branches each for the e=0 and e=1 roots excluding depths 4 and 7. At e=2 it checks 496 rows and 17,856 decisions, comprising 10,109 triple, 5,302 volume, 993 earlier-row and 1,452 constant cases. The root excludes 11+3h calls at e=2+h. This proves \(T_M(e,0)\ge D(e)\).

For e≥2 the middle range uses the 23-label strategy of Lemma 3, reflected to start at type 91. Use the unreflected strategy for type 90. On both outer ranges spend the same first call, ignore its local value and use the 13-label strategy in D(e)−1 calls. Pad six labels to thirteen by appending dummy labels. Each internal comparison is implemented by an available interval and a map to a side. A truthful interval always gives the truthful side. Cuts outside the real labels have constant truth. The local strategies therefore have a common first query. Lemma 1 assembles the global strategy. For e≤1 use Section 3. Since \(T_M\le T_I\le T_P\), the lower bound proves equality. Lemma 2 adds u. The two exceptional one-error repertoires force type 91 in the universal intersection, completing Theorems 1 and 2.

**Corollary 3.** For ordered binary comparisons, \(B_{13}(0)=4\) and \(B_{13}(e)=3e+5\) for e≥1. Also \(B_{23}(0)=5,\ B_{23}(1)=9,\ B_{23}(e)=3e+6\) for e≥2. The zero-error cases are ordinary binary search. For 13 labels lift impossibility at e=1,d=7, then use Lemma 3. For 23 labels use the one-error recurrence, then the mixed lower bound **on G₁ itself**, where any ordered cut can be realized by an interval. A cheaper binary strategy would violate that lower bound.

## 7. Rank 70

**Theorem 4.** K(70)=2531, an increase of 36 from K(69)=2495.

On the odd unit-arm star with 2m+1 arms, order interior backward spans by decreasing absolute error. K(r) is the least odd arm count from which the r longest occupy the first r positions permanently in strict order, longest first. Use the error and polynomial degree lemmas of [2, Section 6]. For span d set s=d+3, p=2m−s, z=2m, w=4m−s. The implementation evaluates

\[
E_p=U/(4mw^4)-N/B,\quad B=s(s-1)(s-2)\binom{2m}{s},
\quad U=4ms^2w^2-s(48z^3-44sz^2+6s^2z-s^3)-2[ s=4 ]w^4.
\]

Here N is the binomial sum in [2, Section 6.2], implemented explicitly for all s in `baseline107/baseline106/scripts/direct_rows.py`. Direct summation and binomial moments agree on all 17,675 spans at 2523,2525,…,2535 arms. At 2529 arms span 2456 ranks 71 and span two ranks 70. At 2531 span 2458 ranks 70 and span two ranks 71. The strict prefix rises from 69 to 70.

To certify the infinite ray take q=69, m≥1265. Write \(L_p=(2m+p)^4(2m)_{\underline{p+3}}\) with a falling factorial and \(P_p=4mL_p E_p\). The inherited bound deg P_p≤p+8 permits integer interpolation. After clearing denominators and cancelling common factors all 69 adjacent differences have positive constants and nonnegative coefficients in m−1265 in numerator and denominator. Hence \(E_0>\cdots>E_{69}\).

For \(E_q\pm E_{2m-s}\) expand \((2m-s)_{\underline q}\,[P_qw^4B\pm L_q(UB-4mw^4N)]\) in the basis \(\binom mj\). Write a=2j−s, b=s−j, ν=2q+12=150. Multiply each coefficient by the positive factor \(2^{2\nu}(b+\nu)!\,a!\,(j-1)_{\underline{\nu+3}}/(2^a j!)\) on the two large quadrants. By the same normalization lemma its total degree is at most 3ν+6=456. The mixed forward differences through that degree give the following counts.

| Base | Sign | Positive | Zero | Negative |
|---|---|---:|---:|---:|
| (0,600) | + | 74,688 | 29,965 | 0 |
| (0,600) | − | 74,302 | 30,351 | 0 |
| (1200,−150) | + | 100,416 | 4,237 | 0 |
| (1200,−150) | − | 100,346 | 4,307 | 0 |

Newton expansion gives nonnegativity throughout both quadrants. They cover the support a≥0,b≥−150 when s=a+2b≥2398. The first positive horizontal orders at (0,600) are 69 and 70. For even s take a=70 for both signs. For odd s take 69 for plus and 71 for minus. Then b≥600 and j=(s+a)/2≤m by parity since p≥69 for plus and p≥70 for strict minus. Thus a positive term occurs. The comparison at p=69 with plus also proves E₆₉>0.

For 4≤s≤2397 all 4788 signed rows pass. Of these 1191 need translation to \(m_0=\max(1265,\lceil(s+69)/2\rceil)\) by the binomial addition formula. The resulting coefficients are nonnegative with positive base values. Thus \(E_{69}>|E_p|\) for every shorter span. `ray70.mjs` recomputes the certificate. The last failure at 2529 proves minimality.

## 8. Every fixed pool on 175 arms

**Theorem 5.** Each of the \(2^{30275}\) optional directed-arc pools S has shortest length 88 at every starting leaf b. Write \(C=174!/2^{87}\). Then

\[
N_b(S)=3C+\sum_{(u,v)\in S}w((u-b)\bmod175,(v-b)\bmod175).
\]

Leaves are numbered cyclically. Base arcs are the directed rim and both directions between the centre and each leaf. Optional arcs join distinct leaves and exclude the rim. A state is an inclusion-minimal strongly connected spanning subgraph. At each step at most two arcs are deleted and permitted arcs can be added simultaneously. Count state sequences from the rim with both centre arcs at b to the bidirectional star.

Deleting the 175 rim arcs takes at least 88 steps, achieved with the empty pool [4]. Of 176 available deletion slots only one can be used for another arc. Each introduced optional arc must disappear before the target. Hence a shortest chain uses at most one such arc, at most once. The empty pool contributes 3C by [4]. Group the remaining chains by their unique optional arc, rotate by −b, and apply the timing rules of [2,4]. The complete specialization is in `TIMING175.md`. Both residues have modulus 175 and the interior falling factorial is f(171,d). The arc b→b+2 contributes C/15051.

| Family | Arcs | Profiles | Positive bins | Zero bins |
|---|---:|---:|---:|---:|
| Start-incident | 346 | 173 | 15,138 | 1,309,350 |
| Forward | 14,878 | 172 | 56,938,106 | 14,878 |
| Interior backward | 14,706 | 171 | 55,015,146 | 1,279,422 |
| One boundary contact | 344 | 172 | 461,390 | 855,442 |
| Both boundary contacts | 1 | 1 | 87 | 3,741 |
| Total | 30,275 | 689 | 112,429,867 | 3,462,833 |

Each profile has 3828 introduction/removal pairs. The 2,637,492 profile entries yield 115,892,700 labelled bins. The direct formula stream and the profile decoder agree on all 20 part hashes and the whole 33,735,203,656-byte stream including its header. The final part covers leaf labels 171–174. The stream is hashed incrementally. Its SHA-256 is

`9c8a13c0fa7843670ccfd05bba66fca75f7b54eba8198aca5248f617a69850ca`.

## 9. Scope

The all-budget conclusions use the finite certificates and proofs above. The executable decoder and simulations provide additional checks. The extended tests enumerate 115,280 binary target/error-position words across seven finite cases. The full interval simulations cover 14,112 seeded trials and seven stress trials at e=100. None of these samples supplies the inference to unbounded e. The result assumes a trusted tail and the given 42-class reduction. It gives no optimum for other denominators, for a corrupted tail or for physical noise outside the specified model.

### References

1. Okino, K. (2026). Generative Structural Theory v2.119 — All Optimal Fixed Interval Designs, Minimum Query Repertoires for Error-Tolerant Adaptation, and Shortest-Chain Counts for Every 173-Arm Pool. Zenodo. DOI 10.5281/zenodo.24860215
2. Okino, K. (2026). Generative Structural Theory v2.118 — Optimal Adaptive Identification Using Only Admissible Intervals, Exact Costs through Eight Errors, and Shortest-Chain Counts for Every 171-Arm Pool. Zenodo. DOI 10.5281/zenodo.24860206
3. Okino, K. (2026). Generative Structural Theory v2.117 — Repeated Readings with Multiple Errors, Adaptive Query Counts with Slope Three and Uniform Bounds, and Shortest-Chain Counts for Every 169-Arm Pool. Zenodo. DOI 10.5281/zenodo.24850361
4. Okino, K. (2026). Generative Structural Theory v2.37. Counting Shortest Chains on Odd Unit-Arm Stars, with Exact Weights for Seven and Nine Arms. Zenodo. DOI 10.5281/zenodo.24575476
5. Rivest, R. L., Meyer, A. R., Kleitman, D. J., Winklmann, K., and Spencer, J. (1980). Coping with errors in binary search procedures. Journal of Computer and System Sciences, 20(3), 396–404. <https://doi.org/10.1016/0022-0000(80)90014-8>
6. Spencer, J., and Winkler, P. (1992). Three Thresholds for a Liar. Combinatorics, Probability and Computing, 1(1), 81–93. <https://doi.org/10.1017/S0963548300000080>

Copyright 2026 Koji Okino. Creative Commons Attribution 4.0 International.
